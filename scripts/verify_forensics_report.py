#!/usr/bin/env python3
"""Cross-check read-only forensics JSON/CSV output against the repository catalog."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def fail(message: str) -> int:
    print(f"FAIL: {message}", file=sys.stderr)
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report-dir", type=Path, required=True)
    parser.add_argument("--catalog", type=Path, required=True)
    args = parser.parse_args()

    json_path = args.report_dir / "file-forensics.json"
    csv_path = args.report_dir / "file-forensics.csv"
    if not json_path.is_file() or not csv_path.is_file():
        return fail("forensics JSON or CSV report is missing")

    try:
        payload = json.loads(json_path.read_text(encoding="utf-8"))
        records = payload["records"]
        with csv_path.open(encoding="utf-8-sig", newline="") as stream:
            csv_records = list(csv.DictReader(stream))
        with args.catalog.open(encoding="utf-8-sig", newline="") as stream:
            catalog_records = list(csv.DictReader(stream))
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError) as exc:
        return fail(f"cannot parse report/catalog: {type(exc).__name__}: {exc}")

    if len(records) != payload.get("source_files"):
        return fail("JSON source_files does not match its records length")
    if len(records) != len(csv_records):
        return fail("JSON and CSV record counts differ")

    json_by_path = {row.get("path"): row for row in records}
    csv_by_path = {row.get("path"): row for row in csv_records}
    if len(json_by_path) != len(records) or len(csv_by_path) != len(csv_records):
        return fail("duplicate paths found in report")
    if json_by_path.keys() != csv_by_path.keys():
        return fail("JSON and CSV path sets differ")

    for path, row in json_by_path.items():
        digest = row.get("sha256", "")
        if row.get("read_status") == "read_ok" and not SHA256_RE.fullmatch(digest):
            return fail(f"invalid SHA-256 for {path}")
        csv_row = csv_by_path[path]
        for field in ("size_bytes", "sha256", "classification", "read_status"):
            if str(row.get(field, "")) != str(csv_row.get(field, "")):
                return fail(f"JSON/CSV mismatch for {path}: {field}")

    checked_catalog = 0
    for item in catalog_records:
        path = item.get("path", "")
        scanned = json_by_path.get(path)
        if scanned is None:
            return fail(f"catalog path missing from scan: {path}")
        if str(scanned.get("size_bytes")) != str(item.get("size_bytes")):
            return fail(f"catalog size mismatch: {path}")
        if scanned.get("sha256") != item.get("sha256"):
            return fail(f"catalog SHA-256 mismatch: {path}")
        checked_catalog += 1

    duplicate_members: dict[str, list[dict]] = {}
    for row in records:
        group = row.get("duplicate_group")
        if group:
            duplicate_members.setdefault(group, []).append(row)
    for group, members in duplicate_members.items():
        expected_count = len(members)
        if any(row.get("duplicate_count") != expected_count for row in members):
            return fail(f"duplicate group count mismatch: {group}")

    print(
        "PASS: "
        f"{len(records)} scanned records; "
        f"{len(csv_records)} CSV records; "
        f"{checked_catalog} catalog entries cross-checked; "
        f"{len(duplicate_members)} duplicate groups structurally consistent."
    )
    print("Scope: metadata, SHA-256 and generic file-integrity evidence only.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
