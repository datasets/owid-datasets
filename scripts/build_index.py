"""Build data/index.csv: one row per dataset in this collection.

DataHub's page times out listing all 914 CSVs as resources, so the root
datapackage.json lists only this catalogue; datapackage-all.json keeps every
CSV as a resource for programmatic use.
"""
import csv
import json
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://datahub.io/core/owid-datasets/_r/-/"


def main():
    full = json.load(open(os.path.join(ROOT, "datapackage-all.json")))
    out = []
    for res in full["resources"]:
        path = res["path"]
        folder = os.path.dirname(path)
        meta_path = os.path.join(ROOT, folder, "datapackage.old.json")
        meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {}
        sources = meta.get("sources") or [{}]
        with open(os.path.join(ROOT, path), newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader, [])
            rows = [r for r in reader if any(c.strip() for c in r)]  # nine upstream CSVs are header-only
        years = []
        if "Year" in header:
            i = header.index("Year")
            years = [int(r[i]) for r in rows if len(r) > i and r[i].lstrip("-").isdigit()]
        entities = len({r[0] for r in rows if r}) if header[:1] == ["Entity"] else ""
        out.append({
            "dataset": (meta.get("title") or os.path.basename(folder)).strip(),
            "source": (sources[0].get("name") or "").strip(),
            "source_url": (sources[0].get("link") or "").strip(),
            "first_year": min(years) if years else "",
            "last_year": max(years) if years else "",
            "countries_or_regions": entities,
            "rows": len(rows),
            "csv_url": BASE + quote(path),
        })
    out.sort(key=lambda r: r["dataset"].lower())
    with open(os.path.join(ROOT, "data", "index.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(f"wrote {len(out)} datasets to data/index.csv")


if __name__ == "__main__":
    main()
