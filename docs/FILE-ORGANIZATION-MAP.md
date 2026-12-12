# File Organization Map

**Repository:** `sirisakboy/file`  
**Baseline:** `main` at `41957c6037c7d29f84addcb78f07cc07a9a9a68b`  
**Purpose:** organize discovery and navigation without relocating or rewriting source files.

## Preservation rules

- Original files remain at their current paths with their current names and contents.
- No deletion, deduplication, renaming, or physical relocation is performed by this map.
- A matching SHA-256 indicates byte-identical content only; it does not establish interchangeability or semantic compatibility.
- Generic forensic classifications are evidence labels, not proof of application-level validity.
- Unknown binary formats remain opaque and are not interpreted by this organization layer.

## Existing catalog categories

Counts below are records in the existing `CATALOG.csv` (not a claim of semantic validation).

| Existing category | Catalog records |
|---|---:|
| `2021 S6` | 10 |
| `CBR 150 CC` | 6 |
| `Honda ออโต้` | 12 |
| `references` | 3 |
| `root` | 21 |
| `scripts` | 5 |
| `TunePro RT` | 3 |
| `XDF THAI` | 32 |
| `XDF ไทย` | 32 |
| `XDF อังกฤษ` | 35 |
| `ไฟล์ โม` | 167 |
| `ไฟล์เดิมโรงงาน` | 82 |

## Current top-level file distribution

Counts below are tracked file blobs from the Git tree at the baseline commit.

| Top-level path | Files |
|---|---:|
| `.github` | 1 |
| `2021 S6` | 10 |
| `ALEXMAPX-PRO-MAX-PROFILE-INDEX.csv` | 1 |
| `ALEXMAPX-PRO-MAX-PROFILE-INDEX.md` | 1 |
| `CATALOG.csv` | 1 |
| `CBR 150 CC` | 6 |
| `docs` | 2 |
| `ECU-REFERENCE-NOTES.md` | 1 |
| `ECU-REFERENCE.csv` | 1 |
| `Honda ออโต้` | 12 |
| `HONDA-DTC-REFERENCE.csv` | 1 |
| `MOTORBOY-STUDIO-MODULE-PROFILE.csv` | 1 |
| `MOTORBOY-STUDIO-PLATFORM-PROFILE.md` | 1 |
| `MOTORBOY-STUDIO-PROFILE-INDEX.csv` | 1 |
| `MOTORBOY-STUDIO-PROFILE-INDEX.md` | 1 |
| `pdfcoffee.com_data-base-ecu-honda-pdf-free.pdf` | 1 |
| `PINOUT-INDEX.csv` | 1 |
| `PINOUT-INDEX.md` | 1 |
| `PROFILE.md` | 1 |
| `README.md` | 1 |
| `references` | 3 |
| `ROM-CALIBRATION-EXACT-MATCH.csv` | 1 |
| `ROM-ID-INDEX.csv` | 1 |
| `ROM-ID-INDEX.md` | 1 |
| `scripts` | 8 |
| `skills` | 2 |
| `tests` | 2 |
| `TunePro RT` | 3 |
| `XDF THAI` | 32 |
| `XDF ไทย` | 32 |
| `XDF อังกฤษ` | 35 |
| `XDF-BINARY-TO-CONVERT-WORKING-COPY.zip` | 1 |
| `XDF-CLASSIFICATION.csv` | 1 |
| `XDF-CLASSIFICATION.md` | 1 |
| `XDF-XML-READY-WORKING-COPY.zip` | 1 |
| `ไฟล์ โม` | 167 |
| `ไฟล์เดิมโรงงาน` | 82 |

## Navigation model

1. **Vehicle/model folders** — retain the existing top-level and nested folders as the source-of-truth paths.
2. **Reference material** — keep user-supplied documents under `references/user-supplied/`; do not infer contents from filenames.
3. **Catalogs and indexes** — retain existing root-level CSV/Markdown indexes; this document is a navigation layer, not a replacement.
4. **Scripts and tests** — keep maintenance tooling under `scripts/` and `tests/`.
5. **Forensics and Skills** — keep process documentation under `docs/` and bounded read-only Skill definitions under `skills/`.

## Review queue (metadata-only)

- Review extension/signature mismatches as a separate queue; do not overwrite the original file.
- Treat duplicate-hash groups as cross-reference candidates only; preserve every path.
- Keep unreadable or unclassified records visible; do not label unknown formats as damaged without format-specific evidence.
- Reconcile this map against `CATALOG.csv` whenever the catalog changes.

## Forensic baseline

The recorded one-time scan reported 416 file records, 65 exact-hash duplicate groups, zero records classified as `suspected_damaged`, and one extension/signature mismatch. These counts describe that scan run; they are not a semantic validation of every file.
