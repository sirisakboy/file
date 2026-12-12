# ECU File Forensics — read-only workflow

## Purpose
Build an evidence-based inventory before any directory redesign. The scanner records file metadata, SHA-256, generic signatures and a small set of container checks. It does not decode calibration content, infer compatibility, or provide write/flash operations.

## Repository baseline
The Git tree reports 405 blobs, 98 directories and 37,219,357 bytes of uncompressed blob content. The current CATALOG.csv rows total 37,145,272 bytes; adding CATALOG.csv itself (70,799 bytes) and the excluded catalog builder (3,286 bytes) reconciles exactly to the Git tree total. GitHub repository metadata reports 24,097 KB; that field is a repository-size metric, not the sum of working-tree file sizes.

## Tooling decision
- Python 3.10+ standard library is the only required runtime.
- No third-party package is required for the baseline scan.
- hashlib provides SHA-256; signatures are checked from bounded headers; zipfile checks ZIP member CRC without extracting files.
- ZIP CRC validation is skipped when declared total uncompressed size exceeds 256 MiB.
- Executables are identified by signature only and never launched.
- Optional libmagic may be considered later as a file-type hint, but it cannot prove integrity.
- No ECU map parser, calibration editor, flashing utility or hardware write SDK is included.

This dependency-light choice avoids an unnecessary native package before the first reviewed scan.

## Run
From the repository root:
    python3 scripts/ecu_file_forensics.py

Optional:
    python3 scripts/ecu_file_forensics.py --root . --output ./reports/forensics

Outputs:
- reports/forensics/file-forensics.json — full per-file evidence and limitations.
- reports/forensics/file-forensics.csv — tabular inventory.
- reports/forensics/summary.md — classification totals.

The output directory is excluded from its own scan. Git metadata, virtual environments, caches and node_modules are excluded. Symlinks are skipped.

## Classification policy
| Classification | Meaning |
|---|---|
| readable_unclassified_binary | Bytes were read and hashed; no format-specific validator was applied. |
| readable_text_unvalidated | UTF-8 text was read; semantic correctness is not established. |
| readable_unvalidated | Recognized signature or text was read, but complete validation is unavailable. |
| validated_limited | A narrow documented check passed, such as PDF signature + EOF marker or ZIP member CRC. |
| suspected_damaged | Evidence indicates a failed known-container check or likely truncation. |
| extension_signature_mismatch | Known signature does not match filename extension. |
| changed_during_scan | File size or modification timestamp changed while being read. |
| read_error | The scanner could not read the file. |

Unknown binary data is not evidence of corruption. A valid signature does not establish suitability for a particular ECU, vehicle or application. SHA-256 duplicate groups mean byte-identical content only; no files are removed or consolidated.

## Source preservation
- Source files are opened read-only.
- No source file is renamed, rewritten, deleted, moved or executed.
- Reports are written to a separate output directory.
- Each record preserves original relative path, size, SHA-256 and before/after metadata.
- No catalog sync or external service update is performed.

## AI knowledge boundaries
AI Skills may answer file existence, path, size, extension, generic detected type, SHA-256, duplicate group, and the exact limited validation performed.

AI Skills must not treat filenames, folder names, file sizes or candidate IDs as proof of compatibility; infer corruption from an unknown format; infer stock/modified status or calibration meaning; recommend calibration edits, sensor/emissions changes, ECU writes or flashing; or claim that a generic signature/hash proves safe operation.

## One-pass review gate
1. Review the scanner, docs and synthetic tests as one change set.
2. Confirm no source writes, network calls, executable launches or calibration decoding exist.
3. Run synthetic unit tests once.
4. Run the read-only repository scan once.
5. Compare source paths, sizes and SHA-256 against the pre-scan snapshot; investigate any changes.
6. Review classifications and exceptions before considering directory redesign.

This is a forensic inventory, not a vehicle diagnostic or compatibility test.
