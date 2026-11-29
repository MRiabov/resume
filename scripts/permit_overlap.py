#!/usr/bin/env python3
"""Join Ireland's company-level employment permit file to the company register.

DETE publishes every named employer issued an employment permit, monthly, at
`enterprise.gov.ie` (see `targets/employment-permit-data.md`). The register in
`targets/us-companies-ireland.csv` lists companies with an Irish site; the
permit file says which of them have actually hired a non-EEA national. A company
in both has proven it will run the paperwork, which is the property worth having
when applying cold.

The join is imperfect by nature: the permit file carries the registered entity
(`Stripe Technology Company Limited`), not the brand, so it reuses the
normalisation in `screen_candidates.py`. A handful of false positives survive
it — `BlackRock` matches `Blackrock Clinic Unlimited Company`, a hospital — so
the output is a lead list to eyeball, not a verdict.

Columns in the output:
    company            register spelling
    permit_employer    the entity as DETE publishes it
    months_active      months in the year with at least one permit
    permits            permits issued to that entity in the year
    entity_check       ok, or verify when `permit-aliases.csv` says so
    cv, confidence     from the register

`targets/permit-aliases.csv` carries the human verdicts on the join: `exclude`
for matches that are a different company (`BlackRock` and a Dublin hospital) and
`verify` for ones worth a look before use.

Usage:
    python3 scripts/permit_overlap.py                     # current year
    python3 scripts/permit_overlap.py --year 2025
    python3 scripts/permit_overlap.py --file permits.xlsx  # skip the download
"""

from __future__ import annotations

import argparse
import csv
import sys
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from screen_candidates import DEFAULT_REGISTER, matches, normalise  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "targets" / "permit-overlap.csv"
BASE = "https://enterprise.gov.ie/en/publications/publication-files/"
# The filename changed once: 2026 uses `employment-permits-issued-to-companies-`,
# earlier years use `permits-issued-to-companies-`. Try both.
TEMPLATES = (
    "employment-permits-issued-to-companies-{year}.xlsx",
    "permits-issued-to-companies-{year}.xlsx",
)
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def download(year: int) -> tuple[Path, str]:
    for template in TEMPLATES:
        url = BASE + template.format(year=year)
        try:
            with urllib.request.urlopen(url, timeout=60) as response:
                payload = response.read()
        except Exception:
            continue
        handle = tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False)
        handle.write(payload)
        handle.close()
        return Path(handle.name), url
    raise SystemExit(f"error: no permit file published for {year}")


def read_permit_file(path: Path) -> list[tuple[str, int, int]]:
    """Return (employer, months_active, permits) for one DETE workbook.

    Parsed from the sheet XML rather than openpyxl so the script has no
    third-party dependency: one sheet, one row per employer, month columns then
    a grand total.
    """
    with zipfile.ZipFile(path) as archive:
        strings = [
            element.text or ""
            for element in ET.fromstring(
                archive.read("xl/sharedStrings.xml")
            ).findall(f".//{NS}si/{NS}t")
        ]
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))

    rows: list[tuple[str, int, int]] = []
    for row in sheet.iter(f"{NS}row"):
        values: list[str | None] = []
        for cell in row:
            value = cell.find(f"{NS}v")
            if value is None:
                values.append(None)
            elif cell.get("t") == "s":
                values.append(strings[int(value.text)])
            else:
                values.append(value.text)
        if len(values) < 3 or not values[0] or values[0] == "Employer Name":
            continue
        counts = [int(v) for v in values[1:] if v not in (None, "")]
        if len(counts) < 2:
            continue
        # The last column is the grand total; summing it too would double count.
        monthly = counts[:-1]
        rows.append((values[0], sum(1 for count in monthly if count), sum(monthly)))
    return rows


def load_register(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise SystemExit(f"error: register not found at {path}")
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def load_aliases(path: Path) -> dict[str, dict[str, str]]:
    """Human review of the join, keyed by register company.

    Name normalisation is enough for 95% of the file but collapses genuinely
    different companies: `BlackRock` lands on `Blackrock Clinic Unlimited
    Company`, `Citi` on `Citi Bus Limited`. An LLM classifier over the 84 matches
    would catch that too, and one pass at authoring time is how this file was
    produced — but doing it inside `make permits` would make a monthly,
    reproducible join depend on a key and a model version. So the verdicts are
    data: `exclude` drops the row, `verify` keeps it flagged for a human.
    """
    if not path.exists():
        return {}
    with path.open(newline="") as handle:
        return {row["company"]: row for row in csv.DictReader(handle)}


def join(
    register: list[dict[str, str]],
    permits: list[tuple[str, int, int]],
    aliases: dict[str, dict[str, str]],
):
    """Pick one entity per register company.

    A brand can hold several entities in the file (`Amazon Data Services` and
    `Amazon Web Services EMEA SARL`), so take an exact normalised match first
    and otherwise the largest, rather than whichever row the sheet lists first.
    """
    normalised = [(normalise(name), name, months, total) for name, months, total in permits]
    for row in register:
        key = normalise(row["company"])
        if not key:
            continue
        alias = aliases.get(row["company"], {})
        if alias.get("decision") == "exclude":
            continue
        pinned = alias.get("permit_employer")
        if pinned:
            hit = next((entry for entry in normalised if entry[1] == pinned), None)
        else:
            exact = [entry for entry in normalised if entry[0] == key]
            hit = exact[0] if exact else max(
                (entry for entry in normalised if entry[0] and matches(key, entry[0])),
                key=lambda entry: (entry[3], entry[2]),
                default=None,
            )
        if hit:
            yield {
                "company": row["company"],
                "permit_employer": hit[1],
                "months_active": hit[2],
                "permits": hit[3],
                "entity_check": "verify" if alias.get("decision") == "verify" else "ok",
                "cv": row.get("cv", ""),
                "confidence": row.get("confidence", ""),
            }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--year", type=int, default=2026)
    parser.add_argument("--file", type=Path, help="an already downloaded workbook")
    parser.add_argument("--register", type=Path, default=DEFAULT_REGISTER)
    parser.add_argument("--aliases", type=Path, default=ROOT / "targets" / "permit-aliases.csv")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()

    if args.file:
        source, path = str(args.file), args.file
    else:
        path, source = download(args.year)

    register = load_register(args.register)
    aliases = load_aliases(args.aliases)
    permits = read_permit_file(path)
    rows = sorted(
        join(register, permits, aliases),
        key=lambda row: (-row["months_active"], -row["permits"]),
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    repeat = sum(1 for row in rows if row["months_active"] >= 6)
    excluded = [name for name, alias in aliases.items() if alias.get("decision") == "exclude"]
    print(f"{source}")
    print(f"{len(permits)} employers in the permit file")
    print(f"{len(rows)} of {len(register)} register companies matched; {repeat} in 6+ months")
    if excluded:
        print(f"excluded as wrong entity: {', '.join(sorted(excluded))}")
    print(f"wrote {args.output}")
    for row in rows[:15]:
        print(f"  {row['months_active']:2d} mo {row['permits']:4d} permits  {row['company']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
