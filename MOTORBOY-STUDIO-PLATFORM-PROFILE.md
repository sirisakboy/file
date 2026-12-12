# MotorBoy Studio — platform profile (source-grounded)

**Profile status: partial / documentation-derived.** This profile describes the public GitHub project as inspected on **2026-12-11 UTC**, at `main` commit [`467569046728d4b2ae4e5f1b3bac5e4e1b948c69`](https://github.com/sirisakboy/MotorBoy-Studio/commit/467569046728d4b2ae4e5f1b3bac5e4e1b948c69). It is a profile of the platform and its documented modules, not a native MotorBoy Studio import file, live-deployment audit, or claim that every described feature has been tested in this workspace.

## Identity and purpose

The project's README describes **MotorBoy Studio — Shop Server Console** as a local-first workshop and shop-server console spanning three areas:

1. **Workshop Operations** — repair workflow, ECU diagnostics, customer history.
2. **Developer Lab** — web application, APIs and developer tools.
3. **Shop AI Database** — shop knowledge, inventory, customer memory and AI-agent context.

Its AI-learning role is a set of bounded, inspectable browser-local training labs alongside project discovery, shop knowledge and agent tools. It is **not documented as an LLM fine-tuning or GPU training platform**. The README specifically distinguishes the local intent classifier from fine-tuning and describes the separate Python/Go training pipeline as future and approval-gated.

## Major project modules

| Domain | Module | What the repository documents | Important boundary |
|---|---|---|---|
| AI training | Intent Model Lab | Naive Bayes intent classifier; dataset CRUD/import/export, evaluation and model history. | Browser-local; not LLM fine-tuning; no GPU/backend training claim. |
| AI training | Finance & Revenue Lab | Ridge regression for numeric time series, walk-forward testing and paper backtest. | Not trading or financial advice; no live orders. |
| AI training | Video Teacher | User-labelled video frames and a nearest-centroid classifier over 56 color/texture features. | Local video; no audio/deep semantic understanding or identity recognition. |
| AI training | Grid Runner | Q-learning agent for the built-in grid game; Q-table export. | Training is for the built-in game, not external game control. |
| AI training | Translation & Clarity Lab | Browser-local TH/EN/Isan/shop-language training and two-way clarity responses. | Method details are not specified in the overview; don't infer model quality or broad translation coverage. |
| Shop AI | Shop AI Database / Knowledge Retriever | Local IndexedDB records for shop knowledge and keyword retrieval; selected excerpts can ground mascot context. | Not a vector database; local data does not automatically sync across devices. Customer information needs privacy controls. |
| Shop AI | MotorBoy Studio AI / RCMB Mascot | Vendored `motorboy-shop` backend, department routing, SSE chat and a Gemini/public-AI/local cascade. | Public-AI fallback can send relevant prompt/context off-device; Local-0.1 is not a vehicle-specific diagnosis guarantee. |
| Project organization | Project Atlas | Curated `file`, `data`, `skill`, `tool`, `memory` resources plus generated path/storage-key inventory. | Deterministic keyword search; it does not index file contents or claim vector search. |
| Learning library | Study Library | Allowlisted URL study, compiled notes/source records, optional Supabase persistence and scheduled refresh. | Not a general web-search/browser agent; source allowlist and privacy constraints apply. |
| ECU catalog | Git-backed ECU File Catalog | Inventories supported ECU-related files from `sirisakboy/file`, including hashes/provenance and duplicate links. | Git remains canonical; Supabase is metadata/index, not a binary store. Catalog inference from path is not a compatibility decision. |
| Skills | Git-backed Skill Catalog | Searches/presents skill prompts from the linked `love-u` repository. | Skills are reference prompts; the catalog sync does not execute their scripts. |
| Agent / MCP | Agent Runtime and read-only MCP | Project search, catalog lookup, study retrieval and allowlisted tools/resources. | Read-only boundaries are documented; no public arbitrary shell or host filesystem access. |
| Workshop tools | DTC, VIN, hardware inspectors | Browser tools include DTC lookup, structural VIN inspection and feature-detected USB/Serial/Bluetooth metadata. | DTC data is described as an initial, incomplete dictionary; browser hardware adapters are read-only. |

The reviewed Atlas manifest contains **62 curated resources, 27 storage records, 12 skills and 6 memory records** under the categories `file`, `data`, `skill`, `tool` and `memory`. The module list above is a condensed profile, not a replacement for that source manifest. A CSV index with paths and limitations is provided in [`MOTORBOY-STUDIO-MODULE-PROFILE.csv`](MOTORBOY-STUDIO-MODULE-PROFILE.csv).

## How the ECU repository fits MotorBoy Studio

The linked Studio's catalog-sync documentation names `sirisakboy/file` as the canonical ECU-file repository. Its documented sync stores metadata, hashes, provenance and duplicate links in Supabase; it creates **zero binary copies**. The reviewed ECU catalog parser accepts `.bin`, `.xdf`, `.fsd`, `.log`, `.rom`, `.hex` and `.txt` (excluding the top-level `TunePro RT` directory) and infers model/ECU ID from paths. Those path-derived fields are hints, not verified mappings.

Reapplying that documented file-selection logic to the current workspace gives **376 importable records**: 235 normalized BIN files, 116 XDFs, 24 logs and 1 FSD file. The two BIN filenames that don't have a conventional `.bin` suffix are still treated as BIN by the Studio parser. These 376 records have 297 unique SHA-256 contents and 65 duplicate groups containing 144 file records (79 copies beyond one per group). This agrees with the catalog-sync document's baseline for the `file` repository at commit `1d2c5e521b4d`.

The new metadata outputs in this workspace (`ROM-ID-INDEX`, `ECU-REFERENCE`, `PINOUT-INDEX`, `ALEXMAPX-PRO-MAX-PROFILE-INDEX`, DTC and MotorBoy profile files) use CSV/Markdown/PDF/Python extensions; **they are not part of the existing ECU importer's file allowlist**. They remain reference material in Git and have not been synchronized to Supabase or added to the MotorBoy Studio Atlas. No external sync was performed for this profile task.

## Evidence layers from the current ECU workspace

The local [`MOTORBOY-STUDIO-PROFILE-INDEX.md`](MOTORBOY-STUDIO-PROFILE-INDEX.md) is an **ECU candidate sub-index**, not the overall Studio profile. It groups 18 candidate ROM-ID strings found in 205 of 233 BINs; 28 BINs have no candidate at the scanned offsets. Thirteen candidate IDs have exact Calibration-ID text matches in the user-provided ECU reference PDFs (48 source rows). These are cross-reference leads only. They do not confirm the ROM's vehicle, ECU part, XDF, file status or MotorBoy support.

Other references stay separate because the key or evidence needed to join them is absent:

- ALEXMAPX excerpt: 34 listed records under 23 model headings; its 10-character ECM IDs are not the ROM-ID strings and were not joined to them.
- PINOUT index: six 33-pin diagrams transcribed from a screenshot; connector view and OEM verification are missing.
- Honda DTC PDF: 18 extracted entries with no sufficiently precise model/year applicability.
- XDF inventory: 116 files, but no verified BIN↔XDF mapping was established here.

No compatibility profile is promoted to `verified` from these leads. See the CSVs and [`ECU-REFERENCE-NOTES.md`](ECU-REFERENCE-NOTES.md) for row-level provenance and cautions.

## What remains incomplete

1. **Native profile schema:** no MotorBoy Studio ECU-profile import schema or sample profile was found in the inspected repository; this profile is documentation, not importable config.
2. **ECU metadata bridge:** the current catalog parser doesn't consume the separate ROM-ID index or store a verified calibration mapping. A future catalog change should add provenance and evidence status separately from path-derived `ecu_id`/`model`.
3. **Verification:** exact ECU label, vehicle generation/market, ROM read method, XDF layout, checksums and connectors require authoritative source/hardware checks before a compatibility or wiring claim.
4. **Multi-project knowledge flow:** Project Atlas and Study Library provide documented discovery/retrieval surfaces, but importing this repository's indexes into them requires an explicit catalog/Atlas change in the MotorBoy Studio repository. No such remote edit or sync was made here.
5. **Training data:** ECU BIN/XDF files are not automatically AI training examples. A training dataset needs a specific task, labels, consent/licensing/provenance and validation; catalog retrieval alone does not train model weights.

## Source files inspected

All links below are pinned to the same reviewed MotorBoy Studio commit:

- [README.md](https://github.com/sirisakboy/MotorBoy-Studio/blob/467569046728d4b2ae4e5f1b3bac5e4e1b948c69/README.md) — product capabilities, model labs, privacy boundaries and limitations.
- [atlas/project-index.json](https://github.com/sirisakboy/MotorBoy-Studio/blob/467569046728d4b2ae4e5f1b3bac5e4e1b948c69/atlas/project-index.json) — curated resources, skills, storage and memory schema.
- [docs/project-organization.md](https://github.com/sirisakboy/MotorBoy-Studio/blob/467569046728d4b2ae4e5f1b3bac5e4e1b948c69/docs/project-organization.md) — Atlas and project-memory boundaries.
- [docs/catalog-sync.md](https://github.com/sirisakboy/MotorBoy-Studio/blob/467569046728d4b2ae4e5f1b3bac5e4e1b948c69/docs/catalog-sync.md) — Git-backed ECU/skill catalog and sync limitations.
- [core/catalogs/ecu-catalog.js](https://github.com/sirisakboy/MotorBoy-Studio/blob/467569046728d4b2ae4e5f1b3bac5e4e1b948c69/core/catalogs/ecu-catalog.js) — current ECU file allowlist and path-based metadata inference.
