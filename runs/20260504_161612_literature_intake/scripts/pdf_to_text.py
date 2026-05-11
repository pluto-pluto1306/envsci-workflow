"""PDF -> Markdown extractor for envsci_workflow lit intake.

Each output .md file:
- frontmatter: source_filename, short_id, n_pages, n_chars, sha256, extracted_at, extractor
- per-page sections "## [page N]" with raw text
- final "## metadata (from PDF info)" block with /Title /Author etc.
"""
from __future__ import annotations
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import fitz  # pymupdf

PDF_DIR = Path(r"C:\Users\pluto\Desktop\新建文件夹")
RUN_DIR = Path(r"C:\Users\pluto\envsci_workflow\runs\20260504_161612_literature_intake")
OUT_DIR = RUN_DIR / "handoff" / "lit_text"

YEAR_RE = re.compile(r"(19[89][0-9]|20[0-3][0-9])")
WORD_RE = re.compile(r"[A-Za-z][A-Za-z\-]+")
SKIP = {"et", "al", "and", "the", "a", "an", "of", "in", "on", "for", "to", "by"}


def derive_initial_sid(stem: str) -> str:
    year_m = YEAR_RE.search(stem)
    year = year_m.group(1) if year_m else "0000"
    surname = None
    for w in WORD_RE.findall(stem):
        wl = w.lower()
        if wl in SKIP:
            continue
        surname = wl
        break
    if not surname:
        surname = "unknown"
    return f"{surname}{year}"


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_pdf(pdf_path: Path):
    doc = fitz.open(pdf_path)
    pages = []
    n_chars = 0
    for i, page in enumerate(doc, 1):
        text = page.get_text("text")
        n_chars += len(text)
        pages.append((i, text))
    meta = dict(doc.metadata or {})
    n_pages = doc.page_count
    doc.close()
    return pages, meta, n_pages, n_chars


def write_markdown(out_path: Path, *, filename, short_id, sha256, pages, meta, n_pages, n_chars, dup_of=None):
    extracted_at = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        f.write("---\n")
        f.write(f"source_filename: {json.dumps(filename, ensure_ascii=False)}\n")
        f.write(f"short_id: {short_id}\n")
        f.write(f"n_pages: {n_pages}\n")
        f.write(f"n_chars: {n_chars}\n")
        f.write(f"sha256: {sha256}\n")
        if dup_of:
            f.write(f"duplicate_of: {dup_of}\n")
        f.write(f"extracted_at: {extracted_at}\n")
        f.write(f"extractor: pymupdf-1.27\n")
        f.write("---\n\n")
        f.write(f"# {filename}\n\n")
        for pno, txt in pages:
            f.write(f"## [page {pno}]\n\n")
            f.write(txt.rstrip())
            f.write("\n\n")
        f.write("## metadata (from PDF info)\n\n")
        f.write("```yaml\n")
        for k, v in meta.items():
            try:
                f.write(f"{k}: {json.dumps(v, ensure_ascii=False)}\n")
            except Exception:
                f.write(f"{k}: <unserializable>\n")
        f.write("```\n")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    pdfs = sorted(PDF_DIR.glob("*.pdf"))
    print(f"found {len(pdfs)} PDFs", flush=True)

    # pass 1: hash + initial sid
    items = []
    for pdf in pdfs:
        try:
            sha = sha256_file(pdf)
        except Exception as e:
            print(f"HASH FAIL {pdf.name}: {e}")
            sha = None
        items.append({"pdf": pdf, "sid_init": derive_initial_sid(pdf.stem), "sha256": sha})

    # pass 2: handle sid collisions among non-duplicate files using a/b/c
    sid_to_unique_shas = {}
    for it in items:
        sid_to_unique_shas.setdefault(it["sid_init"], []).append(it["sha256"])

    sid_unique_count = {sid: len(set(sl)) for sid, sl in sid_to_unique_shas.items()}

    # mapping: sha256 -> first short_id assigned
    sha_to_sid = {}
    sid_letter_counter = Counter()
    for it in items:
        sid = it["sid_init"]
        sha = it["sha256"]
        if sha in sha_to_sid:
            it["sid_final"] = sha_to_sid[sha]
            it["dup_of"] = sha_to_sid[sha]
            continue
        # need fresh sid
        if sid_unique_count.get(sid, 1) > 1:
            sid_letter_counter[sid] += 1
            suffix = chr(ord("a") + sid_letter_counter[sid] - 1)
            it["sid_final"] = f"{sid}{suffix}"
        else:
            it["sid_final"] = sid
        sha_to_sid[sha] = it["sid_final"]
        it["dup_of"] = None

    # pass 3: extract & write
    rows = []
    for it in items:
        pdf = it["pdf"]
        sid_final = it["sid_final"]
        dup_of = it["dup_of"]
        sha = it["sha256"]
        out_path = OUT_DIR / f"{sid_final}.md"
        if dup_of and out_path.exists():
            # already written from the first occurrence with same sha
            rows.append({"filename": pdf.name, "short_id": sid_final, "status": f"duplicate_of:{dup_of}", "n_pages": "", "n_chars": "", "sha256": sha})
            print(f"DUP   {sid_final:24s}  <- {pdf.name}")
            continue
        try:
            pages, meta, n_pages, n_chars = extract_pdf(pdf)
        except Exception as e:
            print(f"FAIL  {pdf.name}: {e}")
            rows.append({"filename": pdf.name, "short_id": sid_final, "status": f"fail:{e}", "n_pages": 0, "n_chars": 0, "sha256": sha})
            continue
        write_markdown(out_path, filename=pdf.name, short_id=sid_final, sha256=sha,
                       pages=pages, meta=meta, n_pages=n_pages, n_chars=n_chars,
                       dup_of=None)
        rows.append({"filename": pdf.name, "short_id": sid_final, "status": "ok", "n_pages": n_pages, "n_chars": n_chars, "sha256": sha})
        print(f"OK    {sid_final:24s} {n_pages:>3}p {n_chars:>7}c  <- {pdf.name}")

    csv_path = OUT_DIR / "_filename_to_shortid.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["filename", "short_id", "status", "n_pages", "n_chars", "sha256"])
        writer.writeheader()
        writer.writerows(rows)
    ok = sum(1 for r in rows if r["status"] == "ok")
    dup = sum(1 for r in rows if r["status"].startswith("duplicate_of:"))
    fail = sum(1 for r in rows if r["status"].startswith("fail:"))
    print(f"\nSummary: total={len(rows)}, ok={ok}, dup={dup}, fail={fail}")
    print(f"Mapping -> {csv_path}")


if __name__ == "__main__":
    main()
