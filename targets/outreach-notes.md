# Outreach notes

Copy for the messages that go with `targets/unposted-signals.csv`. Reusable for
posted reqs too — the DM to the hiring manager is the same message whether or
not there is an advert to apply to.

Read `list-of-projects.md` before editing these. Every number below has a
provenance entry and a confidence label there, and the claim boundaries are not
negotiable.

## The rules

- **Under 120 words.** The ceiling on a LinkedIn connection note is 300
  characters, so a short version of every template is needed anyway.
- **One claim, one ask.** Two claims reads as a CV pasted into a message.
- **Name the signal.** The first line proves you looked at *this* company.
- **Ask a question the manager can answer.** "Is your team adding an engineer
  this half?" — not "are you hiring", which a manager without a req must answer
  no to.
- **No attachment on first contact.** Offer the write-up; send it when asked.
- **Never imply a team.** One person built all of this.

## Proof bank

The defensible version of each claim, and where it comes from.

| Claim | Say it like this | Confidence | Use for |
|---|---|---|---|
| Nyle — missing targets | "ad recommendations that colleagues attributed ~$90K in sales at high advertising efficiency over five months" | Colleague-reported ballpark | Adtech, marketplace, e-commerce, optimisation |
| Nyle — branded-search backtest | "a backtest showing branded-search ads were mostly buying sales the listing would have won organically, which removed spend the system had been recommending" | Observational backtest, not a holdout | Any team that owns a recommendation or bidding system |
| Nyle — product launch | "an agentic research pipeline that produced business-plan-style launch reports, delivered to customers per report" | Shipped and sold; the final redo was never merged | LLM agents, research automation, market analysis |
| RunAudit — document review | "document review for security auditors, about 3x faster" | Stated in the CV; keep "about" | Regulated data, compliance, evidence work |
| Client POC — evidence | "619 of 619 evidence quotes verified against the stored source, licence holder correct 13 of 13 against a hand-curated baseline, zero false positives" | Measured with my own harness; baseline is hand-curated, not ground truth | Anyone buying an LLM system who fears invented answers |
| Client POC — delivery | "scoped from a written requirements doc and delivered, deployed, in four days" | Fixed price, four-day delivery, 339 commits | Small teams and founder-led companies |

For the client POC, the cost figure ($1.256 for nine profiles) is a strong
line for a technical audience and a weak one for a generalist. Use it when the
message is going to an engineer who will recognise it as a real measurement.

## Never write

- **€350.** It was a first paid piece, not a rate. Quoting it anchors you at
  roughly €90 a day.
- **"Validated"** or anything implying the client runs their process on the POC.
  It is deployed and live; acceptance was never in scope.
- **"We"** or "my team". One person, start to finish.
- **"Published a benchmark"** about CAD-QA. The dataset was released; there is
  no first-author paper and it is not SOTA.
- **A time saving** on the POC. None was measured.
- **The 80%-of-jobs-never-advertised statistic.** Not defensible, and irrelevant
  to the person reading.
- **"Passionate about AI."** Replace it with the thing you built.

## Template A — ML / LLM team

For a team whose signal is `new_product`, `shipping`, or an evaluation-shaped
problem. Leads with evaluation, because that is the differentiator at 1-2 YoE.

**Subject:** `evaluation for [their system] — quick question`

> Hi [Name] — I saw [company] [signal: shipped X / opened the Dublin R&D
> centre]. I've spent the last year on the unglamorous half of systems like
> that: the evaluation harness and the guardrails, not the demo. A backtest I
> ran showed our branded-search ad recommendations were mostly buying sales the
> listing would have won organically, and that finding removed spend the system
> had been recommending. I'm finishing an M.Sc. in AI in February, in Dublin on
> Stamp 4. Is your team adding an engineer this half? Happy to send the
> write-up either way.

**300-character version:**

> Hi [Name] — saw [company] [signal]. I build the evaluation and guardrail side
> of LLM systems, not just the demo: a backtest I ran cut ad spend that was
> buying sales we'd have won anyway. Finishing an M.Sc. in AI in Feb, Dublin,
> Stamp 4. Is your team adding an engineer this half?

## Template B — backend / platform team

For a team whose signal is a data platform, an ingestion problem, or a
durable-workflow migration.

**Subject:** `[their stack] — one question`

> Hi [Name] — [signal: you're rebuilding X / the Cork centre is new]. I build
> the backend LLM features actually run on: typed persistence instead of JSON
> blobs, durable workflows for long-running jobs, and ingestion that survives
> malformed input. At an audit-software company I rebuilt document ingestion so
> every extracted claim keeps its source and location, which is what made the
> review workflow auditable rather than suggestive. Before that, ClickHouse
> analytics for ad optimisation. Dublin, Stamp 4, M.Sc. finishing in February.
> Is [team] growing?

## Template C — small Irish outpost or founder-led

For the `hub_only` rows with 8-60 engineers. Do not pretend to know they are
hiring; offer the thing a small team actually lacks, which is delivery capacity.

**Subject:** `[company] [Cork/Galway] — contract or permanent`

> Hi [Name] — [company]'s [site] team looks like a small group doing [X]. I work
> both ways: a client handed me a written requirements doc in November, I
> scoped it, and delivered a deployed deep-research service in four days — nine
> instruments, every populated field carrying a source, a location and a quote
> verified against the original text, 619 of 619 checks passing. If your team
> needs something shipped before it can justify a hire, that is the shape of
> work I do. If not, I would like to be considered when the next role opens.

## Follow-up

One only, seven days later, and it must add something. "Just bumping this"
converts nothing.

> Hi [Name] — one thing I left out: [the write-up / the repo / the eval
> numbers]. No reply needed if the timing is wrong; I'd rather ask once than
> three times.

If there is nothing new to add, do not send a follow-up. Set `stage` to
`closed_no` and revisit in three months if a new signal appears.

## Replies

| Reply | What to do |
|---|---|
| "Not hiring right now" | Ask what would change it and when the next window opens. Then set a reminder for that date, not a monthly poke. |
| "Send your CV" | Send the matching tailored CV only — `ml-focused` or `backend`, per the `cv` column. One line on the other CV if the team spans both. |
| "Talk to [person]" | Ask for the introduction rather than forwarding the message yourself; a forwarded cold email loses the vouching. |
| Silence after the follow-up | `closed_no`. Do not send a third message. |

## Pre-send checklist

- [ ] Their name and company are right, and the signal is one you can point to.
- [ ] Under 120 words (or under 300 characters for a connection note).
- [ ] One claim, with its confidence word kept ("about", "~", "colleagues
      attributed").
- [ ] One question that a manager without a req can answer.
- [ ] No €350, no "we", no "validated", no invented metric.
- [ ] `stage` set to `contacted` and `last_touch` to today in the CSV.
- [ ] `access` raised to 1 or 2 to match the route you actually used.
