"""Free local Tesseract OCR for scanned PDFs in data/raw/.

Writes data/text/<sha256>.ocr.md with explicit OCR provenance header and per-page
markers. Never overwrites native text extracts.

Usage:
    uv run python scripts/ocr_pdf.py <sha256> [<sha256> ...] [--dpi 200]
"""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import subprocess
import tempfile

import pymupdf

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
TEXT_DIR = ROOT / "data" / "text"


def ocr_blob(sha256: str, dpi: int = 200, max_pages: int | None = None) -> tuple[pathlib.Path, int, int]:
    pdf_path = RAW_DIR / f"{sha256}.pdf"
    if not pdf_path.exists():
        raise FileNotFoundError(pdf_path)
    doc = pymupdf.open(str(pdf_path))
    n = min(len(doc), max_pages) if max_pages else len(doc)
    out_parts = []
    total_chars = 0
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(n):
            page = doc[i]
            pix = page.get_pixmap(dpi=dpi)
            img_path = pathlib.Path(tmp) / f"p{i+1}.png"
            pix.save(str(img_path))
            proc = subprocess.run(
                ["tesseract", str(img_path), "stdout", "--psm", "6", "-l", "eng"],
                capture_output=True,
                text=True,
                check=False,
            )
            txt = proc.stdout.strip()
            total_chars += len(txt)
            out_parts.append(f"\n\n<!-- PAGE {i+1} (OCR dpi={dpi}) -->\n\n{txt}")
    out_path = TEXT_DIR / f"{sha256}.ocr.md"
    header = (
        f"---\n"
        f"sha256: {sha256}\n"
        f"extraction_method: tesseract_eng_dpi{dpi}\n"
        f"ocr_pages: {n}\n"
        f"total_pages: {len(doc)}\n"
        f"ocr_chars: {total_chars}\n"
        f"generated_at_utc: {dt.datetime.now(dt.timezone.utc).isoformat()}\n"
        f"---\n"
    )
    out_path.write_text(header + "".join(out_parts) + "\n", encoding="utf-8")
    return out_path, n, total_chars


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("shas", nargs="+")
    ap.add_argument("--dpi", type=int, default=200)
    ap.add_argument("--max-pages", type=int, default=None)
    args = ap.parse_args()
    for sha in args.shas:
        p, n, chars = ocr_blob(sha, dpi=args.dpi, max_pages=args.max_pages)
        print(f"OCR done: {sha[:12]}  pages={n}  chars={chars}  -> {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
