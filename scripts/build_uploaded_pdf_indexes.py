#!/usr/bin/env python3
"""Build auditable reference indexes from the user-supplied Honda PDFs.

Requires pypdf (python3 -m pip install pypdf). Only the vehicle/ECU tables on
pages 1-7 of data-base and pages 1-2 of data-sepeda are parsed. The additional
"Pinout/Binfile" columns in those PDFs are not physical connector pin maps.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

try:
    from pypdf import PdfReader
except ImportError:
    print("Missing dependency pypdf; install with: python3 -m pip install pypdf", file=sys.stderr)
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "references" / "user-supplied"
ECU_OUT = ROOT / "ECU-REFERENCE.csv"
MATCH_OUT = ROOT / "ROM-CALIBRATION-EXACT-MATCH.csv"
DTC_OUT = ROOT / "HONDA-DTC-REFERENCE.csv"
ROM_INDEX = ROOT / "ROM-ID-INDEX.csv"

PART_RE = re.compile(r"(?<!\S)(?:\d{5}|\?{5})-[A-Z0-9?]{3,4}-[A-Z0-9?]{3}(?!\S)")
YEAR_RE = re.compile(r"(?:19\d{2}|20\d{2}|9999)")
KNOWN_VENDORS = {"KEIHIN", "SHINDENGEN"}
SOURCE_STATUS = "user_uploaded_unverified"

ECU_FIELDS = (
    "model_as_printed", "year_start_as_printed", "year_end_as_printed",
    "ecu_part_number_as_printed", "calibration_id_as_printed", "ecu_vendor_as_printed",
    "other_trailing_text", "raw_row", "source_file", "source_page", "source_status",
)
MATCH_FIELDS = (
    "model_as_printed", "year_start_as_printed", "year_end_as_printed",
    "ecu_part_number_as_printed", "calibration_id_as_printed", "ecu_vendor_as_printed",
    "source_file", "source_page", "candidate_rom_id_exact_match", "candidate_bin_count",
    "candidate_bin_paths", "match_status", "source_status",
)
DTC_FIELDS = ("code_mil_status_as_printed", "cause_as_printed", "symptom_as_printed", "source_file", "source_page", "source_status")


def write_csv(path: Path, fields: tuple[str, ...], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def parse_ecu_row(line: str, filename: str, page: int) -> dict[str, str] | None:
    line = " ".join(line.split())
    if not line or line.lower().startswith(("model ", "ecm id ", "pinout ")):
        return None
    match = PART_RE.search(line)
    if match:
        left = line[:match.start()].strip()
        part = match.group(0)
        right = line[match.end():].strip()
    else:
        # Some spreadsheet rows explicitly contain only a dash in the part field.
        dash = re.search(r"\s-\s*$", line)
        if not dash:
            return None
        left = line[:dash.start()].strip()
        part = "-"
        right = ""

    years = list(YEAR_RE.finditer(left))
    selected = years[-2:]
    start = selected[0].group(0) if selected else ""
    end = selected[1].group(0) if len(selected) > 1 else ""
    model = left
    for item in reversed(selected):
        model = model[:item.start()] + model[item.end():]
    model = " ".join(model.split()).strip()

    tail = right.split()
    vendors = [token for token in tail if token.upper() in KNOWN_VENDORS]
    vendor = vendors[0] if vendors else ""
    calibration = next((token for token in tail if token.upper() not in KNOWN_VENDORS), "")
    other = " ".join(token for token in tail if token not in {vendor, calibration})
    return {
        "model_as_printed": model,
        "year_start_as_printed": start,
        "year_end_as_printed": end,
        "ecu_part_number_as_printed": part,
        "calibration_id_as_printed": calibration,
        "ecu_vendor_as_printed": vendor,
        "other_trailing_text": other,
        "raw_row": line,
        "source_file": filename,
        "source_page": str(page),
        "source_status": SOURCE_STATUS,
    }


def extract_ecu_rows() -> list[dict[str, str]]:
    specs = (
        ("data-base-ecu-honda_compress.pdf", range(1, 8)),
        ("data-sepeda-honda_compress.pdf", range(1, 3)),
    )
    rows: list[dict[str, str]] = []
    for filename, pages in specs:
        reader = PdfReader(str(SOURCES / filename))
        for page_number in pages:
            text = reader.pages[page_number - 1].extract_text() or ""
            for line in text.splitlines():
                row = parse_ecu_row(line, filename, page_number)
                if row:
                    rows.append(row)
    return rows


# Verbatim/near-verbatim transcription of the one-page user-supplied DTC table.
# Keep the source wording; do not generalize applicability to all Honda models.
DTC_ROWS = [
    ("Steady on", "There is a jumper in the service connector; not faulty control unit (ECM); short circuit in the service connector", "Engine is operating normally"),
    ("No light", "ECM power failure; Tilt sensor defective; Open in the tilt sensor circuit; Malfunctioning engine stop relay; Open in the engine stop relay circuit; Engine breaker not working properly; Open circuit in engine stop switch circuit; The ignition switch is not working; Not good ECM; Blown fuse PGM-FI (20A); Open in engine stop circuit; Starter / ignition fuse blown (10A)", "Engine fails to start"),
    ("No light", "An open in the MIL circuit of the indicator", "Not OK ECM; Engine running fine"),
    ("1", "MAP sensor contact is off or not; Open in MAP sensor circuit; Malfunctioning MAP sensor", "Engine is operating normally"),
    ("2", "Vacuum hose MAP sensor is removed or disconnected; Malfunctioning MAP sensor", "Engine is operating normally"),
    ("7", "Whether the contact of the FCT sensor moves away; Open or short in ECT sensor circuit; Faulty ECT sensor", "Heavy engine start at low temperature"),
    ("8", "TP contact of the sensor moves away or not; Open or short in TP sensor circuit; Faulty TP sensor", "Poor engine feedback on throttle opening"),
    ("9", "Whether the contact of the IAT sensor moves away or not; Open or short in IAT sensor circuit; c) AT sensor defective", "Engine running normally"),
    ("11", "The contact of the speedometer sensor; An open or short in the speedometer sensor circuit; Speedometer sensor defective", "Engine running normally"),
    ("12", "The contact of the injector No. 1 connector is removed or not; Open or short in injector No. 1 connector circuit; Injector No 1 defective", "Engine does not start"),
    ("13", "The contact of the injector No. 2 connector is removed or not; Open or short in injector No. 2 connector circuit; c) Injector No. 2 is not working", "The engine does not start"),
    ("14", "The contact of the injector No. 3 connector is removed or not; Open or short in injector No. 3 connector circuit; Injector No. 3 is not working", "The engine does not start"),
    ("15", "The contact of the injector No. 4 connector is removed or not; Open or short in the injector No. 4 connector circuit; Injector No. 4 is not working", "The engine does not start"),
    ("18", "Whether or not the contact of the pulse generator sensor connector moves away; Open or short in the pulse generator sensor connector circuit; Pulse generator sensor defective", "Engine does not start"),
    ("19", "Whether or not the contact of the pulse ignition sensor departs; Open or short in the pulse ignition sensor circuit; c) Pulse ignition sensor defective", "Engine does not start"),
    ("21", "O2 sensor defective", "Engine is operating normally; California only"),
    ("23", "Faulty O2 heating sensor", "Engine is operating normally; California only"),
    ("33", "Damaged E2-PROM in ECM", "Engine running normally; Self-diagnosis not saved"),
]


def main() -> int:
    ecu_rows = extract_ecu_rows()
    write_csv(ECU_OUT, ECU_FIELDS, ecu_rows)

    # Exact string equality only; candidate IDs remain candidates, not verified applications.
    with ROM_INDEX.open(encoding="utf-8-sig", newline="") as stream:
        rom_rows = list(csv.DictReader(stream))
    bins_by_id: dict[str, list[str]] = {}
    for row in rom_rows:
        rom_id = row.get("rom_id", "").strip()
        if rom_id and row.get("identification_status", "") == "candidate":
            bins_by_id.setdefault(rom_id, []).append(row.get("source_path", ""))

    match_rows = []
    for row in ecu_rows:
        calibration_id = row["calibration_id_as_printed"]
        paths = bins_by_id.get(calibration_id, []) if calibration_id else []
        match_rows.append({
            "model_as_printed": row["model_as_printed"],
            "year_start_as_printed": row["year_start_as_printed"],
            "year_end_as_printed": row["year_end_as_printed"],
            "ecu_part_number_as_printed": row["ecu_part_number_as_printed"],
            "calibration_id_as_printed": calibration_id,
            "ecu_vendor_as_printed": row["ecu_vendor_as_printed"],
            "source_file": row["source_file"],
            "source_page": row["source_page"],
            "candidate_rom_id_exact_match": calibration_id if paths else "",
            "candidate_bin_count": str(len(paths)),
            "candidate_bin_paths": " | ".join(paths),
            "match_status": "exact_text_match_candidate_only" if paths else ("no_exact_candidate_match" if calibration_id else "no_calibration_id_in_source"),
            "source_status": SOURCE_STATUS,
        })
    write_csv(MATCH_OUT, MATCH_FIELDS, match_rows)

    dtc_rows = [{
        "code_mil_status_as_printed": code,
        "cause_as_printed": cause,
        "symptom_as_printed": symptom,
        "source_file": "honda-dlc-codes-2_compress.pdf",
        "source_page": "1",
        "source_status": SOURCE_STATUS,
    } for code, cause, symptom in DTC_ROWS]
    write_csv(DTC_OUT, DTC_FIELDS, dtc_rows)
    matches = sum(bool(row["candidate_rom_id_exact_match"]) for row in match_rows)
    print(f"Wrote {len(ecu_rows)} ECU reference rows; {matches} have exact candidate-ROM-ID text matches; {len(dtc_rows)} DTC rows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
