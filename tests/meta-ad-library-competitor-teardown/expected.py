"""meta-ad-library-competitor-teardown: recompute the expected numbers from a Meta Ad Library capture sheet (standard library only).

Rules come from the skill: one row per Library ID per snapshot, creative family = same Page + same
first sentence of the primary text + same headline + same call to action + same destination.
Age = days from 'started_running' to the capture date, for active rows with a shown start date.
Angle and offer labels are a reference coding by a person (judgement, listed below), not computed.
"""
import csv
import datetime as dt
import os
import re
import sys
from collections import OrderedDict, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))

# Reference coding of each family (primary angle, offer type, offer detail). Judgement, see the skill.
CODING = {
    "Stop paying to ship water.": ("problem-solution", "percent off", "20% off starter kit"),
    "Same bathroom, 30 seconds apart.": ("transformation", "none", ""),
    "Rated 4.8 out of 5 by 3,100 customers.": ("testimonial", "free shipping", "free shipping over 30 EUR"),
    "Black Friday: 30% off every refill tablet.": ("promotional offer", "percent off + deadline", "30% off, ends Monday"),
    "How it works: drop, fill, spray.": ("demonstration", "none", ""),
    "Plastic-free cleaning, from cupboard to bin.": ("values", "none", ""),
    "Your laundry detergent, 94% lighter.": ("demonstration", "multi-buy", "buy 2 packs, get 1 free"),
    "Dermatologist tested for sensitive skin.": ("authority", "none", ""),
    "\"I switched six months ago and I'm never going back.\"": ("testimonial", "none", ""),
    "Black Friday: 25% off laundry strips, this week only.": ("promotional offer", "percent off + deadline", "25% off, this week only"),
    "Try a full month.": ("risk reversal", "guarantee", "30-day money-back guarantee"),
    "Liquid detergent vs.": ("comparison", "none", ""),
    "New: unscented strips for sensitive skin.": ("product launch", "none", ""),
    "Greasy hob, one spray, one wipe.": ("transformation", "first-order discount", "15% off first order"),
    "We started CleanCrate in a Cork kitchen after one too many headaches from bleach.": ("founder story", "none", ""),
    "12,000 Irish homes clean with CleanCrate.": ("testimonial", "none", ""),
    "Black Friday: 30% off + free shipping on every crate.": ("promotional offer", "percent off + free shipping", "30% off + free shipping"),
    "That bleach smell is a sign.": ("problem-solution", "none", ""),
    "Summer refill sale: 3 refill packs for 25 EUR.": ("promotional offer", "fixed bundle", "3 packs for 25 EUR"),
    "Halloween stains?": ("demonstration", "none", ""),
}
ANGLES = ["problem-solution", "transformation", "demonstration", "testimonial", "authority", "promotional offer",
          "risk reversal", "comparison", "values", "founder story", "product launch", "objection / FAQ", "humor",
          "lifestyle / identity"]


def first_sentence(t):
    m = re.match(r"(.+?[.?!]\"?)(\s|$)", t.strip())
    return m.group(1) if m else t.strip()


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    seen, out, dups = set(), [], []
    for r in rows:
        if r["library_id"] in seen:
            dups.append(r["library_id"])
            continue
        seen.add(r["library_id"])
        out.append(r)
    return rows, out, dups


def days(a, b):
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


def families(rows):
    fam = OrderedDict()
    for r in rows:
        key = (r["page_id"], first_sentence(r["primary_text"]), r["headline"], r["cta_button"], r["link"])
        fam.setdefault(key, []).append(r)
    out = []
    for key, rs in fam.items():
        hook = key[1]
        angle, otype, odetail = CODING.get(hook, ("unknown", "unknown", ""))
        active = [r for r in rs if r["status"] == "Active"]
        ages = [days(r["started_running"], r["capture_date"]) for r in active if r["started_running"]]
        out.append({
            "page": rs[0]["page_name"], "page_id": key[0], "hook": hook, "headline": key[2], "ids": [r["library_id"] for r in rs],
            "active_ids": [r["library_id"] for r in active], "format": rs[0]["format"], "angle": angle,
            "offer_type": otype, "offer": odetail, "cta": key[3], "link": key[4],
            "status": "Active" if active else "Inactive",
            "age": max(ages) if ages else None,
            "versions": max(int(r["ads_using_this_creative"] or 1) for r in rs),
            "start": min((r["started_running"] for r in rs if r["started_running"]), default=""),
            "ended": max((r["ended"] for r in rs if r["ended"]), default=""),
        })
    return out


def age_label(a):
    if a is None:
        return "age unknown"
    if a >= 90:
        return "evergreen (90+ days)"
    if a >= 30:
        return "long-running (30+ days)"
    return "new (under 30 days)"


def winner_tier(f):
    """Long-runner signal (rule of thumb, never proof of results)."""
    if f["status"] != "Active" or f["age"] is None:
        return None
    variants = max(len(f["active_ids"]), f["versions"])
    if f["age"] >= 60 and variants >= 2:
        return "strong"
    if f["age"] >= 30:
        return "medium"
    return None


def fmt_ids(ids):
    return ", ".join(ids)


def main():
    path = os.path.join(HERE, "input", "ad-library-2026-11-30.csv")
    page = sys.argv[1] if len(sys.argv) > 1 else "Brightleaf Home"
    raw, rows, dups = load(path)
    raw_p = [r for r in raw if r["page_name"] == page]
    rows_p = [r for r in rows if r["page_name"] == page]
    dups_p = [d for d in dups if any(r["library_id"] == d for r in rows_p)]
    fams = families(rows_p)
    act = [f for f in fams if f["status"] == "Active"]
    print(f"Page: {page}; capture {rows_p[0]['capture_date']}, {rows_p[0]['country']}")
    print(f"Rows {len(raw_p)}, duplicates removed {len(dups_p)} ({fmt_ids(dups_p)}), distinct IDs {len(rows_p)}, "
          f"families {len(fams)} (active {len(act)}, inactive {len(fams) - len(act)})")
    print("Unknown start dates (active):", [r["library_id"] for r in rows_p if r["status"] == "Active" and not r["started_running"]])
    print()
    print("| Family (Library IDs) | Angle | Hook | Format | Offer | Status and age | Versions |")
    print("|---|---|---|---|---|---|---|")
    order = sorted(fams, key=lambda f: (f["status"] != "Active", -(f["age"] if f["age"] is not None else -1)))
    for f in order:
        if f["status"] == "Active":
            st = f"Active, {f['age']} days, {age_label(f['age'])}" if f["age"] is not None else "Active, age unknown"
        else:
            st = f"Inactive, ran {f['start']} to {f['ended']} ({days(f['start'], f['ended'])} days)"
        print(f"| {fmt_ids(f['ids'])} | {f['angle']} | {f['hook']} | {f['format']} | {f['offer'] or 'none'} | {st} | {f['versions']} |")
    print()
    for k in ("format", "angle", "offer_type"):
        c = defaultdict(int)
        for f in act:
            c[f[k]] += 1
        print(f"Active {k} mix:", dict(sorted(c.items(), key=lambda x: -x[1])))
    print("Long-running active families (30+ days):", [(f["hook"][:30], f["age"]) for f in act if f["age"] and f["age"] >= 30])


if __name__ == "__main__":
    main()
