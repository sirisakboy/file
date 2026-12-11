#!/usr/bin/env python3
"""Build a SHA-256 inventory of the files stored in this repository."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "CATALOG.csv"
FIELDS = ("category", "path", "extension", "detected_format", "size_bytes", "sha256")


def detect_format(path: Path) -> str:
    """Identify a few common file signatures; do not infer compatibility."""
    with path.open("rb") as stream:
        header = stream.read(2048)
    text = header.decode("utf-8", errors="ignore").lstrip("\ufeff\x00\t\r\n ").lower()
    if b"%pdf-" in header[:1024]:
        return "PDF"
    if text.startswith(("<!doctype html", "<html")):
        return "HTML"
    if header.startswith(bytes.fromhex("504b0304")):
        return "ZIP"
    if header.startswith(b"MZ"):
        return "Windows executable"
    if header.startswith(bytes.fromhex("89504e470d0a1a0a")):
        return "PNG image"
    if header.startswith(bytes.fromhex("ffd8ff")):
        return "JPEG image"
    try:
        header.decode("utf-8")
    except UnicodeDecodeError:
        return "binary/unknown"
    return "UTF-8 text"


def catalog_bytes() -> bytes:
    rows = []
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if not path.is_file() or any(part in {".git", "__pycache__"} for part in relative.parts):
            continue
        if path.suffix == ".pyc":
            continue
        if path == OUTPUT or path == Path(__file__):
            continue
        parts = relative.parts
        category = parts[0] if len(parts) > 1 else "root"
        extension = path.suffix.lower() or "[none]"
        digest = hashlib.sha256()
        size = 0
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                size += len(chunk)
                digest.update(chunk)
        detected_format = detect_format(path)
        rows.append((category, relative.as_posix(), extension, detected_format, size, digest.hexdigest()))

    rows.sort(key=lambda row: row[1].casefold())
    text = io.StringIO(newline="")
    writer = csv.writer(text, lineterminator="\n")
    writer.writerow(FIELDS)
    writer.writerows(rows)
    # UTF-8 BOM makes Thai paths display correctly in common spreadsheet apps.
    return text.getvalue().encode("utf-8-sig")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="exit non-zero if CATALOG.csv is missing or out of date",
    )
    args = parser.parse_args()
    expected = catalog_bytes()

    if args.check:
        try:
            current = OUTPUT.read_bytes()
        except FileNotFoundError:
            current = None
        if current != expected:
            print("CATALOG.csv is missing or out of date; run: python3 scripts/build_catalog.py", file=sys.stderr)
            return 1
        print("CATALOG.csv is up to date.")
        return 0

    OUTPUT.write_bytes(expected)
    print(f"Wrote {OUTPUT.relative_to(ROOT)} ({expected.count(bytes([10])) - 1} files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
