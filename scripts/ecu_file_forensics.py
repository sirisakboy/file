#!/usr/bin/env python3
"""Read-only file integrity inventory for the ECU reference repository."""
from __future__ import annotations
import argparse, csv, hashlib, json, os, stat, zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CHUNK_SIZE = 1024 * 1024
MAX_ZIP_UNCOMPRESSED_BYTES = 256 * 1024 * 1024
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules", ".pytest_cache"}
MAGIC = (
    (b"%PDF-", "PDF"), (b"PK\x03\x04", "ZIP"), (b"\x89PNG\r\n\x1a\n", "PNG"),
    (b"\xff\xd8\xff", "JPEG"), (b"MZ", "Windows executable (PE candidate)"),
    (b"\x7fELF", "ELF executable/object"), (b"SQLite format 3\x00", "SQLite database"),
    (b"\x1f\x8b", "GZIP"), (b"RIFF", "RIFF container"),
)
FIELDS = ("path","extension","size_bytes","sha256","detected_type","extension_match","read_status",
          "structure_status","classification","duplicate_group","duplicate_count",
          "mtime_ns_before","mtime_ns_after","size_before","size_after","notes")

def detect_type(header: bytes) -> str:
    for signature, label in MAGIC:
        if header.startswith(signature): return label
    try: header.decode("utf-8")
    except UnicodeDecodeError: return "binary/unknown"
    return "UTF-8 text"

def expected_type(extension: str) -> set[str]:
    return {".pdf":{"PDF"},".zip":{"ZIP"},".png":{"PNG"},".jpg":{"JPEG"},
            ".jpeg":{"JPEG"},".exe":{"Windows executable (PE candidate)"},
            ".dll":{"Windows executable (PE candidate)"},".sqlite":{"SQLite database"},
            ".db":{"SQLite database"},".gz":{"GZIP"}}.get(extension.lower(),set())

def validate_known_container(path: Path, kind: str, size: int, header: bytes, tail: bytes):
    if kind == "PDF":
        if b"%%EOF" not in tail:
            return "truncated_suspected","PDF signature present but terminal EOF marker not found."
        return "validated_limited","PDF signature and terminal EOF marker present; full parsing not performed."
    if kind == "ZIP":
        try:
            with zipfile.ZipFile(path) as archive:
                members=archive.infolist()
                total_uncompressed=sum(item.file_size for item in members)
                if total_uncompressed > MAX_ZIP_UNCOMPRESSED_BYTES:
                    return "not_validated","ZIP CRC scan skipped: declared uncompressed size exceeds 256 MiB safety limit."
                bad_member=archive.testzip()
            if bad_member: return "invalid",f"ZIP CRC check failed for member: {bad_member}"
            return "validated_limited","ZIP directory and member CRC checks passed within the 256 MiB limit; no extraction performed."
        except (OSError,zipfile.BadZipFile,RuntimeError) as exc:
            return "invalid",f"ZIP validation failed: {type(exc).__name__}: {exc}"
    if kind == "Windows executable (PE candidate)":
        if len(header)<64: return "truncated_suspected","MZ header is too short for a DOS header."
        pe_offset=int.from_bytes(header[60:64],"little")
        if pe_offset > size-4: return "truncated_suspected","PE header offset points beyond file bounds."
        with path.open("rb") as stream:
            stream.seek(pe_offset)
            pe_signature=stream.read(4)
        if pe_signature != b"PE\x00\x00":
            return "signature_only","MZ signature present, but PE signature was not confirmed; executable was not run."
        return "validated_limited","MZ and PE signatures confirmed; executable was not parsed or run."
    if kind == "ELF executable/object":
        return "signature_only","ELF magic present; executable/object was not parsed or run."
    if kind in {"PNG","JPEG","SQLite database","GZIP","RIFF container"}:
        return "signature_only","Recognized leading signature only; full validation is not implemented."
    if path.suffix.lower() in {".bin",".xdf",".fsd",".rom",".hex"}:
        return "not_validated","Opaque binary/data format; content was not decoded or interpreted."
    return "not_validated","No format-specific structural validator is available."

