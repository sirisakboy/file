#!/usr/bin/env python3
"""Build an index from the ALEXMAPX PRO MAX profile excerpt pasted by the user."""
from __future__ import annotations

import csv
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "ALEXMAPX-PRO-MAX-PROFILE-INDEX.csv"
MD_PATH = ROOT / "ALEXMAPX-PRO-MAX-PROFILE-INDEX.md"
SOURCE = "user_chat_text_ALEXMAPX_PRO_MAX_ECU_list_excerpt"
SOURCE_STATUS = "user_provided_unverified_incomplete_excerpt"

# (model heading, row number in heading, part code, ECM ID, type, size, years,
#  status, signal, completeness)
ROWS = [
    ("Honda ADV 150", 1, "K0WF-T01", "01037C0D01", "SHINDENGEN", "384 KB", "2019-2020", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda ADV 150", 2, "K0WL-T01", "01048D0D01", "SHINDENGEN", "384 KB", "2019-2021", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda ADV 160", 1, "K0WM-TA1", "01048E0D01", "SHINDENGEN", "384 KB", "2022-2024", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CB150R", 1, "K94-T02", "0102A00D01", "KEIHIN", "96 KB", "2018-2019", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CBR 150R", 1, "K45-NA1", "0103420D01", "KEIHIN", "64 KB", "2018-2020", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CBR 150R", 2, "K45-TA1", "0103250D01", "KEIHIN", "64 KB", "2019+", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CBR 250 R", 1, "KYJ-901", "0100B80D01", "KEIHIN", "56 KB", "2011-2014", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CBR150R", 1, "KPP-602", "0145F60D02", "KEIHIN", "56 KB", "2010-2012", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CBR150R", 2, "KPP-T03", "0100C50D02", "KEIHIN", "56 KB", "2011-2017", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CBR300F & R", 1, "K33-951", "01019E0D01", "KEIHIN", "128 KB", "2014-2016", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CBR300R", 1, "K33-N02", "0102620D01", "KEIHIN", "64 KB", "2014-2016", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CBR300R & CB300F", 1, "K33-T53", "0101740D02", "KEIHIN", "128 KB", "2014-2016", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda Click 110i", 1, "KVB-S53", "0100DF0D02", "KEIHIN", "48 KB", "2010-2012", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda Click 125", 1, "K60F-T01", "0101D00D01", "SHINDENGEN", "384 KB", "2017-2019", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda Click 125", 2, "K60S-T71", "01030A0D01", "SHINDENGEN", "384 KB", "2017-2019", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda Click 125", 3, "KZR-701", "0100FD0D01", "SHINDENGEN", "384 KB", "2012+", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda Click 125", 4, "KZR-702", "0100FE0D02", "SHINDENGEN", "384 KB", "2012+", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda Click 125i", 1, "K2VH-T11", "0104DC0D01", "SHINDENGEN", "256 KB", "2023-2025", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda Click 150", 1, "K59K-T11", "0103070D01", "SHINDENGEN", "384 KB", "2018-2019", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda Click 160i", 1, "K2SF-T01", "01046D0D01", "SHINDENGEN", "256 KB", "2022+", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda Click 160i", 2, "K2SN-T51", "01065F0D11", "SHINDENGEN", "256 KB", "2026+", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CRF 250 Rally", 1, "KZZJ-L41", "0102360F11", "KEIHIN", "96 KB", "2017-2019", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CRF110F", 1, "KYK-D12", "0102D10D01", "KEIHIN", "64 KB", "2019+", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CRF250L", 1, "KZZ-903", "01011A0D02", "KEIHIN", "128 KB", "2017-2019", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CRF250L & LD & Rally", 1, "KZZJ-J01", "0102360F11", "KEIHIN", "96 KB", "2017-2020", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CRF250L & M", 1, "KZZ-902", "01011A0D01", "KEIHIN", "128 KB", "2012-2013", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CRF250L & Rally", 1, "KZZ-J01", "0102360D01", "KEIHIN", "96 KB", "2017-2019", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CRF250M", 1, "KZZ-A22", "01015B0D01", "KEIHIN", "128 KB", "2013-2016", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CRF300L & Rally", 1, "K1T-T01", "0104070D01", "KEIHIN", "96 KB", "2021-2022", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CRF300L & Rally", 2, "K1T-TA1", "0104C60D01", "KEIHIN", "96 KB", "2023-2024", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CT125", 1, "K2E-T11", "01047E0D01", "KEIHIN", "64 KB", "2023+", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CT125", 2, "K2E-T31", "0105EB0D01", "KEIHIN", "64 KB", "2025+", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CT125", 3, "K2E-T01", "0103B00D01", "KEIHIN", "96 KB", "2020-2023", "ทำไฟล์เสร็จแล้ว", "K-LINE", "complete_as_pasted"),
    ("Honda CT125", 4, "K2E-T02", "0103F90D01", "KEIHIN", "96 KB", "2020-2022", "", "", "truncated_at_end_of_user_message"),
]
FIELDS = (
    "model_heading_as_pasted", "entry_number_under_heading", "part_code_as_pasted",
    "ecm_id_as_pasted", "ecu_type_as_pasted", "file_size_as_pasted",
    "model_year_as_pasted", "status_as_pasted", "signal_as_pasted",
    "record_completeness", "source", "source_status",
)


