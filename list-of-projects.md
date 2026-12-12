# Project and contribution inventory

This file is the shared memory for agents working on Maksym's CV and
applications. It replaces ad-hoc GitHub lookups: read the summary below before
searching the company repositories, and open the generated PR index when you
need a specific contribution.

## How to use this file

- **Tailoring a CV or application?** Read the curated summaries first. They
  group hundreds of PRs into the handful of workstreams that are worth putting
  on a CV.
- **Need proof for a claim?** Find the workstream, then search the PR index for
  the repository and date range. PR titles are descriptive because they were
  written as change logs, not marketing copy.
- **Do not invent impact.** PR titles show what was built; the metric bullets
  in the CV (`~$90K` sales at high advertising efficiency from missing targets,
  `3x` faster audits) come from the resume
  history or from Maksym and must keep their stated confidence. The
  missing-target number is a colleague-reported ballpark, not a measured
  attribution.
- **Dates are PR timestamps, not employment dates.** RunAudit PR activity
  overlaps the Nyle AI period; the resume uses contract dates, which can differ
  from when code was pushed.
- **Writing an application answer?** Reuse
  [Application answers](#application-answers) rather than rewriting a story
  from memory; it carries the design, the PR evidence and the claims not to
  make. Add a new entry whenever an answer turns out well.

## Where to look first

The two companies answer different questions. **Nyle AI** is the evidence for
data/ML engineering at scale: production analytics, model evaluation, and
LLM systems on a ClickHouse/PostgreSQL platform. **RunAudit** is the evidence
for regulated, evidence-heavy data work: document ingestion, traceability,
audit workpapers, and a curated evaluation corpus.

**Client work** ([below](#client-work-paid-outside-the-pr-index)) answers a
third: can he scope, price and deliver for a paying client on his own? The
clinical-trial licensing POC is the only paid engagement outside employment, and
it is the strongest single piece of evidence in this file for freelance or
contract positioning. It also sits in the same niche as RunAudit — both are
document-heavy, regulated review work where a wrong answer is expensive.

### Nyle AI — `math.nyle.ai` (489 PRs) and `Nyle_Frontend` (12)

A Python analytics and ML platform for Amazon sellers, worked on from May to
October 2026. The PR titles are unusually descriptive, so the index is a
usable change log.

**Product Launch — agentic research and viability.** The largest single
workstream: an agentic pipeline that researches product opportunities,
estimates demand and unit economics, evaluates compliance and technical
feasibility, and produces customer-facing reports. Includes realtime
scraping, competitor/review enrichment, capital-aware viability, purchase
intent expansion, and agent-to-agent handoffs. Representative PRs: #268,
#390, #415, #421, #448, #501, #519, #551, #622, #695, #721, #808, #813, #837.

The v1 weekly research shipped (#388, #390, #421, #422, #424). The final redo
was built off-PR and its documentation was then merged on its own
(#1810, 2026-11-27: the PRD/PLAN/ADR design of record, pipeline specs,
production-transfer plans, and the manual workbook with its run evidence).
The production-transfer half is PR #1812: a draft, 100 commits, open since
2026-11-27, which replaces the old `product_launch_opportunities` engine, the
scraper client and the buffer. Read `docs/plans/product-launch/**` on the
default branch for the design, and
`docs/current/product-launch-opportunities.md` in
`/home/maksym/Work/job/worktrees/math.nyle.ai/redo-product-launch/math.nyle.ai`
for the earlier tree. The redo is substantially larger than the shipped v1:

- two-stage workflow: cheap weekly discovery across all sellers, then bounded
  deep research only for shortlisted opportunities;
- deep research runs a market agent, deterministic demand expansion, competitor
  and review analysis, unit economics, compliance and technical feasibility,
  then writes a business-plan-style report recommending what to launch and how
  to differentiate;
- per-opportunity reports plus portfolio-level executive summaries, used by
  internal teams to recommend products to launch;
- cost target around $10 per customer run;
- built on Hatchet workflows and ClickHouse, with typed report JSON, a
  deterministic fallback, scraper-verified evidence, audit metadata and PDF
  rendering.

**How it shipped:** the company was capital-constrained, so the redo never ran
as a merged production pipeline in the engagement window. The documentation and
manual workbook are merged (#1810) and the production transfer is a ready draft
(#1812), while Maksym delivered the reports to customers on a paid-per-report
basis. That is a commercial outcome plus an open handover branch, not an
abandoned project. Keep the capital context in this inventory; do not put the
company's financial situation on a CV. The defensible CV claim is that the
reports were delivered to customers for a per-report fee, with the design of
record merged into the repository.

**Insights engine.** Deterministic, precomputed "non-obvious facts" about an
account, channelled into structured dashboard responses, then rendered into
HTML/PDF reports. Covers channel scoping, actionable steps, schema versions
v2/v3, visual blocks, and resilience when a weekly generation is missed.
Representative PRs: #285, #303, #316, #318, #373, #389, #401, #494, #564,
#831, #971.

**Missing targets and opportunity scoring.** ML/LLM ranking of advertising
opportunities: risk ranking, relevance scoring, LLM review, ACOS guardrails,
impact estimation, capturable demand, stage caches, and snapshot serving.
This is the closest thing in the Nyle history to "build a model, validate it,
then ship a decision surface". **Outcome:** colleagues reported roughly
**$90K in sales at high advertising efficiency** from the missing-target
recommendations, over the last five months of the Nyle engagement. Internally,
that implies about $22.5K of ad spend. Do not put the advertising-efficiency
metric on a CV: readers outside ad tech cannot tell whether it is good. The
five-month period is Maksym's figure, not a PR-derived window; treat
the numbers as colleague-reported ballparks, not a measured attribution. Representative PRs: #175, #283, #404, #420, #507, #577,
#578, #615, #626, #660, #692, #754.

**Market Intelligence and forecasting.** Search Query Performance ingestion,
search-term and product-target relevance scoring, category benchmarks,
forecast orchestration, fan-out through Hatchet child workflows, and Google
Keyword Planner ETL. Representative PRs: #207, #251, #343, #360, #381, #451,
#466, #497, #539, #701, #720.

**Ads optimisation and guardrails.** Placement policy models, organic-rank
attention, paid/organic cannibalisation curves, budget caps, branded-search
and low-stock guardrails, and centralised lost-sales formulas. Representative
PRs: #182, #188, #250, #279, #282, #292, #378, #592, #620, #673, #715.
The strongest single story in this workstream is the branded-search
incrementality finding; it is written up as an interview answer in
[Application answers](#application-answers) below.

**Data platform, ETL, and reliability.** ClickHouse extracts and integration
tests, replica sync, historical snapshots, category refresh, uv workspace
migration, and a storage module split. Representative PRs: #187, #192, #216,
#248, #314, #462, #514, #785, #786, #787, #921, #1073.

**LLM platform and agents.** A central OpenRouter provider boundary, bounded
delegated-agent loops, batched deep-research tool calls, tool-call argument
repair, cost observability, and assistant surfaces (Nyle Team, rich response
blocks, agent plans). Representative PRs: #339, #376, #377, #573, #644, #765,
#807, #823, #828, #832, #909, #972, #975, #801, #907, #973.

**Frontend and task manager.** Twelve PRs in `Nyle_Frontend`, mostly task
manager integration proposals (promotion/deal tasks, seller feedback,
sponsored display, listing media, Subscribe & Save, B2B pricing). Ten were
closed rather than merged, so treat them as prototypes and API foundations,
not shipped features.

### RunAudit — monorepo (225 PRs) plus the split-service stack (~168 PRs)

There are two distinct eras, and they support different CV claims.

**Current monorepo, September–December 2026 (`RunAudit/runaudit`).** An
audit workbench for security firms: audit navigation, fieldwork hubs, control
tests, observations, workpapers, reviewer workflows, evidence requests,
notification centre, and administration. Strong evidence for regulated data
handling:

- evidence ingestion, classification, and per-document testing stages (#112,
  #136, #159, #165, #261, #284), including interview transcripts as evidence
  for both testing stages (#327);
- workpapers and sign-off (#102, #105, #161, #237), and AI observations read
  in the workpaper's own field order (#331);
- control-test runtime and failure surfacing (#276, #280, #281, #283), where
  each control now completes as one unit so a single failed unit never blocks
  the run (#303, #304, #305), and provider failures are contained and retried
  instead of dropped (#301, #302);
- cloud review as a second evidence path: criterion-level cloud predicates, a
  cloud reading model, and a terminal agent v1 running alongside the
  deterministic predicate engine (#325, #326, #329, #330, #331);
- typed persistence replacing payload JSONB (#284), timestamptz (#72), and a
  persistence-shape ratchet that blocks new freeform-dict debt (#74, #94);
- EU-hosted LLM gateway (#271), provider credential checks (#194), and
  read-only portal tokens for evidence requests and cloud review (#333);
- Hatchet orchestration (#127) and an evaluation corpus generator (#128, #133);
- reporting: a director-facing narrative contract over typed report facts
  (#314; the contract itself is #320, open) and the report provider named on
  the worker (#309);
- notification centre with a dispatcher, preferences, push and email (#282),
  where a run announcement does not wait for the report deck (#307);
- CI/CD, staging, accessibility, and infrastructure hardening (#70, #103,
  #139, #149, #223), on a regular develop → main release cadence (#319, #338).

**Split-service stack, April–August 2026.** Backend, frontend, data-handler,
gap-analysis engine, preload, infrastructure, specs, and devtools. This era
built the document-review product:

- framework support: ISO 27001, NIST CSF, SOC 2, DORA, GDPR, PCI DSS
  (`runaudit-backend` #21, #40, #41, #44; `runaudit-preload` #21, #22, #24);
- document normalisation and evidence: markdown-first ingestion (#27),
  durable storage (#36), revisioned remediation (#35), PDF anchors and source
  viewer (#45), Excel evidence (#48), LLM-backed report generation (#47);
- model evaluation and observability: silver evaluation dataset and harness
  (`runaudit-backend` #42; `runaudit-devtools` #5, #8), Langfuse tracing
  (`gap-analysis-engine` #17), evaluation job submission (#31, #53);
- platform: Hatchet migration (#43), Clerk auth (#28), structlog (#37, #21),
  Railway runtime simplification (#24, #51, #29), CI and quality gates
  (Ruff, typecheck, Playwright parallelism);
- product/specs: PRD and architecture overhaul (`runaudit-specs` #11),
  workbench documentation (#24), and a spec per feature.

### Client work (paid, outside the PR index)

This work is not in any of the company tables below. It is the only paid
engagement outside employment, and it is the evidence for freelance or contract
claims: a client, a written requirements document, a fixed price, a deadline,
and a delivered, deployed product.

**Clinical-trial instrument licensing POC (November 2026).** Repository:
`~/Work/job/clinical-trial-instrument-license-lookup` (private,
`MRiabov/clinical-trial-instrument-license-lookup`). Live: SPA at
<https://licensing-profile.pages.dev>, API on Railway; both are in
`docs/general-architecture/deployment.md`. The deployed SPA is the product
frontend calling the live FastAPI service; `apps/demo` is a separate
mock-fixture build, and it is not deployed.

- **What it is.** A deep-research agent that assembles a licensing profile for a
  clinical-trial instrument (validated questionnaire: EQ-5D, SF-36, KCCQ, PANSS,
  ALSFRS-R …), per instrument version, from public web research plus a
  mixed-format internal knowledge base. Every value carries its source, its
  location inside that source, and a verbatim quote.
- **The design bet, and the reason to read the repo.** The model emits
  *observations with quotes*, and a deterministic pass composes the profile and
  sets every field's status. The application re-verifies each quote against the
  stored page or chunk and drops what it cannot locate, counting the drops. A
  generated summary would have been faster and would have quietly resolved the
  conflicts the tool exists to show. This is the argument to make to anyone
  buying an LLM system: it is auditable field by field, it shows conflicting
  sources side by side instead of picking a winner, and a missing value renders
  as `not found` rather than a guess.
- **Scope landed beyond the brief.** Instrument-version discovery as a
  background job, per-version research, clinical versus academic licensing
  reported separately with third-party providers (MAPI) flagged, BCP-47 language
  codes with the source wording retained, official versus acquired translations,
  application steps with form URLs and access posture, and an Excel tracker
  import that reports project usage per version. The client's own 9 acceptance
  criteria became 13 in `docs/features/licensing_profile/prd.md`, each with the
  deviation and its reason recorded.
- **Commercial terms.** €350 fixed for a proof of concept, agreed on 2 November
  2026 in `docs/reference/client-requirements/chat.md`. The client is a senior
  software developer who found Maksym through a group where Maksym was active;
  the engagement is related to the client's job but outside their work, funded
  from their own budget. Identifiers are redacted in the committed export; the
  unredacted copy is held outside the repository.
- **Delivery.** Requirements PDF on 2 November, first commit on 4 November,
  delivery on 6 November: four days brief to handover, 339 non-merge commits.
  Backend, SPA, standalone demo, CircleCI, deployed to Cloudflare Pages and
  Railway. The reference material, transcriptions and workbook are committed so
  the requirements survive a fresh clone.
- **Measured result.** An evaluation round over the client's nine-instrument
  test set, three independent scorers, recorded in
  `docs/features/licensing_profile/eval-knowledge-base.md`: **619 of 619
  evidence quotes verified** against the stored source text, the **licence
  holder correct on 13 of 13** against a hand-curated web baseline with **zero
  false positives**, and **$1.256** of total model and search spend for nine
  profiles, about half an hour of wall time with six in flight. The round also
  found its own defects, which is the part worth quoting: 30 of 98 corpus
  statements were never read, 17 of those because alias matching on chunk text
  missed spreadsheet rows, and the filename-retrieval fix is recorded as
  **not re-measured**.

**Claims that are supported.**

- Scoped from a client requirements document and delivered in four days at a
  fixed price.
- Evidence-first extraction: a source, a location and a verified verbatim quote
  on every populated field; conflicts surfaced, never resolved silently.
- A nine-instrument evaluation with per-field accuracy against a hand-curated
  baseline, 100% evidence-quote validity, and measured cost per profile.
- The honest-empty-state pattern: fields that found nothing render `not found`
  with what was searched, rather than a plausible invention.

**Claims to avoid.**

- **Any time saving.** No time saving was measured, and nothing in the record
  supports one. The customer asked for a POC explicitly "not looking for
  something ready-to-implement in a real world setting", so there was no
  production workflow to measure against. This retires the "half an hour a day"
  line used in outreach in November 2026.
- **Validated use.** Say that the service is deployed and live; do not say it is
  validated, or that the client runs their process on it. It has been live since
  6 November 2026 — SPA on Cloudflare Pages, FastAPI on Railway, managed
  Postgres, paid model and search providers behind it — with the API allowed to
  sleep while the CDN keeps the UI up
  (`docs/general-architecture/deployment.md`). What is missing is acceptance,
  not deployment: no signed-off accuracy target for the test set and no
  customer workflow to measure against, because the POC was bought on the terms
  above. The scoring surface inside the product is deliberately cut and shows
  an empty state.
- **"Mock fixtures."** `apps/demo` is a separate mock-fixture build and is not
  deployed. Never describe the live app that way — it calls the real API.
- **The client's identity, employer, or sector beyond "clinical-trial
  instrument licensing".** The transcript was redacted for a reason.
- **A team.** One person, start to finish; do not imply otherwise.

**Pricing lesson.**

€350 for a build delivered in four days, roughly €90 a day, for a backend, a
SPA, a demo, CI and a deployment. It was reasonable as a first paid piece,
because it bought a live demo, a written requirements-to-delivery trail and a
reference. It is not a rate. A second engagement of this shape should be quoted
an order of magnitude higher, and the scope-and-price conversation — not the
choice of customer segment — is the constraint on freelance income.

### Personal projects (outside the PR index)

These are not in the company PR tables, but they are the evidence behind two
CV project bullets. Keep the provenance attached.

**CAD-QA / LongCAD-QA — a benchmark for long-horizon geometric reasoning
(April–December 2026).** Public: `MRiabov/LongCAD-QA` (code, dataset) and
`MRiabov/LongCAD-QA-trajectories` (evaluation traces). Submitted as an MSc
research project at NCI, report dated 27 November 2026.

- Released a 7,768-task benchmark of CadQuery programs — 5,646 train, 968
  validation, 1,154 test, built from 1,701 programs and 1,288 families — where
  2,549 tasks need six or more reasoning steps and every answer is
  kernel-computed rather than stated in the program.
- Evaluated three frontier models with and without tools: 65.3–86.3% success
  when the model has to read the geometry, 91.0–92.5% with a CadQuery harness,
  at $0.21–$0.81 per 100 predictions.
- Published all 2,100 evaluation traces — reasoning, every tool call and its
  output, cost, final answer — so a failure can be inspected, not just counted.
- Caveat: an MSc report, not a peer-reviewed paper. Do not claim "published a
  benchmark" unqualified or SOTA, and do not quote 10,000 tasks (the P0 target;
  the release is 7,768).

- **High-resolution wire segmentation** — a reproduction of a published
  transformer segmentation method, with tiled inference at 3000x4000 px. Code
  and weights were released. The speed and memory figures belong to the paper,
  not to an independent result.

### Reported outcomes

Use these when a CV or application needs proof that a project worked. Keep the
confidence label with the number; do not upgrade a ballpark into a measurement.

| Project | Reported outcome | Confidence |
|---|---|---|
| Nyle — ads optimisation | Former CV claim: $400K+ in budget reallocations, $160K+ incremental profit | Retired from the CVs (projected/estimated); do not reintroduce without Maksym's confirmation |
| Nyle — missing targets | ~$90K in sales at high advertising efficiency (~$22.5K ad spend) over the last five months | Colleague-reported ballpark (Nov 2026); not a measured attribution |
| Nyle — product launch | Business-plan-style reports used by internal teams and delivered to customers on a paid-per-report basis | Design of record and manual workbook merged (#1810); production transfer is an open draft with 100 commits (#1812) |
| Nyle — insights | Business owners use weekly profit and waste findings to act | Qualitative; no metric |
| RunAudit — document review | Auditors complete ISO 27001 / NIST CSF workflows ~3x faster | Stated in the CV; confirm |
| RunAudit — evidence and workpapers | Auditors review source-anchored evidence and sign off workpapers | Product capability; no external metric |
| Client — clinical-trial licensing POC | Nine instruments: 619/619 evidence quotes verified against source, licence holder 13/13 against a hand-curated baseline, 0 false positives, $1.256 model and search spend | Measured by Maksym's own harness, November 2026; the baseline is hand-curated, not ground truth; 30 of 98 corpus statements were never read |
| Personal — LongCAD-QA | 7,768-task benchmark; three frontier models scored 65.3–86.3% without tools and 91.0–92.5% with a CadQuery harness; 2,100 evaluation traces published | Measured on the released dataset, November–December 2026, on one 100-task sample; MSc project report, not a peer-reviewed result |
| Personal — wire segmentation | Reproduced a published transformer segmentation method and released code and weights | Reproduction; the speed and memory figures belong to the paper, not an independent result |

CV-ready phrasing for the missing-targets result:

> Built Amazon advertising opportunity scoring that surfaced missing targets;
> the recommendations generated ~$90K in sales at high advertising efficiency
> in five months.

### Mapping CV claims to evidence

| Claim used in the CV | Where the evidence is |
|---|---|
| Curated evaluation dataset and harness | `runaudit-backend` #42, `runaudit-devtools` #5/#8, `runaudit` #128/#133/#163 |
| Released dataset and evaluation pipeline | `MRiabov/LongCAD-QA` (7,768 tasks) and `MRiabov/LongCAD-QA-trajectories` (2,100 traces); MSc project report, no peer-reviewed paper |
| Model evaluation, failure analysis, backtests | Nyle #420, #456, #507, #660; RunAudit `gap-analysis-engine` #17 |
| Missing-target recommendations produced real sales | Nyle #283, #420, #578, #626, #660, #692; `~$90K sales at high advertising efficiency` is colleague-reported (ballpark) |
| Reproducible big-data analytics | Nyle #248, #462, #785–#787, #921 |
| Evidence traceability and audit-grade documentation | RunAudit #102, #112, #161, #165, #261, #284 |
| Criterion-level cloud review with a deterministic predicate engine | RunAudit #325, #326, #329, #330, #331 (terminal agent v1 is #329) |
| LLM document review, ~3x faster audits | RunAudit #27, #35, #48; metric comes from resume history, not a PR |
| Imaging at whole-slide-like scale | personal `wire-seg-hr-impl` / `WireSegHR` (a paper reproduction); not in the company repos |
| Delivered an auditable deep-research agent for a paying client | client clinical-trial POC: `backend/eval/` harness, `docs/features/licensing_profile/eval-knowledge-base.md`, `docs/reference/client-requirements/` |
| Scoped and priced a build from a client requirements document | client clinical-trial POC: `chat.md` (€350 agreed 2 November 2026), `requirements.md`, `requirements.pdf`, delivered 6 November 2026 |
| Statistical grounding | B.Sc. Economics & Statistics; not repo evidence |

### Application answers

Long-form answers to application and interview questions, kept here so a later
session reuses them instead of rewriting from memory. Each one separates the
mechanically verifiable part (PRs) from the narrated part (what was measured,
what was concluded), and keeps the confidence labels.

**"Describe an experiment you ran on an ML pipeline" — branded-search
incrementality, Nyle AI.**

- **Claim being defended:** advertising on own-brand search terms did not
  create incremental sales once the listing already ranked well organically,
  so the system stopped recommending that spend.
- **Design:** observational backtest, not a randomised holdout. Search terms
  were labelled branded / non-branded (own brand vs competitor brand, fuzzy
  typo matching gated by an LLM, Amazon and Google); historical terms were
  bucketed by the organic rank the listing held; a panel of weeks was replayed
  to estimate marginal sales per marginal unit of ad spend per bucket. The
  organic-rank split is the natural control, because spend was not randomised;
  the branded bucket was cross-checked against weeks where spend did move.
- **Finding:** in the branded bucket the marginal return collapsed towards
  zero once organic rank was strong - spend moved, sales did not. Non-branded
  buckets kept a positive slope. Where the listing did not rank well, branded
  ads still converted, which is why the conclusion is about organic rank, not
  about brand terms being worthless.
- **What shipped:** paid/organic cannibalisation curves that discount forecast
  sales for placements the listing would win anyway, feeding the bid
  optimiser, plus a branded-query top-of-search threshold rule.
- **Evidence:** labels #334, #392, #516, #530, #537; cannibalisation curves and
  bid-task integration #378, normalisation #409/#457, monotone enforcement
  #540 (open) → #620 (merged); Google cannibalisation #521; SQP top-of-search
  thresholds #671; backtest documentation #456.
- **Guardrail caveat:** the direct "block branded ads above an organic-rank
  threshold" PR #182 was **closed, not merged**. Do not claim the block
  shipped; say the finding fed the cannibalisation curves and the threshold
  rule, which did merge.
- **No dollar figure.** The `~$90K` belongs to missing-target recommendations.
  Do not borrow it for this workstream, and do not present the backtest as
  causal evidence from an A/B test.

Answer text, as used in applications:

```text
The result: ads on branded search terms were cannibalising organic sales, so we
stopped buying them where the product already ranked well. Replaying historical
search-term data showed that cutting branded spend held sales flat, while
non-branded spend kept a positive return.

Context. I was an ML scientist and engineer on the ads optimisation team at an
ecommerce SaaS; the product recommended where sellers should advertise, and I
built the pipeline that found and scored new placements.

The observation. Sellers advertising on their own brand term see excellent
platform metrics: high CTR, high attributed ROAS. Those are attribution, not
incrementality. Amazon credits the ad with a sale the organic listing would
probably have won anyway. A shopper searching a brand name has already decided
what to buy; the ad pays for a click that was coming for free.

The experiment. I labelled search terms branded / non-branded (own brand vs
competitor brand, LLM review plus fuzzy matching for typos and localised
spellings), then bucketed historical terms by the organic rank the product held
at the time. For each bucket I replayed a panel of weeks and estimated marginal
sales per marginal unit of ad spend: does the return fall to zero above some
organic rank, and does sales respond to spend at all in the branded bucket?
Because I was cutting across time rather than randomising, I used the
organic-rank split as the natural comparison and checked the flat-spend bucket
against weeks where spend did move.

Result. In the branded bucket, marginal sales per marginal spend collapsed
towards zero once organic rank was strong: spend moved, the sales line did not.
Non-branded buckets kept a positive slope. Where we did not rank well, the same
branded ads still converted - so it was organic rank, not the brand, that made
them useless.

What shipped. The finding became paid/organic cannibalisation curves (later
enforced monotone) that discount forecast sales for placements the listing
would win anyway, feeding the bid optimiser, plus a branded-query threshold
rule. The system stopped recommending spend on terms it could not defend.

Caveat. This is a backtest, not a randomised holdout: observational,
seasonality- and selection-exposed. I would present the direction as solid and
any single euro figure as an estimate.
```

### Caveats

- **Counts include closed and stacked PRs.** A closed PR is not necessarily
  rejected; it may have been superseded by another PR. Merged is the
  conservative signal.
- **`[codex]` in a title means the PR was opened from a Codex-assisted
  session.** It is still Maksym's work; do not treat it as a different author.
- **PR dates are not employment dates.** Nyle's first PR is 2026-05-01 while
  the CV says April 2026; RunAudit split-repo activity (April–August) overlaps
  the Nyle period. Use the CV's employment dates in applications. Nyle's last
  three PRs (#1758, #1810, #1812) are dated 2026-11-23 → 11-27, after the
  October end date the CV uses; they are product-launch documentation and the
  production-transfer draft, not a second employment period.
- **Company repos are private.** Links only resolve for accounts with access.
- **Client work and personal projects have their own sections above.** The
  clinical-trial POC is paid client work with a commercial price and its own
  claim boundaries — read those before quoting it. LongCAD-QA (formerly
  CAD-QA) and `wire-seg-hr-impl` are summarised with their provenance. `RepairsComponents-v0`,
  HereCRM, and CodeContext are not listed; add them only if an application
  needs them.
- Regenerate before relying on the totals; the file is a snapshot, not a live
  view.

<!-- BEGIN GENERATED: PR INVENTORY -->

_Generated 2026-12-12 16:34 UTC from GitHub PRs authored by `MRiabov`. Regenerate with `python3 scripts/generate_list_of_projects.py`._

## PR totals

- **Nyle AI** — 501 PRs across 2 repos (388 merged, 38 open, 75 closed); activity 2026-05-01 → 2026-11-27. AI/ML Engineer, April 2026 - October 2026.
- **RunAudit** — 393 PRs across 9 repos (342 merged, 28 open, 23 closed); activity 2026-04-13 → 2026-12-02. AI Engineer (Jan-Apr 2026) and Tech & Product Lead (Oct 2026 - ongoing).

**Total: 894 PRs, 730 merged.** Only PRs are counted; direct pushes and commits without a PR are not listed.

## PR index

### Nyle AI

501 PRs. Repositories are listed in the order they are configured in the generator.

<details>
<summary><b>Nyle-ai/math.nyle.ai</b> — 489 PRs (386 merged, 38 open, 65 closed), 2026-05-01 → 2026-11-27</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#166](https://github.com/Nyle-ai/math.nyle.ai/pull/166) | 2026-05-01 | closed | [codex] Add pooled low-information target response model |
| [#167](https://github.com/Nyle-ai/math.nyle.ai/pull/167) | 2026-05-01 | closed | Switch MI relevance to product similarity |
| [#168](https://github.com/Nyle-ai/math.nyle.ai/pull/168) | 2026-05-01 | merged | [codex] Add current system documentation |
| [#169](https://github.com/Nyle-ai/math.nyle.ai/pull/169) | 2026-05-01 | merged | [codex] Extract experiment infrastructure |
| [#170](https://github.com/Nyle-ai/math.nyle.ai/pull/170) | 2026-05-02 | merged | improving docs |
| [#171](https://github.com/Nyle-ai/math.nyle.ai/pull/171) | 2026-05-02 | merged | docs: add root model inventory |
| [#172](https://github.com/Nyle-ai/math.nyle.ai/pull/172) | 2026-05-02 | closed | [codex] Implement listing API backend |
| [#173](https://github.com/Nyle-ai/math.nyle.ai/pull/173) | 2026-05-02 | closed | [codex] Implement listing reviewer agent |
| [#174](https://github.com/Nyle-ai/math.nyle.ai/pull/174) | 2026-05-02 | closed | [codex] Implement listing content agent |
| [#175](https://github.com/Nyle-ai/math.nyle.ai/pull/175) | 2026-05-02 | closed | [codex] Add ASIN ad risk ranker |
| [#176](https://github.com/Nyle-ai/math.nyle.ai/pull/176) | 2026-05-03 | closed | Task manager P1 integration: launch, catalog, listing, ads, seller, and product group workflows |
| [#177](https://github.com/Nyle-ai/math.nyle.ai/pull/177) | 2026-05-03 | closed | [codex] Add video generation workflow |
| [#178](https://github.com/Nyle-ai/math.nyle.ai/pull/178) | 2026-05-04 | merged | Update testing guide counts |
| [#179](https://github.com/Nyle-ai/math.nyle.ai/pull/179) | 2026-05-04 | closed | [codex] Document what-if analysis |
| [#180](https://github.com/Nyle-ai/math.nyle.ai/pull/180) | 2026-05-04 | closed | What-if deals promotions data exploration |
| [#181](https://github.com/Nyle-ai/math.nyle.ai/pull/181) | 2026-05-04 | closed | Promotion optimization system experiments |
| [#182](https://github.com/Nyle-ai/math.nyle.ai/pull/182) | 2026-05-04 | closed | Block branded search ads with organic rank guardrail |
| [#183](https://github.com/Nyle-ai/math.nyle.ai/pull/183) | 2026-05-05 | closed | Fix full math test suite baseline |
| [#184](https://github.com/Nyle-ai/math.nyle.ai/pull/184) | 2026-05-05 | merged | Move PR workflow skill under Codex config |
| [#185](https://github.com/Nyle-ai/math.nyle.ai/pull/185) | 2026-05-05 | merged | Organize Task Manager message docs |
| [#186](https://github.com/Nyle-ai/math.nyle.ai/pull/186) | 2026-05-05 | merged | Fix fast runner ClickHouse environment handling |
| [#187](https://github.com/Nyle-ai/math.nyle.ai/pull/187) | 2026-05-05 | merged | Core: migrate dependencies to uv workspace |
| [#188](https://github.com/Nyle-ai/math.nyle.ai/pull/188) | 2026-05-05 | closed | Add low-stock advertising guardrail |
| [#189](https://github.com/Nyle-ai/math.nyle.ai/pull/189) | 2026-05-05 | closed | Fix ClickHouse inventory safety stock inputs |
| [#190](https://github.com/Nyle-ai/math.nyle.ai/pull/190) | 2026-05-05 | closed | [codex] Fix what-if target goal routing |
| [#191](https://github.com/Nyle-ai/math.nyle.ai/pull/191) | 2026-05-05 | merged | [codex] Copy Claude instructions to Agents |
| [#192](https://github.com/Nyle-ai/math.nyle.ai/pull/192) | 2026-05-05 | closed | Add Sponsored Products placement ingestion |
| [#193](https://github.com/Nyle-ai/math.nyle.ai/pull/193) | 2026-05-05 | merged | Broaden fast test runner coverage |
| [#194](https://github.com/Nyle-ai/math.nyle.ai/pull/194) | 2026-05-05 | open | What-if promotions: post-promotion halo experiment |
| [#195](https://github.com/Nyle-ai/math.nyle.ai/pull/195) | 2026-05-05 | open | Promotion what-if: segment by promotion type |
| [#196](https://github.com/Nyle-ai/math.nyle.ai/pull/196) | 2026-05-05 | closed | What-if promotions: implement post-promotion halo scoring |
| [#197](https://github.com/Nyle-ai/math.nyle.ai/pull/197) | 2026-05-05 | open | Ranking: preserve rank-growth experiments and preview |
| [#198](https://github.com/Nyle-ai/math.nyle.ai/pull/198) | 2026-05-05 | closed | Implement combined Super Gantt endpoint |
| [#200](https://github.com/Nyle-ai/math.nyle.ai/pull/200) | 2026-05-05 | merged | May 5 full merge |
| [#201](https://github.com/Nyle-ai/math.nyle.ai/pull/201) | 2026-05-06 | merged | Stabilize MI brand enrichment fixture |
| [#202](https://github.com/Nyle-ai/math.nyle.ai/pull/202) | 2026-05-06 | merged | May 5 full merge follow-up |
| [#204](https://github.com/Nyle-ai/math.nyle.ai/pull/204) | 2026-05-06 | closed | [codex] Cover MI representative product scoring |
| [#205](https://github.com/Nyle-ai/math.nyle.ai/pull/205) | 2026-05-06 | merged | docs: add business context |
| [#206](https://github.com/Nyle-ai/math.nyle.ai/pull/206) | 2026-05-06 | open | Integrate visible promotion estimation models |
| [#207](https://github.com/Nyle-ai/math.nyle.ai/pull/207) | 2026-05-06 | merged | Add SQP weekly, monthly, and quarterly ingestion |
| [#208](https://github.com/Nyle-ai/math.nyle.ai/pull/208) | 2026-05-06 | merged | Amazon ETL missing data coverage |
| [#210](https://github.com/Nyle-ai/math.nyle.ai/pull/210) | 2026-05-06 | merged | Cover DS product-similarity relevance scoring |
| [#211](https://github.com/Nyle-ai/math.nyle.ai/pull/211) | 2026-05-06 | merged | [codex] Add risk ranker guardrail tests |
| [#214](https://github.com/Nyle-ai/math.nyle.ai/pull/214) | 2026-05-06 | merged | Test low-stock ad guardrail edge cases |
| [#215](https://github.com/Nyle-ai/math.nyle.ai/pull/215) | 2026-05-06 | closed | Fix what-if schema field names |
| [#216](https://github.com/Nyle-ai/math.nyle.ai/pull/216) | 2026-05-07 | closed | ci: run ETL extract integration tests |
| [#218](https://github.com/Nyle-ai/math.nyle.ai/pull/218) | 2026-05-07 | merged | Fix what-if zero defaults and diff exactness |
| [#219](https://github.com/Nyle-ai/math.nyle.ai/pull/219) | 2026-05-07 | closed | Revert listing restrictions extract |
| [#221](https://github.com/Nyle-ai/math.nyle.ai/pull/221) | 2026-05-08 | open | Add SQP click and rank fields to market intelligence |
| [#222](https://github.com/Nyle-ai/math.nyle.ai/pull/222) | 2026-05-08 | merged | Fix Ads placement extract table initialization |
| [#223](https://github.com/Nyle-ai/math.nyle.ai/pull/223) | 2026-05-08 | merged | Fix empty Ads report type defaults |
| [#232](https://github.com/Nyle-ai/math.nyle.ai/pull/232) | 2026-05-09 | merged | Scenario consistency reference experiment |
| [#233](https://github.com/Nyle-ai/math.nyle.ai/pull/233) | 2026-05-09 | merged | Fix product profit formulas |
| [#234](https://github.com/Nyle-ai/math.nyle.ai/pull/234) | 2026-05-09 | merged | Revert product profit formula fix |
| [#235](https://github.com/Nyle-ai/math.nyle.ai/pull/235) | 2026-05-09 | merged | Fix product profit formulas |
| [#236](https://github.com/Nyle-ai/math.nyle.ai/pull/236) | 2026-05-09 | merged | Fix product profit formulas |
| [#237](https://github.com/Nyle-ai/math.nyle.ai/pull/237) | 2026-05-09 | merged | chore: bump math version for prod deploy |
| [#238](https://github.com/Nyle-ai/math.nyle.ai/pull/238) | 2026-05-10 | open | Experiment: consistency ledger replay and production handoff |
| [#239](https://github.com/Nyle-ai/math.nyle.ai/pull/239) | 2026-05-10 | closed | COO inventory what-if projections and benchmark |
| [#240](https://github.com/Nyle-ai/math.nyle.ai/pull/240) | 2026-05-10 | merged | [codex] Document goals architecture |
| [#248](https://github.com/Nyle-ai/math.nyle.ai/pull/248) | 2026-05-11 | merged | docs: refresh ClickHouse data reference |
| [#250](https://github.com/Nyle-ai/math.nyle.ai/pull/250) | 2026-05-11 | merged | [codex] Implement low-stock campaign budget caps |
| [#251](https://github.com/Nyle-ai/math.nyle.ai/pull/251) | 2026-05-11 | merged | Market Intelligence Search Term Relevance |
| [#260](https://github.com/Nyle-ai/math.nyle.ai/pull/260) | 2026-05-12 | merged | Fix MI brand competitor relevance |
| [#261](https://github.com/Nyle-ai/math.nyle.ai/pull/261) | 2026-05-12 | merged | Improved insights structured dashboard responses |
| [#262](https://github.com/Nyle-ai/math.nyle.ai/pull/262) | 2026-05-12 | merged | [codex] Add listing API integration tests |
| [#265](https://github.com/Nyle-ai/math.nyle.ai/pull/265) | 2026-05-13 | merged | Fix SQP relevance-weighted ranking |
| [#266](https://github.com/Nyle-ai/math.nyle.ai/pull/266) | 2026-05-13 | merged | Fix demo generator ads schema alignment |
| [#268](https://github.com/Nyle-ai/math.nyle.ai/pull/268) | 2026-05-13 | closed | Add product launch opportunities research |
| [#272](https://github.com/Nyle-ai/math.nyle.ai/pull/272) | 2026-05-13 | merged | Fix insights OpenAPI schema contract |
| [#276](https://github.com/Nyle-ai/math.nyle.ai/pull/276) | 2026-05-13 | merged | Fix insights OpenAPI schema titles |
| [#279](https://github.com/Nyle-ai/math.nyle.ai/pull/279) | 2026-05-14 | merged | Add placement policy model training and API |
| [#282](https://github.com/Nyle-ai/math.nyle.ai/pull/282) | 2026-05-14 | merged | Add organic rank customer attention model |
| [#283](https://github.com/Nyle-ai/math.nyle.ai/pull/283) | 2026-05-14 | merged | Missing target upgrade experiment |
| [#285](https://github.com/Nyle-ai/math.nyle.ai/pull/285) | 2026-05-15 | merged | Insights: precompute deterministic non-obvious facts for account and scoped reads |
| [#286](https://github.com/Nyle-ai/math.nyle.ai/pull/286) | 2026-05-15 | merged | Add Ads Top of Search ETL extracts |
| [#292](https://github.com/Nyle-ai/math.nyle.ai/pull/292) | 2026-05-15 | merged | Organic rank ad investment experiment |
| [#293](https://github.com/Nyle-ai/math.nyle.ai/pull/293) | 2026-05-16 | merged | Fix SQP relevance scoring schedule |
| [#295](https://github.com/Nyle-ai/math.nyle.ai/pull/295) | 2026-05-18 | merged | Fix SQP relevance percent contract |
| [#302](https://github.com/Nyle-ai/math.nyle.ai/pull/302) | 2026-05-20 | merged | Admin insights management overrides |
| [#303](https://github.com/Nyle-ai/math.nyle.ai/pull/303) | 2026-05-20 | merged | Insights: add channel-scoped generation |
| [#304](https://github.com/Nyle-ai/math.nyle.ai/pull/304) | 2026-05-20 | merged | [codex] Add client name refresh helper |
| [#305](https://github.com/Nyle-ai/math.nyle.ai/pull/305) | 2026-05-20 | merged | Refine insight copy and family names |
| [#310](https://github.com/Nyle-ai/math.nyle.ai/pull/310) | 2026-05-20 | merged | Add insight SQL coverage tests |
| [#312](https://github.com/Nyle-ai/math.nyle.ai/pull/312) | 2026-05-20 | merged | Fix ad lost net profit calculation |
| [#313](https://github.com/Nyle-ai/math.nyle.ai/pull/313) | 2026-05-20 | merged | [codex] Disable untrusted task catalog types |
| [#314](https://github.com/Nyle-ai/math.nyle.ai/pull/314) | 2026-05-21 | merged | Add task ClickHouse replica sync |
| [#316](https://github.com/Nyle-ai/math.nyle.ai/pull/316) | 2026-05-21 | merged | Insights actionable steps |
| [#318](https://github.com/Nyle-ai/math.nyle.ai/pull/318) | 2026-05-21 | merged | Insights: migrate structured response to frontend DSL v2 |
| [#321](https://github.com/Nyle-ai/math.nyle.ai/pull/321) | 2026-05-21 | merged | Fix insights precompute benchmark cache keyword |
| [#322](https://github.com/Nyle-ai/math.nyle.ai/pull/322) | 2026-05-22 | merged | Boost own-brand search relevance scoring |
| [#324](https://github.com/Nyle-ai/math.nyle.ai/pull/324) | 2026-05-22 | merged | Tune insight actionable copy |
| [#328](https://github.com/Nyle-ai/math.nyle.ai/pull/328) | 2026-05-22 | merged | Insights: add Shopify and channel-scoped adoption |
| [#329](https://github.com/Nyle-ai/math.nyle.ai/pull/329) | 2026-05-22 | merged | Support v3 structured insights |
| [#330](https://github.com/Nyle-ai/math.nyle.ai/pull/330) | 2026-05-23 | merged | Keep insight percentages as points |
| [#331](https://github.com/Nyle-ai/math.nyle.ai/pull/331) | 2026-05-23 | merged | Insights: add Google Ads candidates |
| [#332](https://github.com/Nyle-ai/math.nyle.ai/pull/332) | 2026-05-23 | merged | [codex] Add ad TOS IS to SQP |
| [#333](https://github.com/Nyle-ai/math.nyle.ai/pull/333) | 2026-05-23 | closed | [codex] Add SQP performance labels |
| [#334](https://github.com/Nyle-ai/math.nyle.ai/pull/334) | 2026-05-23 | merged | Branded search query labels |
| [#335](https://github.com/Nyle-ai/math.nyle.ai/pull/335) | 2026-05-23 | merged | Add Shopify first-visit conversion insight |
| [#336](https://github.com/Nyle-ai/math.nyle.ai/pull/336) | 2026-05-23 | merged | Add product target relevance experiments |
| [#337](https://github.com/Nyle-ai/math.nyle.ai/pull/337) | 2026-05-24 | merged | Align insights v3 schema contract |
| [#338](https://github.com/Nyle-ai/math.nyle.ai/pull/338) | 2026-05-24 | merged | [codex] Add SQP performance labels |
| [#339](https://github.com/Nyle-ai/math.nyle.ai/pull/339) | 2026-05-25 | merged | [codex] Add OpenRouter provider with Gemini fallback |
| [#342](https://github.com/Nyle-ai/math.nyle.ai/pull/342) | 2026-05-25 | merged | [codex] Fix admin insight candidate channel scope |
| [#343](https://github.com/Nyle-ai/math.nyle.ai/pull/343) | 2026-05-25 | merged | [codex] Add product target relevance scoring |
| [#344](https://github.com/Nyle-ai/math.nyle.ai/pull/344) | 2026-05-25 | merged | [codex] Fix duplicated insight prose |
| [#346](https://github.com/Nyle-ai/math.nyle.ai/pull/346) | 2026-05-25 | merged | [codex] Add relevant ClickHouse agent skills |
| [#351](https://github.com/Nyle-ai/math.nyle.ai/pull/351) | 2026-05-26 | closed | Insights: diversify structured callout visuals |
| [#353](https://github.com/Nyle-ai/math.nyle.ai/pull/353) | 2026-05-26 | merged | Ads CTA insight mode with admin rollout |
| [#355](https://github.com/Nyle-ai/math.nyle.ai/pull/355) | 2026-05-27 | merged | Bump insight cache render contract |
| [#357](https://github.com/Nyle-ai/math.nyle.ai/pull/357) | 2026-05-27 | merged | Add unified product id to assistant page actions |
| [#359](https://github.com/Nyle-ai/math.nyle.ai/pull/359) | 2026-05-27 | merged | Insights: direct visual blocks |
| [#360](https://github.com/Nyle-ai/math.nyle.ai/pull/360) | 2026-05-27 | merged | [codex] Add LLM search-term relevance filter |
| [#364](https://github.com/Nyle-ai/math.nyle.ai/pull/364) | 2026-05-28 | merged | Template CTA copy values |
| [#365](https://github.com/Nyle-ai/math.nyle.ai/pull/365) | 2026-05-28 | merged | Fail hard on incomplete CTA insight data |
| [#370](https://github.com/Nyle-ai/math.nyle.ai/pull/370) | 2026-05-29 | closed | Further insights experiments: LLM composer |
| [#371](https://github.com/Nyle-ai/math.nyle.ai/pull/371) | 2026-05-29 | merged | Fix search-term LLM relevance parser fallback |
| [#372](https://github.com/Nyle-ai/math.nyle.ai/pull/372) | 2026-05-29 | merged | Fix SQP relevance floor |
| [#373](https://github.com/Nyle-ai/math.nyle.ai/pull/373) | 2026-05-29 | merged | Production deep-research insights |
| [#374](https://github.com/Nyle-ai/math.nyle.ai/pull/374) | 2026-06-01 | closed | [codex] Revert PR 334 branded search query labels |
| [#375](https://github.com/Nyle-ai/math.nyle.ai/pull/375) | 2026-06-01 | closed | [codex] Reapply PR 334 branded search query labels |
| [#376](https://github.com/Nyle-ai/math.nyle.ai/pull/376) | 2026-06-01 | merged | [codex] Move non-secret LLM config to YAML |
| [#377](https://github.com/Nyle-ai/math.nyle.ai/pull/377) | 2026-06-01 | closed | Bound delegated agent insight loops |
| [#378](https://github.com/Nyle-ai/math.nyle.ai/pull/378) | 2026-06-01 | merged | Paid/organic cannibalization curves and bid-task integration |
| [#379](https://github.com/Nyle-ai/math.nyle.ai/pull/379) | 2026-06-01 | merged | Add weekly user activity status workflow |
| [#380](https://github.com/Nyle-ai/math.nyle.ai/pull/380) | 2026-06-01 | closed | Review threshold budget handoff research (archived) |
| [#381](https://github.com/Nyle-ai/math.nyle.ai/pull/381) | 2026-06-01 | merged | Review thresholds: category benchmarks and DS read models |
| [#382](https://github.com/Nyle-ai/math.nyle.ai/pull/382) | 2026-06-01 | merged | Skip completed deep-research reruns |
| [#384](https://github.com/Nyle-ai/math.nyle.ai/pull/384) | 2026-06-01 | merged | Serve deep research cache for scoped insights |
| [#385](https://github.com/Nyle-ai/math.nyle.ai/pull/385) | 2026-06-02 | closed | Classify deep-research insight channels |
| [#386](https://github.com/Nyle-ai/math.nyle.ai/pull/386) | 2026-06-02 | merged | fix: cap SQL prompt integration query limits |
| [#387](https://github.com/Nyle-ai/math.nyle.ai/pull/387) | 2026-06-02 | merged | [codex] Fix MI missing target task reconciliation |
| [#388](https://github.com/Nyle-ai/math.nyle.ai/pull/388) | 2026-06-02 | merged | Product launch opportunity research PRD |
| [#389](https://github.com/Nyle-ai/math.nyle.ai/pull/389) | 2026-06-02 | merged | Add deep research report download endpoint |
| [#390](https://github.com/Nyle-ai/math.nyle.ai/pull/390) | 2026-06-02 | merged | Product launch opportunities: rough discovery and deep research pilot |
| [#391](https://github.com/Nyle-ai/math.nyle.ai/pull/391) | 2026-06-02 | merged | Opportunity score PRD and technical plan |
| [#392](https://github.com/Nyle-ai/math.nyle.ai/pull/392) | 2026-06-02 | merged | [codex] Add branded labels to organic keywords |
| [#393](https://github.com/Nyle-ai/math.nyle.ai/pull/393) | 2026-06-02 | merged | Draft: Opportunity score prototypes and DS scoring workflows |
| [#394](https://github.com/Nyle-ai/math.nyle.ai/pull/394) | 2026-06-02 | merged | [codex] Fix weekly search-term relevance incremental mode |
| [#395](https://github.com/Nyle-ai/math.nyle.ai/pull/395) | 2026-06-02 | merged | Hotfix insights report rendering edge cases |
| [#396](https://github.com/Nyle-ai/math.nyle.ai/pull/396) | 2026-06-03 | merged | Deep research: expand channel signals and dedupe Total facts |
| [#401](https://github.com/Nyle-ai/math.nyle.ai/pull/401) | 2026-06-05 | merged | Insights: add CPO section |
| [#402](https://github.com/Nyle-ai/math.nyle.ai/pull/402) | 2026-06-05 | merged | [codex] Fix demo SQP performance tier schema |
| [#404](https://github.com/Nyle-ai/math.nyle.ai/pull/404) | 2026-06-05 | merged | [codex] Add temporary ACOS guardrail for MI missing targets |
| [#409](https://github.com/Nyle-ai/math.nyle.ai/pull/409) | 2026-06-08 | merged | Fix cannibalization search-term normalization |
| [#410](https://github.com/Nyle-ai/math.nyle.ai/pull/410) | 2026-06-08 | merged | Classify ASIN ad targets by ownership |
| [#411](https://github.com/Nyle-ai/math.nyle.ai/pull/411) | 2026-06-08 | merged | Fix deep research fanout enqueue timeouts |
| [#415](https://github.com/Nyle-ai/math.nyle.ai/pull/415) | 2026-06-09 | closed | Product Launch: funnel forecasting experiment and data feasibility audits |
| [#417](https://github.com/Nyle-ai/math.nyle.ai/pull/417) | 2026-06-09 | merged | Fix product launch surfacing in CPO insights |
| [#418](https://github.com/Nyle-ai/math.nyle.ai/pull/418) | 2026-06-09 | merged | [codex] Fix org context in extract fan-out workflows |
| [#419](https://github.com/Nyle-ai/math.nyle.ai/pull/419) | 2026-06-10 | merged | Fix duplicate missing target rows |
| [#420](https://github.com/Nyle-ai/math.nyle.ai/pull/420) | 2026-06-10 | merged | Opportunity scores: SQP relevance, missing targets, DS guardrails |
| [#421](https://github.com/Nyle-ai/math.nyle.ai/pull/421) | 2026-06-10 | merged | feat: harden product launch deep research tool agent |
| [#422](https://github.com/Nyle-ai/math.nyle.ai/pull/422) | 2026-06-10 | merged | feat: integrate product launch tool agent into production |
| [#423](https://github.com/Nyle-ai/math.nyle.ai/pull/423) | 2026-06-10 | merged | fix: raise product launch Apify review prefetch timeout to 20 minutes |
| [#424](https://github.com/Nyle-ai/math.nyle.ai/pull/424) | 2026-06-10 | merged | feat: product launch deep-research PDF download endpoint |
| [#425](https://github.com/Nyle-ai/math.nyle.ai/pull/425) | 2026-06-10 | merged | Add DownloadableFile block to insight structured schema |
| [#426](https://github.com/Nyle-ai/math.nyle.ai/pull/426) | 2026-06-10 | merged | docs: move completed plan docs to docs/current |
| [#428](https://github.com/Nyle-ai/math.nyle.ai/pull/428) | 2026-06-10 | merged | Fix duplicate missing product targets across source ASINs |
| [#429](https://github.com/Nyle-ai/math.nyle.ai/pull/429) | 2026-06-10 | open | Data Handler: Magic Upload (PRD, research, Phase 1 API) |
| [#430](https://github.com/Nyle-ai/math.nyle.ai/pull/430) | 2026-06-11 | merged | Document research experiment patterns |
| [#431](https://github.com/Nyle-ai/math.nyle.ai/pull/431) | 2026-06-11 | merged | Correct data sources for demand estimation in product launch |
| [#432](https://github.com/Nyle-ai/math.nyle.ai/pull/432) | 2026-06-11 | merged | docs: refresh recent data model inventory |
| [#435](https://github.com/Nyle-ai/math.nyle.ai/pull/435) | 2026-06-11 | merged | fix: backfill product launch insight downloads |
| [#436](https://github.com/Nyle-ai/math.nyle.ai/pull/436) | 2026-06-11 | closed | COO inventory placement ingestion and planning |
| [#437](https://github.com/Nyle-ai/math.nyle.ai/pull/437) | 2026-06-11 | closed | Product Launch: gate deep research on keyword coverage |
| [#438](https://github.com/Nyle-ai/math.nyle.ai/pull/438) | 2026-06-12 | merged | Product launch evaluation admin, validation, and research reports |
| [#439](https://github.com/Nyle-ai/math.nyle.ai/pull/439) | 2026-06-12 | merged | Optimize MI search terms forecast input path |
| [#443](https://github.com/Nyle-ai/math.nyle.ai/pull/443) | 2026-06-12 | merged | Deduplicate structured insight prose |
| [#445](https://github.com/Nyle-ai/math.nyle.ai/pull/445) | 2026-06-12 | merged | Fix CPO product launch report downloads |
| [#448](https://github.com/Nyle-ai/math.nyle.ai/pull/448) | 2026-06-15 | merged | Product launch COGS and package assumptions |
| [#449](https://github.com/Nyle-ai/math.nyle.ai/pull/449) | 2026-06-15 | merged | Add product launch what-if API facade |
| [#451](https://github.com/Nyle-ai/math.nyle.ai/pull/451) | 2026-06-15 | merged | Wire MI forecasts into dashboard endpoints |
| [#453](https://github.com/Nyle-ai/math.nyle.ai/pull/453) | 2026-06-16 | merged | Product launch: admin downloads, scans, and report images |
| [#454](https://github.com/Nyle-ai/math.nyle.ai/pull/454) | 2026-06-16 | merged | fix: filter insight report downloads by role |
| [#455](https://github.com/Nyle-ai/math.nyle.ai/pull/455) | 2026-06-16 | open | Add scoped deep research for ads reports |
| [#456](https://github.com/Nyle-ai/math.nyle.ai/pull/456) | 2026-06-16 | merged | Document masked ad opportunity profitability backtests |
| [#457](https://github.com/Nyle-ai/math.nyle.ai/pull/457) | 2026-06-16 | merged | Fix cannibalization search-term normalization |
| [#458](https://github.com/Nyle-ai/math.nyle.ai/pull/458) | 2026-06-16 | merged | Add Market Intelligence visual insight blocks |
| [#460](https://github.com/Nyle-ai/math.nyle.ai/pull/460) | 2026-06-16 | closed | fix: keep insight report filter sections-only |
| [#461](https://github.com/Nyle-ai/math.nyle.ai/pull/461) | 2026-06-17 | merged | Fix DS forecast total_metrics reader |
| [#462](https://github.com/Nyle-ai/math.nyle.ai/pull/462) | 2026-06-17 | merged | Add DS ClickHouse integration tests and CI pytest gate |
| [#464](https://github.com/Nyle-ai/math.nyle.ai/pull/464) | 2026-06-17 | merged | Forced insight slots for market and CPO deep research |
| [#465](https://github.com/Nyle-ai/math.nyle.ai/pull/465) | 2026-06-17 | merged | Fix DS forecast inventory and CFO metric readers |
| [#466](https://github.com/Nyle-ai/math.nyle.ai/pull/466) | 2026-06-17 | merged | Fan out MI search terms and products inference via Hatchet child workflows |
| [#468](https://github.com/Nyle-ai/math.nyle.ai/pull/468) | 2026-06-18 | merged | Fix DS test script safety checks |
| [#469](https://github.com/Nyle-ai/math.nyle.ai/pull/469) | 2026-06-18 | merged | Optimize MI products forecast runtime |
| [#471](https://github.com/Nyle-ai/math.nyle.ai/pull/471) | 2026-06-18 | merged | Fix MI search terms fanout child completion |
| [#475](https://github.com/Nyle-ai/math.nyle.ai/pull/475) | 2026-06-18 | merged | Sanitize product launch report language |
| [#476](https://github.com/Nyle-ai/math.nyle.ai/pull/476) | 2026-06-18 | merged | Filter scrape findings from launch reports |
| [#478](https://github.com/Nyle-ai/math.nyle.ai/pull/478) | 2026-06-18 | merged | Reject scrape details in launch report submissions |
| [#479](https://github.com/Nyle-ai/math.nyle.ai/pull/479) | 2026-06-18 | merged | Bump DS version for search forecast fanout fix |
| [#480](https://github.com/Nyle-ai/math.nyle.ai/pull/480) | 2026-06-18 | closed | Product launch: improve deep research tools |
| [#481](https://github.com/Nyle-ai/math.nyle.ai/pull/481) | 2026-06-18 | merged | Split products forecast stats queries |
| [#483](https://github.com/Nyle-ai/math.nyle.ai/pull/483) | 2026-06-18 | closed | Make agents use canonical metric glossary |
| [#484](https://github.com/Nyle-ai/math.nyle.ai/pull/484) | 2026-06-18 | merged | Make agents use canonical metric glossary |
| [#485](https://github.com/Nyle-ai/math.nyle.ai/pull/485) | 2026-06-18 | merged | Fix MI forecast ClickHouse production blockers |
| [#486](https://github.com/Nyle-ai/math.nyle.ai/pull/486) | 2026-06-19 | merged | Fix MI forecast child fanout result handling |
| [#487](https://github.com/Nyle-ai/math.nyle.ai/pull/487) | 2026-06-19 | merged | Fix MI forecast metadata-only child results |
| [#488](https://github.com/Nyle-ai/math.nyle.ai/pull/488) | 2026-06-19 | merged | Make MI products forecast prepare state idempotent |
| [#490](https://github.com/Nyle-ai/math.nyle.ai/pull/490) | 2026-06-19 | merged | Product launch: start agent research from live keyword scrape |
| [#491](https://github.com/Nyle-ai/math.nyle.ai/pull/491) | 2026-06-19 | merged | Fix MI forecast timeline responses |
| [#492](https://github.com/Nyle-ai/math.nyle.ai/pull/492) | 2026-06-19 | merged | Product launch: add differentiation report outputs |
| [#493](https://github.com/Nyle-ai/math.nyle.ai/pull/493) | 2026-06-19 | merged | Add admin-managed MI seed scopes |
| [#494](https://github.com/Nyle-ai/math.nyle.ai/pull/494) | 2026-06-19 | merged | Insights PDF visual rendering |
| [#495](https://github.com/Nyle-ai/math.nyle.ai/pull/495) | 2026-06-19 | closed | docs: plan customer profile generation |
| [#496](https://github.com/Nyle-ai/math.nyle.ai/pull/496) | 2026-06-19 | merged | Fix unscoped MI forecast timelines |
| [#497](https://github.com/Nyle-ai/math.nyle.ai/pull/497) | 2026-06-19 | closed | Wire MI product forecasts into v3 products list |
| [#499](https://github.com/Nyle-ai/math.nyle.ai/pull/499) | 2026-06-19 | merged | Customer relevance profile generation and admin review |
| [#500](https://github.com/Nyle-ai/math.nyle.ai/pull/500) | 2026-06-19 | merged | docs: plan product launch executive summaries |
| [#501](https://github.com/Nyle-ai/math.nyle.ai/pull/501) | 2026-06-19 | merged | Add product launch executive summaries |
| [#502](https://github.com/Nyle-ai/math.nyle.ai/pull/502) | 2026-06-19 | open | Wire Product Launch admin seed context |
| [#503](https://github.com/Nyle-ai/math.nyle.ai/pull/503) | 2026-06-19 | merged | Document forced insight rollout caveats |
| [#504](https://github.com/Nyle-ai/math.nyle.ai/pull/504) | 2026-06-19 | merged | Product launch: enrich keyword SERP context for agents |
| [#505](https://github.com/Nyle-ai/math.nyle.ai/pull/505) | 2026-06-19 | merged | Fix MI forecast recent zero gap fill |
| [#506](https://github.com/Nyle-ai/math.nyle.ai/pull/506) | 2026-06-19 | merged | Use product launch executive summaries in CPO insights |
| [#507](https://github.com/Nyle-ai/math.nyle.ai/pull/507) | 2026-06-22 | merged | LLM missing-target advertising review experiment |
| [#514](https://github.com/Nyle-ai/math.nyle.ai/pull/514) | 2026-06-23 | merged | [codex] Add Amazon path category refresh workflow |
| [#516](https://github.com/Nyle-ai/math.nyle.ai/pull/516) | 2026-06-23 | merged | Branded search: own-brand fuzzy typo matching |
| [#517](https://github.com/Nyle-ai/math.nyle.ai/pull/517) | 2026-06-23 | merged | Fix market matching to use category paths |
| [#518](https://github.com/Nyle-ai/math.nyle.ai/pull/518) | 2026-06-23 | merged | Fix failing Amazon extract workflows |
| [#519](https://github.com/Nyle-ai/math.nyle.ai/pull/519) | 2026-06-24 | merged | Product launch: realtime scraping, AsinSight enrichment, and report polish |
| [#520](https://github.com/Nyle-ai/math.nyle.ai/pull/520) | 2026-06-24 | merged | Fix branded search backfill for large countries |
| [#521](https://github.com/Nyle-ai/math.nyle.ai/pull/521) | 2026-06-24 | merged | Google branded search cannibalization v1 |
| [#523](https://github.com/Nyle-ai/math.nyle.ai/pull/523) | 2026-06-24 | merged | CI: align deploy math test workers |
| [#524](https://github.com/Nyle-ai/math.nyle.ai/pull/524) | 2026-06-24 | merged | Chore: bump DS worker version for Google branded rollout |
| [#526](https://github.com/Nyle-ai/math.nyle.ai/pull/526) | 2026-06-25 | merged | Chore: bump DS worker version for Google branded rollout |
| [#527](https://github.com/Nyle-ai/math.nyle.ai/pull/527) | 2026-06-25 | closed | Fix COO order item identifier migration |
| [#528](https://github.com/Nyle-ai/math.nyle.ai/pull/528) | 2026-06-25 | closed | Expand branded fuzzy category evidence from ads/organic ASINs |
| [#529](https://github.com/Nyle-ai/math.nyle.ai/pull/529) | 2026-06-25 | merged | docs: add internal scraper skill |
| [#530](https://github.com/Nyle-ai/math.nyle.ai/pull/530) | 2026-06-25 | merged | Gate branded fuzzy candidates with LLM |
| [#531](https://github.com/Nyle-ai/math.nyle.ai/pull/531) | 2026-06-25 | merged | Organic keywords: label missing targets |
| [#534](https://github.com/Nyle-ai/math.nyle.ai/pull/534) | 2026-06-26 | open | Add Total forecast accuracy insight signal |
| [#535](https://github.com/Nyle-ai/math.nyle.ai/pull/535) | 2026-06-26 | merged | [codex] Deep Research insight task groups |
| [#536](https://github.com/Nyle-ai/math.nyle.ai/pull/536) | 2026-06-26 | merged | Fix MI term cache category path migration |
| [#537](https://github.com/Nyle-ai/math.nyle.ai/pull/537) | 2026-06-26 | merged | Classify Google branded queries with LLM |
| [#538](https://github.com/Nyle-ai/math.nyle.ai/pull/538) | 2026-06-26 | merged | Add branded search insight prompts |
| [#539](https://github.com/Nyle-ai/math.nyle.ai/pull/539) | 2026-06-26 | merged | Schedule Market Intelligence forecast orchestrator |
| [#540](https://github.com/Nyle-ai/math.nyle.ai/pull/540) | 2026-06-26 | open | Enforce monotone paid-organic cannibalization curves |
| [#541](https://github.com/Nyle-ai/math.nyle.ai/pull/541) | 2026-06-26 | merged | Precompute MI selector forecast aggregates |
| [#543](https://github.com/Nyle-ai/math.nyle.ai/pull/543) | 2026-06-26 | merged | Add weekly path-term cache workflow |
| [#544](https://github.com/Nyle-ai/math.nyle.ai/pull/544) | 2026-06-26 | merged | Allow weekly path cache prod trigger |
| [#550](https://github.com/Nyle-ai/math.nyle.ai/pull/550) | 2026-06-29 | merged | Schedule weekly path-term cache rollup |
| [#551](https://github.com/Nyle-ai/math.nyle.ai/pull/551) | 2026-06-29 | merged | Product launch: agent economics modelling experiment |
| [#552](https://github.com/Nyle-ai/math.nyle.ai/pull/552) | 2026-06-29 | merged | MI forecasts: aggregate remaining chart endpoints |
| [#554](https://github.com/Nyle-ai/math.nyle.ai/pull/554) | 2026-06-29 | merged | Fix keyword relevance backfill query |
| [#555](https://github.com/Nyle-ai/math.nyle.ai/pull/555) | 2026-06-29 | closed | Product launch: technical investigation spec |
| [#556](https://github.com/Nyle-ai/math.nyle.ai/pull/556) | 2026-06-29 | merged | Guard deep research data quality diagnostics |
| [#557](https://github.com/Nyle-ai/math.nyle.ai/pull/557) | 2026-06-29 | merged | Fix scoped SQP opportunity category scope |
| [#558](https://github.com/Nyle-ai/math.nyle.ai/pull/558) | 2026-06-29 | merged | Remove legacy insights precompute path |
| [#559](https://github.com/Nyle-ai/math.nyle.ai/pull/559) | 2026-06-29 | merged | Add cached product launch context to findings reports |
| [#560](https://github.com/Nyle-ai/math.nyle.ai/pull/560) | 2026-06-29 | merged | Fix MI search forecast source cache |
| [#562](https://github.com/Nyle-ai/math.nyle.ai/pull/562) | 2026-06-29 | merged | Fix exact missing-target relevance cache hydration |
| [#563](https://github.com/Nyle-ai/math.nyle.ai/pull/563) | 2026-06-29 | merged | Fix missing-target task JSON date serialization |
| [#564](https://github.com/Nyle-ai/math.nyle.ai/pull/564) | 2026-06-29 | merged | Granular scoped insights for sales and marketing channels |
| [#565](https://github.com/Nyle-ai/math.nyle.ai/pull/565) | 2026-06-29 | merged | [codex] Enforce scoped insight boundaries |
| [#566](https://github.com/Nyle-ai/math.nyle.ai/pull/566) | 2026-06-29 | merged | [codex] Add configurable demo seller onboarding seed script |
| [#567](https://github.com/Nyle-ai/math.nyle.ai/pull/567) | 2026-06-29 | merged | Fix missing-target task JSON decimal serialization |
| [#568](https://github.com/Nyle-ai/math.nyle.ai/pull/568) | 2026-06-30 | merged | Fix task JSONB payload serialization |
| [#569](https://github.com/Nyle-ai/math.nyle.ai/pull/569) | 2026-06-30 | merged | [codex] Make demo onboarding config JSON-first |
| [#570](https://github.com/Nyle-ai/math.nyle.ai/pull/570) | 2026-06-30 | merged | docs: capture google expansion discovery |
| [#571](https://github.com/Nyle-ai/math.nyle.ai/pull/571) | 2026-06-30 | merged | docs: refine Google expansion experiment readiness |
| [#572](https://github.com/Nyle-ai/math.nyle.ai/pull/572) | 2026-06-30 | merged | research: add Google expansion experiment and launch report |
| [#573](https://github.com/Nyle-ai/math.nyle.ai/pull/573) | 2026-06-30 | merged | Enable batched deep research tool calls |
| [#574](https://github.com/Nyle-ai/math.nyle.ai/pull/574) | 2026-06-30 | merged | Allow additional instructions for insight research |
| [#577](https://github.com/Nyle-ai/math.nyle.ai/pull/577) | 2026-07-01 | merged | research: build Google missing target experiment |
| [#578](https://github.com/Nyle-ai/math.nyle.ai/pull/578) | 2026-07-01 | merged | ASIN missing targets: final LLM review and known-profitable advertise policy |
| [#579](https://github.com/Nyle-ai/math.nyle.ai/pull/579) | 2026-07-01 | merged | Restore known-good missing keyword targets |
| [#580](https://github.com/Nyle-ai/math.nyle.ai/pull/580) | 2026-07-01 | merged | Fix MI products forecast serving cache |
| [#582](https://github.com/Nyle-ai/math.nyle.ai/pull/582) | 2026-07-01 | merged | Fix products forecast cache build logging |
| [#583](https://github.com/Nyle-ai/math.nyle.ai/pull/583) | 2026-07-01 | merged | [codex] Fallback insight channel scopes to account cache |
| [#584](https://github.com/Nyle-ai/math.nyle.ai/pull/584) | 2026-07-01 | closed | Persist organic keyword brand labels |
| [#586](https://github.com/Nyle-ai/math.nyle.ai/pull/586) | 2026-07-01 | merged | Fix insight response contract for frontend parser |
| [#590](https://github.com/Nyle-ai/math.nyle.ai/pull/590) | 2026-07-02 | merged | Fix duplicate Customer.io welcome template values |
| [#592](https://github.com/Nyle-ai/math.nyle.ai/pull/592) | 2026-07-02 | merged | Centralize ads lost sales formulas |
| [#593](https://github.com/Nyle-ai/math.nyle.ai/pull/593) | 2026-07-02 | merged | [codex] Fix branded search algorithm lookup |
| [#599](https://github.com/Nyle-ai/math.nyle.ai/pull/599) | 2026-07-02 | open | Fix recent MI product forecast gap fill |
| [#603](https://github.com/Nyle-ai/math.nyle.ai/pull/603) | 2026-07-03 | merged | [codex] Fallback branded labels for table APIs |
| [#606](https://github.com/Nyle-ai/math.nyle.ai/pull/606) | 2026-07-03 | merged | chore: bump math version for Google missing targets |
| [#607](https://github.com/Nyle-ai/math.nyle.ai/pull/607) | 2026-07-03 | merged | Fix ASIN final LLM review rollout visibility |
| [#608](https://github.com/Nyle-ai/math.nyle.ai/pull/608) | 2026-07-03 | merged | Product Launch: materialize recommendations in unified products |
| [#609](https://github.com/Nyle-ai/math.nyle.ai/pull/609) | 2026-07-03 | merged | fix: resolve Google missing target prod output path |
| [#610](https://github.com/Nyle-ai/math.nyle.ai/pull/610) | 2026-07-03 | merged | Owned Product Critique: product-side diagnosis reports |
| [#611](https://github.com/Nyle-ai/math.nyle.ai/pull/611) | 2026-07-06 | merged | Fix branded search path term cache lookup |
| [#612](https://github.com/Nyle-ai/math.nyle.ai/pull/612) | 2026-07-06 | merged | Fix product target exact cache backfill splitting |
| [#613](https://github.com/Nyle-ai/math.nyle.ai/pull/613) | 2026-07-06 | closed | fix: bound Google missing target scorer runtime |
| [#614](https://github.com/Nyle-ai/math.nyle.ai/pull/614) | 2026-07-06 | merged | docs: decompose Google missing target workflow |
| [#615](https://github.com/Nyle-ai/math.nyle.ai/pull/615) | 2026-07-06 | merged | Google missing targets: add stage caches |
| [#616](https://github.com/Nyle-ai/math.nyle.ai/pull/616) | 2026-07-06 | open | Fix organic rank-attention SQP source |
| [#617](https://github.com/Nyle-ai/math.nyle.ai/pull/617) | 2026-07-06 | merged | Fix product launch final report repair patches |
| [#619](https://github.com/Nyle-ai/math.nyle.ai/pull/619) | 2026-07-06 | merged | [codex] Fix Deep Research structured metric contract |
| [#620](https://github.com/Nyle-ai/math.nyle.ai/pull/620) | 2026-07-06 | merged | Enforce monotone paid-organic cannibalization curves |
| [#622](https://github.com/Nyle-ai/math.nyle.ai/pull/622) | 2026-07-06 | merged | Product launch: split report generation into child workflows |
| [#623](https://github.com/Nyle-ai/math.nyle.ai/pull/623) | 2026-07-06 | merged | Strip inline product launch report image payloads |
| [#624](https://github.com/Nyle-ai/math.nyle.ai/pull/624) | 2026-07-06 | merged | [codex] Add chatbot product launch opportunities tool |
| [#625](https://github.com/Nyle-ai/math.nyle.ai/pull/625) | 2026-07-07 | merged | Resolve insight tasks from PostgreSQL |
| [#626](https://github.com/Nyle-ai/math.nyle.ai/pull/626) | 2026-07-07 | merged | Google missing targets: stage scorer and review workflow |
| [#627](https://github.com/Nyle-ai/math.nyle.ai/pull/627) | 2026-07-07 | merged | Product launch: add durable market and technical agent handoffs |
| [#628](https://github.com/Nyle-ai/math.nyle.ai/pull/628) | 2026-07-07 | merged | Restore math integration CI workers |
| [#629](https://github.com/Nyle-ai/math.nyle.ai/pull/629) | 2026-07-07 | merged | fix: bump math version for Google missing target deploy |
| [#630](https://github.com/Nyle-ai/math.nyle.ai/pull/630) | 2026-07-07 | merged | fix: bump math and DS production versions |
| [#631](https://github.com/Nyle-ai/math.nyle.ai/pull/631) | 2026-07-07 | merged | fix: serialize missing-target task generation |
| [#632](https://github.com/Nyle-ai/math.nyle.ai/pull/632) | 2026-07-07 | merged | fix: unblock Google missing-target task generation |
| [#633](https://github.com/Nyle-ai/math.nyle.ai/pull/633) | 2026-07-07 | merged | Fix product launch chatbot report schema query |
| [#634](https://github.com/Nyle-ai/math.nyle.ai/pull/634) | 2026-07-07 | merged | fix: bump math and DS versions for Google missing target deploy |
| [#635](https://github.com/Nyle-ai/math.nyle.ai/pull/635) | 2026-07-07 | merged | Fix chatbot product launch runtime PDF links |
| [#636](https://github.com/Nyle-ai/math.nyle.ai/pull/636) | 2026-07-07 | merged | fix: add Google missing-target workflow boundary logs |
| [#637](https://github.com/Nyle-ai/math.nyle.ai/pull/637) | 2026-07-07 | merged | fix: bound Hatchet slot release wait |
| [#638](https://github.com/Nyle-ai/math.nyle.ai/pull/638) | 2026-07-07 | merged | fix: skip slot release in Google missing-target workflow |
| [#639](https://github.com/Nyle-ai/math.nyle.ai/pull/639) | 2026-07-08 | open | Fix missing target LLM review budgets |
| [#640](https://github.com/Nyle-ai/math.nyle.ai/pull/640) | 2026-07-08 | merged | fix(tests): isolate goal interface writes |
| [#641](https://github.com/Nyle-ai/math.nyle.ai/pull/641) | 2026-07-08 | merged | Gate missing target tasks by algorithm version |
| [#642](https://github.com/Nyle-ai/math.nyle.ai/pull/642) | 2026-07-08 | closed | fix: serialize Google missing-target scorer startup |
| [#644](https://github.com/Nyle-ai/math.nyle.ai/pull/644) | 2026-07-08 | merged | Fix OpenRouter cost observability |
| [#646](https://github.com/Nyle-ai/math.nyle.ai/pull/646) | 2026-07-08 | merged | refactor: split Google missing-target workflows |
| [#648](https://github.com/Nyle-ai/math.nyle.ai/pull/648) | 2026-07-08 | merged | fix: bump math version for missing target deploy |
| [#649](https://github.com/Nyle-ai/math.nyle.ai/pull/649) | 2026-07-09 | merged | Gate missing-target consumers by latest version |
| [#650](https://github.com/Nyle-ai/math.nyle.ai/pull/650) | 2026-07-09 | merged | fix: finish Google missing-target runs without candidates |
| [#651](https://github.com/Nyle-ai/math.nyle.ai/pull/651) | 2026-07-09 | merged | chore: bump Math to 1.52.184 |
| [#652](https://github.com/Nyle-ai/math.nyle.ai/pull/652) | 2026-07-09 | merged | fix: make Google Ads task payloads JSON-safe |
| [#653](https://github.com/Nyle-ai/math.nyle.ai/pull/653) | 2026-07-09 | merged | Add product report availability flags |
| [#654](https://github.com/Nyle-ai/math.nyle.ai/pull/654) | 2026-07-09 | merged | Fix Lace Lab Google missing-target identity bridge |
| [#655](https://github.com/Nyle-ai/math.nyle.ai/pull/655) | 2026-07-09 | merged | Raise Google missing-target review cap |
| [#656](https://github.com/Nyle-ai/math.nyle.ai/pull/656) | 2026-07-09 | merged | Type product report request options as enum |
| [#657](https://github.com/Nyle-ai/math.nyle.ai/pull/657) | 2026-07-09 | merged | Fix Google missing-target LLM cache lookup |
| [#658](https://github.com/Nyle-ai/math.nyle.ai/pull/658) | 2026-07-09 | open | Docs: static keyword heatmap endpoint |
| [#659](https://github.com/Nyle-ai/math.nyle.ai/pull/659) | 2026-07-09 | merged | Research forecast-backed heatmap feasibility |
| [#660](https://github.com/Nyle-ai/math.nyle.ai/pull/660) | 2026-07-09 | merged | Google missing targets: estimate impact values |
| [#661](https://github.com/Nyle-ai/math.nyle.ai/pull/661) | 2026-07-09 | merged | Add SQP TOS label flag |
| [#662](https://github.com/Nyle-ai/math.nyle.ai/pull/662) | 2026-07-09 | merged | Add marketing channel filter to ads missing targets |
| [#663](https://github.com/Nyle-ai/math.nyle.ai/pull/663) | 2026-07-09 | merged | Add CPO product launch actionable block |
| [#664](https://github.com/Nyle-ai/math.nyle.ai/pull/664) | 2026-07-09 | merged | Google missing targets: support bridged report runs |
| [#669](https://github.com/Nyle-ai/math.nyle.ai/pull/669) | 2026-07-10 | merged | Product launch: add on-demand technical reports |
| [#671](https://github.com/Nyle-ai/math.nyle.ai/pull/671) | 2026-07-10 | merged | Apply branded SQP TOS thresholds |
| [#672](https://github.com/Nyle-ai/math.nyle.ai/pull/672) | 2026-07-10 | open | Influencer marketing: stateful creator discovery and review dossiers |
| [#673](https://github.com/Nyle-ai/math.nyle.ai/pull/673) | 2026-07-10 | merged | Centralize lost sales on accepted Missing Targets |
| [#674](https://github.com/Nyle-ai/math.nyle.ai/pull/674) | 2026-07-10 | merged | Add organic metrics to missing targets |
| [#675](https://github.com/Nyle-ai/math.nyle.ai/pull/675) | 2026-07-10 | merged | Revert organic metrics response change |
| [#678](https://github.com/Nyle-ai/math.nyle.ai/pull/678) | 2026-07-13 | merged | Fix Google branded ClickHouse query coverage |
| [#681](https://github.com/Nyle-ai/math.nyle.ai/pull/681) | 2026-07-13 | merged | Product launch: generate proposed product images |
| [#682](https://github.com/Nyle-ai/math.nyle.ai/pull/682) | 2026-07-13 | merged | Fix branded search cache cooldown |
| [#685](https://github.com/Nyle-ai/math.nyle.ai/pull/685) | 2026-07-13 | merged | Docs: add internal worker service access skill |
| [#687](https://github.com/Nyle-ai/math.nyle.ai/pull/687) | 2026-07-13 | merged | Retry product launch rate limits until task deadline |
| [#688](https://github.com/Nyle-ai/math.nyle.ai/pull/688) | 2026-07-13 | merged | Product launch: queue realtime keyword scraping |
| [#690](https://github.com/Nyle-ai/math.nyle.ai/pull/690) | 2026-07-14 | merged | Make product launch cost targets advisory |
| [#691](https://github.com/Nyle-ai/math.nyle.ai/pull/691) | 2026-07-14 | merged | Compile metrics in product launch report children |
| [#692](https://github.com/Nyle-ai/math.nyle.ai/pull/692) | 2026-07-14 | merged | Missing targets: estimate capturable demand and plan production transfer |
| [#694](https://github.com/Nyle-ai/math.nyle.ai/pull/694) | 2026-07-14 | merged | Repair task replica reconciliation |
| [#695](https://github.com/Nyle-ai/math.nyle.ai/pull/695) | 2026-07-14 | merged | Enforce capital-aware product launch viability |
| [#696](https://github.com/Nyle-ai/math.nyle.ai/pull/696) | 2026-07-14 | merged | Scope task replica repair to reconciliation |
| [#697](https://github.com/Nyle-ai/math.nyle.ai/pull/697) | 2026-07-14 | merged | Bump Math version to 1.52.205 |
| [#698](https://github.com/Nyle-ai/math.nyle.ai/pull/698) | 2026-07-14 | merged | Fix scraper queue migration adoption |
| [#699](https://github.com/Nyle-ai/math.nyle.ai/pull/699) | 2026-07-14 | merged | Bump Math version to 1.52.206 |
| [#700](https://github.com/Nyle-ai/math.nyle.ai/pull/700) | 2026-07-14 | merged | Missing targets: retain realtime query-result evidence |
| [#701](https://github.com/Nyle-ai/math.nyle.ai/pull/701) | 2026-07-14 | merged | Google Keyword Planner: production ETL and analytics transform |
| [#703](https://github.com/Nyle-ai/math.nyle.ai/pull/703) | 2026-07-14 | merged | Move product report actions to v3 meta |
| [#704](https://github.com/Nyle-ai/math.nyle.ai/pull/704) | 2026-07-14 | merged | Product launch: include fixed launch costs in OPEX |
| [#705](https://github.com/Nyle-ai/math.nyle.ai/pull/705) | 2026-07-14 | merged | Fix Deep Research missing OpenRouter tool calls |
| [#706](https://github.com/Nyle-ai/math.nyle.ai/pull/706) | 2026-07-14 | merged | Make Deep Research sections durable Hatchet tasks |
| [#708](https://github.com/Nyle-ai/math.nyle.ai/pull/708) | 2026-07-15 | merged | Tasks: include Google missing targets in chatbot exports |
| [#709](https://github.com/Nyle-ai/math.nyle.ai/pull/709) | 2026-07-15 | merged | Product launch: acquisition and review targets |
| [#710](https://github.com/Nyle-ai/math.nyle.ai/pull/710) | 2026-07-15 | merged | Fix deep research signal gating |
| [#711](https://github.com/Nyle-ai/math.nyle.ai/pull/711) | 2026-07-15 | merged | Fix Google Ads lost sales aggregation |
| [#712](https://github.com/Nyle-ai/math.nyle.ai/pull/712) | 2026-07-15 | merged | docs: refresh model inventory |
| [#713](https://github.com/Nyle-ai/math.nyle.ai/pull/713) | 2026-07-15 | merged | Release: bump Math and DS production versions |
| [#714](https://github.com/Nyle-ai/math.nyle.ai/pull/714) | 2026-07-15 | closed | Canonical POST report actions with GET fallback |
| [#715](https://github.com/Nyle-ai/math.nyle.ai/pull/715) | 2026-07-15 | merged | Total: include recommended launch projections in lost sales |
| [#716](https://github.com/Nyle-ai/math.nyle.ai/pull/716) | 2026-07-16 | merged | Release: bump DS to 0.2.46 |
| [#717](https://github.com/Nyle-ai/math.nyle.ai/pull/717) | 2026-07-16 | merged | Product launch: apply viable 7-12 month acquisition fallback |
| [#718](https://github.com/Nyle-ai/math.nyle.ai/pull/718) | 2026-07-16 | open | Product launch: enforce viability correctness |
| [#719](https://github.com/Nyle-ai/math.nyle.ai/pull/719) | 2026-07-16 | merged | fix: share and prioritize scraper queue |
| [#720](https://github.com/Nyle-ai/math.nyle.ai/pull/720) | 2026-07-16 | merged | Fan out search-term forecasts by user and country |
| [#721](https://github.com/Nyle-ai/math.nyle.ai/pull/721) | 2026-07-16 | merged | feat(ds): add deterministic product-launch demand expansion |
| [#723](https://github.com/Nyle-ai/math.nyle.ai/pull/723) | 2026-07-16 | merged | Ads: expose TOS labels on target tables |
| [#726](https://github.com/Nyle-ai/math.nyle.ai/pull/726) | 2026-07-16 | merged | Revert "Ads: expose TOS labels on target tables" |
| [#729](https://github.com/Nyle-ai/math.nyle.ai/pull/729) | 2026-07-16 | merged | Product launch: route on-demand evaluation through canonical workflow |
| [#731](https://github.com/Nyle-ai/math.nyle.ai/pull/731) | 2026-07-17 | merged | fix: wire realtime scraper deployment secrets |
| [#733](https://github.com/Nyle-ai/math.nyle.ai/pull/733) | 2026-07-17 | merged | release: bump DS version to 0.2.49 |
| [#734](https://github.com/Nyle-ai/math.nyle.ai/pull/734) | 2026-07-17 | merged | release: promote DS 0.2.49 scraper queue wiring |
| [#735](https://github.com/Nyle-ai/math.nyle.ai/pull/735) | 2026-07-17 | merged | Product discontinuation: add marketplace-specific recommendations |
| [#736](https://github.com/Nyle-ai/math.nyle.ai/pull/736) | 2026-07-17 | merged | Fix Google SQP contract and product attribution |
| [#737](https://github.com/Nyle-ai/math.nyle.ai/pull/737) | 2026-07-17 | merged | refactor(sqp): split Amazon and Google response models |
| [#744](https://github.com/Nyle-ai/math.nyle.ai/pull/744) | 2026-07-20 | merged | Fix keyword opportunity realtime cache query alias |
| [#745](https://github.com/Nyle-ai/math.nyle.ai/pull/745) | 2026-07-20 | closed | refactor(ds): prune product launch runtime |
| [#746](https://github.com/Nyle-ai/math.nyle.ai/pull/746) | 2026-07-20 | merged | Replay keyword opportunity query alias fix to master |
| [#747](https://github.com/Nyle-ai/math.nyle.ai/pull/747) | 2026-07-20 | merged | Fix reversed ASIN attribute key-value pairs |
| [#748](https://github.com/Nyle-ai/math.nyle.ai/pull/748) | 2026-07-20 | merged | Promote Google SQP source-specific contract to develop |
| [#749](https://github.com/Nyle-ai/math.nyle.ai/pull/749) | 2026-07-20 | open | Research: size Market Intelligence filter population |
| [#750](https://github.com/Nyle-ai/math.nyle.ai/pull/750) | 2026-07-20 | merged | fix(ds): use central LLM provider for launch audits |
| [#751](https://github.com/Nyle-ai/math.nyle.ai/pull/751) | 2026-07-20 | merged | fix(math): restrict delegated insight agents to cached summaries |
| [#752](https://github.com/Nyle-ai/math.nyle.ai/pull/752) | 2026-07-20 | merged | Product launch: render artifacts independently from report JSON |
| [#754](https://github.com/Nyle-ai/math.nyle.ai/pull/754) | 2026-07-20 | merged | Missing targets: serve snapshots from PostgreSQL JSONB |
| [#755](https://github.com/Nyle-ai/math.nyle.ai/pull/755) | 2026-07-20 | merged | release: promote missing-target PostgreSQL cache and current develop |
| [#756](https://github.com/Nyle-ai/math.nyle.ai/pull/756) | 2026-07-20 | merged | Missing targets: discover backfill users from PostgreSQL |
| [#761](https://github.com/Nyle-ai/math.nyle.ai/pull/761) | 2026-07-21 | merged | Force fresh Math worker image for missing-target backfill |
| [#762](https://github.com/Nyle-ai/math.nyle.ai/pull/762) | 2026-07-21 | merged | Release Math 1.52.218 missing-target backfill worker |
| [#763](https://github.com/Nyle-ai/math.nyle.ai/pull/763) | 2026-07-21 | merged | fix(math): restore delegated executive tools |
| [#764](https://github.com/Nyle-ai/math.nyle.ai/pull/764) | 2026-07-21 | merged | Product launch: sync Apify key to production workers |
| [#765](https://github.com/Nyle-ai/math.nyle.ai/pull/765) | 2026-07-21 | merged | Enforce the central OpenRouter provider boundary |
| [#774](https://github.com/Nyle-ai/math.nyle.ai/pull/774) | 2026-07-22 | merged | Fix Deep Research task grounding and add deterministic brand scope |
| [#775](https://github.com/Nyle-ai/math.nyle.ai/pull/775) | 2026-07-22 | open | Product Launch: intent-aware research pipeline integration |
| [#777](https://github.com/Nyle-ai/math.nyle.ai/pull/777) | 2026-07-22 | closed | Insights PDF: group research findings by brand |
| [#778](https://github.com/Nyle-ai/math.nyle.ai/pull/778) | 2026-07-22 | open | Missing Target historical aggregates: integration |
| [#784](https://github.com/Nyle-ai/math.nyle.ai/pull/784) | 2026-07-22 | open | fix: gate missing targets on current listing state |
| [#785](https://github.com/Nyle-ai/math.nyle.ai/pull/785) | 2026-07-23 | merged | Historical Ads Lost Sales: shared storage and publication |
| [#786](https://github.com/Nyle-ai/math.nyle.ai/pull/786) | 2026-07-23 | merged | Historical Ads Lost Sales: Google state snapshots |
| [#787](https://github.com/Nyle-ai/math.nyle.ai/pull/787) | 2026-07-23 | merged | Historical Ads Lost Sales: Amazon transform |
| [#788](https://github.com/Nyle-ai/math.nyle.ai/pull/788) | 2026-07-23 | open | Missing target history: Google transform |
| [#789](https://github.com/Nyle-ai/math.nyle.ai/pull/789) | 2026-07-23 | open | Missing target history: serve exact requested ranges |
| [#791](https://github.com/Nyle-ai/math.nyle.ai/pull/791) | 2026-07-23 | merged | Fix product-launch agent context version allocation |
| [#792](https://github.com/Nyle-ai/math.nyle.ai/pull/792) | 2026-07-23 | merged | Fix Insights: filter Market and Total by sales channel |
| [#793](https://github.com/Nyle-ai/math.nyle.ai/pull/793) | 2026-07-23 | open | Missing target history: ClickHouse materialization replacement |
| [#794](https://github.com/Nyle-ai/math.nyle.ai/pull/794) | 2026-07-23 | open | CPO chatbot: integrate Product Launch with threaded workspace |
| [#795](https://github.com/Nyle-ai/math.nyle.ai/pull/795) | 2026-07-23 | merged | Insights: allow 15-minute deep-research completions |
| [#796](https://github.com/Nyle-ai/math.nyle.ai/pull/796) | 2026-07-24 | merged | Fix product-launch identifiers to use unified UUIDs |
| [#797](https://github.com/Nyle-ai/math.nyle.ai/pull/797) | 2026-07-24 | merged | refactor(product-launch): reduce typed workflow boundaries |
| [#799](https://github.com/Nyle-ai/math.nyle.ai/pull/799) | 2026-07-24 | closed | Staging: use unified UUIDs for product launches |
| [#800](https://github.com/Nyle-ai/math.nyle.ai/pull/800) | 2026-07-24 | merged | Fix cached search-query-performance corrupting Pydantic models (Google SQP 500s) |
| [#801](https://github.com/Nyle-ai/math.nyle.ai/pull/801) | 2026-07-24 | open | Nyle Team: standalone threaded assistant + multi-agent room |
| [#802](https://github.com/Nyle-ai/math.nyle.ai/pull/802) | 2026-07-24 | merged | feat: add initial_investment product metric (launch CapEx) |
| [#803](https://github.com/Nyle-ai/math.nyle.ai/pull/803) | 2026-07-25 | merged | feat(product-launch): dated per-month initial_investment capital stream |
| [#804](https://github.com/Nyle-ai/math.nyle.ai/pull/804) | 2026-07-25 | merged | Product Launch: SERP-sourced competitors + review-scrape write path &amp; retry fixes |
| [#805](https://github.com/Nyle-ai/math.nyle.ai/pull/805) | 2026-07-25 | merged | ds: weekly per-user active-country revenue-share snapshot |
| [#806](https://github.com/Nyle-ai/math.nyle.ai/pull/806) | 2026-07-25 | merged | hotfix: switch deep-research/product-launch models qwen/qwen3.7-max → xiaomi/mimo-v2.5-pro |
| [#807](https://github.com/Nyle-ai/math.nyle.ai/pull/807) | 2026-07-25 | closed | feat(llm): add LLMSearchService for web-grounded research with citations |
| [#808](https://github.com/Nyle-ai/math.nyle.ai/pull/808) | 2026-07-25 | closed | feat(product-launch): run technical research on DeepSeek + web search instead of Perplexity Sonar |
| [#809](https://github.com/Nyle-ai/math.nyle.ai/pull/809) | 2026-07-26 | closed | Product launch: debloat and refactoring plan |
| [#810](https://github.com/Nyle-ai/math.nyle.ai/pull/810) | 2026-07-26 | merged | Product launch: rename universes to sets |
| [#812](https://github.com/Nyle-ai/math.nyle.ai/pull/812) | 2026-07-26 | closed | Product launch: plan default purchase-intent expansion |
| [#813](https://github.com/Nyle-ai/math.nyle.ai/pull/813) | 2026-07-26 | merged | Product launch: default purchase-intent expansion |
| [#814](https://github.com/Nyle-ai/math.nyle.ai/pull/814) | 2026-07-26 | closed | Product launch: retain incremental technical handoff progress |
| [#815](https://github.com/Nyle-ai/math.nyle.ai/pull/815) | 2026-07-27 | merged | refactor(ds): type Product Launch test contracts |
| [#816](https://github.com/Nyle-ai/math.nyle.ai/pull/816) | 2026-07-27 | merged | test(ds): validate purchase intent expansion end to end |
| [#817](https://github.com/Nyle-ai/math.nyle.ai/pull/817) | 2026-07-27 | closed | Experiment: bounded Product Launch configurator |
| [#818](https://github.com/Nyle-ai/math.nyle.ai/pull/818) | 2026-07-27 | merged | Fix Product Launch cached evidence and intent briefs |
| [#819](https://github.com/Nyle-ai/math.nyle.ai/pull/819) | 2026-07-27 | closed | Fix Insights to reuse strict AdChannel enum |
| [#820](https://github.com/Nyle-ai/math.nyle.ai/pull/820) | 2026-07-27 | merged | Fix Insights to reuse strict AdChannel enum |
| [#822](https://github.com/Nyle-ai/math.nyle.ai/pull/822) | 2026-07-27 | merged | research(ds): evaluate Product Launch value-added market model |
| [#823](https://github.com/Nyle-ai/math.nyle.ai/pull/823) | 2026-07-27 | merged | LLM: add bounded tool-call argument repair service |
| [#824](https://github.com/Nyle-ai/math.nyle.ai/pull/824) | 2026-07-27 | closed | Product launch: reuse persisted intent briefs on retry |
| [#828](https://github.com/Nyle-ai/math.nyle.ai/pull/828) | 2026-07-27 | merged | LLM: add bounded incremental tool-call repair |
| [#829](https://github.com/Nyle-ai/math.nyle.ai/pull/829) | 2026-07-27 | merged | LLM: return tool-call repair telemetry |
| [#830](https://github.com/Nyle-ai/math.nyle.ai/pull/830) | 2026-07-27 | merged | Standardize API and internal channel types on shared enums |
| [#831](https://github.com/Nyle-ai/math.nyle.ai/pull/831) | 2026-07-27 | merged | Insights: survive one missed weekly generation |
| [#832](https://github.com/Nyle-ai/math.nyle.ai/pull/832) | 2026-07-27 | merged | LLM: require documented repair schemas |
| [#833](https://github.com/Nyle-ai/math.nyle.ai/pull/833) | 2026-07-27 | closed | Product Launch: recalculate review growth after category scrape |
| [#834](https://github.com/Nyle-ai/math.nyle.ai/pull/834) | 2026-07-27 | merged | Product Launch: transfer split handoffs and bounded configurator |
| [#835](https://github.com/Nyle-ai/math.nyle.ai/pull/835) | 2026-07-28 | merged | Products: resolve unified IDs and Shopify SKUs in batch |
| [#836](https://github.com/Nyle-ai/math.nyle.ai/pull/836) | 2026-07-28 | merged | Product Launch: add context diagnostics and preserve post-technical state |
| [#837](https://github.com/Nyle-ai/math.nyle.ai/pull/837) | 2026-07-28 | closed | feat(product-launch): add reciprocal agent dialogue |
| [#839](https://github.com/Nyle-ai/math.nyle.ai/pull/839) | 2026-07-28 | closed | research(ds): test Product Launch market-gap discovery |
| [#840](https://github.com/Nyle-ai/math.nyle.ai/pull/840) | 2026-07-28 | merged | Assistant: import pasted supplier COGS through shared persistence |
| [#841](https://github.com/Nyle-ai/math.nyle.ai/pull/841) | 2026-07-28 | merged | Channels: separate public and backend compatibility enums |
| [#842](https://github.com/Nyle-ai/math.nyle.ai/pull/842) | 2026-07-28 | closed | research(ds): hand market gaps to technical investigation |
| [#843](https://github.com/Nyle-ai/math.nyle.ai/pull/843) | 2026-07-28 | merged | research(product-launch): deterministic portfolio experiment |
| [#844](https://github.com/Nyle-ai/math.nyle.ai/pull/844) | 2026-07-29 | merged | Product Launch: repair semantic tool-validation failures |
| [#848](https://github.com/Nyle-ai/math.nyle.ai/pull/848) | 2026-07-29 | merged | Promote assistant supplier COGS import to staging |
| [#849](https://github.com/Nyle-ai/math.nyle.ai/pull/849) | 2026-07-29 | merged | Promote assistant supplier COGS import to master |
| [#851](https://github.com/Nyle-ai/math.nyle.ai/pull/851) | 2026-07-29 | merged | Math: bump version for supplier COGS deployment |
| [#854](https://github.com/Nyle-ai/math.nyle.ai/pull/854) | 2026-07-30 | open | fix(products): keep development imports visible without metrics |
| [#858](https://github.com/Nyle-ai/math.nyle.ai/pull/858) | 2026-07-30 | merged | Product Launch: require exact owned category paths |
| [#862](https://github.com/Nyle-ai/math.nyle.ai/pull/862) | 2026-07-31 | merged | Products: show development supplier imports in V3 catalog |
| [#870](https://github.com/Nyle-ai/math.nyle.ai/pull/870) | 2026-07-31 | open | Auth: keep owned catalogs out of demo mode |
| [#871](https://github.com/Nyle-ai/math.nyle.ai/pull/871) | 2026-07-31 | open | fix(products): support supplier products without external identifiers |
| [#885](https://github.com/Nyle-ai/math.nyle.ai/pull/885) | 2026-08-03 | closed | Product Launch: fix category selector identity and evidence |
| [#898](https://github.com/Nyle-ai/math.nyle.ai/pull/898) | 2026-08-04 | merged | Notifications: add downloadable report contract |
| [#901](https://github.com/Nyle-ai/math.nyle.ai/pull/901) | 2026-08-04 | open | Product Launch: transfer deterministic recommendation pipeline |
| [#904](https://github.com/Nyle-ai/math.nyle.ai/pull/904) | 2026-08-04 | closed | fix(product-launch): import reviewed InoPro demo forecast |
| [#907](https://github.com/Nyle-ai/math.nyle.ai/pull/907) | 2026-08-05 | open | feat: add rich assistant response blocks |
| [#909](https://github.com/Nyle-ai/math.nyle.ai/pull/909) | 2026-08-06 | merged | LLM: tool-call repair — sync #775 service + deterministic lexical alignment &amp; distinctness validation |
| [#910](https://github.com/Nyle-ai/math.nyle.ai/pull/910) | 2026-08-06 | merged | Sync schemas branch with develop: channels, products, notifications, assistant (replays #801 + #907) |
| [#911](https://github.com/Nyle-ai/math.nyle.ai/pull/911) | 2026-08-07 | open | LLM feature extraction: standalone per-category service (stacked on #901) |
| [#914](https://github.com/Nyle-ai/math.nyle.ai/pull/914) | 2026-08-10 | open | fix(ds): relevance hydration staged AsinSight -&gt; organic_rank SERP fallback |
| [#921](https://github.com/Nyle-ai/math.nyle.ai/pull/921) | 2026-08-11 | merged | refactor(ds): split storage/clickhouse.py into domain modules |
| [#929](https://github.com/Nyle-ai/math.nyle.ai/pull/929) | 2026-08-12 | open | feat(product-launch-team-view): stream Product Launch stages into the Nyle Team room |
| [#956](https://github.com/Nyle-ai/math.nyle.ai/pull/956) | 2026-08-17 | merged | fix(assistant): keep frontend codegen total across WS frames, tools, and history |
| [#971](https://github.com/Nyle-ai/math.nyle.ai/pull/971) | 2026-08-20 | merged | fix(insights): render research PDFs from JSON instead of markdown |
| [#972](https://github.com/Nyle-ai/math.nyle.ai/pull/972) | 2026-08-20 | merged | feat(llm): retry failed tool-call repair with original agent context |
| [#973](https://github.com/Nyle-ai/math.nyle.ai/pull/973) | 2026-08-20 | merged | feat(assistant): Agent Plan header with unique suggested_actions |
| [#975](https://github.com/Nyle-ai/math.nyle.ai/pull/975) | 2026-08-21 | open | feat(llm): opt out of lexical repair for runtime closed ID sets |
| [#976](https://github.com/Nyle-ai/math.nyle.ai/pull/976) | 2026-08-21 | merged | fix(assistant): strip Gemini tool-call signatures before serving history |
| [#1055](https://github.com/Nyle-ai/math.nyle.ai/pull/1055) | 2026-09-28 | open | fix(customer-relevance-profile): own eligible-user discovery, drop product-launch import |
| [#1059](https://github.com/Nyle-ai/math.nyle.ai/pull/1059) | 2026-09-29 | merged | feat(product-launch): serve PD parent / PVD child families in the products list |
| [#1060](https://github.com/Nyle-ai/math.nyle.ai/pull/1060) | 2026-09-29 | merged | release: staging → master (product-launch serving path #1059) |
| [#1073](https://github.com/Nyle-ai/math.nyle.ai/pull/1073) | 2026-10-03 | open | chore(dev): make the forecasting (ds) stack opt-in locally |
| [#1758](https://github.com/Nyle-ai/math.nyle.ai/pull/1758) | 2026-11-23 | merged | fix(products): read launch review bases from the unified grain |
| [#1810](https://github.com/Nyle-ai/math.nyle.ai/pull/1810) | 2026-11-27 | merged | Product Launch: redo docs and manual workbook |
| [#1812](https://github.com/Nyle-ai/math.nyle.ai/pull/1812) | 2026-11-27 | open | Product Launch: production transfer |

</details>

<details>
<summary><b>Nyle-ai/Nyle_Frontend</b> — 12 PRs (2 merged, 10 closed), 2026-05-03 → 2026-05-15</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#1086](https://github.com/Nyle-ai/Nyle_Frontend/pull/1086) | 2026-05-03 | closed | Task Manager API foundation: frontend plumbing for backend lifecycle tasks |
| [#1087](https://github.com/Nyle-ai/Nyle_Frontend/pull/1087) | 2026-05-03 | closed | B2B pricing and bulk discount task: frontend plumbing |
| [#1088](https://github.com/Nyle-ai/Nyle_Frontend/pull/1088) | 2026-05-03 | closed | Promotion and deal tasks: frontend plumbing |
| [#1089](https://github.com/Nyle-ai/Nyle_Frontend/pull/1089) | 2026-05-03 | closed | Listing media tasks: frontend plumbing |
| [#1090](https://github.com/Nyle-ai/Nyle_Frontend/pull/1090) | 2026-05-03 | closed | Subscribe &amp; Save enrollment: frontend plumbing |
| [#1091](https://github.com/Nyle-ai/Nyle_Frontend/pull/1091) | 2026-05-03 | closed | Sponsored Display recommendations: frontend plumbing |
| [#1092](https://github.com/Nyle-ai/Nyle_Frontend/pull/1092) | 2026-05-03 | closed | Seller feedback task: frontend plumbing |
| [#1093](https://github.com/Nyle-ai/Nyle_Frontend/pull/1093) | 2026-05-05 | closed | Promotion and deal tasks: what-if task handoff |
| [#1095](https://github.com/Nyle-ai/Nyle_Frontend/pull/1095) | 2026-05-05 | closed | Implement Super Gantt frontend |
| [#1109](https://github.com/Nyle-ai/Nyle_Frontend/pull/1109) | 2026-05-14 | merged | Hotfix SQP relevance columns |
| [#1111](https://github.com/Nyle-ai/Nyle_Frontend/pull/1111) | 2026-05-14 | merged | Add feature-flagged Ad Sales placements table |
| [#1115](https://github.com/Nyle-ai/Nyle_Frontend/pull/1115) | 2026-05-15 | closed | Add feature-flagged Ad Sales placements table |

</details>

**Nyle-ai/utils.nyle.ai** — no PRs authored by this account.

### RunAudit

393 PRs. Repositories are listed in the order they are configured in the generator.

<details>
<summary><b>RunAudit/runaudit</b> — 225 PRs (217 merged, 4 open, 4 closed), 2026-09-17 → 2026-12-02</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#50](https://github.com/RunAudit/runaudit/pull/50) | 2026-09-17 | merged | Add generated ISACA glossary reference corpus |
| [#51](https://github.com/RunAudit/runaudit/pull/51) | 2026-09-17 | merged | ci: path-gate docker-build and OWASP so docs-only PRs skip them |
| [#52](https://github.com/RunAudit/runaudit/pull/52) | 2026-09-17 | merged | Phase 1: glossary from the IIA and ISACA corpora; founder pack out of docs/ |
| [#62](https://github.com/RunAudit/runaudit/pull/62) | 2026-10-06 | merged | Migrate apps/frontend to Tailwind CSS v4 |
| [#64](https://github.com/RunAudit/runaudit/pull/64) | 2026-10-06 | merged | Fieldwork hub demo: header nav, formatting, and terminology |
| [#65](https://github.com/RunAudit/runaudit/pull/65) | 2026-10-07 | merged | Tidy docs into the Placis model: feature-nested docs + code, glossary renames, docs gates |
| [#66](https://github.com/RunAudit/runaudit/pull/66) | 2026-10-07 | merged | Audit navigation redesign: cloud review page and fieldwork nav |
| [#67](https://github.com/RunAudit/runaudit/pull/67) | 2026-10-07 | merged | Fix docs links broken by the feature-tree restructure |
| [#68](https://github.com/RunAudit/runaudit/pull/68) | 2026-10-07 | merged | Deploy the demo shell to S3 + CloudFront on push |
| [#69](https://github.com/RunAudit/runaudit/pull/69) | 2026-10-10 | closed | Add a project-scoped Linear MCP config |
| [#70](https://github.com/RunAudit/runaudit/pull/70) | 2026-10-11 | merged | Add a develop to staging pipeline (single-host staging on staging.runaudit.dev) |
| [#71](https://github.com/RunAudit/runaudit/pull/71) | 2026-10-11 | merged | Make Python lint/format blocking; clear the ruff autofix backlog |
| [#72](https://github.com/RunAudit/runaudit/pull/72) | 2026-10-11 | merged | Persist timestamps as timezone-aware UTC (timestamptz) |
| [#73](https://github.com/RunAudit/runaudit/pull/73) | 2026-10-11 | merged | Publish the demo from develop instead of main |
| [#74](https://github.com/RunAudit/runaudit/pull/74) | 2026-10-12 | merged | Add storage-shape rules to persistence conventions |
| [#75](https://github.com/RunAudit/runaudit/pull/75) | 2026-10-12 | merged | Fix demo workbench width jump and status badge position |
| [#76](https://github.com/RunAudit/runaudit/pull/76) | 2026-10-12 | merged | Keep the demo deploy in sync by owning the OIDC role from develop |
| [#77](https://github.com/RunAudit/runaudit/pull/77) | 2026-10-12 | merged | Fix StagingStack ingress rule description rejected by EC2 |
| [#78](https://github.com/RunAudit/runaudit/pull/78) | 2026-10-12 | merged | Fix staging: MinIO AIStor object store and the api image entrypoint |
| [#79](https://github.com/RunAudit/runaudit/pull/79) | 2026-10-12 | merged | Retire document editing (the mislabelled remediation feature) |
| [#80](https://github.com/RunAudit/runaudit/pull/80) | 2026-10-14 | merged | Scope CI and CD to the images and stacks a change affects |
| [#81](https://github.com/RunAudit/runaudit/pull/81) | 2026-10-14 | merged | Require the full feature-init doc set in the docs gate |
| [#82](https://github.com/RunAudit/runaudit/pull/82) | 2026-10-14 | merged | Record the feature delivery sequence in the development principles |
| [#83](https://github.com/RunAudit/runaudit/pull/83) | 2026-10-14 | merged | Treat feature containers as README-only in the docs gate |
| [#84](https://github.com/RunAudit/runaudit/pull/84) | 2026-10-14 | merged | Audit navigation: read contract, objective feature, single-screen creation |
| [#85](https://github.com/RunAudit/runaudit/pull/85) | 2026-10-14 | merged | Give the audit objective its ADR (drop the ratchet key) |
| [#86](https://github.com/RunAudit/runaudit/pull/86) | 2026-10-14 | merged | Give audit navigation its ADR and file-trees |
| [#87](https://github.com/RunAudit/runaudit/pull/87) | 2026-10-14 | merged | Unify the demo's typography onto one closed text scale |
| [#88](https://github.com/RunAudit/runaudit/pull/88) | 2026-10-14 | merged | Base deploy change detection on the pushed branch, not the default branch |
| [#89](https://github.com/RunAudit/runaudit/pull/89) | 2026-10-14 | merged | Model auditee contacts on the audit and use them as evidence-request recipients |
| [#90](https://github.com/RunAudit/runaudit/pull/90) | 2026-10-14 | merged | Workbench observation model: docs and demo prototype (incomplete) |
| [#91](https://github.com/RunAudit/runaudit/pull/91) | 2026-10-14 | merged | Observations: the demo findings view becomes the read-only observations view |
| [#93](https://github.com/RunAudit/runaudit/pull/93) | 2026-10-15 | merged | Audit navigation: port the tool map into the frontend and backend |
| [#94](https://github.com/RunAudit/runaudit/pull/94) | 2026-10-15 | merged | Docs gates: a persistence-shape ratchet so no new payload or freeform dict debt lands |
| [#95](https://github.com/RunAudit/runaudit/pull/95) | 2026-10-15 | merged | Audit forms: Save and Save &amp; continue at the foot of every form |
| [#96](https://github.com/RunAudit/runaudit/pull/96) | 2026-10-15 | merged | Never say bare hub; say fieldwork hub |
| [#98](https://github.com/RunAudit/runaudit/pull/98) | 2026-10-15 | merged | Reset demo state on each build and gate the demo in CI |
| [#99](https://github.com/RunAudit/runaudit/pull/99) | 2026-10-15 | merged | Workbench: per-control run/re-run and field-level apply |
| [#100](https://github.com/RunAudit/runaudit/pull/100) | 2026-10-15 | merged | New audit: merge defaults into stale drafts on restore |
| [#101](https://github.com/RunAudit/runaudit/pull/101) | 2026-10-15 | merged | docs: turn on the pytest side of the testing contract |
| [#102](https://github.com/RunAudit/runaudit/pull/102) | 2026-10-15 | merged | docs+code: the preparer signs off a work paper; review is the reviewer's optional act |
| [#103](https://github.com/RunAudit/runaudit/pull/103) | 2026-10-16 | merged | tests: implement 57 missing route HappyPaths and shrink the test ratchet |
| [#104](https://github.com/RunAudit/runaudit/pull/104) | 2026-10-16 | merged | Remove embeddings, pgvector, and the legacy gap-analysis reader |
| [#105](https://github.com/RunAudit/runaudit/pull/105) | 2026-10-16 | merged | Fieldwork: manual work papers, the AI observation layer, the workbench, and observations |
| [#106](https://github.com/RunAudit/runaudit/pull/106) | 2026-10-16 | merged | Audit navigation: stop the guard flashing "locked" while the map refetches |
| [#107](https://github.com/RunAudit/runaudit/pull/107) | 2026-10-16 | merged | Fix CI worker package name after the rename |
| [#108](https://github.com/RunAudit/runaudit/pull/108) | 2026-10-16 | merged | Skip controls-only preload when the seed is already present |
| [#109](https://github.com/RunAudit/runaudit/pull/109) | 2026-10-16 | merged | Administration: the feature spec, technical audit, and the demo screens |
| [#110](https://github.com/RunAudit/runaudit/pull/110) | 2026-10-16 | merged | Preload applies the Alembic revisions on every run |
| [#111](https://github.com/RunAudit/runaudit/pull/111) | 2026-10-16 | merged | Clerk: verify session tokens through the vendor SDK |
| [#112](https://github.com/RunAudit/runaudit/pull/112) | 2026-10-16 | merged | Evidence: a testing stage per document (upload zones, classified supplies, moves) |
| [#113](https://github.com/RunAudit/runaudit/pull/113) | 2026-10-16 | merged | Administration: firm directory, audit access, and dashboard archive |
| [#115](https://github.com/RunAudit/runaudit/pull/115) | 2026-10-17 | merged | Follow-up: manual evidence-request workflow |
| [#118](https://github.com/RunAudit/runaudit/pull/118) | 2026-10-19 | merged | Release: develop -&gt; main (2026-10-19) |
| [#119](https://github.com/RunAudit/runaudit/pull/119) | 2026-10-19 | merged | Skip the staging smoke test until DNS resolves |
| [#123](https://github.com/RunAudit/runaudit/pull/123) | 2026-10-22 | merged | Name the icon-only controls and check them in CI |
| [#124](https://github.com/RunAudit/runaudit/pull/124) | 2026-10-23 | merged | Keep the people list stable and refresh the stale browser specs |
| [#125](https://github.com/RunAudit/runaudit/pull/125) | 2026-10-23 | merged | Add demo-first and typed-code rules to AGENTS.md |
| [#126](https://github.com/RunAudit/runaudit/pull/126) | 2026-10-23 | merged | Stop control-test polling when an audit has no active runs |
| [#127](https://github.com/RunAudit/runaudit/pull/127) | 2026-10-23 | merged | Migrate orchestration to Hatchet |
| [#128](https://github.com/RunAudit/runaudit/pull/128) | 2026-10-23 | merged | Restore the silver eval corpus generator |
| [#129](https://github.com/RunAudit/runaudit/pull/129) | 2026-10-23 | merged | Drop the CI aggregator job |
| [#130](https://github.com/RunAudit/runaudit/pull/130) | 2026-10-23 | merged | Collapse the Python test matrix into one job |
| [#131](https://github.com/RunAudit/runaudit/pull/131) | 2026-10-23 | merged | Keep the evidence-wait unit tests off Postgres |
| [#132](https://github.com/RunAudit/runaudit/pull/132) | 2026-10-23 | merged | Give the accessibility route walks separate budgets |
| [#133](https://github.com/RunAudit/runaudit/pull/133) | 2026-10-23 | merged | Restore the silver eval corpus generator |
| [#134](https://github.com/RunAudit/runaudit/pull/134) | 2026-10-23 | merged | Bound the backend CI package install and drop Tesseract |
| [#135](https://github.com/RunAudit/runaudit/pull/135) | 2026-10-23 | merged | Make the LibreOffice CI install best-effort |
| [#136](https://github.com/RunAudit/runaudit/pull/136) | 2026-10-23 | merged | Port evidence requests and consolidate the Evidence page |
| [#137](https://github.com/RunAudit/runaudit/pull/137) | 2026-10-23 | merged | Record CI speed and flakiness as an action point |
| [#138](https://github.com/RunAudit/runaudit/pull/138) | 2026-10-23 | merged | Skip the PDF export tests when LibreOffice is absent |
| [#139](https://github.com/RunAudit/runaudit/pull/139) | 2026-10-23 | merged | Cache CI packages and browsers, pin the runner image |
| [#140](https://github.com/RunAudit/runaudit/pull/140) | 2026-10-23 | merged | Fold static checks into change detection; trim demo E2E |
| [#141](https://github.com/RunAudit/runaudit/pull/141) | 2026-10-23 | merged | Cache the pinned actionlint binary |
| [#142](https://github.com/RunAudit/runaudit/pull/142) | 2026-10-23 | merged | Generate criteria for the seven restored ISO controls |
| [#143](https://github.com/RunAudit/runaudit/pull/143) | 2026-10-23 | merged | Cut the audit read path's per-query schema work |
| [#144](https://github.com/RunAudit/runaudit/pull/144) | 2026-10-23 | merged | Gate integration tests on the members they exercise |
| [#145](https://github.com/RunAudit/runaudit/pull/145) | 2026-10-23 | merged | Reuse the resolved audit access on navigation reads |
| [#146](https://github.com/RunAudit/runaudit/pull/146) | 2026-10-23 | merged | Move the Trivy scan off PRs to a weekly image scan |
| [#147](https://github.com/RunAudit/runaudit/pull/147) | 2026-10-23 | merged | Remove the manual-QA browser shards |
| [#148](https://github.com/RunAudit/runaudit/pull/148) | 2026-10-23 | merged | Retire the redundant Swagger UI service |
| [#149](https://github.com/RunAudit/runaudit/pull/149) | 2026-10-23 | merged | Tighten CI permissions, secrets, and shell |
| [#150](https://github.com/RunAudit/runaudit/pull/150) | 2026-10-23 | merged | Resolve the docker matrix from the plan; share the LibreOffice install |
| [#151](https://github.com/RunAudit/runaudit/pull/151) | 2026-10-23 | merged | Show two-stage coverage on the dashboard audit card |
| [#152](https://github.com/RunAudit/runaudit/pull/152) | 2026-10-23 | merged | Make env_up work from any worktree, with safe reload |
| [#153](https://github.com/RunAudit/runaudit/pull/153) | 2026-10-23 | merged | Upgrade runtimes and dependencies to current releases |
| [#154](https://github.com/RunAudit/runaudit/pull/154) | 2026-10-23 | merged | Replace mdformat with rumdl |
| [#155](https://github.com/RunAudit/runaudit/pull/155) | 2026-10-24 | merged | Fix env doctor sync check and stale venv error |
| [#156](https://github.com/RunAudit/runaudit/pull/156) | 2026-10-24 | merged | Fix frontend chunking regression under Vite 8 |
| [#157](https://github.com/RunAudit/runaudit/pull/157) | 2026-10-24 | merged | Rename the integration stack profile to integration-test |
| [#158](https://github.com/RunAudit/runaudit/pull/158) | 2026-10-24 | merged | Make worktree env_up resolve shared venv and node_modules safely |
| [#159](https://github.com/RunAudit/runaudit/pull/159) | 2026-10-24 | merged | Fix evidence refresh, PDF ingestion crash, and failed-run visibility |
| [#160](https://github.com/RunAudit/runaudit/pull/160) | 2026-10-24 | merged | Scope uv caches by sync set and seed develop/main |
| [#161](https://github.com/RunAudit/runaudit/pull/161) | 2026-10-24 | merged | Fix evidences, fieldwork, and reports: uploads, AI output, work-paper conclusions, sign-off, presentation |
| [#162](https://github.com/RunAudit/runaudit/pull/162) | 2026-10-24 | merged | Fall back to the develop node_modules when the checkout tree is incomplete |
| [#163](https://github.com/RunAudit/runaudit/pull/163) | 2026-10-24 | merged | Retire the fast/standard control-test choice and run every test on the whole corpus |
| [#164](https://github.com/RunAudit/runaudit/pull/164) | 2026-10-24 | merged | Audit details: land creation on the overview, not the objective |
| [#165](https://github.com/RunAudit/runaudit/pull/165) | 2026-10-24 | merged | Show and download the supplied file, not its Markdown reading copy |
| [#166](https://github.com/RunAudit/runaudit/pull/166) | 2026-10-24 | merged | Reload once when a stale chunk fails to load |
| [#167](https://github.com/RunAudit/runaudit/pull/167) | 2026-10-25 | closed | Reviewer functionality: production implementation |
| [#168](https://github.com/RunAudit/runaudit/pull/168) | 2026-10-25 | merged | Build images on PRs only when the image definition changes |
| [#169](https://github.com/RunAudit/runaudit/pull/169) | 2026-10-25 | merged | Follow-up: keep queue due and overdue marks inside their field |
| [#192](https://github.com/RunAudit/runaudit/pull/192) | 2026-10-26 | merged | Dependabot: open dependency PRs against develop, not main |
| [#193](https://github.com/RunAudit/runaudit/pull/193) | 2026-10-26 | merged | Frontend: Biome for formatting, import order, and lint |
| [#194](https://github.com/RunAudit/runaudit/pull/194) | 2026-10-26 | merged | Add startup checks for model provider credentials |
| [#195](https://github.com/RunAudit/runaudit/pull/195) | 2026-10-26 | merged | Skip the Biome reformat in git blame |
| [#196](https://github.com/RunAudit/runaudit/pull/196) | 2026-10-26 | merged | Demo: Biome for formatting and import order |
| [#197](https://github.com/RunAudit/runaudit/pull/197) | 2026-10-26 | merged | Evidences: keep run action in sync with evidence changes |
| [#198](https://github.com/RunAudit/runaudit/pull/198) | 2026-10-26 | merged | Remove redundant counters from the audit UI |
| [#199](https://github.com/RunAudit/runaudit/pull/199) | 2026-10-26 | merged | Pin the CDK CLI to a release that reads the current cloud assembly |
| [#201](https://github.com/RunAudit/runaudit/pull/201) | 2026-10-26 | merged | One tooltip style; explain the greyed-out follow-up Request evidence |
| [#202](https://github.com/RunAudit/runaudit/pull/202) | 2026-10-26 | merged | Follow-up: evidence requests need a complete definition; Request evidence dialog fixes |
| [#203](https://github.com/RunAudit/runaudit/pull/203) | 2026-10-26 | merged | Disabled controls: offer the fix in the one tooltip |
| [#204](https://github.com/RunAudit/runaudit/pull/204) | 2026-10-26 | merged | Disabled controls: explain review and workbench actions |
| [#205](https://github.com/RunAudit/runaudit/pull/205) | 2026-10-26 | merged | Follow-up: port the reviewed frontend into the production app |
| [#206](https://github.com/RunAudit/runaudit/pull/206) | 2026-10-26 | merged | Evidences and fieldwork debug round: run-state fixes and bounded agent loops |
| [#207](https://github.com/RunAudit/runaudit/pull/207) | 2026-10-26 | merged | Reviewer functionality: production implementation |
| [#208](https://github.com/RunAudit/runaudit/pull/208) | 2026-10-27 | merged | Release: develop -&gt; main (2026-10-27) |
| [#223](https://github.com/RunAudit/runaudit/pull/223) | 2026-10-27 | merged | CI: a merge to main deploys production without a reviewer gate |
| [#226](https://github.com/RunAudit/runaudit/pull/226) | 2026-10-27 | merged | CI: a merge to main deploys production without a reviewer gate |
| [#227](https://github.com/RunAudit/runaudit/pull/227) | 2026-10-27 | merged | Frontend: keep reviewer skeletons while reads are pending |
| [#228](https://github.com/RunAudit/runaudit/pull/228) | 2026-10-27 | merged | Preparers and Reviewers: profile pictures for everyone on the audit |
| [#229](https://github.com/RunAudit/runaudit/pull/229) | 2026-10-27 | merged | Reject env_up --reload from another checkout |
| [#230](https://github.com/RunAudit/runaudit/pull/230) | 2026-10-27 | merged | Demo: enforce accessible names in CI |
| [#231](https://github.com/RunAudit/runaudit/pull/231) | 2026-10-27 | merged | Let env_up --reload move the stack to another checkout |
| [#232](https://github.com/RunAudit/runaudit/pull/232) | 2026-10-28 | merged | RFI: group the control picker by framework and stop showing article ids |
| [#233](https://github.com/RunAudit/runaudit/pull/233) | 2026-10-28 | merged | Sync main into develop: restore the ancestry the 2026-10-27 squash broke |
| [#234](https://github.com/RunAudit/runaudit/pull/234) | 2026-10-28 | merged | Infrastructure: stop emitting the retired frontend log group (unbreaks every CDK deploy) |
| [#235](https://github.com/RunAudit/runaudit/pull/235) | 2026-10-28 | merged | Release: develop -&gt; main (2026-10-28) |
| [#236](https://github.com/RunAudit/runaudit/pull/236) | 2026-10-28 | merged | Serve the app, marketing, and portal on their own runaudit.ai hosts |
| [#237](https://github.com/RunAudit/runaudit/pull/237) | 2026-10-28 | merged | Fieldwork: count one work paper per control in the hub |
| [#238](https://github.com/RunAudit/runaudit/pull/238) | 2026-10-29 | merged | CI: remove Dependabot configuration |
| [#239](https://github.com/RunAudit/runaudit/pull/239) | 2026-10-29 | merged | Release: develop -&gt; main (2026-10-29) |
| [#240](https://github.com/RunAudit/runaudit/pull/240) | 2026-10-29 | merged | Merge main into develop after the 2026-10-28 release |
| [#241](https://github.com/RunAudit/runaudit/pull/241) | 2026-10-29 | merged | Browser notifications: send the audit-completion alert from a Hatchet task |
| [#242](https://github.com/RunAudit/runaudit/pull/242) | 2026-10-29 | merged | Treat concurrent organization provisioning as the existing row |
| [#243](https://github.com/RunAudit/runaudit/pull/243) | 2026-10-30 | merged | Docs: record the verified Resend records for runaudit.ai |
| [#244](https://github.com/RunAudit/runaudit/pull/244) | 2026-10-30 | merged | Write rows with one atomic upsert instead of delete-then-insert |
| [#245](https://github.com/RunAudit/runaudit/pull/245) | 2026-10-30 | merged | Route staging Bedrock through global inference profiles |
| [#246](https://github.com/RunAudit/runaudit/pull/246) | 2026-10-30 | merged | Docs: make production sign-up invite-only |
| [#247](https://github.com/RunAudit/runaudit/pull/247) | 2026-10-30 | merged | Avatars: keep Clerk's generated default out of the app |
| [#248](https://github.com/RunAudit/runaudit/pull/248) | 2026-10-30 | merged | Evidence request modal: fix long-name overflow and show per-field validation |
| [#249](https://github.com/RunAudit/runaudit/pull/249) | 2026-10-30 | merged | Evidence requests: look up the IS auditor and stop reporting failed emails as sent |
| [#250](https://github.com/RunAudit/runaudit/pull/250) | 2026-10-30 | merged | Control review: fix the running hatch's squares and broken stripes |
| [#251](https://github.com/RunAudit/runaudit/pull/251) | 2026-10-30 | merged | Copy: replace leaked control_test identifiers in user-facing text |
| [#252](https://github.com/RunAudit/runaudit/pull/252) | 2026-10-30 | merged | Demo: make the empty dashboard collaborative |
| [#253](https://github.com/RunAudit/runaudit/pull/253) | 2026-10-30 | merged | Docs: close finished action points in docs/todo |
| [#254](https://github.com/RunAudit/runaudit/pull/254) | 2026-10-30 | merged | Review: the footer's Next never opens a locked stage |
| [#255](https://github.com/RunAudit/runaudit/pull/255) | 2026-10-30 | merged | Header: show the user's name from 1280px outside fieldwork |
| [#256](https://github.com/RunAudit/runaudit/pull/256) | 2026-10-30 | merged | Infra: move the production database to db.t4g.medium |
| [#257](https://github.com/RunAudit/runaudit/pull/257) | 2026-10-30 | merged | Release: develop -&gt; main (2026-10-30) |
| [#258](https://github.com/RunAudit/runaudit/pull/258) | 2026-10-30 | merged | Merge main into develop after the 2026-10-29 release |
| [#259](https://github.com/RunAudit/runaudit/pull/259) | 2026-10-30 | merged | Grant the worker Textract access and let failed evidence be unlinked |
| [#260](https://github.com/RunAudit/runaudit/pull/260) | 2026-10-30 | merged | Preload: batch the seed, drop the per-row sleep, skip unchanged seeds |
| [#261](https://github.com/RunAudit/runaudit/pull/261) | 2026-10-30 | merged | Offer the reading copy on a cited scan, once a day |
| [#262](https://github.com/RunAudit/runaudit/pull/262) | 2026-10-30 | merged | Release: develop -&gt; main (2026-10-30) |
| [#264](https://github.com/RunAudit/runaudit/pull/264) | 2026-10-30 | merged | Merge main into develop after the 2026-10-30 release |
| [#265](https://github.com/RunAudit/runaudit/pull/265) | 2026-10-30 | merged | Merge main into develop after the 2026-10-30 release (merge commit) |
| [#269](https://github.com/RunAudit/runaudit/pull/269) | 2026-11-04 | open | Move the web apps to one pnpm workspace on Vite+ |
| [#270](https://github.com/RunAudit/runaudit/pull/270) | 2026-11-06 | open | Specify the test suite's performance baseline and how to improve it |
| [#271](https://github.com/RunAudit/runaudit/pull/271) | 2026-11-06 | merged | Route production LLM calls through the EU-hosted Opper gateway |
| [#272](https://github.com/RunAudit/runaudit/pull/272) | 2026-11-06 | merged | Staging: give the host the Merge model key on every roll |
| [#273](https://github.com/RunAudit/runaudit/pull/273) | 2026-11-06 | merged | Release: develop -&gt; main (2026-11-06) |
| [#274](https://github.com/RunAudit/runaudit/pull/274) | 2026-11-07 | merged | Browser notifications: fix the first opt-in and wire staging keys |
| [#275](https://github.com/RunAudit/runaudit/pull/275) | 2026-11-07 | merged | Release: develop -&gt; main (2026-11-07) |
| [#276](https://github.com/RunAudit/runaudit/pull/276) | 2026-11-07 | closed | Async control-test runtime: per-call records, 402 surfacing, and partial jobs |
| [#277](https://github.com/RunAudit/runaudit/pull/277) | 2026-11-07 | merged | Notification centre: docs and demo |
| [#278](https://github.com/RunAudit/runaudit/pull/278) | 2026-11-07 | merged | Async control-test runtime: per-call records, 402 surfacing, and partial jobs |
| [#279](https://github.com/RunAudit/runaudit/pull/279) | 2026-11-07 | merged | Control test: retire the criterion read tool |
| [#280](https://github.com/RunAudit/runaudit/pull/280) | 2026-11-07 | merged | Control test: bound the fan-out and share the prompt corpus |
| [#281](https://github.com/RunAudit/runaudit/pull/281) | 2026-11-07 | merged | Control test: re-run failed checks at criterion granularity |
| [#282](https://github.com/RunAudit/runaudit/pull/282) | 2026-11-08 | merged | Notification centre: dispatcher, preferences, push, and email |
| [#283](https://github.com/RunAudit/runaudit/pull/283) | 2026-11-08 | merged | Fieldwork: stop re-testing signed-off controls and surface failed runs |
| [#284](https://github.com/RunAudit/runaudit/pull/284) | 2026-11-08 | merged | Persistence: replace every payload JSONB with typed columns and child tables |
| [#285](https://github.com/RunAudit/runaudit/pull/285) | 2026-11-08 | merged | refactor(persistence): split the handler SQL into per-area modules |
| [#286](https://github.com/RunAudit/runaudit/pull/286) | 2026-11-08 | closed | Docs: record the feature-owned SQL migration as an action point |
| [#287](https://github.com/RunAudit/runaudit/pull/287) | 2026-11-08 | merged | Fix staging auth DB resolution and the branched Alembic head |
| [#288](https://github.com/RunAudit/runaudit/pull/288) | 2026-11-08 | merged | Fieldwork hub: read only control-test jobs for the run strip |
| [#289](https://github.com/RunAudit/runaudit/pull/289) | 2026-11-08 | merged | Demo: stop toasting synchronous saves |
| [#290](https://github.com/RunAudit/runaudit/pull/290) | 2026-11-08 | merged | Deploy: require the internal service token and the upload-signing key |
| [#291](https://github.com/RunAudit/runaudit/pull/291) | 2026-11-08 | merged | Docs: match the notification copy rule to the shipped kinds |
| [#292](https://github.com/RunAudit/runaudit/pull/292) | 2026-11-08 | merged | fix(ui): keep typed text when clicking off a dialog |
| [#293](https://github.com/RunAudit/runaudit/pull/293) | 2026-11-08 | merged | Notification copy: end report notices with the company |
| [#294](https://github.com/RunAudit/runaudit/pull/294) | 2026-11-08 | merged | Release: develop -&gt; main (2026-11-08) |
| [#295](https://github.com/RunAudit/runaudit/pull/295) | 2026-11-08 | merged | Staging: deploy the host IAM surface without replacing the instance |
| [#296](https://github.com/RunAudit/runaudit/pull/296) | 2026-11-08 | merged | Hotfix: preload resolves the database URL from the RDS secret |
| [#297](https://github.com/RunAudit/runaudit/pull/297) | 2026-11-08 | merged | Hotfix: keep the database password when Alembic runs |
| [#298](https://github.com/RunAudit/runaudit/pull/298) | 2026-11-08 | merged | Hotfix: tolerate legacy date formats in the de-JSONB backfill |
| [#299](https://github.com/RunAudit/runaudit/pull/299) | 2026-11-08 | merged | Merge main into develop (2026-11-08 release) |
| [#300](https://github.com/RunAudit/runaudit/pull/300) | 2026-11-08 | merged | Audit creation: one capacity per person on Preparers and Reviewers |
| [#301](https://github.com/RunAudit/runaudit/pull/301) | 2026-11-08 | merged | Fieldwork: contain provider failures, pace retries, paint a partial run failed |
| [#302](https://github.com/RunAudit/runaudit/pull/302) | 2026-11-09 | merged | Release: fieldwork provider containment and retry policy |
| [#303](https://github.com/RunAudit/runaudit/pull/303) | 2026-11-09 | merged | Fieldwork: one failed unit never blocks the run |
| [#304](https://github.com/RunAudit/runaudit/pull/304) | 2026-11-09 | merged | Fieldwork: complete each control as one unit (ADR 22) |
| [#305](https://github.com/RunAudit/runaudit/pull/305) | 2026-11-09 | merged | Release: complete each control as one unit |
| [#306](https://github.com/RunAudit/runaudit/pull/306) | 2026-11-09 | merged | Fieldwork: give observation summaries an explicit stage |
| [#307](https://github.com/RunAudit/runaudit/pull/307) | 2026-11-09 | merged | Notifications: announce a run without waiting for its deck |
| [#308](https://github.com/RunAudit/runaudit/pull/308) | 2026-11-09 | merged | Fieldwork: fresh stage scans and a rerun confirmation past half the scope |
| [#309](https://github.com/RunAudit/runaudit/pull/309) | 2026-11-12 | merged | Report export: name the report provider on the worker |
| [#310](https://github.com/RunAudit/runaudit/pull/310) | 2026-11-13 | merged | Fieldwork: read a design criterion as a design requirement |
| [#311](https://github.com/RunAudit/runaudit/pull/311) | 2026-11-13 | merged | Evidence: repair a mis-encoded ti/tt glyph from its width |
| [#312](https://github.com/RunAudit/runaudit/pull/312) | 2026-11-13 | merged | Audit scope: keep the stored scope visible and name the run a save queues |
| [#313](https://github.com/RunAudit/runaudit/pull/313) | 2026-11-13 | merged | Fieldwork: name the control-test job input, not its payload |
| [#314](https://github.com/RunAudit/runaudit/pull/314) | 2026-11-13 | merged | Presentation: read work-paper conclusions and generate on request |
| [#315](https://github.com/RunAudit/runaudit/pull/315) | 2026-11-13 | merged | Audit access: an administrator keeps the assignment control in reviewer mode |
| [#316](https://github.com/RunAudit/runaudit/pull/316) | 2026-11-13 | merged | Dashboard: stop the audit card flickering between bars and the run progress |
| [#317](https://github.com/RunAudit/runaudit/pull/317) | 2026-11-13 | merged | Assignments: tell two people with the same name apart in the person pickers |
| [#318](https://github.com/RunAudit/runaudit/pull/318) | 2026-11-13 | merged | Fix report output: readable filename, auditor name, factual snapshot |
| [#319](https://github.com/RunAudit/runaudit/pull/319) | 2026-11-13 | merged | Release: develop -&gt; main (2026-11-13) |
| [#320](https://github.com/RunAudit/runaudit/pull/320) | 2026-11-13 | open | Reporting: director-facing narrative contract and typed report facts |
| [#321](https://github.com/RunAudit/runaudit/pull/321) | 2026-11-13 | open | Marketing: build the walkthrough from the product's own components |
| [#323](https://github.com/RunAudit/runaudit/pull/323) | 2026-11-16 | merged | Fieldwork: abstract control-test evidence and add the compliance test batch |
| [#324](https://github.com/RunAudit/runaudit/pull/324) | 2026-11-16 | merged | Criterion prompts: reviewed generation pass and complete criteria decomposition |
| [#325](https://github.com/RunAudit/runaudit/pull/325) | 2026-11-18 | merged | Cloud review: criterion cloud predicates and the cloud reading model |
| [#326](https://github.com/RunAudit/runaudit/pull/326) | 2026-11-18 | merged | Cloud review demo: the cloud reading becomes criterion evidence (design review) |
| [#327](https://github.com/RunAudit/runaudit/pull/327) | 2026-11-18 | merged | Interview evidence: transcripts are evidence for both testing stages (docs + demo) |
| [#328](https://github.com/RunAudit/runaudit/pull/328) | 2026-11-18 | merged | Demo vocabulary: gate rendered copy and demo identifiers on the glossary |
| [#329](https://github.com/RunAudit/runaudit/pull/329) | 2026-11-18 | merged | Cloud review: the terminal agent is v1, alongside the predicate engine |
| [#330](https://github.com/RunAudit/runaudit/pull/330) | 2026-11-18 | merged | Cloud review demo: one observations list, the criteria bar, and a progressive run |
| [#331](https://github.com/RunAudit/runaudit/pull/331) | 2026-11-19 | merged | Workbench: read the AI observation in the work paper's field order |
| [#332](https://github.com/RunAudit/runaudit/pull/332) | 2026-11-19 | merged | Fieldwork: give the control test the work paper and prior result |
| [#333](https://github.com/RunAudit/runaudit/pull/333) | 2026-11-19 | merged | Evidence requests and cloud review: read-only tokens through the portal |
| [#334](https://github.com/RunAudit/runaudit/pull/334) | 2026-11-19 | merged | Fieldwork: name the re-run action for incomplete controls |
| [#335](https://github.com/RunAudit/runaudit/pull/335) | 2026-11-19 | merged | Data handler: split the modules over 750 lines |
| [#338](https://github.com/RunAudit/runaudit/pull/338) | 2026-12-02 | merged | Release: blog author LinkedIn bylines |

</details>

<details>
<summary><b>RunAudit/runaudit-backend</b> — 37 PRs (29 merged, 6 open, 2 closed), 2026-04-13 → 2026-08-02</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#21](https://github.com/RunAudit/runaudit-backend/pull/21) | 2026-04-13 | open | [codex] Add ISO 27001 control audit experiment |
| [#22](https://github.com/RunAudit/runaudit-backend/pull/22) | 2026-04-26 | merged | Integration test guard: runaudit-backend |
| [#23](https://github.com/RunAudit/runaudit-backend/pull/23) | 2026-04-26 | merged | Analytics worker CLI evaluation: backend payload emission |
| [#24](https://github.com/RunAudit/runaudit-backend/pull/24) | 2026-04-26 | open | [codex] Railway runtime simplification: backend API |
| [#25](https://github.com/RunAudit/runaudit-backend/pull/25) | 2026-04-26 | merged | Repository quality gates: backend Ruff pre-commit |
| [#26](https://github.com/RunAudit/runaudit-backend/pull/26) | 2026-04-26 | open | [codex] Generate FastAPI OpenAPI contracts |
| [#27](https://github.com/RunAudit/runaudit-backend/pull/27) | 2026-04-26 | merged | Markdown-first document normalization: backend |
| [#28](https://github.com/RunAudit/runaudit-backend/pull/28) | 2026-04-26 | merged | Clerk auth boundary: backend verification |
| [#29](https://github.com/RunAudit/runaudit-backend/pull/29) | 2026-04-27 | closed | Clean stack integration: backend |
| [#30](https://github.com/RunAudit/runaudit-backend/pull/30) | 2026-04-28 | merged | Runtime settings centralization: backend API |
| [#31](https://github.com/RunAudit/runaudit-backend/pull/31) | 2026-04-28 | merged | Own evaluation job submission in backend |
| [#32](https://github.com/RunAudit/runaudit-backend/pull/32) | 2026-04-28 | merged | Clean stack integration: backend jobs, uploads, gates, and remediation APIs |
| [#33](https://github.com/RunAudit/runaudit-backend/pull/33) | 2026-06-07 | merged | Admin control gates: backend API |
| [#34](https://github.com/RunAudit/runaudit-backend/pull/34) | 2026-06-07 | closed | Audit report PDF and draft autosave backend |
| [#35](https://github.com/RunAudit/runaudit-backend/pull/35) | 2026-06-13 | merged | Document editing remediation: revisioned backend API and publish flow |
| [#36](https://github.com/RunAudit/runaudit-backend/pull/36) | 2026-06-13 | merged | Durable document storage: backend |
| [#37](https://github.com/RunAudit/runaudit-backend/pull/37) | 2026-06-13 | merged | Adopt structlog for backend logging |
| [#38](https://github.com/RunAudit/runaudit-backend/pull/38) | 2026-06-13 | merged | Fast mode one-shot: backend payload |
| [#39](https://github.com/RunAudit/runaudit-backend/pull/39) | 2026-06-13 | merged | Document remediation completion: grouped publish and affected reruns |
| [#40](https://github.com/RunAudit/runaudit-backend/pull/40) | 2026-06-14 | merged | CSF support: add framework reference profiles |
| [#41](https://github.com/RunAudit/runaudit-backend/pull/41) | 2026-06-14 | merged | Framework support: backend API contract updates |
| [#42](https://github.com/RunAudit/runaudit-backend/pull/42) | 2026-06-15 | open | Silver eval dataset system: eval runner auth lane |
| [#43](https://github.com/RunAudit/runaudit-backend/pull/43) | 2026-06-17 | open | Migrate backend orchestration to Hatchet workflows |
| [#44](https://github.com/RunAudit/runaudit-backend/pull/44) | 2026-06-17 | merged | Sort SOC 2 control tree by criteria order |
| [#45](https://github.com/RunAudit/runaudit-backend/pull/45) | 2026-06-20 | merged | Document source viewer: backend artifacts and PDF anchors |
| [#46](https://github.com/RunAudit/runaudit-backend/pull/46) | 2026-06-20 | merged | Browser push subscription API |
| [#47](https://github.com/RunAudit/runaudit-backend/pull/47) | 2026-06-20 | merged | Add LLM-backed audit report generation |
| [#48](https://github.com/RunAudit/runaudit-backend/pull/48) | 2026-06-21 | merged | Excel audit evidence: backend normalization and anchors |
| [#49](https://github.com/RunAudit/runaudit-backend/pull/49) | 2026-06-21 | merged | Backend spreadsheet viewer mode contract |
| [#50](https://github.com/RunAudit/runaudit-backend/pull/50) | 2026-06-21 | merged | Refresh backend data-handler lock |
| [#51](https://github.com/RunAudit/runaudit-backend/pull/51) | 2026-06-22 | merged | Document audit list evaluation lifecycle fields |
| [#52](https://github.com/RunAudit/runaudit-backend/pull/52) | 2026-06-23 | merged | Split audit dashboard and preload list endpoints |
| [#53](https://github.com/RunAudit/runaudit-backend/pull/53) | 2026-06-24 | merged | Centralize audit evaluation job submission |
| [#54](https://github.com/RunAudit/runaudit-backend/pull/54) | 2026-06-26 | open | Fix audit timeline display labels |
| [#55](https://github.com/RunAudit/runaudit-backend/pull/55) | 2026-07-04 | merged | Synthesize terminal job timeline events |
| [#56](https://github.com/RunAudit/runaudit-backend/pull/56) | 2026-07-05 | merged | Bump data-handler dashboard lifecycle fix |
| [#57](https://github.com/RunAudit/runaudit-backend/pull/57) | 2026-08-02 | merged | Audit workbench: typed API and report authority |

</details>

<details>
<summary><b>RunAudit/RunAudit_Frontend</b> — 40 PRs (33 merged, 5 open, 2 closed), 2026-04-20 → 2026-08-02</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#49](https://github.com/RunAudit/RunAudit_Frontend/pull/49) | 2026-04-20 | open | [codex] Add Clerk auth migration |
| [#50](https://github.com/RunAudit/RunAudit_Frontend/pull/50) | 2026-04-26 | open | Refresh frontend lockfile |
| [#51](https://github.com/RunAudit/RunAudit_Frontend/pull/51) | 2026-04-26 | closed | [codex] Railway runtime simplification: frontend |
| [#52](https://github.com/RunAudit/RunAudit_Frontend/pull/52) | 2026-04-26 | merged | Repository quality gates: frontend typecheck script |
| [#53](https://github.com/RunAudit/RunAudit_Frontend/pull/53) | 2026-04-26 | open | [codex] Generate OpenAPI frontend client |
| [#54](https://github.com/RunAudit/RunAudit_Frontend/pull/54) | 2026-04-26 | merged | Markdown-first document normalization: frontend |
| [#55](https://github.com/RunAudit/RunAudit_Frontend/pull/55) | 2026-04-26 | merged | Clerk auth boundary: frontend integration |
| [#56](https://github.com/RunAudit/RunAudit_Frontend/pull/56) | 2026-04-27 | closed | Clean stack integration: frontend |
| [#57](https://github.com/RunAudit/RunAudit_Frontend/pull/57) | 2026-04-28 | merged | Clean up frontend Portuguese copy |
| [#58](https://github.com/RunAudit/RunAudit_Frontend/pull/58) | 2026-04-28 | merged | Clean stack integration: Vite app, auditable evaluation UI, and document remediation |
| [#59](https://github.com/RunAudit/RunAudit_Frontend/pull/59) | 2026-06-07 | merged | Auditable gates pipeline: frontend |
| [#60](https://github.com/RunAudit/RunAudit_Frontend/pull/60) | 2026-06-07 | merged | Fix markdown evidence rendering and line numbers |
| [#61](https://github.com/RunAudit/RunAudit_Frontend/pull/61) | 2026-06-07 | merged | Admin control gates and draft autosave UI |
| [#62](https://github.com/RunAudit/RunAudit_Frontend/pull/62) | 2026-06-13 | merged | Document editing remediation: inline findings UI and patch review |
| [#63](https://github.com/RunAudit/RunAudit_Frontend/pull/63) | 2026-06-13 | merged | Frontend Vite TanStack migration |
| [#64](https://github.com/RunAudit/RunAudit_Frontend/pull/64) | 2026-06-13 | merged | Fast mode one-shot: frontend guard |
| [#65](https://github.com/RunAudit/RunAudit_Frontend/pull/65) | 2026-06-13 | merged | Document remediation completion: progress UI and affected reruns |
| [#66](https://github.com/RunAudit/RunAudit_Frontend/pull/66) | 2026-06-14 | merged | Kibo UI migration, AI chat, and audit workflow polish |
| [#67](https://github.com/RunAudit/RunAudit_Frontend/pull/67) | 2026-06-20 | merged | Document source viewer: original markdown switch and PDF overlays |
| [#68](https://github.com/RunAudit/RunAudit_Frontend/pull/68) | 2026-06-20 | merged | Browser push audit completion opt-in |
| [#69](https://github.com/RunAudit/RunAudit_Frontend/pull/69) | 2026-06-20 | merged | Fix detailed report quick action |
| [#70](https://github.com/RunAudit/RunAudit_Frontend/pull/70) | 2026-06-20 | open | Website v0.1 |
| [#71](https://github.com/RunAudit/RunAudit_Frontend/pull/71) | 2026-06-21 | merged | Excel audit evidence: frontend upload and anchors |
| [#72](https://github.com/RunAudit/RunAudit_Frontend/pull/72) | 2026-06-21 | merged | Frontend spreadsheet evidence rendering |
| [#73](https://github.com/RunAudit/RunAudit_Frontend/pull/73) | 2026-06-22 | merged | Retry transient frontend network failures |
| [#74](https://github.com/RunAudit/RunAudit_Frontend/pull/74) | 2026-06-22 | merged | Default new audit type selection |
| [#75](https://github.com/RunAudit/RunAudit_Frontend/pull/75) | 2026-06-22 | merged | Reveal invalid new audit fields on continue |
| [#76](https://github.com/RunAudit/RunAudit_Frontend/pull/76) | 2026-06-22 | merged | Stabilize dashboard processing status |
| [#77](https://github.com/RunAudit/RunAudit_Frontend/pull/77) | 2026-06-22 | merged | Fix wizard navigation history |
| [#78](https://github.com/RunAudit/RunAudit_Frontend/pull/78) | 2026-06-22 | open | Use Clerk testing setup for e2e auth |
| [#79](https://github.com/RunAudit/RunAudit_Frontend/pull/79) | 2026-06-22 | merged | Render audit lifecycle from audit list response |
| [#80](https://github.com/RunAudit/RunAudit_Frontend/pull/80) | 2026-06-23 | merged | Use dashboard audit list endpoint |
| [#81](https://github.com/RunAudit/RunAudit_Frontend/pull/81) | 2026-06-24 | merged | Enable Playwright worker parallelism in CI |
| [#82](https://github.com/RunAudit/RunAudit_Frontend/pull/82) | 2026-06-24 | merged | Rely on backend-owned audit evaluation jobs |
| [#83](https://github.com/RunAudit/RunAudit_Frontend/pull/83) | 2026-07-04 | merged | Fix current evaluation job status display |
| [#84](https://github.com/RunAudit/RunAudit_Frontend/pull/84) | 2026-07-04 | merged | Fix Railway frontend cache mount |
| [#85](https://github.com/RunAudit/RunAudit_Frontend/pull/85) | 2026-07-04 | merged | Use Railway cache key prefix for frontend build |
| [#86](https://github.com/RunAudit/RunAudit_Frontend/pull/86) | 2026-07-04 | merged | Remove frontend Docker cache mount |
| [#87](https://github.com/RunAudit/RunAudit_Frontend/pull/87) | 2026-07-05 | merged | Fix spreadsheet staging viewer latency and highlights |
| [#88](https://github.com/RunAudit/RunAudit_Frontend/pull/88) | 2026-08-02 | merged | Audit workbench: switchable auditor review surface |

</details>

<details>
<summary><b>RunAudit/data-handler</b> — 18 PRs (17 merged, 1 closed), 2026-04-26 → 2026-08-02</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#11](https://github.com/RunAudit/data-handler/pull/11) | 2026-04-26 | merged | Integration test guard: data-handler |
| [#12](https://github.com/RunAudit/data-handler/pull/12) | 2026-04-26 | merged | Analytics worker CLI evaluation: data-handler payload contract |
| [#13](https://github.com/RunAudit/data-handler/pull/13) | 2026-04-26 | merged | Repository quality gates: data-handler Ruff pre-commit |
| [#14](https://github.com/RunAudit/data-handler/pull/14) | 2026-04-26 | merged | Markdown-first document normalization: data contract |
| [#15](https://github.com/RunAudit/data-handler/pull/15) | 2026-04-27 | closed | Clean stack integration: data handler |
| [#16](https://github.com/RunAudit/data-handler/pull/16) | 2026-04-28 | merged | Runtime settings centralization: data handler |
| [#17](https://github.com/RunAudit/data-handler/pull/17) | 2026-04-28 | merged | Clean stack integration: revision, proposal, comment, and gate persistence |
| [#18](https://github.com/RunAudit/data-handler/pull/18) | 2026-06-07 | merged | Auditable gates pipeline: data model |
| [#19](https://github.com/RunAudit/data-handler/pull/19) | 2026-06-07 | merged | Persisted gates and audit draft state storage |
| [#20](https://github.com/RunAudit/data-handler/pull/20) | 2026-06-13 | merged | Document editing remediation: revision, proposal, and comment persistence |
| [#21](https://github.com/RunAudit/data-handler/pull/21) | 2026-06-13 | merged | Adopt structlog for data handler logging |
| [#22](https://github.com/RunAudit/data-handler/pull/22) | 2026-06-14 | merged | Framework support: display name registry |
| [#23](https://github.com/RunAudit/data-handler/pull/23) | 2026-06-20 | merged | Document source viewer: artifact descriptors |
| [#24](https://github.com/RunAudit/data-handler/pull/24) | 2026-06-20 | merged | Browser push subscription persistence |
| [#25](https://github.com/RunAudit/data-handler/pull/25) | 2026-06-22 | merged | Fix audit list evaluation lifecycle source of truth |
| [#26](https://github.com/RunAudit/data-handler/pull/26) | 2026-06-23 | merged | Add audit dashboard projection |
| [#27](https://github.com/RunAudit/data-handler/pull/27) | 2026-07-05 | merged | Use current evaluation attempts for audit lifecycle |
| [#28](https://github.com/RunAudit/data-handler/pull/28) | 2026-08-02 | merged | Audit workbench: durable control workpapers |

</details>

<details>
<summary><b>RunAudit/gap-analysis-engine</b> — 22 PRs (17 merged, 4 open, 1 closed), 2026-04-26 → 2026-07-04</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#12](https://github.com/RunAudit/gap-analysis-engine/pull/12) | 2026-04-26 | merged | Agent workspace materialization and CLI evaluation: gap-analysis-engine |
| [#13](https://github.com/RunAudit/gap-analysis-engine/pull/13) | 2026-04-26 | merged | Analytics worker CLI evaluation: provider execution adapter |
| [#14](https://github.com/RunAudit/gap-analysis-engine/pull/14) | 2026-04-26 | open | [codex] Railway runtime simplification: analytics worker |
| [#15](https://github.com/RunAudit/gap-analysis-engine/pull/15) | 2026-04-26 | merged | Repository quality gates: worker Ruff pre-commit |
| [#16](https://github.com/RunAudit/gap-analysis-engine/pull/16) | 2026-04-26 | open | [codex] Remove Swagger UI compose service |
| [#17](https://github.com/RunAudit/gap-analysis-engine/pull/17) | 2026-04-26 | open | Langfuse LLM observability: worker CLI evaluation tracing |
| [#18](https://github.com/RunAudit/gap-analysis-engine/pull/18) | 2026-04-27 | closed | Clean stack integration: gap analysis engine |
| [#19](https://github.com/RunAudit/gap-analysis-engine/pull/19) | 2026-04-28 | merged | Runtime settings centralization: analytics worker |
| [#20](https://github.com/RunAudit/gap-analysis-engine/pull/20) | 2026-04-28 | merged | Clean stack integration: tool-call evaluation, fast mode, and remediation worker |
| [#21](https://github.com/RunAudit/gap-analysis-engine/pull/21) | 2026-06-07 | merged | Auditable gates pipeline: worker |
| [#22](https://github.com/RunAudit/gap-analysis-engine/pull/22) | 2026-06-07 | merged | Classify compliant evidence ranges |
| [#23](https://github.com/RunAudit/gap-analysis-engine/pull/23) | 2026-06-07 | merged | Admin control gates: scoring override |
| [#24](https://github.com/RunAudit/gap-analysis-engine/pull/24) | 2026-06-13 | merged | Document editing remediation: worker patch proposals and hunk provenance |
| [#25](https://github.com/RunAudit/gap-analysis-engine/pull/25) | 2026-06-13 | merged | Adopt structlog for analytics worker logging |
| [#26](https://github.com/RunAudit/gap-analysis-engine/pull/26) | 2026-06-13 | merged | Fast mode one-shot: worker runtime |
| [#27](https://github.com/RunAudit/gap-analysis-engine/pull/27) | 2026-06-13 | merged | Document remediation completion: worker progress checkpoints |
| [#28](https://github.com/RunAudit/gap-analysis-engine/pull/28) | 2026-06-14 | merged | CSF support: add worker reference profiles |
| [#29](https://github.com/RunAudit/gap-analysis-engine/pull/29) | 2026-06-14 | merged | Framework support: worker prompt registry |
| [#30](https://github.com/RunAudit/gap-analysis-engine/pull/30) | 2026-06-17 | open | Run analytics jobs with Hatchet workflows |
| [#31](https://github.com/RunAudit/gap-analysis-engine/pull/31) | 2026-06-20 | merged | Send browser push audit completion alerts |
| [#32](https://github.com/RunAudit/gap-analysis-engine/pull/32) | 2026-06-21 | merged | Excel audit evidence: worker canonical markdown support |
| [#33](https://github.com/RunAudit/gap-analysis-engine/pull/33) | 2026-07-04 | merged | Log CLI evaluation terminal audit events |

</details>

<details>
<summary><b>RunAudit/runaudit-preload</b> — 12 PRs (9 merged, 2 open, 1 closed), 2026-04-26 → 2026-06-17</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#13](https://github.com/RunAudit/runaudit-preload/pull/13) | 2026-04-26 | open | [codex] Railway runtime simplification: preload job |
| [#14](https://github.com/RunAudit/runaudit-preload/pull/14) | 2026-04-26 | merged | Repository quality gates: preload Ruff pre-commit |
| [#15](https://github.com/RunAudit/runaudit-preload/pull/15) | 2026-04-26 | merged | Markdown-first document normalization: preload |
| [#16](https://github.com/RunAudit/runaudit-preload/pull/16) | 2026-04-27 | closed | Clean stack integration: preload |
| [#17](https://github.com/RunAudit/runaudit-preload/pull/17) | 2026-04-28 | merged | Runtime settings centralization: preload |
| [#18](https://github.com/RunAudit/runaudit-preload/pull/18) | 2026-04-28 | merged | Clean stack integration: ISO gate preload and human-edit protection |
| [#19](https://github.com/RunAudit/runaudit-preload/pull/19) | 2026-06-07 | merged | Admin control gates preload: seeded ISO gates and human-edit protection |
| [#20](https://github.com/RunAudit/runaudit-preload/pull/20) | 2026-06-13 | merged | Adopt structlog for preload logging |
| [#21](https://github.com/RunAudit/runaudit-preload/pull/21) | 2026-06-14 | merged | CSF support: seed framework control gates |
| [#22](https://github.com/RunAudit/runaudit-preload/pull/22) | 2026-06-14 | merged | DORA/GDPR support: add EUR-Lex source texts |
| [#23](https://github.com/RunAudit/runaudit-preload/pull/23) | 2026-06-17 | merged | Align CSF controls with gate seed |
| [#24](https://github.com/RunAudit/runaudit-preload/pull/24) | 2026-06-17 | open | Use readable PCI DSS and SOC 2 control labels |

</details>

<details>
<summary><b>RunAudit/runaudit-infrastructure</b> — 5 PRs (2 merged, 2 open, 1 closed), 2026-04-26 → 2026-04-28</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#1](https://github.com/RunAudit/runaudit-infrastructure/pull/1) | 2026-04-26 | open | [codex] Railway runtime simplification: infrastructure ownership docs |
| [#2](https://github.com/RunAudit/runaudit-infrastructure/pull/2) | 2026-04-26 | merged | Repository quality gates: infrastructure Ruff pre-commit |
| [#3](https://github.com/RunAudit/runaudit-infrastructure/pull/3) | 2026-04-26 | open | [codex] Remove Swagger UI runtime stack |
| [#4](https://github.com/RunAudit/runaudit-infrastructure/pull/4) | 2026-04-27 | closed | Clean stack integration: infrastructure |
| [#5](https://github.com/RunAudit/runaudit-infrastructure/pull/5) | 2026-04-28 | merged | Clean stack integration: Railway runtime and evaluation configuration |

</details>

<details>
<summary><b>MRiabov/runaudit-specs</b> — 24 PRs (12 merged, 4 open, 8 closed), 2026-04-26 → 2026-08-02</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#1](https://github.com/MRiabov/runaudit-specs/pull/1) | 2026-04-26 | closed | Repository quality gates: migration spec and mdformat hook |
| [#2](https://github.com/MRiabov/runaudit-specs/pull/2) | 2026-04-26 | closed | [codex] Document OpenAPI generation workflow |
| [#3](https://github.com/MRiabov/runaudit-specs/pull/3) | 2026-04-26 | closed | Markdown-first document normalization: specs |
| [#4](https://github.com/MRiabov/runaudit-specs/pull/4) | 2026-04-26 | closed | Clerk auth boundary: migration spec |
| [#5](https://github.com/MRiabov/runaudit-specs/pull/5) | 2026-04-27 | closed | Clean stack integration: specs |
| [#6](https://github.com/MRiabov/runaudit-specs/pull/6) | 2026-04-28 | merged | Runtime settings centralization: migration spec |
| [#7](https://github.com/MRiabov/runaudit-specs/pull/7) | 2026-04-28 | merged | Document backend-owned evaluation submission |
| [#8](https://github.com/MRiabov/runaudit-specs/pull/8) | 2026-04-28 | closed | Clean stack integration: specs |
| [#9](https://github.com/MRiabov/runaudit-specs/pull/9) | 2026-06-07 | closed | Specs: admin control gates and document remediation migration notes |
| [#10](https://github.com/MRiabov/runaudit-specs/pull/10) | 2026-06-13 | closed | Document editing remediation spec |
| [#11](https://github.com/MRiabov/runaudit-specs/pull/11) | 2026-06-13 | merged | Overhaul specs docs into PRD and architecture structure |
| [#12](https://github.com/MRiabov/runaudit-specs/pull/12) | 2026-06-13 | merged | Durable document storage: migration spec |
| [#13](https://github.com/MRiabov/runaudit-specs/pull/13) | 2026-06-13 | open | Frontend Vite TanStack migration docs |
| [#14](https://github.com/MRiabov/runaudit-specs/pull/14) | 2026-06-13 | merged | Specs: document editing remediation completion |
| [#15](https://github.com/MRiabov/runaudit-specs/pull/15) | 2026-06-14 | merged | CSF support: document reference corpus and gate seeding |
| [#16](https://github.com/MRiabov/runaudit-specs/pull/16) | 2026-06-14 | merged | Framework source expansion docs |
| [#17](https://github.com/MRiabov/runaudit-specs/pull/17) | 2026-06-15 | merged | Document silver eval dataset system |
| [#18](https://github.com/MRiabov/runaudit-specs/pull/18) | 2026-06-17 | open | Document Hatchet workflow orchestration migration |
| [#19](https://github.com/MRiabov/runaudit-specs/pull/19) | 2026-06-20 | merged | Document source viewer specification |
| [#20](https://github.com/MRiabov/runaudit-specs/pull/20) | 2026-06-20 | merged | Document browser push audit completion notifications |
| [#21](https://github.com/MRiabov/runaudit-specs/pull/21) | 2026-06-20 | open | Website v0.1 specs |
| [#22](https://github.com/MRiabov/runaudit-specs/pull/22) | 2026-06-21 | merged | Specs: spreadsheet audit evidence contract |
| [#23](https://github.com/MRiabov/runaudit-specs/pull/23) | 2026-06-21 | open | Specify spreadsheet evidence frontend viewer |
| [#24](https://github.com/MRiabov/runaudit-specs/pull/24) | 2026-08-02 | merged | Audit workbench: product and technical documentation |

</details>

<details>
<summary><b>MRiabov/runaudit-devtools</b> — 10 PRs (6 merged, 1 open, 3 closed), 2026-04-27 → 2026-08-02</summary>

| PR | Created | State | Title |
|---:|---|---|---|
| [#1](https://github.com/MRiabov/runaudit-devtools/pull/1) | 2026-04-27 | closed | Clean stack integration: devtools |
| [#2](https://github.com/MRiabov/runaudit-devtools/pull/2) | 2026-04-28 | merged | Clean stack integration: devtools |
| [#3](https://github.com/MRiabov/runaudit-devtools/pull/3) | 2026-06-13 | merged | Devtools: fix env_up for Vite frontend |
| [#4](https://github.com/MRiabov/runaudit-devtools/pull/4) | 2026-06-14 | merged | CSF support: add reference package generator |
| [#5](https://github.com/MRiabov/runaudit-devtools/pull/5) | 2026-06-15 | merged | Silver eval dataset system: dataset and closed-loop harness |
| [#6](https://github.com/MRiabov/runaudit-devtools/pull/6) | 2026-06-20 | closed | Stabilize worktree env startup |
| [#7](https://github.com/MRiabov/runaudit-devtools/pull/7) | 2026-06-20 | merged | Stabilize worktree env startup |
| [#8](https://github.com/MRiabov/runaudit-devtools/pull/8) | 2026-06-21 | closed | Silver eval: spreadsheet plan-write evidence |
| [#9](https://github.com/MRiabov/runaudit-devtools/pull/9) | 2026-06-21 | merged | Silver eval: spreadsheet plan-write evidence |
| [#10](https://github.com/MRiabov/runaudit-devtools/pull/10) | 2026-08-02 | open | Allow dev PostgreSQL host port override |

</details>

<!-- END GENERATED: PR INVENTORY -->
