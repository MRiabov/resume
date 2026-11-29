# Hiring that never gets advertised

Companion to `targets/README.md`, and deliberately **not** a second copy of it.
That register answers *which companies do I already know about*. This file
answers *how do I find the ones I don't*, and then what to do about them.

Data: `targets/unposted-signals.csv`.
Scoring: `make pipeline`.
Screening: `make screen FILE=names.txt`.
Outreach copy: `targets/outreach-notes.md`.

## The scope is deliberately wider than the register

The register is US-headquartered companies with an Irish site, because that was
the question it was built to answer. For a job search the filter that matters is
**"has an Irish engineering site"** — headquarters is irrelevant to whether you
can be hired there.

That difference is not academic. In the first discovery pass below, the two
strongest leads fail the register's US filter outright:

- **Tines** — Dublin-and-Boston co-headquarters, 100 new Dublin roles, more than
  half entry-level.
- **Origina** — Irish-HQ, 350 roles across engineering, security, data and AI.

Neither can ever appear in `us-companies-ireland.csv`. If the pipeline inherited
the register's scope, the best leads would be structurally invisible.

**What the file is not.** It is not a list of companies to apply to. It is a
short list of companies where you can point at a *specific reason* to write this
month. A row without evidence does not belong here.

## Why a role can exist with no advert

| Situation | What you can see | What you cannot |
|---|---|---|
| Backfill after a departure | A team posting three unrelated roles, or a manager reposting the same req | The seat being filled by referral before it is posted |
| Internal mobility | Nothing | The req that never became external |
| Agency-only search | A recruiter's vague LinkedIn post | The company name, sometimes |
| Approved headcount, not yet posted | A new office, a funding round, a press release with a number in it | The req, for 2-10 weeks |
| Referral-first culture | Employees posting "we're growing" with no link | Anything on the careers page |
| Pre-launch | Founder activity, a registered entity, a recruiter's ad | The employer |

The fourth row is what the IDA press releases in this file are: a company
publishes a headcount commitment ("double the Irish workforce over 18 months",
"350 new jobs") months before it can staff the roles.

## Where new names come from

Ranked by how many names you get per hour, and by how few of them you already
have.

**1. IDA Ireland press releases** — `idaireland.com/latest-news/press-release`,
filtered to the current year. Every release is a company stating a headcount
commitment in Ireland. This is the single highest-yield source, and it is a
weekly read: Whatnot, Ericsson, OpenAI, Bloomberg, Mastercard and Klaviyo all
appeared there in the four weeks before this file was written.

**2. Silicon Republic jobs news** — `siliconrepublic.com/jobs-news/`. Covers the
Irish-HQ companies that IDA never mentions, and it states seniority. The Tines
lead in this file came from there and is the only lead with an explicit
entry-level commitment.

**3. LinkedIn, inverted.** The register was built top-down from company lists.
Do it bottom-up instead: search People for `Ireland` plus the skills on the CV —
`ClickHouse`, `FastAPI`, `LLM evaluation`, `Hatchet`, `Polars` — then group the
results by employer. Any employer with four or more engineers holding those
skills and no register entry is a new target. This is the only method here that
finds a team by what it does rather than by who announced it.

**4. LinkedIn headcount delta, on the Irish entity.** Company page → People →
function, sorted by "started recently". Six engineers joining in as many weeks
with no advert is a stronger signal than any press release, and it is the only
one that reflects a decision made *this month*.

**5. Agency desks.** Unposted roles concentrate at contingency agencies, because
that is where a hiring manager goes when they want to move before posting.
The Irish tech desks worth a relationship: Archer, Reperio Human Capital, CPL,
ITSearch. They are not on the register and never will be — it lists employers.
One good desk in your niche beats a hundred applications, but you have to be
specific about what you want or you become a CV in a database.

**6. CRO filings, for the patient.** Irish subsidiaries disclose the average
number of employees in their accounts. Two consecutive annual returns show
whether the Dublin or Cork entity grew and by how much, usually before anything
is announced. Incorporation dates are the other half: a foreign software company
that registered an Irish entity six months ago is pre-hiring. Both need manual
lookups — there is no free feed — so treat this as a monthly hour, not a habit.

**7. Sponsors and sponsorships.** Meetup sponsorships (Python Ireland, the Dublin
AI meetups), conference stands, and GitHub orgs with Ireland-based committers.

## Screen before you add

Discovery produces names faster than anyone can check them by hand, and entity
names never match: the register stores `DocuSign`, a release says
`DocuSign, Inc.`, and a subsidiary calls itself `Stripe Technology Europe
Limited`. `make screen` normalises both sides and tells you what is genuinely new.

```sh
pbpaste | python3 scripts/screen_candidates.py -      # paste a list
python3 scripts/screen_candidates.py names.txt
```

It prints two lists: new names, and names already on the register with the
match it made. It does not write to the pipeline — a name with no signal is a
candidate, not a lead, and auto-adding rows is exactly how a sheet refills with
companies that were already known.

First run, on the top employers from the Irish job boards plus the leads found
today: **21 screened, 14 already on the register** (including `DocuSign, Inc.` →
`DocuSign` and `Stripe Technology Europe Limited` → `Stripe`), **7 new**. Two of
those seven were agencies, which is why the method above is separate from
`signal_type`.

## Signal taxonomy and weights

