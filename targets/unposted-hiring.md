# Hiring that never gets advertised

Companion to `targets/README.md`. That register answers *which US companies
have an Irish engineering site*. This file answers *who is about to add
headcount, and how to reach them before a requisition exists*.

Data: `targets/unposted-signals.csv` (one row per company, scored).
Scorer: `python3 scripts/score_unposted_targets.py` (or `make pipeline`).
Outreach copy: `targets/outreach-notes.md`.

**Why this is separate from the register.** A posted req is the *end* of a
company's hiring process, not the start. By the time it appears the team has
already argued for the headcount, the budget is signed, and often a shortlist
exists. Everything before that point is invisible on a careers page, and a cold
message at the right moment is competing with nobody.

**The two failure modes this file exists to prevent.**

1. Waiting for the advert. It is the last artefact to appear and the first to
   close.
2. Writing "are you hiring?" That invites a no, and it is unanswerable by a
   manager who has headcount but no req.

## Why a role can exist with no advert

| Situation | What you can see | What you cannot |
|---|---|---|
| Backfill after a departure | A team suddenly posting three unrelated roles, or a manager reposting the same req | The role being filled by referral before it is posted |
| Internal mobility | Nothing | The req that never became external |
| Agency-only search | A recruiter's vague LinkedIn post | The company name, sometimes |
| Approved headcount, not yet posted | A new office, a new product line, a funding round | The req, for 2-10 weeks |
| Referral-first culture | Employees posting "we're growing" with no link | Anything on the careers page |
| Stealth-mode or pre-launch | Founder activity, a domain, a job ad from a recruiter | The employer |

The first five are the majority of senior and specialist hiring. The sixth is
where a first job at 1-2 YoE is realistic only at small, founder-led companies.

## Signal taxonomy and weights

Weight is how strongly the signal implies *approved* headcount, not how exciting
the company is.

| `signal_type` | Weight | What it means | Where to look |
|---|---|---|---|
| `funding` | 3 | Money landed and is earmarked for hiring | Crunchbase, Dealroom, Silicon Republic, Irish Times business, the company's own announcement |
| `contract_win` | 3 | A signed obligation to deliver that needs staff | Press releases, tender awards (eTenders), enterprise customer announcements |
| `headcount` | 3 | Engineers visibly joined recently with no matching advert | LinkedIn company page → People → filter function, sort by "started recently" |
| `new_site` | 3 | A new office, centre or R&D hub opening | IDA Ireland announcements, Silicon Republic, local press, the company's newsroom |
| `new_product` | 2 | A launch implies a team behind it | Changelog, Product Hunt, release notes, investor updates |
| `sponsor_filing` | 2 | Immigration paperwork filed to hire a specific person | US: LCA disclosure data (`h1bdata.info`, USCIS exports). UK: register of licensed sponsors. **Ireland publishes no company-level equivalent** — an Irish role cannot be spotted this way |
| `shipping` | 2 | Delivery velocity rose without a hiring announcement | Engineering blog cadence, GitHub org activity, changelog frequency |
| `hub_only` | 1 | A documented engineering presence and nothing more | The register itself, Tier B |
| `none` | 0 | Nothing found | — |

`hub_only` is what the 30 seeded rows carry, and it is deliberately weak: it is
not evidence of hiring, it is evidence that a team exists to write to. Every
seeded row is `access = 0` for the same reason — no contact has been picked yet,
so the first pass over the sheet is research, not outreach.

**Underused Irish signals**, in rough order of value:

- **CRO annual return.** The Irish entity's accounts disclose the average number
  of employees. Two consecutive years of filings show whether the Dublin or
  Cork entity grew, and by how much, long before any advert. Costs a few euro
  per document from the CRO; `solo.com` and `cro.ie` both serve them.
- **IDA Ireland and Enterprise Ireland announcements.** Site openings are
  announced with headcount targets ("200 jobs over five years"). That is a
  written commitment to hire, published months before the roles.
