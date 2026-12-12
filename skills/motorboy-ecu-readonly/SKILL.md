---
name: MotorBoy-ECU-ReadOnly
description: Read-only companion skill for MotorBoy-ECU. Consumes ECU File Forensics JSON/CSV reports and repository catalog metadata. Reports file identity, provenance, generic type, integrity evidence and duplicates without decoding or modifying ECU calibration data.
metadata:
  version: "1.0.0"
  language: en
  runtime: "AI Skill"
  mode: "read-only"
  source_skill: "MotorBoy-ECU v2.3.0"
  source_repository: "https://github.com/sirisakboy/love-u/tree/main/skills/MotorBoy-ECU"
  evidence_repository: "https://github.com/sirisakboy/file"
  report_schema: "ecu-file-forensics/1.0"
  stdlib_only: true
---

# MotorBoy-ECU Read-only Compatibility Skill v1.0.0

## Purpose
This is a bounded, read-only companion derived from the file-identification and fingerprinting concepts in MotorBoy-ECU v2.3.0. It is not a replacement for the original Skill. The original repository and its files remain independent and unchanged.

Use this Skill to review repository inventory evidence and prepare normalized metadata for MotorBoy-Studio. It does not establish vehicle, ECU, firmware or calibration compatibility.

## Required input
Prefer the latest CI artifact:
- `file-forensics.json` (schema_version `1.0`)
- `file-forensics.csv`
- `summary.md`

Optional cross-reference:
- repository `CATALOG.csv`

If the artifact is missing, expired, incomplete or from a different repository revision, report that limitation. Never silently substitute a previous report.

## Supported fields
Preserve these fields exactly:
- `path`
- `extension`
- `size_bytes`
- `sha256`
- `detected_type`
- `extension_match`
- `read_status`
- `structure_status`
- `classification`
- `duplicate_group`
- `duplicate_count`
- `mtime_ns_before`, `mtime_ns_after`
- `size_before`, `size_after`
- `notes`
- `scan_timestamp_utc`

Do not invent absent fields or normalize away original paths.

## Decision policy
1. A successful read and SHA-256 establish that bytes were read and fingerprinted; they do not prove semantic correctness.
2. `readable_unclassified_binary` means unknown/opaque binary, not damaged.
3. `readable_text_unvalidated` means UTF-8 decoding succeeded, not that the document is valid.
4. `validated_limited` means only the exact generic check in `notes` passed.
5. `extension_signature_mismatch` is a review flag, not an automatic corruption verdict.
6. `suspected_damaged` requires the scanner's documented structural evidence. State the exact failed check.
7. Equal SHA-256 values indicate byte-identical content. They do not prove that copies are interchangeable or that one can be deleted.
8. File names, folders, file size, ECU-ID strings, hashes and catalog labels do not prove ECU/vehicle compatibility or stock/modified status.
9. If evidence conflicts or is absent, return `unknown` and explain what is missing.
10. Distinguish CI workflow success from validation of each individual file.

## Allowed operations
- Read forensic JSON/CSV and catalog metadata.
- Compare path, byte size and SHA-256 values.
- Summarize classification counts and exact duplicate groups.
- Identify missing, changed, mismatched or unvalidated records.
- Produce a read-only normalized metadata record for MotorBoy-Studio.
- Recommend human review of metadata discrepancies.

## Strict exclusions
Do not:
- Decode, parse, extract, visualize or interpret BIN/XDF/HEX/FSD calibration contents.
- Identify or score fuel, ignition, VE or other calibration maps.
- Calculate or repair ECU checksums.
- Infer tuning values, performance effects, emissions behavior or vehicle suitability.
- Recommend or perform ECU communication, backup, recovery, write, erase or flash operations.
- Execute repository binaries or invoke hardware interfaces.
- Change, rename, move, delete, merge or rewrite source files.

Do not invoke the broader operational, map-analysis, XDF-parser, autotune, checksum-repair or ECU I/O routines described by the original MotorBoy-ECU Skill. This companion intentionally supports only inventory and provenance review.

## Output contract
For each file-specific finding, return:
- `finding`: exact classification or `unknown`
- `path`: exact repository-relative path
- `size_bytes`
- `sha256`
- `detected_type`
- `evidence`: relevant report fields and exact scanner note
- `limitations`: what was not validated
- `next_review`: human review needed, or `none`

For summaries, include the report timestamp, source revision if known, scanned-record count, classification totals, duplicate-group count and any catalog cross-check result. Never claim the scan validates ECU compatibility.

## MotorBoy-Studio handoff
Emit metadata only. Keep source repository identity and relative path intact. Treat hashes as content identifiers, not compatibility identifiers. Consumers must preserve unknown values and must not convert an unvalidated classification into a pass state.

## Versioning
- v1.0.0: first read-only companion based on MotorBoy-ECU v2.3.0 concepts and ECU File Forensics schema 1.0.
- The source Skill is not modified by updates to this companion.
