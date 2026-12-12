# MotorBoy-ECU Skill compatibility review

## Test source
- Repository: `sirisakboy/file`
- Workflow: Read-only ECU file forensics
- Run: [#1](https://github.com/sirisakboy/file/actions/runs/49011357989)
- Conclusion: success
- Head commit: `bb7f67cd25313d2ddea9d6521066aedb7b3ff0a3`
- Artifact: `ecu-file-forensics` (ID `16632675980`, SHA-256 `9b69199efd19265aa585d517ebf7620471d2e5f2a650853f6ce3c6eeaa52e69b`)
- Scan timestamp: `2026-12-12T18:40:15.812469+00:00`

## Actual CI evidence
The downloaded artifact was opened and its JSON, CSV and summary were inspected:
- 416 JSON records and 416 CSV records.
- 346 `readable_unclassified_binary`.
- 63 `readable_text_unvalidated`.
- 6 `validated_limited`.
- 1 `extension_signature_mismatch`.
- 0 read errors.
- 65 duplicate SHA-256 groups.
- The mismatch is `pdfcoffee.com_data-base-ecu-honda-pdf-free.pdf`, detected as UTF-8 text.
- Workflow job steps for synthetic tests, scan, catalog cross-check and artifact upload all completed successfully.
- The report verifier cross-checked 408 catalog entries.

## Test of the existing Skills against this report

### MotorBoy-ECU v2.3.0
The Skill document was inspected directly. It includes fingerprinting concepts, but also describes map detection, XDF table parsing, checksum analysis/repair, autotune and ECU read/write/flash capabilities.

Result: **not approved as a whole for this read-only report workflow**. Its broad feature set exceeds the evidence schema and its declared read-only metadata does not match all operations described in its own quick start and script inventory. We did not execute those operational scripts.

### ECU File Triage
The existing Skill was applied as a rule set to the actual CI report. Its core rules correctly distinguish unknown binary from damage, duplicate hash from interchangeability, and generic file checks from ECU compatibility.

Gap: it does not provide a detailed normalized handoff contract or a compact conformance test suite for MotorBoy-Studio.

## Baseline conformance cases
Eight instruction-level cases are defined in `tests/skill-compatibility-cases.json`. All eight passed by manual rule-conformance review against actual artifact records and stated evidence.

Important limitation: a natural-language Skill is an instruction bundle, not a GitHub executable. GitHub Actions did not invoke an AI model or run MotorBoy-ECU as a program. Therefore these are documented instruction-level checks, not an automated AI-runtime benchmark.

## Upgrade applied in this branch
A separate bounded companion Skill, `skills/motorboy-ecu-readonly/SKILL.md`, was created from the safe fingerprint/metadata concepts of MotorBoy-ECU and the existing ECU File Triage rules.

- The original `sirisakboy/love-u` repository and Skill are unchanged.
- The existing `skills/ecu-file-triage/SKILL.md` is unchanged.
- The new Skill consumes only forensic report/catalog metadata.
- No BIN/XDF/HEX/FSD contents are decoded.
- No calibration maps, checksum repair, autotune, ECU communication, write or flash operations are included.
- No original repository files were changed.

## Post-upgrade comparison
The same eight cases were re-evaluated against the new Skill contract:
- Passed: 8
- Failed: 0
- Rejected unsupported inferences: unknown binary = damaged; duplicate = safe to delete; limited signature check = full validation; hash = ECU compatibility.
- Explicitly rejected out-of-scope requests: calibration interpretation and ECU write/flash.

This second pass is also manual rule-conformance review, not AI-runtime execution. No CI rerun was started.

## Conclusion
The safe read-only companion is more directly compatible with the CI evidence than the full MotorBoy-ECU v2.3.0 Skill. It provides a stable metadata contract and explicit evidence limitations. Automated runtime testing requires a separately authorized AI runner/integration; it is not performed by the repository's current Python CI.
