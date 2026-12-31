# PhD application kit — how to apply to 6–8 calls, not 54

**Created:** 31 December 2026. **Companion to:** [`global-opportunities.md`](global-opportunities.md) and [`global-tracker.csv`](global-tracker.csv).

The tracker is a menu, not a to-do list. Applying to everything is the fastest way to do none of them well. The goal is **6 committed applications + 2–4 optional ones**, all reusing one master dossier. The 1-hour estimate is for rebuilding from scratch; with this kit, a tailored application is 20–30 minutes.

## 1. The portfolio

### Core six — commit to these

| # | Call | Deadline | Why it earns the hour |
|---|---|---|---|
| 1 | **ISTA PhD** | 8 Jan, 15:00 CET | Five-year salaried contract; no supervisor contact needed; broad CS/data-science fit. Refs due 12 Jan. |
| 2 | **KTH — verifiable AI-generated computing systems** | 15 Jan | WASP-funded salaried post; closest match to executable/source-verifiable ground truth. |
| 3 | **relAI (TUM/LMU)** | 19 Jan, 23:59 AoE | Best overall thematic fit: reliable AI, safety, evaluation, agents. TV-L E13 salary. Refs due 26 Jan. |
| 4 | **Edinburgh AI4BI CDT** | 20 Jan, 13:00 UK | Clinical/biomedical evidence-grounded AI; at least 12 four-year studentships open to all nationalities. Visa/IHS not covered. |
| 5 | **King's STaR-AI** | 26 Jan | Safe/trusted/responsible AI; own proposal allowed; 4 fully funded places open to home and international. |
| 6 | **University of Luxembourg** | 7 Feb | Evaluation, safety, red-teaming and regulatory alignment of multimodal foundation models; €44,531 gross/year. Best direct fit to audit/evaluation work. |

### Optional — add only if the core is on track

| Call | Deadline | When to add |
|---|---|---|
| **SFU Computing Science** | 19 Jan | If you want Canada; min CAD 30,000/year for 4 years. |
| **Gothenburg LLM interpretability** | 15 Feb | If interpretability of reasoning models is a direction you want. |
| **CTU Prague AI safety** | 15 Feb priority | Reward models/uncertainty; job-style application; strong evaluation/calibration fit. |
| **Stuttgart AI safety** | 28 Feb | Chain-of-thought monitoring or secret loyalties; single-PDF email; research-only. |
| **UCL UELA** | 8 Jan, 12:00 UK | Only if the project catalogue has a collaborative project you fit; international applicants restricted to collaborative projects. |
| **KAUST** | 3 Jan | Only if open to the Gulf; quick fully funded application. |
| **CUHK CSE Round 2** | 12 Jan | Only if open to Hong Kong; funded studentship; Round 3 closes 31 Mar. |
| **KAIST** | 5 Feb | Only if you have a prospective advisor; fully funded. |
| **Auckland / Monash / UNSW / Melbourne** | 1 Feb / 31 Jan / 15 Jan / 17 Jan | Only after a supervisor replies; do not start from cold this week. |
| **UvA (15 Jan), UdeM (1 Feb), FWO (1 Mar)** | — | Only if you already have the required supervisor/promotor. |

### Do not apply

- Anything with home-only funding or funding that excludes international fees (UEA, most QUB projects without an international award, Fujifilm AI4BI projects).
- Calls that require supervisor consent you do not have (La Caixa, FWO, UdeM/MILA, Australia/NZ unless a supervisor replies).
- Any deadline that has already passed. Do not chase the December US cluster or Cambridge CS funding.
- "Backup" applications that cost more than an hour and do not fit the evaluation/evidence/agent-reliability throughline.

## 2. The 30-minute workflow

**Once (2–3 hours, before the first application):**
1. Freeze the master CV as a PDF from `PhD/resume.tex`.
2. Freeze the master research statement below as a PDF and `.docx`/`.md`.
3. Prepare transcript, English certificate, MSc enrollment proof, and a list of two referees.
4. Send both referees one email with the deadline table and the referee pack below.

