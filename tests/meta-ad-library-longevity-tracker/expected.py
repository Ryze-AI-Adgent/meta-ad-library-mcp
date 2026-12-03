"""meta-ad-library-longevity-tracker: recompute the expected numbers from a Meta Ad Library capture sheet (standard library only).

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
    p1 = os.path.join(HERE, "input", "ad-library-2026-11-02.csv")
    p2 = os.path.join(HERE, "input", "ad-library-2026-11-30.csv")
    raw1, r1, d1 = load(p1)
    raw2, r2, d2 = load(p2)
    a = {r["library_id"]: r for r in r1}
    b = {r["library_id"]: r for r in r2}
    gap = days(r1[0]["capture_date"], r2[0]["capture_date"])
    print(f"Snapshot 1 {r1[0]['capture_date']}: rows {len(raw1)}, dup {len(d1)}, IDs {len(a)}; "
          f"snapshot 2 {r2[0]['capture_date']}: rows {len(raw2)}, dup {len(d2)} ({fmt_ids(d2)}), IDs {len(b)}; gap {gap} days")
    new = sorted(set(b) - set(a)); gone = sorted(set(a) - set(b)); both = sorted(set(a) & set(b))
    changed = [i for i in both if a[i]["status"] != b[i]["status"]]
    print(f"new {len(new)}: {fmt_ids(new)}")
    print(f"still observed {len(both)}; status changed {len(changed)}: " +
          ", ".join(f"{i} {a[i]['status']} -> {b[i]['status']} (ended {b[i]['ended']})" for i in changed))
    print(f"no longer observed {len(gone)}: {fmt_ids(gone)}")
    for pg in OrderedDict.fromkeys(r["page_name"] for r in r2):
        print(f"  {pg}: new {sum(1 for i in new if b[i]['page_name'] == pg)}, still {sum(1 for i in both if b[i]['page_name'] == pg)}, "
              f"gone {sum(1 for i in gone if a[i]['page_name'] == pg)}")
    f1 = {(f["page_id"], f["hook"]): f for f in families(r1)}
    f2 = {(f["page_id"], f["hook"]): f for f in families(r2)}
    print()
    print("| Family (Library IDs) | Page | Snapshot 1 | Snapshot 2 | Age at snapshot 2 | Versions, 1 to 2 | Signal |")
    print("|---|---|---|---|---|---|---|")
    keys = list(OrderedDict.fromkeys(list(f1) + list(f2)))
    def srt(k):
        f = f2.get(k)
        return -(f["age"] if f and f["age"] is not None else -1)
    surv = defaultdict(list)
    for k in sorted(keys, key=srt):
        x, y = f1.get(k), f2.get(k)
        s1 = x["status"] if x else "not in snapshot 1"
        s2 = y["status"] if y else "no longer observed"
        if y and y["status"] == "Inactive":
            s2 = f"Inactive (ended {y['ended']})"
        age = (str(y["age"]) if y["age"] is not None else "unknown") if y and y["status"] == "Active" else "-"
        v1 = max(len(x["active_ids"]), x["versions"]) if x else None
        v2 = max(len(y["active_ids"]), y["versions"]) if y and y["status"] == "Active" else None
        sig = []
        if x and y and x["status"] == "Active" and y["status"] == "Active" and v1 and v2 and v2 > v1:
            sig.append("growing family")
        if x and y and y["status"] == "Active" and y["age"] is not None and y["age"] >= 90:
            sig.append("steady long-runner")
        if y and not x and y["status"] == "Inactive":
            sig.append("quick stop")
        if x and x["status"] == "Active":
            if y and y["status"] == "Active":
                surv["still active"].append(k[1][:28])
            elif y:
                surv["seen stopped"].append(k[1][:28])
            else:
                surv["no longer observed"].append(k[1][:28])
        if y and not x:
            surv["new family"].append(k[1][:28])
        ids = fmt_ids(y["ids"] if y else x["ids"])
        pg = (y or x)["page"]
        print(f"| {ids} | {pg} | {s1} | {s2} | {age} | {v1 if v1 else '-'} to {v2 if v2 else '-'} | {', '.join(sig) or ''} |")
    print()
    for k2, v in surv.items():
        print(k2, len(v), v)
    newf = [f2[k] for k in f2 if k not in f1]
    starts = sorted((f["start"], f["page"], f["angle"]) for f in newf if f["start"])
    print("New families by start:", starts)


if __name__ == "__main__":
    main()
