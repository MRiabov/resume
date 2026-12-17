# Muck Rack — Senior Software Engineer, Fullstack (Search)

Evidence bank for the positioning **"marketing-AI engineer with real search/relevance
experience"**. Not the resume: choose from these bullets and rewrite them in the
CV's voice. PR numbers are Nyle AI (`Nyle-ai/math.nyle.ai`) unless noted.

Job shape: customer-facing search on Vue + Python/Django, Elasticsearch/Kafka/Celery/MySQL,
TypeScript, design systems, LLM-backed features judged by evals, on-call.

## Why this angle works

Muck Rack is a PR/comms SaaS, so "marketing AI" is the industry, and its Search team
answers the same question Maksym answered at Nyle: *given a large corpus of queries and
content, which results are relevant, which are worth acting on, and did acting change
the business?* The ad-tech work is marketing-domain evidence for a search-shaped role,
which is rarer than either half on its own.

The differentiator is not "I used an LLM". It is that the chain
**query data → relevance classification → ranking → recommendation → measured
outcome** was built end to end, including a marketing-economics conclusion
(branded-search cannibalisation) that most LLM engineers cannot defend.

## The five search features at Nyle

Each is a real, merged workstream. Pick two or three; the rest is interview material.

### 1. Query and SERP data platform (the substrate)

Facts: Amazon Search Query Performance ingested at weekly/monthly/quarterly grain;
Google SQP and Google Keyword Planner ETL; search-volume, click and rank fields;
per-source response models; fan-out of inference across searches and products as
Hatchet child workflows; ClickHouse storage.

- #207 Add SQP weekly, monthly, and quarterly ingestion — merged
- #286 Add Ads Top of Search ETL extracts — merged
- #466 Fan out MI search terms and products inference via Hatchet child workflows — merged
- #701 Google Keyword Planner: production ETL and analytics transform — merged
- #736 Fix Google SQP contract and product attribution — merged
- #737 refactor(sqp): split Amazon and Google response models — merged
- #800 Fix cached SQP corrupting Pydantic models (Google SQP 500s) — merged
- #1109 Hotfix SQP relevance columns (`Nyle_Frontend`) — merged

CV-safe claim: *built the ingestion and fan-out for Amazon Search Query Performance,
Google SQP and Google Keyword Planner data that every search recommendation reads from.*

### 2. Query → catalog relevance (LLM classification as a ranking input)

Facts: search terms scored for relevance to a seller's catalogue; an LLM filter for the
ambiguous middle, deterministic floors and fallbacks around it, own-brand boost,
incremental weekly recompute, backfill; the score is then used for ranking, not shown
as a number.

- #251 Market Intelligence Search Term Relevance — merged
- #360 Add LLM search-term relevance filter — merged
- #371 Fix search-term LLM relevance parser fallback — merged
- #372 Fix SQP relevance floor — merged
- #394 Fix weekly search-term relevance incremental mode — merged
- #322 Boost own-brand search relevance scoring — merged
- #343 Add product target relevance scoring — merged
- #210 / #336 DS product-similarity and product-target relevance experiments — merged
- #554 Fix keyword relevance backfill query — merged
- #265 Fix SQP relevance-weighted ranking — merged

This is the closest thing to "search engineering" in the history: a relevance model
whose output changes an ordering. Do not call it Elasticsearch or BM25 work.
Do not claim volume numbers — none are recorded.

### 3. Brand and intent classification over queries

Facts: query terms labelled own-brand / competitor-brand / non-branded across Amazon
and Google, with fuzzy typo matching gated by an LLM review step; labels cached and
backfilled per country; the taxonomy then drove both insight copy and bid policy.

- #334 Branded search query labels — merged
- #392 Add branded labels to organic keywords — merged
- #516 Branded search: own-brand fuzzy typo matching — merged
- #520 Fix branded search backfill for large countries — merged
- #521 Google branded search cannibalization v1 — merged
- #538 Add branded search insight prompts — merged