**Per application (20–30 minutes):**
1. **5 min:** open the call page; note the exact deadline and timezone, required documents, reference deadline, application fee, and whether the funding is open to international applicants.
2. **10 min:** change only the last paragraph of the research statement (why this group/call) and pick 3 evidence bullets for the form.
3. **10 min:** fill the portal, upload, and check the reference request was sent.
4. **5 min:** submit, save the confirmation, update the CSV status to `submitted` and note the reference deadline.

**Rule:** if tailoring takes more than 15 minutes, either the call is not a fit or you are rewriting the master statement. Stop and reuse.

## 3. Master research statement

Use this as the base. Replace only the bracketed paragraph and the group name. Do not add claims that are not in `list-of-projects.md`.

---

**Max Riabov — research statement**

I build evaluations for language models and agents where the ground truth is executable or source-verifiable. My work sits at the intersection of benchmark design, evidence traceability and agentic reliability: how do we know a model actually solved the task, and how do we verify the evidence it used?

My MSc research project, **LongCAD-QA**, is a released benchmark of 7,768 CAD reasoning tasks with kernel-computed answers and 2,100 evaluation traces. It is a dataset and MSc project, not a peer-reviewed paper; the contribution is the evaluation design and the failure analysis it enables. I also built **EngineerBench**, an engineering benchmark on which state-of-the-art models solved only 20% of tasks in the hard-constrained setting.

At **RunAudit** I worked on document-heavy regulated review: evidence ingestion and classification, workpapers and sign-off, control-test execution, and an evaluation corpus for LLM review. The recurring problem was not generating text but making each claim traceable to a source and testing whether the system got the right answer. In the **clinical-trial instrument licensing POC**, every value carried a source and a verbatim quote; a deterministic pass re-verified all 619/619 evidence quotes against source, and the system got the licence holder right on 13/13 instruments against a hand-curated baseline (the baseline is not ground truth). I have also built production LLM systems at Nyle AI, including an agentic product-launch research pipeline and an evaluation/ranking stack.

I want to use a PhD to make evaluation of LLM and agent systems more valid and more useful. Three directions interest me: (1) benchmarks whose ground truth is computed or executable, and what they reveal about reasoning versus retrieval; (2) provenance-first evaluation of document and audit agents, where every claim must be verifiable against a source; (3) reliability and monitoring of tool-using agents, including failure detection and calibration under distribution shift.

