#!/usr/bin/env python3
"""Generate a comprehensive conversion checklist and mapping between binary XDF files and ECU ROMs (.bin)
to assist with conversion using TunerPro RT.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLASSIFICATION_CSV = ROOT / "XDF-CLASSIFICATION.csv"
CHECKLIST_CSV = ROOT / "XDF-CONVERSION-CHECKLIST.csv"
CHECKLIST_MD = ROOT / "XDF-CONVERSION-CHECKLIST.md"

def extract_part_number(filename: str) -> str:
    # Match patterns like 38770-K03-H01, K03-H01, K73-T32, etc.
    match = re.search(r'(38770-[A-Za-z0-9-]+|[A-Za-z]{3,4}[-0-9A-Za-z]+)', filename)
    if match:
        cleaned = re.sub(r'\.(xdf|bin)$', '', match.group(1), flags=re.IGNORECASE)
        return cleaned.upper()
    return ""

def main():
    if not CLASSIFICATION_CSV.exists():
        print("XDF-CLASSIFICATION.csv not found. Run build_xdf_working_sets.py first.")
        return

    binary_rows = []
    with CLASSIFICATION_CSV.open("r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["content_class"] == "binary_non_xml_signature_05_22_97_00":
                binary_rows.append(row)

    # Collect all bin files in workspace
    bin_files = list(ROOT.rglob("*.bin"))
    bin_map = {}
    for b in bin_files:
        pnum = extract_part_number(b.name)
        if pnum:
            bin_map.setdefault(pnum, []).append(b.relative_to(ROOT).as_posix())

    checklist_rows = []
    for row in binary_rows:
        source_path = row["source_path"]
        fname = Path(source_path).name
        pnum = extract_part_number(fname)
        
        matching_bins = []
        for key, paths in bin_map.items():
            if key in pnum or pnum in key:
                matching_bins.extend(paths)
        matching_bins = sorted(list(set(matching_bins)))[:5]  # limit to 5

        checklist_rows.append({
            "source_path": source_path,
            "part_number_key": pnum,
            "file_size_bytes": row["file_size_bytes"],
            "sha256": row["sha256"],
            "working_archive_member": row["archive_member"],
            "matching_rom_bins": "; ".join(matching_bins),
            "conversion_status": "pending_tunerpro_save_as_xml",
        })

    # Write CSV
    fields = [
        "source_path", "part_number_key", "file_size_bytes", "sha256",
        "working_archive_member", "matching_rom_bins", "conversion_status"
    ]
    with CHECKLIST_CSV.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(checklist_rows)

    # Write Markdown Report
    lines = [
        "# XDF Binary to XML Conversion Checklist",
        "",
        f"รายการไฟล์ XDF แบบ Binary ทั้งหมด **{len(checklist_rows)}** ไฟล์ ที่อยู่ใน `XDF-BINARY-TO-CONVERT-WORKING-COPY.zip` และจับคู่กับไฟล์ ROM BIN ที่เกี่ยวข้องเพื่อใช้เปิดใน **TunerPro RT** (`C:\\Program Files (x86)\\TunerPro RT\\TunerPro.exe`)",
        "",
        "## วิธีการแปลง (Workflow)",
        "1. เปิด **TunerPro RT**",
        "2. เปิดไฟล์ XDF จาก `XDF-BINARY-TO-CONVERT-WORKING-COPY.zip` (หรือโฟลเดอร์ที่แตกไว้)",
        "3. (แนะนำ) เปิดไฟล์ `.bin` ที่จับคู่ด้านล่างเพื่อทดสอบความถูกต้องของ Definition",
        "4. เลือก **File -> Save As...** แล้วบันทึกเป็น XML XDF (`.xdf`)",
        "",
        "## รายการไฟล์ทั้งหมด",
        "",
        "| No. | Source Path | Part Key | Matching ROMs | Status |",
        "|---:|---|---|---|---|",
    ]

    for idx, r in enumerate(checklist_rows, 1):
        bins_summary = r["matching_rom_bins"] if r["matching_rom_bins"] else "(No direct part match)"
        lines.append(f"| {idx} | `{r['source_path']}` | `{r['part_number_key']}` | `{bins_summary}` | {r['conversion_status']} |")

    CHECKLIST_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated conversion checklist with {len(checklist_rows)} items -> {CHECKLIST_MD.name}, {CHECKLIST_CSV.name}")

if __name__ == "__main__":
    main()