- **LinkedIn headcount delta on the Irish entity, not the global brand.** A
  company can shrink globally and grow in Dublin. Filter People by location and
  function, then read the join dates.
- **Meetup and conference sponsorship.** Sponsoring Python Ireland or a Dublin
  AI meetup is a recruiting move with a marketing budget attached.

## The rubric

```
score = 3 × signal_weight + 2 × access + 2 × fit        (max 17)
```

| Axis | 0 | 1 | 2 |
|---|---|---|---|
| `signal_type` | `none` | `hub_only` | `new_product`, `sponsor_filing`, `shipping` (weight 2) — and 3 for `funding`, `contract_win`, `headcount`, `new_site` |
| `access` | Only a recruiter inbox, or no route found | A named hiring manager you can reach cold | A referral, or a named engineer who will forward it |
| `fit` | Wrong function (chip verification, kernel C) **or** senior-only board | Right function, level uncertain or above | Right function and a plausible entry rung (grad programme, SWE I/II, small team that takes juniors) |

`fit = 0` is a **veto**, not a low weight: the row is parked regardless of
score. That is why ThreatLocker sits at 9 and parked — a new Dublin HQ is a
real signal and kernel development in C is still the wrong job.

| Band | Score | What it means |
|---|---|---|
| `act` | 13+ | Strong signal, good fit. Find a contact this week. |
| `build` | 9-12 | Worth a contact; the level may not exist yet. |
| `watch` | 5-8 | Real team, weak signal. Check monthly; do not write yet. |
| `park` | ≤4 or `fit = 0` | Not a target. Kept so it is not re-researched. |

Worked examples from the seeded sheet: Autodesk at 13 (`new_site`, fit 2) is
the one row worth a message today; Rent the Runway at 5 (`hub_only`, fit 1) is
a 60-person Galway engineering team that is worth watching but not yet writing
to.

## Working the sheet

Three passes, in this order, each about 45 minutes.

**Pass 1 — evidence (30 rows).** For each `watch` row, look for one of the
weight-2 or weight-3 signals. If none exists, leave it. Do not upgrade a row
because the company is impressive; the score is about the signal.

**Pass 2 — contact (top 10 by score).** A named human who owns the work, not a
recruiter: engineering manager, tech lead, or the founder at a small company.
Fill `contact_name`, `contact_role`, `contact_url`, `access`, and set `stage` to
`contact_selected`.

**Pass 3 — send (top 5).** Use `targets/outreach-notes.md`. Set `stage` to
`contacted` and `last_touch` to the send date. The script then dates the single
follow-up at +7 days.

**Cadence.** One 45-minute session a week. The script prints the action list,
including rows that are due and `identified` rows scoring `act`/`build`. One
follow-up per contact, then stop: a second chase after silence costs you the
referral you might want in six months.

**Kill rule.** A row with `signal_date` older than 45 days is flagged stale.
Re-check it or park it; a six-month-old funding round is not a signal any more.

**Measure one thing.** Reply rate by `signal_type`. Under 10% after 20 sends
means the message is wrong, not the company list — rewrite the opening, do not
add 20 more rows.

## Guardrails

- **Public professional information only.** Name, title, work profile URL. No
  personal email addresses, no phone numbers, nothing scraped from a data
  broker, nothing in this repo that the person would object to seeing. A
  business contact for a work purpose is a legitimate interest under GDPR; a
  personal mobile number in a git repository is not.
- **One message per person.** No sequences, no automation, no "just following
  up" three times.
- **Never invent the reason for writing.** If the only signal is `hub_only`, say
  what you actually noticed ("your Dublin team builds X") rather than implying a
  hiring event you cannot evidence. People can tell, and the register's
  confidence levels exist precisely to stop this drift.
- **Do not quote the "80% of jobs are never advertised" figure.** It traces back
  to informal surveys and is repeated far more confidently than the evidence
  supports. The direction is right — plenty of hiring happens off-board — but a
  number in a message to a hiring manager just invites a correction.