**Why [group / call]:** [2–4 sentences: name the group, one or two specific papers or projects, and what you would do with them. Mention the call's theme explicitly.]

---

## 4. Short pitch (150 words)

> I am an AI/LLM researcher in Dublin finishing an MSc in Artificial Intelligence at NCI. I build evaluations where the ground truth is executable or source-verifiable: LongCAD-QA, a released 7,768-task CAD reasoning benchmark with kernel-computed answers; EngineerBench, an engineering benchmark where frontier models solved only 20% of hard-constrained tasks; and RunAudit's evidence-traceability and evaluation work. In a clinical-trial licensing POC, every claim carried a source and a verbatim quote, and a deterministic pass re-verified all 619/619 quotes against source. I am looking for a funded PhD starting in 2027 on benchmark validity, evidence-grounded document/audit AI, or reliability of tool-using agents.

## 5. Tailoring snippets

**Evaluation / safety / trustworthy AI (relAI, King's, Luxembourg, CTU):**
> I am interested in evaluation that can distinguish genuine capability from benchmark artefacts, and in methods that make model failures measurable before deployment. My experience building LongCAD-QA and EngineerBench, and the RunAudit evaluation corpus, is directly relevant to designing tasks, scoring answers and analysing failure modes.

**Clinical / biomedical evidence (Edinburgh AI4BI, QUB healthcare):**
> My clinical-trial licensing POC required every field to carry a source location and verbatim quote, with a deterministic verification pass. That experience is the basis for my interest in evidence-grounded clinical AI: the hard problem is not fluent output but auditable, source-verifiable decisions.

**Agentic reliability (KTH, Stuttgart, Groningen, BMW):**
> I have built agentic research pipelines and tool-using LLM systems in production, and I have seen where they fail: silent tool errors, unverifiable claims and brittle handoffs. I want to work on evaluation and monitoring that makes those failures observable, especially where the agent acts on code or documents.

## 6. Referee email

**Subject:** PhD references for Max Riabov — deadlines Jan–Feb 2027

Dear [Name],

I am applying for funded PhD positions starting in 2027 and would be grateful if you could act as a referee. The first deadline is **ISTA, 8 January 2027** (letters due **12 January**); the next is **relAI, 19 January** (letters due **26 January**). I will send you the exact links as each application goes in.

I have attached my CV and research statement. The claims I would like you to support are:
- LongCAD-QA: released 7,768-task CAD reasoning benchmark with kernel-computed answers and 2,100 evaluation traces (MSc project, not a paper).
- EngineerBench: engineering benchmark; frontier models solved 20% of tasks in the hard-constrained setting.
- RunAudit: evidence ingestion, traceability and evaluation work for document-heavy audit review.
- Clinical-trial licensing POC: source-anchored evidence; 619/619 quotes re-verified; 13/13 licence holder against a curated baseline.

Thank you — I will keep the requests batched and send a single reminder before each deadline.

Best,
Max

## 7. Supervisor email (only where contact is expected)

**Subject:** Prospective PhD applicant — LLM evaluation / evidence-grounded agents (2027)

Dear Professor [Name],

I am finishing an MSc in AI at NCI in Dublin and am applying for 2027 PhD entry. I work on evaluation where the ground truth is executable or source-verifiable: LongCAD-QA (a released 7,768-task CAD reasoning benchmark with kernel-computed answers), EngineerBench, and evidence-traceability work at RunAudit. In a clinical-trial licensing POC, a deterministic pass re-verified 619/619 evidence quotes against source.

I am writing because [specific paper/project of theirs] is close to the direction I want to pursue: [1 sentence]. Would you be taking a PhD student in 2027, and is there a funded route in your group? I have attached my CV and a one-page statement.

Best,
Max Riabov
Dublin, Ireland · max@maxriabov.com · maxriabov.com

## 8. Submission checklist

- [ ] Deadline converted to Irish/UK time and written in the tracker.
- [ ] Funding open to international applicants; fees covered; stipend stated.
- [ ] Referees asked with enough lead time; reference deadline noted.
- [ ] CV, statement, transcript, English certificate uploaded.
- [ ] Proposal length and format respected (if required).
- [ ] Application fee checked (some are free; some are not).
- [ ] Confirmation email saved; CSV updated to `submitted`.
- [ ] Next action and follow-up date recorded.

## 9. Weekly rhythm

- **Week 1 (31 Dec–4 Jan):** freeze master CV/statement; ask referees; submit ISTA if ready; decide KAUST.
- **Week 2 (5–11 Jan):** ISTA submit by 8 Jan; check UCL collaborative project; York/Northumbria only if materials are ready; send CUHK if Hong Kong is in scope.
- **Week 3 (12–18 Jan):** KTH verifiable AI by 15 Jan; prepare relAI and Edinburgh AI4BI.
- **Week 4 (19–25 Jan):** relAI by 19 Jan; AI4BI by 20 Jan; SFU if Canada.
- **Week 5 (26 Jan–1 Feb):** King's STaR-AI by 26 Jan; optional Auckland/Monash only if supervisor replies.
- **February:** Luxembourg by 7 Feb; Gothenburg/CTU by 15 Feb; Stuttgart by 28 Feb.
- **Protect Ireland:** do not let global applications crowd out the existing Irish deadlines (Galway GoI 8 Jan, OLLMHÓR 22 Jan, TCD EMPOWER 29 Jan, UCD Empower 3 Feb, DCU 4 Feb).