def rows_as_dicts():
    for model, number, code, ecm_id, ecu_type, size, years, status, signal, completeness in ROWS:
        yield {
            "model_heading_as_pasted": model,
            "entry_number_under_heading": str(number),
            "part_code_as_pasted": code,
            "ecm_id_as_pasted": ecm_id,
            "ecu_type_as_pasted": ecu_type,
            "file_size_as_pasted": size,
            "model_year_as_pasted": years,
            "status_as_pasted": status,
            "signal_as_pasted": signal,
            "record_completeness": completeness,
            "source": SOURCE,
            "source_status": SOURCE_STATUS,
        }


def main():
    data = list(rows_as_dicts())
    with CSV_PATH.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(data)

    groups = []
    for row in data:
        if row["model_heading_as_pasted"] not in groups:
            groups.append(row["model_heading_as_pasted"])
    type_counts = {}
    for row in data:
        kind = row["ecu_type_as_pasted"]
        type_counts[kind] = type_counts.get(kind, 0) + 1

    lines = [
        "# ALEXMAPX PRO MAX — ECU profile index (excerpt)",
        "",
        "ดัชนีนี้ถอดจากข้อความที่ผู้ใช้วางในแชต โดยไม่ตรวจสอบกับหน้าเว็บ/แพ็กเกจ ALEXMAPX หรือ ECU จริง",
        "",
        "## ตัวเลขสรุปตามข้อความต้นทาง",
        "",
        "- กล่อง ECU ทั้งหมด: **110**",
        "- รุ่นรถ: **41**",
        "- KEIHIN: **80**",
        "- SHINDENGEN: **30**",
        "",
        f"## ส่วนที่ถอดได้จากข้อความที่ได้รับ: {len(data)} แถว / {len(groups)} หัวข้อรุ่น",
        "",
        f"- KEIHIN ใน excerpt นี้: {type_counts.get('KEIHIN', 0)} แถว; SHINDENGEN: {type_counts.get('SHINDENGEN', 0)} แถว.",
        "- แถวสุดท้าย `Honda CT125 / K2E-T02` ถูกตัดหลังปี `2020-2022`; สถานะและสัญญาณไม่ได้รับมา จึงเว้นว่างและติดป้าย incomplete.",
        "- ตัวเลขรวมด้านบนเป็นตัวเลขที่ข้อความระบุ ไม่ได้ใช้อนุมาน/เติมรายการที่ไม่ได้ส่งมา; excerpt ปัจจุบันยังไม่ครบรายการ 110 กล่อง.",
        "",
        "## ขอบเขตและข้อควรระวัง",
        "",
        "- ทุกค่ามีสถานะ `user_provided_unverified_incomplete_excerpt`; รหัส ECM, ขนาด, ปี, ประเภทกล่อง, สถานะ และสัญญาณเป็นการถอดตามข้อความเท่านั้น.",
        "- `Part Code` ไม่ใช่ full ECU part number. ห้ามใช้ดัชนีนี้เพียงอย่างเดียวสรุปความเข้ากันได้กับ BIN/XDF, รถจริง หรือ pinout.",
        "- `K-LINE` เป็นสัญญาณที่ข้อความระบุ ไม่ใช่หมายเลขขาหรือคำแนะนำการต่อสาย.",
        "- รูปแบบชื่อรุ่นที่สะกด/เว้นวรรคต่างกันคงแยกตามหัวข้อเดิม ไม่ได้รวมเป็นรุ่นเดียว.",
        "- สร้างไฟล์ CSV/Markdown ใหม่จากรายการที่ฝังในสคริปต์ได้ด้วย `python3 scripts/build_alexmapx_profile_index.py`.",
        "",
        "## รายการที่ถอดได้",
        "",
        "| Model heading | # | Part Code | ID ECM | Type | Size | Years | Status | Signal |",
        "|---|---:|---|---|---|---:|---|---|---|",
    ]
    for row in data:
        values = [
            row["model_heading_as_pasted"], row["entry_number_under_heading"],
            row["part_code_as_pasted"], row["ecm_id_as_pasted"],
            row["ecu_type_as_pasted"], row["file_size_as_pasted"],
            row["model_year_as_pasted"], row["status_as_pasted"] or "[ไม่ปรากฏ—ข้อความถูกตัด]",
            row["signal_as_pasted"] or "[ไม่ปรากฏ—ข้อความถูกตัด]",
        ]
        lines.append("| " + " | ".join(value.replace("|", "\\|") for value in values) + " |")
    MD_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(data)} profile entries across {len(groups)} model headings.")


if __name__ == "__main__":
    main()
