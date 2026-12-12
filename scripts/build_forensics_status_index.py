#!/usr/bin/env python3
"""Build a metadata-only status index from a forensics JSON report and CATALOG.csv.

This script reads only scanner JSON and catalog metadata. It never opens,
decodes, or modifies source ECU/data files.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

FIELDS = (
    "path", "catalog_category", "extension", "size_bytes", "sha256",
    "detected_type", "extension_match", "read_status", "structure_status",
    "classification", "duplicate_group", "duplicate_count", "notes",
)


def read_catalog(path: Path) -> dict[str, str]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"path", "category"}.issubset(reader.fieldnames or []):
            raise ValueError("CATALOG.csv must contain path and category columns")
        return {row["path"]: row["category"] for row in reader if row.get("path")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forensics-json", required=True, type=Path)
    parser.add_argument("--catalog", type=Path, default=Path("CATALOG.csv"))
    parser.add_argument("--csv-out", type=Path, default=Path("FORENSICS-STATUS-INDEX.csv"))
    parser.add_argument("--summary-out", type=Path, default=Path("FORENSICS-STATUS-SUMMARY.md"))
    args = parser.parse_args()

    report = json.loads(args.forensics_json.read_text(encoding="utf-8"))
    records = report.get("records")
    if not isinstance(records, list):
        raise ValueError("Forensics JSON must contain a records array")

    categories = read_catalog(args.catalog)
    args.csv_out.parent.mkdir(parents=True, exist_ok=True)
    counts: Counter[str] = Counter()
    missing = 0

    with args.csv_out.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        for item in sorted(records, key=lambda row: row.get("path", "")):
            path = item.get("path", "")
            category = categories.get(path, "not_in_catalog")
            missing += category == "not_in_catalog"
            counts[item.get("classification", "unclassified")] += 1
            row = {key: item.get(key, "") for key in FIELDS}
            row["catalog_category"] = category
            writer.writerow(row)

    duplicate_groups = {
        item.get("duplicate_group")
        for item in records
        if item.get("duplicate_group")
    }
    mismatches = [
        item for item in records
        if item.get("classification") == "extension_signature_mismatch"
    ]

    lines = [
        "# Forensics status index",
        "",
        f"- Scan timestamp (UTC): {report.get('scan_timestamp_utc', 'unknown')}",
        f"- Files in report: {len(records)}",
        f"- Paths absent from catalog: {missing}",
        f"- Exact SHA-256 duplicate groups: {len(duplicate_groups)}",
        "",
        "## Classification counts",
        "",
        "| Classification | Files |",
        "|---|---:|",
    ]
    lines.extend(f"| {name} | {count} |" for name, count in sorted(counts.items()))
    lines.extend(["", "## Extension/signature review queue", ""])
    if mismatches:
        lines.extend(
            f"- {item.get('path', 'unknown')} — detected "
            f"{item.get('detected_type', 'unknown')}; verify provenance separately."
            for item in mismatches
        )
    else:
        lines.append("- No mismatch recorded.")

    lines.extend([
        "",
        "## Interpretation limits",
        "",
        "- A successful read and SHA-256 prove only that bytes were read and hashed.",
        "- Unknown binary/data formats remain opaque; they are not automatically damaged.",
        "- Limited validation is not semantic or compatibility validation.",
        "- Duplicate hashes do not prove interchangeability.",
        "- No source files are decoded, modified, moved, renamed, or deleted.",
        "",
    ])
    args.summary_out.write_text("\n".join(lines), encoding="utf-8")
    print(
        f"Indexed {len(records)} records; {len(duplicate_groups)} duplicate groups; "
        f"{missing} paths absent from catalog."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