def inspect_file(path: Path, root: Path) -> dict[str,Any]:
    row={"path":path.relative_to(root).as_posix(),"extension":path.suffix.lower() or "[none]",
         "size_bytes":None,"sha256":"","detected_type":"unknown","extension_match":"not_applicable",
         "read_status":"not_read","structure_status":"not_checked","classification":"unknown_format",
         "duplicate_group":"","duplicate_count":1,"mtime_ns_before":None,"mtime_ns_after":None,
         "size_before":None,"size_after":None,"notes":""}
    try:
        before=path.stat(follow_symlinks=False)
        if not stat.S_ISREG(before.st_mode):
            row.update(read_status="skipped_non_regular_file",classification="skipped"); return row
        row["mtime_ns_before"],row["size_before"]=before.st_mtime_ns,before.st_size
        digest,size,header,tail=hashlib.sha256(),0,b"",b""
        with path.open("rb") as stream:
            while True:
                chunk=stream.read(CHUNK_SIZE)
                if not chunk: break
                if not header: header=chunk[:4096]
                tail=(tail+chunk)[-4096:]
                digest.update(chunk); size+=len(chunk)
        after=path.stat(follow_symlinks=False)
        row.update(size_bytes=size,size_after=after.st_size,mtime_ns_after=after.st_mtime_ns,
                   sha256=digest.hexdigest(),detected_type=detect_type(header),read_status="read_ok")
        if before.st_size!=size or after.st_size!=size or before.st_mtime_ns!=after.st_mtime_ns:
            row.update(read_status="changed_during_scan",classification="changed_during_scan",
                       notes="File metadata changed during scan."); return row
        expected=expected_type(row["extension"])
        if expected: row["extension_match"]="match" if row["detected_type"] in expected else "mismatch"
        structure,notes=validate_known_container(path,row["detected_type"],size,header,tail)
        row.update(structure_status=structure,notes=notes)
        if structure in {"invalid","truncated_suspected"}: classification="suspected_damaged"
        elif row["extension_match"]=="mismatch": classification="extension_signature_mismatch"
        elif structure=="validated_limited": classification="validated_limited"
        elif row["detected_type"]=="binary/unknown": classification="readable_unclassified_binary"
        elif row["detected_type"]=="UTF-8 text": classification="readable_text_unvalidated"
        else: classification="readable_unvalidated"
        row["classification"]=classification
    except OSError as exc:
        row.update(read_status="read_error",classification="read_error",notes=f"{type(exc).__name__}: {exc}")
    return row

def iter_source_files(root: Path, output: Path):
    output=output.resolve()
    for current,dirs,names in os.walk(root,followlinks=False):
        base=Path(current)
        dirs[:]=sorted(n for n in dirs if n not in SKIP_DIRS and not (base/n).is_symlink()
                       and not (base/n).resolve().is_relative_to(output))
        for name in sorted(names):
            path=base/name
            if path.is_symlink() or not path.is_file(): continue
            resolved=path.resolve()
            if resolved==output or output in resolved.parents: continue
            yield path

def scan(root: Path, output: Path):
    rows=[inspect_file(path,root) for path in iter_source_files(root,output)]
    groups=defaultdict(list)
    for row in rows:
        if row["sha256"] and row["read_status"]=="read_ok": groups[row["sha256"]].append(row)
    for digest,members in groups.items():
        if len(members)>1:
            for row in members:
                row["duplicate_group"]=digest[:16]; row["duplicate_count"]=len(members)
    return sorted(rows,key=lambda x:x["path"].casefold())

def write_reports(rows,output:Path,root:Path):
    output.mkdir(parents=True,exist_ok=True)
    timestamp=datetime.now(timezone.utc).isoformat()
    for row in rows: row["scan_timestamp_utc"]=timestamp
    (output/"file-forensics.json").write_text(json.dumps({
        "schema_version":"1.0","scan_timestamp_utc":timestamp,"root":str(root),
        "source_files":len(rows),"records":rows,"limitations":[
        "Readability and SHA-256 do not establish file correctness or ECU compatibility.",
        "Unknown binary data is not classified as damaged without format-specific evidence.",
        "BIN/XDF/ROM/HEX/FSD contents are not decoded or interpreted.","Executable files are never run."
    ]},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    with (output/"file-forensics.csv").open("w",encoding="utf-8-sig",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=FIELDS,extrasaction="ignore",lineterminator="\n")
        writer.writeheader(); writer.writerows(rows)
    counts=defaultdict(int)
    for row in rows: counts[row["classification"]]+=1
    duplicate_groups={r["duplicate_group"] for r in rows if r["duplicate_group"]}
    lines=["# ECU repository — file forensics summary","",f"- Scan time (UTC): {timestamp}",
           f"- Source root: {root}",f"- Files scanned: {len(rows)}",
           f"- Duplicate SHA-256 groups: {len(duplicate_groups)}","","## Classification counts","","| Classification | Files |","|---|---:|"]
    lines += [f"| {k} | {v} |" for k,v in sorted(counts.items())]
    lines += ["","## Interpretation","",
      "- readable_unclassified_binary means bytes were read and hashed; no format validator was applied.",
      "- validated_limited means only the explicitly listed generic check passed; it is not compatibility validation.",
      "- suspected_damaged requires evidence such as failed ZIP CRC or a missing PDF EOF marker.",
      "- Duplicate groups are byte-identical SHA-256 matches. No files are deleted, moved, or merged.",
      "- Original source files are not changed by this scanner.","",
      "See file-forensics.json for per-file evidence and file-forensics.csv for tabular review."]
    (output/"summary.md").write_text("\n".join(lines)+"\n",encoding="utf-8")

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output",type=Path,default=None)
    args=parser.parse_args(argv); root=args.root.resolve()
    if not root.is_dir(): parser.error(f"root is not a directory: {root}")
    output=(args.output or root/"reports"/"forensics").resolve()
    if output==root: parser.error("output directory cannot be the repository root")
    rows=scan(root,output); write_reports(rows,output,root)
    print(f"Scanned {len(rows)} files; reports written to {output}")
    return 0

if __name__=="__main__": raise SystemExit(main())
