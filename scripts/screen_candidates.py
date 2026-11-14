#!/usr/bin/env python3
"""Check candidate company names against the companies already on the register.

The point of the pipeline in `targets/unposted-signals.csv` is to hold companies
that are *not* in `targets/us-companies-ireland.csv`. Discovery methods produce
names faster than anyone can eyeball them, and entity names do not match: the
register stores `DocuSign`, a press release says `DocuSign, Inc.`, LinkedIn says
`Docusign`, and a press release about a subsidiary says
`Stripe Technology Europe Limited`.

This script normalises both sides, strips legal suffixes and country tokens, then
matches on exact name, token subset, and a similarity ratio. Anything it cannot
match is a name the register does not have.

It deliberately does **not** append matches to the pipeline. A name with no
signal is not a lead, and a pipeline row without evidence is how the sheet fills
up with companies that were already known. Screen here, then add the row by hand
once you have a signal to point at.

Usage:
    python3 scripts/screen_candidates.py names.txt
    python3 scripts/screen_candidates.py --register targets/us-companies-ireland.csv names.txt
    pbpaste | python3 scripts/screen_candidates.py -
"""

from __future__ import annotations

import argparse
import csv
import difflib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_REGISTER = ROOT / "targets" / "us-companies-ireland.csv"

# Suffixes and qualifiers that carry no identity. Stripping them is what makes
# "Stripe Technology Europe Limited" and "Stripe" the same company, and
# "DocuSign, Inc." and "Docusign" the same string.
NOISE_TOKENS = {
    "inc", "incorporated", "ltd", "limited", "llc", "llp", "plc", "corp",
    "corporation", "co", "company", "gmbh", "sa", "ag", "bv", "nv", "pte",
    "pty", "group", "holdings", "holding", "intl", "international",
    "technologies", "technology", "tech", "software", "solutions", "systems",
    "labs", "laboratories", "enterprises", "ventures", "global",
    "ireland", "europe", "emea", "dublin", "cork", "galway", "limerick",
    "the", "and",
}

SIMILARITY_THRESHOLD = 0.88


def normalise(name: str) -> str:
    text = name.casefold().replace("&", " and ")
    text = re.sub(r"[^a-z0-9 ]+", " ", text)
    tokens = [token for token in text.split() if token and token not in NOISE_TOKENS]
    return " ".join(tokens)


def matches(candidate: str, known: str) -> bool:
    if not candidate or not known:
        return False
    if candidate == known:
        return True

    candidate_tokens, known_tokens = set(candidate.split()), set(known.split())
    shorter = candidate_tokens if len(candidate_tokens) <= len(known_tokens) else known_tokens
    longer = known_tokens if shorter is candidate_tokens else candidate_tokens
    # Token subset catches "amazon" against "amazon web services". The length
    # guard stops two-letter fragments matching everything.
    if shorter and shorter < longer and sum(len(token) for token in shorter) >= 4:
        return True

    return difflib.SequenceMatcher(None, candidate, known).ratio() >= SIMILARITY_THRESHOLD


def load_register(path: Path) -> dict[str, str]:
    """Map the normalised form back to the register's own spelling."""
    if not path.exists():
        raise SystemExit(f"error: register not found at {path}")
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows or "company" not in rows[0]:
        raise SystemExit(f"error: {path} has no `company` column")
    return {normalise(row["company"]): row["company"] for row in rows}


def read_candidates(path: str) -> list[str]:
    if path == "-":
        raw = sys.stdin.read().splitlines()
    else:
        candidate_path = Path(path)
        if not candidate_path.exists():
            raise SystemExit(f"error: {path} does not exist")
        raw = candidate_path.read_text().splitlines()

    names: list[str] = []
    for line in raw:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        # Accept a pasted CSV row by taking the first cell.
        name = line.split(",")[0].strip().strip('"')
        if name and name.casefold() != "company":
            names.append(name)
    return names


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidates", help="file of company names, one per line ('-' for stdin)")
    parser.add_argument("--register", type=Path, default=DEFAULT_REGISTER,
                        help="register CSV to screen against (default: the Ireland register)")
    args = parser.parse_args()

    register = load_register(args.register)
    names = read_candidates(args.candidates)
    if not names:
        print("error: no candidate names found", file=sys.stderr)
        return 1

    fresh: list[str] = []
    known: list[tuple[str, str]] = []
    for name in names:
        candidate = normalise(name)
        hit = next((original for norm, original in register.items() if matches(candidate, norm)), None)
        if hit:
            known.append((name, hit))
        else:
            fresh.append(name)

    print(f"{len(names)} candidates screened against {len(register)} register names\n")

    print(f"new — not on the register ({len(fresh)}):")
    for name in fresh:
        print(f"  - {name}")
    if not fresh:
        print("  (none)")

    print(f"\nalready on the register ({len(known)}):")
    for name, hit in known:
        suffix = "" if name.casefold() == hit.casefold() else f"  ~  {hit}"
        print(f"  - {name}{suffix}")

    if fresh:
        print("\nNext: give each new name a signal_type and a signal_date before "
              "adding it to targets/unposted-signals.csv.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
