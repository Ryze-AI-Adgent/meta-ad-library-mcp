from datetime import date
from argparse import ArgumentParser
import csv
from pathlib import Path


def read_rows(path, required):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError(f"{path.name}: missing columns or duplicate headers")
        missing = sorted(set(required) - set(reader.fieldnames))
        if missing:
            raise ValueError(f"{path.name}: missing columns: {', '.join(missing)}")
        rows = list(reader)
        if not rows:
            raise ValueError(f"{path.name}: no data rows")
        if any(None in row or None in row.values() for row in rows):
            raise ValueError(f"{path.name}: rows must have the same columns as the header")
        return rows


def read_snapshot(path):
    rows = read_rows(path, ("capture_date", "country", "page_id", "library_id", "status"))
    scope = {(date.fromisoformat(row["capture_date"]), row["country"].strip()) for row in rows}
    if len(scope) != 1 or not next(iter(scope))[1]:
        raise ValueError(f"{path.name}: use one capture date and country per file")
    captured, country = next(iter(scope))
    ads = {}
    for row in rows:
        identity, page = row["library_id"].strip(), row["page_id"].strip()
        if not identity or not page:
            raise ValueError(f"{path.name}: blank Library or Page ID")
        value = (page, row["status"].strip().casefold())
        if identity in ads and ads[identity] != value:
            raise ValueError(f"{path.name}: conflicting status or Page for Library ID {identity}")
        ads[identity] = value
    return captured, country, ads


def compare(first_path, second_path):
    earlier, country, first = read_snapshot(first_path)
    later, second_country, second = read_snapshot(second_path)
    if country.casefold() != second_country.casefold() or later <= earlier:
        raise ValueError("use the same country and an earlier snapshot first")
    shared = first.keys() & second.keys()
    if any(first[identity][0] != second[identity][0] for identity in shared):
        raise ValueError("a shared Library ID points to different Page IDs")
    new, missing = second.keys() - first.keys(), first.keys() - second.keys()
    stopped = sum(first[identity][1] == "active" and second[identity][1] == "inactive" for identity in shared)
    unknown = sum(not status or status not in {"active", "inactive"} for _, status in second.values())
    output = [
        f"{country} | {earlier} to {later} | {(later - earlier).days} days",
        f"{len(new)} new | {len(shared)} still observed | {len(missing)} no longer observed",
        f"{stopped} explicitly moved from active to inactive",
        f"Unknown status in second capture: {unknown} observed IDs",
        "No longer observed IDs: " + (", ".join(sorted(missing)) or "none"),
    ]
    if {page for page, _ in first.values()} != {page for page, _ in second.values()}:
        output.append("Observed Page coverage changed. Check the original filters before interpreting gaps.")
    return output


if __name__ == "__main__":
    parser = ArgumentParser(description="Compare two Meta Ad Library captures by Library ID.")
    parser.add_argument("earlier", type=Path)
    parser.add_argument("later", type=Path)
    args = parser.parse_args()
    try:
        print("\n".join(compare(args.earlier, args.later)))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"{error}\n")
