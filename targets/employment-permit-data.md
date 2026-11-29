# Ireland's company-level employment permit data

Every named Irish employer that was **issued an employment permit**, published by
the Department of Enterprise, Tourism and Employment (DETE). Free, monthly,
PSI re-use terms. This is the Irish equivalent of the UK register of licensed
sponsors — Ireland has no *licence* register, but it does publish the actual
issuances per company, which is the more useful of the two for a job search.

Links checked 29 November 2026.

## The source

- Index (all years back to 2014): <https://enterprise.gov.ie/en/what-we-do/workplace-and-skills/employment-permits/statistics>
- Current year page: <https://enterprise.gov.ie/en/publications/employment-permit-statistics-2026.html>
- Current year file: <https://enterprise.gov.ie/en/publications/publication-files/employment-permits-issued-to-companies-2026.xlsx>
- Previous year, same pattern: `.../permits-issued-to-companies-2025.xlsx`, `-2024.xlsx`, and so on.

Verified file shape (2026 edition, 507 KB, ~8,400 employer rows): one sheet,
one row per employer, columns `Employer Name`, `Permits Issued Jan` …
`Permits Issued <latest month>`, `Permits Issued Grand Total`. The department
replaces the current-year file in place each month, so the year-to-date numbers
grow; completed years are frozen.

```bash
curl -sSL -o permits-2026.xlsx \
  https://enterprise.gov.ie/en/publications/publication-files/employment-permits-issued-to-companies-2026.xlsx
```

The country-level and sector-level tables sit next to it on the same page
(`employment-permits-by-nationality-2026.xlsx`, `-by-county-2026.xlsx`,
`-by-sector-2026.xlsx`). The company file is the one that answers "who sponsors
here", which is the only question this note is about.

## Front-ends people actually share around

None of these are official and none add data — they re-cut the same file. Sorted
by what each one is good at.

| Site | What it adds |
|---|---|
| <https://jobsmatch.ie/sponsorship> | Employer / sector / occupation / county views over 2023–2026. Cleanest browsing. |
| <https://www.visajobs.ie/> | Permit history plus a live job board, filters for stated sponsorship. ~23,600 employers, 2019–2026. |
| <https://sponsorarchive.com/ireland> | Month-by-month archive. Answers "still sponsoring, or did they stop". |
| <https://vendors.ie/employment-permits> | Matches each employer name to its CRO number (~82% match rate), so you get the legal entity, not just a trading name. |
| <https://www.publicdataunpacked.ie/employment-permits-by-company> | Simple charts, 2020–2026, sector classification attached. |
| <https://vivek19398.github.io/csep_permit_tracker> | Open-source dashboard, 2010–2026, filterable and CSV-exportable. |

Useful if you want the file already parsed: the MIT-licensed repo
[`Kirankumar-11/Ireland-Employment-Permits-2025-Data-Analysis`](https://github.com/Kirankumar-11/Ireland-Employment-Permits-2025-Data-Analysis)
ships tidy CSVs (`permits_by_company_wide.csv`, `permits_by_company_monthly.csv`)
built from the 2025 workbooks.

## What it is not

- **Not a licence register.** An employer does not need permission to hire from
  abroad; it needs a permit per person. So the list shows who *did* it, not who
  *may*.
- **Not a vacancy list.** A permit issued in March says nothing about a role open
  in November.
- **Not a headcount of permit holders.** It counts issuances in a period. People
  leave, permits expire, and the file does not net any of that out.
- **Not broken down.** The company file has a name and monthly counts and nothing
  else — no county, no sector, no permit type (Critical Skills vs General are
  pooled). Sector labels on the front-ends are inferred from the name or borrowed
  from the other tables, so treat them as approximate.
- **Absence means nothing.** Most Irish employers never appear, which is the
  ordinary case. A company missing from the file is not a company that refuses
  foreign applicants.

## How to use it for this search

1. **Rank by persistence, not volume.** One permit in one month is noise — a
   single hire, possibly an intra-company transfer. Permits spread across six or
   more months means a real international pipeline and an HR function that has
   done the paperwork repeatedly. That is the property worth having.
2. **Join it to the register.** Overlay the file on
   `targets/us-companies-ireland.csv`: a register company that also appears here
   has proven it will hire a non-EEA national, which removes the single most
   common silent rejection. Companies that appear here but not in the register
   are new leads — mostly healthcare, construction, engineering, meat processing
   and logistics, so filter hard for function before writing.
3. **Get the legal entity first.** Public-sector employer names are the registered
   one (`... Unlimited Company`, `... Designated Activity Company`), which will
   not match a LinkedIn page. Resolve through `vendors.ie` or the CRO before
   searching, or you will conclude a live company does not exist.
4. **Write to them as a peer, not a petitioner.** Correct line: "I have Stamp 4
   and can start without a permit." Wrong line: "I need sponsorship." The second
   gets you filtered out for a requirement you do not have.

## Stamp 4 caveat that governs all of the above

Stamp 4 already permits work without an employment permit, and its renewal is
not tied to an employer. For the next role, sponsorship is irrelevant — so no
part of the search should be narrowed to sponsors-only, and the site lists above
should be used as evidence of *hiring behaviour*, not as an eligibility filter.

It stays worth keeping for two reasons. First, these employers have an
established route for non-EEA hires, so an IRP stamp is routine paperwork there
rather than a first. Second, if the permission ever lapses or a permit route is
needed later (a Critical Skills permit is employer-driven, not CV-driven), this
is the population that already knows how to run one.

## Provenance

Figures quoted while researching this (17,341 employers and 116,898 permits for
2023–2026; 8,411 employers and 33,362 permits for January–October 2026) come from
the front-ends above, each reading the same DETE files. They are not independent
sources and they disagree slightly on date windows — always re-derive a number
from the xlsx before putting it in a CV, an application or an outreach message.
