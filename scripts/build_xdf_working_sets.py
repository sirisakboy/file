#!/usr/bin/env python3
"""Classify XDF files by actual content and package safe working copies.

Original XDF files are read-only inputs and are never moved or modified.
"""
from __future__ import annotations

import csv
import hashlib
import io
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "XDF-CLASSIFICATION.csv"
REPORT = ROOT / "XDF-CLASSIFICATION.md"
XML_ZIP = ROOT / "XDF-XML-READY-WORKING-COPY.zip"
BINARY_ZIP = ROOT / "XDF-BINARY-TO-CONVERT-WORKING-COPY.zip"
BINARY_MAGIC = bytes.fromhex("05229700")
FIELDS = (
    "source_path", "content_class", "file_size_bytes", "sha256", "first_four_bytes_hex",
    "xml_root_tag", "working_archive", "archive_member", "source_status",
)


def detect_xml(data: bytes) -> str:
    for encoding in ("utf-8-sig", "utf-16"):
        try:
            root = ET.fromstring(data.decode(encoding))
            return str(root.tag)
        except (UnicodeDecodeError, ET.ParseError):
            continue
    return ""


def collect():
    result = []
    for path in sorted(ROOT.rglob("*.xdf"), key=lambda p: p.relative_to(ROOT).as_posix().casefold()):
        relative = path.relative_to(ROOT).as_posix()
        if ".git" in path.parts:
            continue
        data = path.read_bytes()
        root_tag = detect_xml(data)
        if root_tag:
            content_class = "xml_parseable"
            archive = XML_ZIP.name
            member = f"xml-ready/{relative}"
        elif data.startswith(BINARY_MAGIC):
            content_class = "binary_non_xml_signature_05_22_97_00"
            archive = BINARY_ZIP.name
            member = f"binary-to-convert/{relative}"
        else:
            content_class = "unrecognized_non_xml"
            archive = ""
            member = ""
        result.append({
            "source_path": relative,
            "content_class": content_class,
            "file_size_bytes": str(len(data)),
            "sha256": hashlib.sha256(data).hexdigest(),
            "first_four_bytes_hex": data[:4].hex(),
            "xml_root_tag": root_tag,
            "working_archive": archive,
            "archive_member": member,
            "source_status": "classified_from_content_original_unchanged",
        })
    return result


def build_zip(rows, archive_path, selected_class):
    selected = [row for row in rows if row["content_class"] == selected_class]
    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for row in selected:
            source = ROOT / row["source_path"]
            archive.write(source, arcname=row["archive_member"])
    return selected


def main():
    rows = collect()
    xml_rows = build_zip(rows, XML_ZIP, "xml_parseable")
    binary_rows = build_zip(rows, BINARY_ZIP, "binary_non_xml_signature_05_22_97_00")

    with MANIFEST.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    unknown = [row for row in rows if row["content_class"] == "unrecognized_non_xml"]
    lines = [
        "# XDF content classification and working sets",
        "",
        f"ตรวจไฟล์ `.xdf` ทั้งหมด **{len(rows)}** จากเนื้อหาจริง ไม่ได้ตัดสินจากนามสกุลอย่างเดียว:",
        "",
        f"- XML ที่ parse ได้ (root `XDFFORMAT`): **{len(xml_rows)}** → [`{XML_ZIP.name}`]({XML_ZIP.name})",
        f"- Binary ที่ไม่ใช่ XML และมี signature `05 22 97 00`: **{len(binary_rows)}** → [`{BINARY_ZIP.name}`]({BINARY_ZIP.name})",
        f"- ชนิดอื่น/ยังจัดประเภทไม่ได้: **{len(unknown)}**",
        "",
        "## ขั้นตอนสำหรับชุด binary",
        "",
        "ตาม workflow ที่ผู้ใช้ระบุ: เปิดไฟล์จาก working copy ใน TunerPro RT แล้วเลือก `File → Save As → XML`. เก็บ XML ที่ export เป็นไฟล์ใหม่และตรวจเทียบก่อนแทนหรือปรับ XDF ใด ๆ.",
        "",
        "การ parse ไม่สำเร็จเพราะ 94 ไฟล์เป็น binary format ตาม signature ที่พบ ไม่ใช่ข้อสรุปว่า Python parser เสีย. ไม่ได้พยายาม decode/แปลง binary ด้วย Python.",
        "",
        "## การรักษาต้นฉบับ",
        "",
        "ZIP ทั้งสองเป็น **working copies** ที่สร้างเพื่อให้หยิบไปแก้/แปลงได้สะดวก; ไฟล์ต้นฉบับในโฟลเดอร์เดิมไม่ได้ถูกย้ายหรือเขียนทับ. ใช้ `XDF-CLASSIFICATION.csv` เทียบ source path, SHA-256 และตำแหน่งใน ZIP.",
        "",
        "XML ที่ parse ได้หมายถึงอ่านเป็น XML ได้ ไม่ได้รับรองว่าแผนที่/definition ถูกต้องหรือเข้ากันได้กับ BIN/ECU ใด. การ Save As XML ก็ไม่ได้ยืนยัน compatibility.",
        "",
        "| Class | Count |",
        "|---|---:|",
        f"| XML parseable | {len(xml_rows)} |",
        f"| Binary signature 05 22 97 00 | {len(binary_rows)} |",
        f"| Unrecognized non-XML | {len(unknown)} |",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Classified {len(rows)} XDF files: {len(xml_rows)} XML, {len(binary_rows)} binary, {len(unknown)} unrecognized.")


if __name__ == "__main__":
    main()
