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

## Where the IT jobs are — and are not

**JobsMatch has no job listings.** It is permit statistics: employers, sectors,
occupations. Anything phrased as "jobs on JobsMatch" is a category view, not a
vacancy. The IT cut is the sector filter:

<https://jobsmatch.ie/sponsorship/employers?sector=Information%20%26%20Communication> —
**1,106 employers, 14,982 permits, 2023 to 2026**, second only to Health & Social
Work (28,862) and 13% of all permits.

Two things to know about that list before using it:

- **The biggest filers are consultancies and agencies.** Accenture (697), TCS
  (515), Cognizant (428) appear because they employ the permit holder directly;
  CPL, Reperio Human Capital and Fruition Group appear because a recruiter files
  for a client. In the second case the employer is unknown until interview, so
  treat those rows as recruiter contacts, not company targets.
- **The register's Tier-A companies dominate the permit-heavy tail.** Google
  (1,196 permits) and Amazon (769) are multi-year repeat issuers with a dedicated
  immigration function, which is the property being bought here. None of it is a
  substitute for reading `targets/README.md` to see who has live requisitions.

**Live ads are on VisaJobs:** <https://www.visajobs.ie/jobs>, 6,562 roles on
29 November 2026. Search is `?q=`, which is the only useful filter for our
purposes: `?q=python` returned 14 roles, `?q=machine+learning` 25. That scarcity
is the honest picture — a vacancy with explicit sponsorship evidence is a thin
slice of the Irish market, and it is why the unposted-hiring pipeline exists at
all.

## Overlap with this register

`scripts/permit_overlap.py` joins the two datasets and writes
`targets/permit-overlap.csv` (columns: register company, DETE entity, months
active, permits, entity check, cv, confidence). Regenerate monthly with
`make permits`.

On the 2026 file (January–October): **80 of the 139 register companies appear in
the permit data, 33 of them with permits in six or more of the ten months.** The
most persistent: Google 270, Amazon 129, Analog Devices 95, AWS 93, Microsoft 82,
Mastercard 82, Intel 79, Stripe 63, Apple 44, Meta 44, MongoDB 43, ServiceNow 28,
Bloomberg 27, Intercom 13, Datadog 4.

Two things to hold in mind when reading that table. **A low count is not a weak
employer** — Datadog's 4 permits in 2026 says the Dublin office hires mostly
locally, not that it will not hire you, and the same reading applies to every
single-digit row. And **the join is not a truth machine**: it matches on
normalised names, so `BlackRock` collapses into `Blackrock Clinic Unlimited
Company` (a Dublin hospital), `Citi` into `Citi Bus Limited` (a bus operator),
`Carrier` into `Carrier Intercompany Lending DAC` (a treasury entity, not the
Cork plant) and `Qualcomm` into `Qualcom Systems Limited` (different company,
one `m`). Those four are recorded as `exclude` and a fifth, `Cisco`, as `verify`
in `targets/permit-aliases.csv`.

Worth knowing what the exclusions imply: the real BlackRock may simply have no
permits in the year, which is the ordinary case for a fund manager hiring
locally. An exclusion says "this row was the wrong company", not "no permits".

The classification pass behind that file is the one place a model was used: 84
rows read once, verdicts written down as data. Doing it inside `make permits`
would be more precise on unseen names but would put a key, a model version and a
non-deterministic step in the middle of a monthly reproducible join. The alias
file gets the accuracy once, at authoring time, and costs nothing at runtime. Add
a row there when a new collision shows up; the script prints the current
exclusions on every run.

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

1. **Pick the end of the list that matches the tactic.** Permits spread across
   six or more months means a real international pipeline and an HR function that
   has done the paperwork repeatedly — the right filter for applying through a
   careers page. The opposite end, employers with one or two permits, is the right
   filter for cold-emailing a founder (see below), because they have still proven
   they will hire a non-EEA national and they are small enough to answer.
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

Stamp 4 already permits work without an employment permit, and renewing it does
not require an employer to hold or file a permit on your behalf. For the next
role, sponsorship is irrelevant — so no part of the search should be narrowed to
sponsors-only, and the site lists above should be used as evidence of *hiring
behaviour*, not as an eligibility filter.

It stays worth keeping for two reasons. First, these employers have an
established route for non-EEA hires, so an IRP stamp is routine paperwork there
rather than a first. Second, if the permission ever lapses or a permit route is
needed later (a Critical Skills permit is employer-driven, not CV-driven), this
is the population that already knows how to run one.

One thing to confirm separately, because it is not in the data: a Stamp 4's
renewal conditions follow the basis it was granted on. Former Critical Skills
holders and partner-or-spouse permissions are renewed on different tests, so read
the current Immigration Service Delivery page for the basis actually on the card
rather than assuming the general case.

## If the Stamp 4 comes from temporary protection

A Ukrainian Stamp 4 held under the Temporary Protection Directive is a different
animal from a CSEP-derived one, and its dates are the ones that matter. Checked
29 November 2026:

- **Temporary Protection runs to 4 March 2028**, not 2027. Council Implementing
  Decision (EU) 2026/1912 extended it a third time, and permits were extended
  automatically. A card expiring in March 2027 is therefore an **IRP renewal**,
  not the end of the permission. Renew before expiry (the system asks for up to 12
  weeks' notice) so employers and airlines can still read the card.
- **The Temporary Protection Transition Scheme (TPTS) closes 30 March 2027.**
  This is the real deadline, and it is a once-off: applications open 30 September
  2026 to 30 March 2027 and none are accepted after. It grants a Stamp 4 for two
  years, renewable in two-year blocks, on the ordinary stamp conditions.

TPTS gates, all of which are hard:

| Condition | Reading |
|---|---|
| Resident as a beneficiary of temporary protection for one year on or before 30 September 2026 | Met by anyone here since 2022 |
| Employed or self-employed for six months immediately before 30 September 2026 | Means working on or before **30 March 2026** |
| Average gross earnings of at least €29,432 a year, employment or self-employment only | No social welfare, no spouse's income, no combining |
| Not in State-supported accommodation at the time of application | Excludes UCTAT, rapid build, ARP-supported hosting |
| Still employed at the date of application **and** at the date of decision | A gap between applying and deciding can sink it |

Two consequences that are easy to miss, the first of which is genuinely unsettled.

**Whether Temporary Protection time counts towards naturalisation is contested right
now, and it is moving against holders.** A first draft of this section claimed that
TP time is not reckonable and the clock is at zero. That is what the Department
asserts in parliamentary answers ("existing policy is that time spent on temporary
permissions is not reckonable"), but the General Scheme of the Irish Nationality
and Citizenship (Amendment) Bill 2026 says its own purpose is to "move time spent
in the State on the basis of Temporary Protection ... **from being** reckonable
residence", and IHREC has objected to the "proposed exclusion of residence under
Temporary Protection from reckonable residence" as a change. So either the
exclusion is already the practice and the Bill only codifies it, or it is a
substantive removal. Both readings are live, and the practical answer is to take
advice on your own file rather than rely on either summary.

What is not in doubt is that the same Bill, if enacted, makes naturalisation
harder overall: eight years of reckonable residence instead of five (two
continuous), a language test, a civics test and a self-sufficiency condition. As
of 29 November 2026 it is at pre-legislative scrutiny (meetings on 19 and 24
November), not enacted, with no commencement date published — so the current five
year rule still applies. The savings clause protects the reckonable-residence
calculation for applications lodged before commencement, which makes the timing of
an application, if you might already qualify, worth a professional opinion now
rather than next year.

**Employment continuity has immigration value, not just CV value.** Until the
TPTS decision lands, an ordinary job that pays the threshold beats a gap spent
waiting for the right role. That cuts against the "hold out for ML" instinct in
`targets/README.md`, and the two should be traded off deliberately rather than by
default.

If the gates are not met, Temporary Protection still runs to March 2028 and the
permit route becomes the thing to arrange *before* it ends — which is the one
scenario where a Critical Skills permit is not a downgrade. Note that switching to
any employment permit forfeits temporary protection (the statuses cannot be held
together), so TPTS beats a permit whenever it is available. Whether a beneficiary
of temporary protection can apply for a permit from inside the State is a question
for Immigration Service Delivery or an adviser, not something this data answers.

## The cold-email path, and why CSEP is not available from here

The story that circulates — "he emailed a few startups from that list and they got
him a CSEP" — is real but it starts from a different stamp. A non-EEA graduate
goes Stamp 1G (post-study) → Critical Skills permit → Stamp 1 → Stamp 4 after 21
months. The permit was his entry ticket, because he had no work permission.

A Critical Skills permit can be applied for from inside Ireland only by holders of
**Stamp 1, 1G, 2, 2A or 3** (Citizens Information, checked 29 November 2026).
Stamp 4 is absent from that list by design: it already permits any work. Applying
from Stamp 4 would mean swapping unrestricted work permission for an
employer-tied Stamp 1, a €1,000 fee and a nine-month lock-in with the first
employer. It is a step backwards, not a step up.

What does transfer is the mechanic underneath the story:

- **The founder is the decision-maker.** No HR policy, no ATS, no "we don't
  sponsor" default. That is the entire advantage of the small end of the file.
- **Not every startup can actually sponsor.** The 50:50 rule blocks permits to
  firms where fewer than half the staff are EEA nationals, and the waiver is
  limited to companies within two years of registering as an employer with Revenue
  *and* that are Enterprise Ireland or IDA client companies. A random unfunded
  startup cannot waive it; an EI/IDA-backed one can, and still has to satisfy the
  salary floor (€40,904 on the Critical Skills list, €68,911 off it) and a
  two-year offer.
- **The pitch is stronger from Stamp 4.** No permit fee, no labour market test, no
  two-year commitment, no EEA-ratio exposure, no nine-month lock-in. Put that in
  the first line, before anything about the CV.

Useful when choosing who to email: the file's tail is where the reachable
employers are, but it is also mostly care homes, contractors and agencies. Filter
for product companies with a technical founder, and expect a low reply rate — the
tactic works because it is cheap per email, not because it is reliable.

## Provenance

Figures quoted while researching this (17,341 employers and 116,898 permits for
2023–2026; 8,411 employers and 33,362 permits for January–October 2026) come from
the front-ends above, each reading the same DETE files. They are not independent
sources and they disagree slightly on date windows — always re-derive a number
from the xlsx before putting it in a CV, an application or an outreach message.
