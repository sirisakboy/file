#!/usr/bin/env python3
"""Build a neutral MotorBoy Studio draft profile index from existing indexes.

This does not emit a native MotorBoy Studio configuration. It only combines
candidate BIN IDs with exact-text matches from the user-provided reference CSV.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROM_CSV = ROOT / "ROM-ID-INDEX.csv"
MATCH_CSV = ROOT / "ROM-CALIBRATION-EXACT-MATCH.csv"
PROFILE_CSV = ROOT / "MOTORBOY-STUDIO-PROFILE-INDEX.csv"
PROFILE_MD = ROOT / "MOTORBOY-STUDIO-PROFILE-INDEX.md"

FIELDS = (
    "profile_key", "profile_status", "candidate_rom_id", "rom_id_status",
    "bin_file_count", "bin_sizes_bytes", "unique_sha256_count", "detection_offsets",
    "bin_paths", "calibration_exact_match_record_count", "source_model_part_year_claims",
    "reference_sources_pages", "motorboy_native_format_status", "xdf_link_status",
    "pinout_link_status", "dtc_link_status", "verification_gaps",
)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def join_unique(values):
    return " | ".join(sorted({value for value in values if value}))


def build_profiles():
    rom_rows = read_csv(ROM_CSV)
    by_id: dict[str, list[dict[str, str]]] = defaultdict(list)
    unresolved = []
    for row in rom_rows:
        if row.get("identification_status") == "candidate" and row.get("rom_id"):
            by_id[row["rom_id"]].append(row)
        else:
            unresolved.append(row)

    exact_rows: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in read_csv(MATCH_CSV):
        key = row.get("candidate_rom_id_exact_match", "")
        if key:
            exact_rows[key].append(row)

    profiles = []
    for rom_id in sorted(by_id):
        bins = by_id[rom_id]
        references = exact_rows.get(rom_id, [])
        claims = []
        source_pages = []
        for ref in references:
            model = ref.get("model_as_printed", "")
            years = "-".join(part for part in (ref.get("year_start_as_printed", ""), ref.get("year_end_as_printed", "")) if part)
            part_number = ref.get("ecu_part_number_as_printed", "")
            claim = " / ".join(part for part in (model, years, part_number) if part)
            if claim:
                claims.append(claim)
            source_pages.append(f"{ref.get('source_file', '')} p.{ref.get('source_page', '')}")
        profiles.append({
            "profile_key": f"MBS-DRAFT-{rom_id}",
            "profile_status": "draft_candidate_unverified",
            "candidate_rom_id": rom_id,
            "rom_id_status": "candidate_from_local_BIN_scan",
            "bin_file_count": str(len(bins)),
            "bin_sizes_bytes": join_unique(row.get("size_bytes", "") for row in bins),
            "unique_sha256_count": str(len({row.get("sha256", "") for row in bins if row.get("sha256")})),
            "detection_offsets": join_unique(row.get("detection_offset", "") for row in bins),
            "bin_paths": " | ".join(row.get("source_path", "") for row in bins),
            "calibration_exact_match_record_count": str(len(references)),
            "source_model_part_year_claims": join_unique(claims),
            "reference_sources_pages": join_unique(source_pages),
            "motorboy_native_format_status": "not_generated_no_schema_or_vendor_documentation",
            "xdf_link_status": "not_verified_do_not_infer_from_filename_or_size",
            "pinout_link_status": "not_joined_existing_pinouts_are_unverified_screenshot_transcriptions",
            "dtc_link_status": "not_joined_generic_user_uploaded_DTC_reference",
            "verification_gaps": "verify ECU label, vehicle model/year/market, ROM identity, read method, checksum, XDF mapping, and MotorBoy Studio support against authoritative documentation or hardware",
        })

    profiles.append({
        "profile_key": "MBS-UNRESOLVED-BIN-POOL",
        "profile_status": "unresolved_no_candidate_rom_id",
        "candidate_rom_id": "",
        "rom_id_status": "no_candidate_at_scanned_offsets",
        "bin_file_count": str(len(unresolved)),
        "bin_sizes_bytes": join_unique(row.get("size_bytes", "") for row in unresolved),
        "unique_sha256_count": str(len({row.get("sha256", "") for row in unresolved if row.get("sha256")})),
        "detection_offsets": "",
        "bin_paths": " | ".join(row.get("source_path", "") for row in unresolved),
        "calibration_exact_match_record_count": "0",
        "source_model_part_year_claims": "",
        "reference_sources_pages": "",
        "motorboy_native_format_status": "not_generated_no_schema_or_vendor_documentation",
        "xdf_link_status": "not_verified_do_not_infer_from_filename_or_size",
        "pinout_link_status": "not_joined_existing_pinouts_are_unverified_screenshot_transcriptions",
        "dtc_link_status": "not_joined_generic_user_uploaded_DTC_reference",
        "verification_gaps": "identify ROM using verified metadata or ECU read; scan offsets were inconclusive and must not be treated as a ROM ID",
    })
    return profiles


def main():
    rows = build_profiles()
    with PROFILE_CSV.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    candidates = [row for row in rows if row["candidate_rom_id"]]
    linked = [row for row in candidates if int(row["calibration_exact_match_record_count"]) > 0]
    matched_rows = sum(int(row["calibration_exact_match_record_count"]) for row in candidates)
    unresolved = rows[-1]
    lines = [
        "# MotorBoy Studio — ECU catalog candidate sub-index",
        "",
        "**สถานะ: ดัชนีอ้างอิงฉบับร่างสำหรับคลัง ECU จาก repository `sirisakboy/file` ไม่ใช่ไฟล์ native ECU compatibility profile สำหรับ import เข้า MotorBoy Studio**. MotorBoy Studio มี Git-backed ECU file catalog สำหรับ metadata/hash/provenance แต่จาก source repo ที่ตรวจ ยังไม่พบ schema ที่รับรอง ROM-ID-to-ECU compatibility profile โดยเฉพาะ",
        "",
        "เอกสารภาพรวมแพลตฟอร์มและโมดูล AI อยู่ที่ [`MOTORBOY-STUDIO-PLATFORM-PROFILE.md`](MOTORBOY-STUDIO-PLATFORM-PROFILE.md). ดัชนีย่อยนี้รวมหลักฐานจาก ROM-ID, ECU-reference/exact-match, AlexMapX profile, pinout, DTC และ catalog โดยเก็บสถานะต้นทางแยกกัน และไม่อนุมานความเข้ากันได้จากชื่อไฟล์/part number/ขนาด ROM",
        "",
        "## ภาพรวมจากดัชนีทั้งหมด",
        "",
        f"- BIN ในคลัง: **{len(read_csv(ROM_CSV))}**; มี candidate ID **{sum(int(row['bin_file_count']) for row in candidates)} ไฟล์ / {len(candidates)} กลุ่ม ID**; ไม่มี candidate ID จาก offset ที่สแกน **{unresolved['bin_file_count']} ไฟล์**.",
        f"- Exact text match ของ Calibration ID ในเอกสารผู้ใช้อัปโหลดกับ candidate ROM ID: **{matched_rows} แถวจาก 13 กลุ่ม ID**; นี่เป็นเพียงความตรงกันของข้อความ ไม่ใช่ ECU/BIN compatibility.",
        "- 5 candidate ID groups ไม่มี Calibration ID ที่ตรงกันในเอกสารที่ถอด; ไม่มีการเติมข้อมูลจากรุ่นรถหรือชื่อไฟล์.",
        "- AlexMapX PRO MAX excerpt: 34 แถวจาก 23 หัวข้อรุ่น; ID ECM เป็นอีกฟิลด์/namespace และไม่มี exact match กับ ROM-ID labels ในดัชนี. ไม่ได้เชื่อมข้ามดัชนี.",
        "- PINOUT-INDEX: 6 pinout groups จาก screenshot, ยัง unverified; ไม่ได้ผูกกับ profile แถวใด.",
        "- Honda DTC reference: 18 แถวจากเอกสารผู้ใช้ที่ไม่ยืนยันรุ่น; ไม่ได้ผูกกับ profile แถวใด.",
        "- XDF inventory: 116 ไฟล์; ยังไม่มี mapping ที่ยืนยันระหว่าง profile candidate, BIN และ XDF.",
        "",
        "## วิธีอ่าน profile CSV",
        "",
        "- หนึ่งแถวต่อ candidate ROM ID; แถว `MBS-UNRESOLVED-BIN-POOL` เก็บ BIN ที่ยังไม่มี candidate ID.",
        "- `source_model_part_year_claims` แสดงเฉพาะแถวจากเอกสารผู้ใช้อัปโหลดที่ Calibration ID ตรงกับ candidate ID แบบ exact text; claim เหล่านั้นยังไม่ยืนยัน.",
        "- จำนวน BIN ใน candidate group ไม่ได้หมายความว่าไฟล์เหมือนกันหรือใช้แทนกันได้; ตรวจ SHA-256 รายไฟล์และยืนยัน ECU จริงก่อน.",
        "- profile ทุกแถวยังต้องมีหลักฐาน MotorBoy Studio รองรับ, ECU part label, รุ่น/ปี/ตลาด, checksum/ROM validation และ XDF association ก่อนจัดเป็น profile ใช้งานจริง.",
        "- pinout, DTC และ AlexMapX data เป็นข้อมูลอ้างอิงแยกส่วน ไม่ใช่ configuration fields ที่ตรวจแล้วของ MotorBoy Studio.",
        "",
        "## Candidate profiles",
        "",
        "| Profile draft | Candidate ROM ID | BINs | Sizes (bytes) | Exact-match ref rows | Status |",
        "|---|---|---:|---|---:|---|",
    ]
    for row in candidates:
        lines.append(
            f"| `{row['profile_key']}` | `{row['candidate_rom_id']}` | {row['bin_file_count']} | {row['bin_sizes_bytes']} | {row['calibration_exact_match_record_count']} | draft / unverified |"
        )
    lines.append(
        f"| `{unresolved['profile_key']}` | — | {unresolved['bin_file_count']} | {unresolved['bin_sizes_bytes']} | 0 | unresolved / no candidate ID |"
    )
    lines.extend([
        "",
        "สร้างใหม่หลังอัปเดต source indexes ด้วย `python3 scripts/build_motorboy_studio_profiles.py`.",
        "",
    ])
    PROFILE_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(candidates)} draft candidate profiles plus unresolved pool.")


if __name__ == "__main__":
    main()
