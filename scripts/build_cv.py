#!/usr/bin/env python3
"""Build a tailored CV PDF and save it under its self-describing filename.

LaTeX names its output after the `.tex` file, so building a tailored variant
would leave a generic `resume.pdf` that is impossible to tell apart once it
is uploaded to LinkedIn or attached to an application. Each tailored
`resume.tex` therefore declares its display name in a header comment:

    % CV-NAME: Maksym Riabov - AI-LLM Engineer

This script compiles `resume.tex` with latexmk, then moves the resulting
`resume.pdf` to `<CV-NAME>.pdf` next to the source. Intermediate LaTeX files
stay under `resume.*` (gitignored), so repeated builds are incremental.

Usage:
    python3 scripts/build_cv.py roles/ai-llm-focused
    python3 scripts/build_cv.py companies/Accenture
    python3 scripts/build_cv.py --all
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TAILORED = ROOT / "AI_Engineer" / "tailored"
CV_NAME_RE = re.compile(r"^%\s*CV-NAME:\s*(.+?)\s*$", re.MULTILINE)
LATEX_FLAGS = ["-pdf", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error"]


def cv_name(tex: Path) -> str:
    match = CV_NAME_RE.search(tex.read_text())
    if match is None:
        raise SystemExit(f"{tex}: missing '% CV-NAME: ...' header comment")
    name = match.group(1)
    if any(ch in name for ch in "/\\:*?\"<>|"):
        raise SystemExit(f"{tex}: CV-NAME contains a path character: {name!r}")
    return name


def build(variant: Path) -> Path:
    variant = variant.resolve()
    tex = variant / "resume.tex"
    if not tex.exists():
        raise SystemExit(f"{variant}: no resume.tex")
    name = cv_name(tex)
    print(f"==> {variant.relative_to(ROOT)} -> {name}.pdf")
    subprocess.run(
        ["latexmk", *LATEX_FLAGS, "resume.tex"],
        cwd=variant,
        check=True,
    )
    result = variant / "resume.pdf"
    if not result.exists():
        raise SystemExit(f"{variant}: latexmk did not produce resume.pdf")
    target = variant / f"{name}.pdf"
    shutil.move(str(result), target)
    return target


def variants() -> list[Path]:
    return sorted(
        tex.parent for tex in TAILORED.glob("*/*/resume.tex")
    )


def resolve(arg: str) -> Path:
    candidate = Path(arg)
    if not candidate.is_absolute():
        if candidate.exists():
            return candidate
        candidate = TAILORED / arg
    return candidate


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("variant", nargs="?", help="path under AI_Engineer/tailored, e.g. roles/ml-focused")
    parser.add_argument("--all", action="store_true", help="build every tailored variant")
    args = parser.parse_args()
    if args.all and args.variant:
        parser.error("pass either a variant or --all")
    if not args.all and not args.variant:
        parser.error("pass a variant (e.g. roles/ml-focused) or --all")

    targets = variants() if args.all else [resolve(args.variant)]
    for variant in targets:
        build(variant)
    return 0


if __name__ == "__main__":
    sys.exit(main())
