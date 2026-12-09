#!/usr/bin/env python3
"""Compile a review LaTeX file to PDF and render preview PNGs.

Usage:
    python build_review_pdf.py input.tex output.pdf

The script delegates to the built-in PDF tooling so the calling agent can inspect
rendered pages before delivery.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

PDF_SKILL = Path("/home/oai/skills/pdfs/scripts")
LATEX_TO_PDF = PDF_SKILL / "latex_to_pdf.py"
RENDER_PDF = PDF_SKILL / "render_pdf.py"


def run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, text=True)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_tex", type=Path)
    parser.add_argument("output_pdf", type=Path)
    parser.add_argument("--dpi", type=int, default=180)
    parser.add_argument("--render-dir", type=Path, default=None)
    args = parser.parse_args()

    input_tex = args.input_tex.resolve()
    output_pdf = args.output_pdf.resolve()

    if not input_tex.exists():
        raise SystemExit(f"Input LaTeX file not found: {input_tex}")
    if not LATEX_TO_PDF.exists() or not RENDER_PDF.exists():
        raise SystemExit("Built-in PDF scripts are unavailable in this environment.")

    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    render_dir = args.render_dir or output_pdf.parent / f"_{output_pdf.stem}_renders"
    if render_dir.exists():
        shutil.rmtree(render_dir)
    render_dir.mkdir(parents=True, exist_ok=True)

    run([sys.executable, str(LATEX_TO_PDF), str(input_tex), "-o", str(output_pdf), "--engine", "xelatex"])
    run([
        sys.executable,
        str(RENDER_PDF),
        str(output_pdf),
        "--out_dir",
        str(render_dir),
        "--dpi",
        str(args.dpi),
    ])

    print(f"PDF: {output_pdf}")
    print(f"Rendered previews: {render_dir}")
    print("Inspect every rendered page before delivering the PDF.")


if __name__ == "__main__":
    main()
