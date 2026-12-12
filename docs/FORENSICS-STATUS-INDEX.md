# Forensics Status Index

This page records the metadata-only index generated from the one-time GitHub Actions artifact (run 49011357989; scan timestamp 2026-12-12T18:40:15Z).

## Snapshot

| Classification | Files |
|---|---:|
| readable_unclassified_binary | 346 |
| readable_text_unvalidated | 63 |
| validated_limited | 6 |
| extension_signature_mismatch | 1 |
| **Total** | **416** |

- Exact SHA-256 duplicate groups: **65**
- Read errors: **0**
- Records classified as suspected_damaged: **0**
- Catalog snapshot: **408 records**

## Review queue

One file was flagged for an extension/signature mismatch:

- `pdfcoffee.com_data-base-ecu-honda-pdf-free.pdf` — scanner detected `UTF-8 text`, not a PDF signature.

This is a metadata-level flag only. It does not establish that the content is HTML, corrupt, or safe to rename. Preserve the original and verify provenance separately.

## Rebuild the detailed index

The companion script `scripts/build_forensics_status_index.py` reads scanner JSON and `CATALOG.csv`, then creates a per-file CSV and summary Markdown report. The current catalog header is `category,path,extension,detected_format,size_bytes,sha256`; the script joins by exact `path` and also reports catalog-only paths.

```bash
python scripts/build_forensics_status_index.py \
  --forensics-json file-forensics.json \
  --catalog CATALOG.csv \
  --csv-out reports/FORENSICS-STATUS-INDEX.csv \
  --summary-out reports/FORENSICS-STATUS-SUMMARY.md
```

## Evidence limits

- This is a point-in-time snapshot and becomes stale when repository files change.
- Successful read/hash is not semantic validation.
- Unknown binary/data formats remain opaque.
- Duplicate hashes do not prove interchangeability.
- No original files are moved, renamed, deleted, or modified.
- This process does not interpret calibration data or perform vehicle operations.