### 4. Organic-rank attention and paid/organic interaction (ranking economics)

Facts: a model of how much customer attention a placement gets as a function of the
listing's organic rank; a paid/organic cannibalisation curve that discounts forecast
sales for traffic the listing would win anyway, later enforced monotone; top-of-search
thresholds for branded queries.

- #282 Add organic rank customer attention model — merged
- #292 Organic rank ad investment experiment — merged
- #378 Paid/organic cannibalisation curves and bid-task integration — merged
- #620 Enforce monotone paid/organic cannibalisation curves — merged
- #661 SQP TOS label flag / #671 Apply branded SQP TOS thresholds — merged

The full interview answer, including the backtest design and its caveats, is in
`list-of-projects.md` → "Application answers". Use it; it is the best story in the file
for a search team, because it is a *judgement about relevance* with a commercial result.

### 5. Opportunity ranking and the outcome

Facts: advertising opportunities ranked by relevance, risk and expected impact with
ACOS guardrails; missing-target candidates surfaced from query data; realtime
query-result evidence retained alongside each candidate.

- #283 Missing target upgrade experiment — merged
- #420 Opportunity scores: SQP relevance, missing targets, DS guardrails — merged
- #404 Temporary ACOS guardrail for MI missing targets — merged
- #531 Organic keywords: label missing targets — merged
- #562 Fix exact missing-target relevance cache hydration — merged
- #700 Missing targets: retain realtime query-result evidence — merged
- #744 Fix keyword opportunity realtime cache query alias — merged

Outcome: **~$90K in sales at high advertising efficiency over five months** —
colleague-reported ballpark, not a measured attribution. Never pair it with ACOS.

## Adjacent evidence worth one bullet

- **Agentic web search / deep research (Nyle).** #490 start research from a live
  keyword scrape, #504 enrich keyword SERP context for agents, #573 batched deep-research
  tool calls, #844 repair semantic tool-validation failures — all merged. Caveat: the
  final product-launch redo was never merged (company was capital-constrained); the
  reports were delivered to customers on a paid-per-report basis. Say that, not "shipped".
- **Retrieval over regulated documents (Run Audit).** Framework corpora (ISO 27001,
  NIST CSF, SOC 2, DORA, GDPR, PCI DSS), markdown-first ingestion, PDF anchors and a
  source viewer, evidence classification per document, a silver evaluation corpus
  generator. #104 removed embeddings/pgvector — do not claim "built vector search".
- **Client POC (Nov 2026).** Deep-research agent whose every field carries a source, a
  location and a verbatim quote, re-verified at read time: 619/619 quotes verified,
  licence holder correct on 13/13 against a hand-curated baseline, $1.256 of model and
  search spend for nine profiles. This is the honest-empty-state / attribution story.

## Skill-line ingredients

Search: query-term relevance classification, ranking, branded/own-brand query taxonomy,
organic versus paid position modelling, Amazon SQP and Google Keyword Planner data,
grounding and attribution. Marketing: ACOS guardrails, bid optimisation, keyword
research, incrementality backtests. Data: ClickHouse, PostgreSQL, Celery-style async
workflows (Hatchet), FastAPI, TypeScript/React.

## Claims to avoid

- **Elasticsearch, Vue, Django, Kafka** — not in the history. The JD's must-haves;
  answer them in an interview, not on the page.
- **5+ years** — the CV says 1+; the JD asks 5+. Do not inflate the dates.
- **"Built semantic/vector search"** — #104 deleted the pgvector path at Run Audit.
- **"Blocked branded ads above an organic-rank threshold"** — #182 was closed, not
  merged. The merged result is the cannibalisation curve and the threshold rule.
- **"Published a benchmark"** or any CAD-QA SOTA claim — dataset release, not a paper.
- **Millions of terms / QPS / latency figures** — nothing recorded, do not invent.