Weight is how strongly the signal implies *approved* headcount, not how exciting
the company is.

| `signal_type` | Weight | What it means | Where to look |
|---|---|---|---|
| `funding` | 3 | Money landed and is earmarked for hiring | Crunchbase, Dealroom, Silicon Republic, the company's own announcement |
| `contract_win` | 3 | A signed obligation that needs staff | Press releases, eTenders awards, enterprise customer announcements |
| `headcount` | 3 | Engineers visibly joined with no matching advert | LinkedIn People, sorted by "started recently" |
| `new_site` | 3 | A new office, centre or R&D hub, especially with a number attached | IDA Ireland, Silicon Republic, the company's newsroom |
| `new_product` | 2 | A launch implies a team behind it | Changelog, Product Hunt, release notes, investor updates |
| `sponsor_filing` | 2 | Immigration paperwork filed to hire a specific person | US: LCA disclosure data. UK: register of licensed sponsors. Ireland: DETE's monthly *Employment permits issued to companies* file — see `targets/employment-permit-data.md` |
| `shipping` | 2 | Delivery velocity rose without a hiring announcement | Engineering blog cadence, GitHub org activity, changelog frequency |
| `hub_only` | 1 | A documented engineering presence and nothing more | The register's Tier B |
| `none` | 0 | Nothing found | — |

## The rubric

```
score = 3 × signal_weight + 2 × access + 2 × fit        (max 17)
```

| Axis | 0 | 1 | 2 |
|---|---|---|---|
| signal | `none` | `hub_only` | weight-2 signals — and 3 for `funding`, `contract_win`, `headcount`, `new_site` |
| `access` | Only a recruiter inbox, or no route found | A named hiring manager reachable cold | A referral, or a named engineer who will forward it |
| `fit` | Wrong function (chip verification, kernel C) **or** senior-only board | Right function, level uncertain or above | Right function and a plausible entry rung (grad programme, SWE I/II, small team that takes juniors) |

`fit = 0` is a **veto**, not a low weight: the row parks regardless of score. An
office-opening signal at a company whose only Irish work is kernel C scores 9 and
still parks, because a good signal does not fix a wrong job.

| Band | Score | What it means |
|---|---|---|
| `act` | 13+ | Strong signal, good fit. Find a contact this week. |
| `build` | 9-12 | Worth a contact; the level may not exist yet. |
| `watch` | 5-8 | Real team, weak signal. Check monthly; do not write yet. |
| `park` | ≤4 or `fit = 0` | Not a target. Kept so it is not re-researched. |

The nine rows in the file today, scored by `make pipeline`: **Ekco 13** (25 graduate
placements in AI, automation and data, assessment day in December 2026),
**Dubsof 13** (EUR 5.5m, beta to GA, doubling a small Dublin team), **Tines 13**
(entry-level commitment at a Dublin engineering company), then **Aave Labs / Push
11**, **Auxilion 11**, **Whatnot 11**, **Ericsson 11**, **Comtrade 360 11** and
**Origina 11**. Whatnot and Ericsson are `fit = 1` on purpose — doubling a
130-person site is a genuine approved-headcount signal, but nothing in the release
says it will hire juniors, and a young site usually hires seniors first.

## Working the sheet

**Pass 1 — one new name a day.** Run one discovery source, screen the output,
add only the rows where you can point at a signal. Ten minutes.

**Pass 2 — contact the top three.** A named human who owns the work, not a
recruiter. Fill `contact_name`, `contact_role`, `contact_url`, `access`, and set
`stage` to `contact_selected`.

**Pass 3 — send.** Use `targets/outreach-notes.md`. Set `stage` to `contacted`
and `last_touch` to the send date; the script dates the single follow-up at +7
days.

**Cadence.** One 45-minute session a week. The script prints the action list,
including `identified` rows scoring `act`/`build`.

**Kill rule.** A row whose `signal_date` is more than 45 days old is flagged
stale. Recheck it or park it — a six-month-old funding round is history, not a
signal.

**Measure one thing.** Reply rate by `signal_type`. Under 10% after 20 sends
means the message is wrong, not the list — rewrite the opening, do not add 20
more rows.

## Guardrails

- **The sheet only holds rows with evidence.** If you cannot name the signal and
  its date, it is not a row yet. That is the discipline that stops this file
  collapsing back into a copy of the register.
- **Public professional information only.** Name, title, work profile URL. No
  personal emails, no phone numbers, nothing from a data broker. A business
  contact for a work purpose is a legitimate interest under GDPR; a personal
  mobile number in a git repository is not.
- **One message per person, one follow-up.** No sequences, no automation.
- **Check the jurisdiction on every headline.** NTT Data's 200 "highly skilled"
  AI roles announced on 26 November 2026 are in **Derry**, created by a £23.1m
  investment in Northern Ireland — a UK right-to-work question, not an Irish one.
  A Stamp 4 does nothing for them, and the same trap sits in any "island of
  Ireland" or "north-west" framing. Filter by county before screening.
- **Do not quote the "80% of jobs are never advertised" figure.** It traces back
  to informal surveys and is repeated more confidently than the evidence
  supports. The direction is right; the number invites a correction.
- **Signals are dated, and one source is marked unverified.** Origina's 350 jobs
  came from a search result rather than a fetched page, so `signal_date` is blank
  and the row says so. Confirm before spending an evening on it.
