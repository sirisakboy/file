#!/usr/bin/env python3
"""Build a read-only, source-path-preserving index of candidate ROM IDs in BINs."""

from __future__ import annotations

import csv
import hashlib
import io
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "ROM-ID-INDEX.csv"
MD_PATH = ROOT / "ROM-ID-INDEX.md"
BIN_ID_OFFSETS = (0x0001, 0x7601)
ID_PATTERN = re.compile(rb"[A-Z0-9]{6,10}")
FIELDS = (
    "rom_id",
    "source_path",
    "detection_offset",
    "size_bytes",
    "sha256",
    "identical_content_count",
    "identification_status",
)


def inspect_bin(path: Path) -> tuple[list[tuple[str, int]], str, int, str]:
    data = path.read_bytes()
    found: list[tuple[str, int]] = []
    for offset in BIN_ID_OFFSETS:
        if offset >= len(data):
            continue
        match = ID_PATTERN.match(data[offset : offset + 10])
        if match:
            rom_id = match.group().decode("ascii")
            # The observed Honda-style identifiers contain both letters and digits.
            if any(c.isalpha() for c in rom_id) and any(c.isdigit() for c in rom_id):
                found.append((rom_id, offset))
    digest = hashlib.sha256(data).hexdigest()
    return found, digest, len(data), "candidate" if found else "not-detected"


def build() -> tuple[bytes, bytes]:
    files = sorted(
        (path for path in ROOT.rglob("*") if path.is_file() and path.suffix.lower() == ".bin"),
        key=lambda path: path.relative_to(ROOT).as_posix().casefold(),
    )
    records = []
    digest_counts: Counter[str] = Counter()
    scanned = []
    for path in files:
        found, digest, size, status = inspect_bin(path)
        digest_counts[digest] += 1
        scanned.append((path, found, digest, size, status))

    grouped: dict[str, list[tuple[Path, int | None, str, int, str]]] = defaultdict(list)
    for path, found, digest, size, status in scanned:
        if found:
            for rom_id, offset in found:
                grouped[rom_id].append((path, offset, digest, size, status))
        else:
            grouped["UNKNOWN / NO CANDIDATE ID"].append((path, None, digest, size, status))

    for rom_id in sorted(grouped, key=lambda value: (value.startswith("UNKNOWN"), value.casefold())):
        for path, offset, digest, size, status in grouped[rom_id]:
            records.append(
                (
                    rom_id,
                    path.relative_to(ROOT).as_posix(),
                    f"0x{offset:04X}" if offset is not None else "",
                    size,
                    digest,
                    digest_counts[digest],
                    status,
                )
            )

    csv_text = io.StringIO(newline="")
    writer = csv.writer(csv_text, lineterminator="\n")
    writer.writerow(FIELDS)
    writer.writerows(records)
    csv_bytes = csv_text.getvalue().encode("utf-8-sig")

    id_counts = Counter(row[0] for row in records)
    md = [
        "# ROM ID index — candidate IDs from local BIN files",
        "",
        f"Scanned **{len(files)} `.bin` files**. This index groups files by candidate ID while preserving every original path; it does not move, rename, delete, or copy source files.",
        "",
        "## How to interpret this index",
        "",
        f"- Candidate IDs are read as ASCII at preliminary file offsets `{', '.join(f'0x{x:04X}' for x in BIN_ID_OFFSETS)}`. The offsets are byte positions in the file, not verified ECU memory addresses.",
        "- `candidate` means the bytes look like an ID at one of those observed positions; it does **not** prove ECU part number, vehicle compatibility, stock status, or XDF compatibility.",
        "- `UNKNOWN / NO CANDIDATE ID` means this simple scan did not find a candidate at those positions, not that the file has no ID anywhere.",
        "- Same ROM ID is not the same as identical file content. Compare SHA-256. `identical_content_count` counts byte-for-byte identical `.bin` files across the repository.",
        "- To see the full machine-readable table, open [`ROM-ID-INDEX.csv`](ROM-ID-INDEX.csv). Rebuild with `python3 scripts/build_rom_id_index.py`.",
        "",
        "## Groups",
        "",
    ]
    for rom_id in sorted(grouped, key=lambda value: (value.startswith("UNKNOWN"), value.casefold())):
        md.extend(
            [
                f"### {rom_id} — {id_counts[rom_id]} file record(s)",
                "",
                "| Source file (original path) | Offset | Size (bytes) | Identical content | SHA-256 |",
                "|---|---:|---:|---:|---|",
            ]
        )
        for path, offset, digest, size, _status in grouped[rom_id]:
            md.append(
                f"| `{path.relative_to(ROOT).as_posix()}` | {f'`0x{offset:04X}`' if offset is not None else '—'} | {size} | {digest_counts[digest]} | `{digest}` |"
            )
        md.append("")
    md_bytes = ("\n".join(md).rstrip() + "\n").encode("utf-8")
    return csv_bytes, md_bytes


def main() -> None:
    csv_bytes, md_bytes = build()
    CSV_PATH.write_bytes(csv_bytes)
    MD_PATH.write_bytes(md_bytes)
    print(f"Indexed {sum(1 for _ in ROOT.rglob('*.bin'))} BIN files into {CSV_PATH.name} and {MD_PATH.name}.")


if __name__ == "__main__":
    main()
