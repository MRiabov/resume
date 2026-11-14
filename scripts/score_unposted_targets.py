#!/usr/bin/env python3
"""Score the off-board target pipeline in `targets/unposted-signals.csv`.

The CSV is the source of truth and is edited by hand. This script does the two
things a human does badly on a spreadsheet with 30+ rows:

- recompute `score` and `band` from the rubric, so the ranking is not a
  hand-maintained guess that drifts as rows are edited;
- derive `next_touch` from the stage and last contact, so the follow-up clock
  is a rule rather than a memory.

It also reports evidence older than 45 days. That is deliberately *not* part of
the score: the score ranks opportunity quality, staleness is an operational
flag, and folding a clock into a committed file would make every row's diff
change daily.

The rubric lives in `targets/unposted-hiring.md` and must stay in sync with
SIGNAL_WEIGHTS and the band thresholds below.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "targets" / "unposted-signals.csv"

# 3 = hard evidence headcount is moving; 2 = strong but indirect; 1 = static
# presence with no current event; 0 = nothing.
SIGNAL_WEIGHTS = {
    "funding": 3,
    "contract_win": 3,
    "headcount": 3,
    "new_site": 3,
    "new_product": 2,
    "sponsor_filing": 2,
    "shipping": 2,
    "hub_only": 1,
    "none": 0,
}

# Days to wait before the next touch, by stage. `identified` and the closed
# stages have no clock: one is research, the other is finished.
STAGE_DELAY_DAYS = {
    "identified": None,
    "contact_selected": 2,
    "contacted": 7,
    "replied": 2,
    "in_process": 5,
    "closed_no": None,
    "closed_yes": None,
}

CV_VALUES = {"ML", "Backend", "Either"}
WARMTH_VALUES = {"referral", "mutual", "cold", "none"}
MAX_SCORE = 3 * 3 + 2 * 2 + 2 * 2  # signal * 3 + access * 2 + fit * 2
STALE_DAYS = 45

# score >= 13 act, >= 9 build, >= 5 watch, else park.
BANDS = ((13, "act"), (9, "build"), (5, "watch"), (0, "park"))


class RowError(Exception):
    pass


def band_for(score: int) -> str:
    for threshold, name in BANDS:
        if score >= threshold:
            return name
    raise AssertionError("bands must cover 0")


def parse_date(value: str, field: str, company: str) -> dt.date | None:
    if not value:
        return None
    try:
        return dt.date.fromisoformat(value)
    except ValueError as exc:
        raise RowError(f"{company}: {field} {value!r} is not YYYY-MM-DD") from exc


def score_row(row: dict[str, str], as_of: dt.date) -> tuple[int, str, dt.date | None, dt.date | None, bool]:
    company = row["company"]

    if row["cv"] not in CV_VALUES:
        raise RowError(f"{company}: cv {row['cv']!r} not in {sorted(CV_VALUES)}")
    if row["signal_type"] not in SIGNAL_WEIGHTS:
        raise RowError(f"{company}: signal_type {row['signal_type']!r} not in {sorted(SIGNAL_WEIGHTS)}")
    if row["stage"] not in STAGE_DELAY_DAYS:
        raise RowError(f"{company}: stage {row['stage']!r} not in {sorted(STAGE_DELAY_DAYS)}")
    if row["warmth"] not in WARMTH_VALUES:
        raise RowError(f"{company}: warmth {row['warmth']!r} not in {sorted(WARMTH_VALUES)}")

    try:
        fit = int(row["fit"])
        access = int(row["access"])
    except ValueError as exc:
        raise RowError(f"{company}: fit and access must be integers 0-2") from exc
    if not 0 <= fit <= 2 or not 0 <= access <= 2:
        raise RowError(f"{company}: fit={fit} access={access} must both be 0-2")

    score = 3 * SIGNAL_WEIGHTS[row["signal_type"]] + 2 * access + 2 * fit
    # fit 0 is a veto, not a low weight: a strong office-opening signal must not
    # float a wrong-stack or senior-only team into the action list.
    band = "park" if fit == 0 else band_for(score)

    last_touch = parse_date(row["last_touch"], "last_touch", company)
    signal_date = parse_date(row["signal_date"], "signal_date", company)
    delay = STAGE_DELAY_DAYS[row["stage"]]
    next_touch = last_touch + dt.timedelta(days=delay) if last_touch and delay is not None else None
    if delay is not None and last_touch is None:
        raise RowError(f"{company}: stage {row['stage']!r} needs a last_touch date")

    stale = bool(signal_date and (as_of - signal_date).days > STALE_DAYS)
    return score, band, next_touch, signal_date, stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", type=dt.date.fromisoformat, default=None,
                        help="reference date for the stale-evidence check (default: today)")
    parser.add_argument("--csv", type=Path, default=CSV_PATH)
    args = parser.parse_args()
    as_of = args.as_of or dt.date.today()

    with args.csv.open(newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = reader.fieldnames or []
        rows = list(reader)

    required = {"company", "fit", "access", "signal_type", "stage", "warmth",
                "last_touch", "signal_date", "score", "band", "next_touch"}
    missing = required - set(fieldnames)
    if missing:
        print(f"error: {args.csv} is missing columns: {sorted(missing)}", file=sys.stderr)
        return 2

    seen: set[str] = set()
    errors: list[str] = []
    scored: list[tuple[int, dt.date, dict[str, str], dt.date | None, bool]] = []

    for row in rows:
        company = row["company"].strip()
        if not company:
            errors.append("row with an empty company name")
            continue
        if company in seen:
            errors.append(f"{company}: duplicate row")
            continue
        seen.add(company)
        try:
            score, band, next_touch, signal_date, stale = score_row(row, as_of)
        except RowError as exc:
            errors.append(str(exc))
            continue
        row["score"] = str(score)
        row["band"] = band
        row["next_touch"] = next_touch.isoformat() if next_touch else ""
        scored.append((score, signal_date or dt.date.min, row, next_touch, stale))

    if errors:
        # Fail loudly and leave the file untouched: a half-scored sheet is worse
        # than an unscored one.
        print("error: not writing the CSV; fix these rows first:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    with args.csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    scored.sort(key=lambda item: (item[0], item[1]), reverse=True)

    # Follow-ups that have come due, plus the `identified` rows good enough to
    # spend the next research slot on. A pipeline of 30 untouched leads has no
    # dates, so without the second category the report would always say
    # "nothing due" and the sheet would be read once and forgotten.
    due = [(row, f"follow up, due {next_touch}")
           for _, _, row, next_touch, _ in scored
           if next_touch is not None and next_touch <= as_of]
    due += [(row, "research a contact first")
            for _, _, row, next_touch, _ in scored
            if next_touch is None and row["stage"] == "identified" and row["band"] in ("act", "build")]
    stale = [item for item in scored if item[4]]

    print(f"{len(scored)} rows scored (max {MAX_SCORE}); as of {as_of}\n")
    header = f"{'score':>5}  {'band':<6}  {'company':<28}  {'cv':<7}  {'signal':<14}  {'stage':<16}  {'next_touch':<10}"
    print(header)
    print("-" * len(header))
    for score, _, row, next_touch, is_stale in scored:
        print(f"{score:>5}  {row['band']:<6}  {row['company'][:28]:<28}  {row['cv']:<7}  "
              f"{row['signal_type']:<14}  {row['stage']:<16}  "
              f"{(next_touch.isoformat() if next_touch else '-'):<10}"
              f"{'  STALE' if is_stale else ''}")

    print()
    if due:
        print(f"action list ({len(due)}):")
        for row, reason in due:
            print(f"  - {row['company']} [{row['band']}] {reason}")
    else:
        print("nothing due.")
    if stale:
        print(f"\nevidence older than {STALE_DAYS} days ({len(stale)}): "
              + ", ".join(item[2]["company"] for item in stale))
    return 0


if __name__ == "__main__":
    sys.exit(main())
