# Ireland AI/LLM PhD supervisors

**Researched:** 28 December 2026; direct-position sweep updated 30 December 2026. **Scope:** Republic of Ireland, 2027 entry. Northern Ireland is excluded because it is a separate UK fee/visa/funding system.  
**Companion data:** [`PhD/supervisors.csv`](supervisors.csv) (one row per person, with the same contacts and links).  
**Trackers:** [`PhD/positions-tracker.csv`](positions-tracker.csv) for advertised PhD positions only, and [`PhD/applications-tracker.csv`](applications-tracker.csv) for scholarship applications and speculative supervisor contacts (EMPOWER, GoI, Hume, Changemakers, direct enquiries).

The aim is a shortlist of supervisors who can supervise **AI/LLM research**, ranked by fit to Maksym's actual evidence and by whether there is a live 2027 funding route.

## Candidate pitch

Lead with the evidence already in `list-of-projects.md`; do not upgrade it:

- **LongCAD-QA / CAD-QA**: released a 7,768-task benchmark of CadQuery programs with kernel-computed answers, plus 2,100 evaluation traces. It is an MSc research project and released dataset, **not a peer-reviewed paper**.
- **EngineerBench**: an engineering benchmark for language models. The 20% success figure applies to its hard-constrained setting.
- **Evidence-first LLM systems**: RunAudit's source-anchored evidence and workpapers; the clinical-trial licensing POC verified 619/619 evidence quotes against source and got licence holder right on 13/13 against a hand-curated baseline (0 false positives; the baseline is not ground truth).
- **Agentic and production systems**: Nyle AI's product-launch research pipeline, missing-target recommendations, and RunAudit's evaluation corpus/LLM orchestration; fine-tuning, SFT, GRPO, synthetic data, Python/PyTorch/vLLM.
- **Location/status**: Dublin, Stamp 4, available for 2027 entry.

The strongest throughline is **evaluation with executable or source-verifiable ground truth**, especially for engineering/CAD, document-heavy regulated work, tool-using agents, and factuality/faithfulness.

## Best first contacts

Ordered by fit and actionability. "Listed" means the supervisor appears on a current 2027 call or project notice; "active" means a current supervision record or research-group page, not a guarantee of capacity.

| # | Supervisor | Unit / centre | Why fit | Contact | Route / timing |
|---|---|---|---|---|---|
| 1 | **Prof Gregory O'Hare** | TCD, School of Computer Science & Statistics / ADAPT | Head of School and Professor of AI; **AI Research In Action (CKDelta) PhD** on graph-grounded LLM reasoning over engineering specs, maintenance records, inspection reports and regulatory filings, with explicit provenance and temporal validity. Closest single project to RunAudit + LongCAD-QA + document traceability. | `GREGORY.OHARE@tcd.ie` | **TCD ARIA project, rolling until filled**; email CV + letter with subject `ARIA Application`; advertised July 2026, so confirm it is still open. Also possible through TCD EMPOWER (29 Jan 2027). |
| 2 | **Dr Yvette Graham** | TCD, School of Computer Science & Statistics / ADAPT | NLP/LLM evaluation, efficient LLMs, generative AI, dialogue, IR; leads ADAPT's Digital Content Transformation strand; current PhD students; project LocalLite on efficient/private agentic LLM deployment. | `ygraham@tcd.ie` | **TCD EMPOWER** — supervisor submits by 12:00, 29 Jan 2027. |
| 3 | **Prof John Kelleher** | TCD, School of Computer Science & Statistics / ADAPT | Director of ADAPT and Professor of Computer Science; LLM probing/interpretability, linguistic knowledge in LLMs, machine translation, energy/data-efficient NLP, low-resource contexts. Strong complement to Yvette Graham if you want interpretability/efficiency rather than pure evaluation. | `JOHN.KELLEHER@tcd.ie` | **TCD EMPOWER** — supervisor submits by 12:00, 29 Jan 2027. |
| 4 | **Dr John McCrae** | University of Galway, School of Computer Science / Rinn AI (formerly Insight) / ADAPT | Multilingual NLP, LLMs for under-resourced languages, tokenisation, neurosymbolic synthetic data, lexical/linguistic resources. **Currently recruiting two fully funded OLLMHÓR PhDs** (morphology-aware tokenisation; neurosymbolic synthetic data). | `john.mccrae@universityofgalway.ie` | **OLLMHÓR direct: apply by 22 Jan 2027** (per his recruitment post; confirm by email), start 1 Mar 2027, €25k stipend + EU fees. Also Galway GoI scholarship EOI by 8 Jan 2027 if relevant. |
| 5 | **Assoc Prof Mark Scanlon** | UCD, School of Computer Science / UCD Forensics & Security | Digital forensics and AI; recent work on standardised LLM evaluation for forensic timelines, fine-tuning LLMs, and **AutoDFBench** (validating AI-generated forensic code/tools against NIST procedures). Strong benchmark-methodology + tool-use/code-generation angle. | `mark.scanlon@ucd.ie` | **UCD Empower** — supervisor submits by 13:00, 3 Feb 2027. |
| 6 | **Prof Anya Belz** | DCU, School of Computing / ADAPT | NLP/NLG evaluation, reproducibility of human evaluation (ReproHum), LLM judgements and evaluation standards; current group works on LLM controllability/reusability and reasoning/factuality/agentic workflows. Best direct evaluation/reproducibility match. | `anya.belz@dcu.ie` | **DCU Empower** — applicant submits by 4 Feb 2027 with signed supervisor endorsement. DCU's 2027 call lists priority areas (e.g. Media Disinformation; Applied Languages/Translation/Digital Humanities); confirm the LLM evaluation framing fits one of them. |
| 7 | **Dr Abhishek Kaushik** | Maynooth University, Computer Science / Hamilton Institute | NLP, LLMs, explainable/trustworthy and human-centred AI, digital trust and security. **Publicly listed on the Maynooth Hume 2027–28 supervisor list** for ECHO-AI: explainable, context-aware, trustworthy AI including NLP and LLMs. | `Abhishek.Kaushik@mu.ie` | **Maynooth Hume** — portal opens 12 Jan, closes 12:00, 23 Feb 2027. Supervisors may support max two applicants; contact before applying. |
| 8 | **Assoc Prof David Lillis** | UCD, School of Computer Science / CeADAR | NLP/AI for law, information retrieval, digital forensics, multi-agent systems; PI of the Transpire trained-AI platform for regulation with Corlytics; named supervisor on ML-Labs. Strong legal/regulated-document and evidence-traceability fit. | `david.lillis@ucd.ie` | **UCD Empower** — 13:00, 3 Feb 2027. |
| 9 | **Assoc Prof Derek Greene** | UCD, School of Computer Science / Rinn AI | Leads NLP/ML/network-analysis group; current interests include **LLMs for OCR correction and document retrieval in specialised domains**, explainable AI, cultural/political analytics. | `derek.greene@ucd.ie` | **UCD Empower** — 13:00, 3 Feb 2027. |
| 10 | **Prof Paul Buitelaar** | University of Galway, School of Computer Science / Data Science Institute / Rinn AI | Leads NLP unit; knowledge extraction, semantic search, LLM-driven document understanding and agentic PDF/OCR/table/figure workflows; co-director of the Centre for Research Training in AI. Profile says **accepting PhD students**. | `paul.buitelaar@universityofgalway.ie` | **Galway GoI Scholarships** — contact/EOI by 17:00, 8 Jan 2027; supervisor submits by 5 Feb 2027. |
| 11 | **Dr Bharathi Raja Chakravarthi** | University of Galway, School of Computer Science / IDAIR | NLP, LLMs, under-resourced/multilingual settings, multimodal ML, bias and inclusive language; manages real-world NLP/agentic AI projects; **accepting PhD students**, currently supervising four PhD students. | `bharathi.raja@universityofgalway.ie` | **Galway GoI Scholarships** — EOI by 8 Jan 2027. |
| 12 | **Dr Abdul Razzaq** | University of Limerick, Computer Science & Information Systems / Lero | NLP and text analytics using LLMs, source-code analysis, software metrics/evaluation, AI-driven software engineering and developer experience. Profile says **accepting PhD students**. | `abdul.razzaq@lero.ie` | **UL Changemakers** — closes 17:00, 19 Feb 2027. |
| 13 | **Dr James Patten** | University of Limerick, Computer Science & Information Systems / Lero / ISE | PI co-leading the €1.6M ABCD (AI for Code Development) project; research on design, evaluation and empirical impact of LLMs for code synthesis, refactoring and automated verification. Strong coding-agent/benchmark fit. | `james.patten@ul.ie` | **UL Changemakers** — 19 Feb 2027. Confirm primary-supervisor eligibility: his profile lists him as Faculty/PI, but the HR title is "Teacher". |
| 14 | **Dr Kevin Casey** | Maynooth University, Computer Science / Hamilton Institute | Listed on Maynooth Hume 2027–28 for **Ephemeral Software Synthesis and Disposable Agentic Architectures**: agent ensembles that synthesise, verify, execute and discard micro-programs, with verification sandboxes and state persistence. Blue-sky but unusually close to coding-agent evaluation. | `kevin.casey@mu.ie` | **Maynooth Hume** — opens 12 Jan, closes 23 Feb 2027. |
| 15 | **Dr Ruairí O'Reilly** | MTU, Computer Science / Lero / ADAPT | Explainable and responsible AI, **generative AI evaluation and synthetic-data quality**, reproducible ML workflows, human–AI decision support; has completed three PhDs and supervises current PhD students. | `ruairi.oreilly@mtu.ie` | No central MTU Empower call in the current list; contact directly about MTU Research to Impact / TU RISE / ADAPT project funding. |
| 16 | **Assoc Prof Anthony Ventresque** | TCD, School of Computer Science & Statistics / Lero | Leads Complex Software Lab; 2026 project on **autonomous LLM agents for web-application testing** (goal-directed agents vs scripted tests), plus search-based software testing and software product lines. | `ANTHONY.VENTRESQUE@tcd.ie` | **TCD EMPOWER** — 29 Jan 2027. The web-agent student project was marked "taken" in Aug 2026, so pitch a PhD-scale extension rather than the same student project. |
| 17 | **Dr Mansoor Ahmed** | Maynooth University, Computer Science / Innovation Value Institute | AI governance, cybersecurity, data privacy, blockchain/regulatory compliance; explicitly interested in AI risk, bias, EU AI Act/GDPR, provenance and audits. Listed on Maynooth Hume 2027–28. | `mansoor.ahmed@mu.ie` | **Maynooth Hume** — 23 Feb 2027. |
| 18 | **Dr Kolawole Adebayo** | Maynooth University, Computer Science / SocialAI Lab | NLP/multimodal AI/LLMs for law, health and education; interpretability, low-resource domains, trustworthy AI. Listed on Maynooth Hume 2027–28. | `Kolawole.Adebayo@mu.ie` | **Maynooth Hume** — 23 Feb 2027. |

### If you only contact six first

1. **Gregory O'Hare** (TCD ARIA) — best direct project fit; rolling, so act now.
2. **Yvette Graham** (TCD EMPOWER) — best evaluation/efficiency supervisor; 29 Jan deadline.
3. **John McCrae** (Galway OLLMHÓR) — live fully funded LLM project; 22 Jan deadline.
4. **Mark Scanlon** (UCD EMPOWER) — benchmark methodology and code-generation evaluation; 3 Feb deadline.
5. **Anya Belz** (DCU EMPOWER) — LLM evaluation/reproducibility; 4 Feb deadline, subject to DCU priority-area fit.
6. **Abhishek Kaushik** (Maynooth Hume) — explicit current LLM/NLP call; 23 Feb deadline.

If document/legal/audit AI is more appealing than pure benchmark work, swap Anya Belz or Abhishek Kaushik for **David Lillis** (UCD). At TCD, **John Kelleher** is the natural second choice behind Yvette Graham; both share the 29 Jan EMPOWER deadline.

## Direct positions added in 30 December sweep

These are specific advertised/directly funded PhD projects, not scholarship calls where you submit your own proposal. They are also in [`PhD/positions-tracker.csv`](positions-tracker.csv) with target contact dates, funding and sources. Check the fit caveats before spending time on an application.

| Position | Supervisor / unit | Fit and caveat | Contact and deadline |
|---|---|---|---|
| **Wave Project PhD** — neurosymbolic low-code/no-code platform — **waiting on second reference** | Prof **Tiziana Margaria**, CS & IS / Wave Project, UL | Neurosymbolic AI plus rigorous analysis/verification and domain-specific application evaluation; a direct software-platform/evaluation angle, not a pure LLM benchmark. Requires strong software-engineering background. | Apply via <https://forms.gle/gAfHPCJYKyh2sizWA> as one PDF; informal enquiries `Tiziana.Margaria@ul.ie` / `wave-flow@ul.ie`. **15 Jan 2027, 23:59**; start 1 Mar 2027; 4 years, €25k + fees + travel/equipment. |
| **Four funded PhDs in Agentic AI, Cybersecurity and 6G Networks** | Prof **Madhusanka Liyanage**, School of Computer Science / NetsLab, UCD | Four separate tracks: RT1 robust and recoverable decentralised learning for 6G AI agents; RT2 resilient, privacy-preserving collaborative learning; RT3 SNNs for energy-efficient AI agents; RT4 zero-touch orchestration and validation of distributed AI agents. Only RT4 is close to agentic evaluation, but the 6G/security domain and strong publication competition apply. | Email CV, transcripts and brief research interest to `madhusanka@ucd.ie`; **rolling, apply ASAP**. 4 years, full fees + €25k stipend, research visits/conferences/laptop. |
| **COINLab PROTECT PhD** — distributed learning and machine unlearning | Dr **Viet Quoc Pham**, SCSS / COINLab, TCD | Federated/distributed learning and machine unlearning, including privacy-preserving unlearning; adjacent to federated LLM unlearning and trustworthy AI rather than core LLM evaluation. | Email one PDF (CV + 2 referees, 1-page proposal, transcripts, English cert, motivation letter) with subject `COINLab - RII PROTECT Application` to `viet.pham@tcd.ie`; **rolling until filled**. 4 years, €25k tax-free + fees + health insurance. |
| **ViroSense PhD in AI algorithms** | Assoc Prof **Jufan Zhang** with Dr **Linyi Yang** and Dr **Lan Wei**, Mechanical & Materials Engineering / MNMT-Dublin, UCD | AI algorithms for nanopore blockade/anomaly detection, human-AI interaction and electro-optical signal integration. Requires PyTorch + LLMs and familiarity with Codex/Claude Code; health/biosensing hardware domain. Candidate has the LLM/coding angle but not the bio/nanopore domain. | Email CV, transcripts, brief research statement and referees to `Jufan.zhang@ucd.ie`, subject `PhD Application - ViroSense - [Your Name]`. **31 Jan 2027** (companion nanopore-engineering role closes 29 Jan); start 1 Mar 2027; 4 years, €25k tax-free + full fees. |
| **Embodied AI and Multi-Agent Robotics PhD** — **passed, do not contact** | Dr **Panpan Zhou**, School of Engineering, University of Galway | Embodied AI, networked multi-agent systems, robotics, game theory/control/optimization. Multi-agent/agentic angle only; no LLM or evaluation focus. | Email one PDF (CV, transcript, IELTS if available, projects/publications, brief proposal, two referees) to `panpan.zhou@universityofgalway.ie` with subject `fully-funded PhD application-[your name]`; IELTS 6.5 overall, no band below 6.0; **no stated deadline**, start Sep 2027 or earlier. Fully funded per supervisor post, exact terms not detailed. Official announcement: <https://www.linkedin.com/posts/panpan-zhou-924950309_i-am-hiring-a-fully-funded-phd-candidate-activity-7507419483918196736-9jOI>; profile: <https://research.universityofgalway.ie/en/persons/panpan-zhou>. |
| **ASEADOS PhD scholarships** — AI Security / AI Investigation / Cybersecurity | Assoc Prof **Nhien-An Le-Khac**, School of Computer Science / ASEADOS, UCD | AI security, AI investigation, cybersecurity for AI, GenAI provenance, forensics and IoT; relevant to evidence traceability, but **requires first-author ICORE A*/A or SCI Q1/Q2 papers**. Treat as backup unless a publication is in hand. | Email `an.lekhac@ucd.ie` to confirm open slots and publication requirement; rolling call posted Sep 2026, start Jan or Sep 2027. 4 years, €22k tax-free + registration fee + travel + computer. |

Checked and not added as positions: UCC cryptography/privacy for AI (Dr Paolo Palmieri) closed 8 Dec 2026; UL BDS clinical-trial LLM closed 30 Jul 2026; TCD human-centred interpretability closed 2025 and TCD GenAI TRDA closed Jul 2026; UCD ICS scholarships were 2024 calls; UCD Quantum AI closed Jun 2026; TU Dublin listings are self-funded; UCD/UCD–TU Dublin Innovate for Ireland projects are energy/economics; UCD Bayesian preference networks is statistics, not AI/LLM. Galway GoI, TCD/UCD/DCU Empower, UL Changemakers and Maynooth Hume remain in [`PhD/applications-tracker.csv`](applications-tracker.csv).

## Second wave and specialist fits

These are real AI/LLM options, but either have no current central funding route, are more domain-specific, or are a better co-supervisor than first supervisor.

| Supervisor | Unit | Focus and fit | Contact / route |
|---|---|---|---|
| **Dr Enkhbold Nyamsuren** | UCC, Computer Science & IT | LLM problem-solving and code-generation evaluation; current PhD student optimising LLMs for problem-solving; paper on evaluating quantised LLMs for code generation on low-resource benchmarks. Profile says available for PhD supervision. | `ENyamsuren@ucc.ie`. UCC's 2027 central call closed 11 Dec 2026; contact for project/Rinn funding and the next call. |
| **Dr Mark Connor** | UCD, School of Business / Natural Computing | LLMs, multi-agent systems, mathematical reasoning capabilities/limits of LLMs, fairness and trustworthy AI. | `mark.connor@ucd.ie`. School of Business, not CS: confirm the PhD route and supervisor eligibility before applying; useful as co-supervisor for LLM reasoning. |
| **Dr Cemalettin Ozturk** | MTU, Logistics & Supply Chain / Research Ireland PI | Advertised project using LLMs to generate supply-chain simulation models from structured network data; smart manufacturing and decision analytics. Engineering-domain LLM fit. | `Cemalettin.Ozturk@mtu.ie`. Confirm current funding; the project was advertised through the Rinn multi-institutional call. |
| **Dr Harry Nguyen** | UCC, Computer Science & IT / Insight / CRT-AI | Reliable agentic AI for science: multi-agent coordination, harness engineering and trustworthy agentic workflows. | `Harry.Nguyen@ucc.ie`. UCC/Rinn project advertised for Oct 2026; 2027 central call closed, so confirm current vacancies. |
| **Dr Martin Cunneen** | University of Limerick, Accounting & Finance / Lero | Trustworthy AI, AI governance, philosophy of AI, language and AI, agentic AI and accountability; leads UL AI-ERA group; accepting PhD students. | `martin.cunneen@ul.ie`. UL Changemakers, 19 Feb 2027. Already supervises seven PhD students, so ask about capacity. |
| **Dr Alison O'Connor** | University of Limerick, Computer Science & Information Systems / Lero | Health-data analytics and trustworthy AI; recent project **Agentic AI for Clinical Trial Support** — multilingual LLM with structured reasoning, response provenance and self-consistency. Strong fit to evidence traceability and clinical POC. | `alison.oconnor@ul.ie`. The specific July 2026 ad is closed; pitch for UL Changemakers 2027 or project funding. |
| **Prof Cathal Gurrin** | DCU, School of Computing / ADAPT | Information retrieval, lifelogging, personal data; 2026 PhD supervised on RAG and reasoning LLMs for lifelog QA. Good for RAG evaluation over multimodal/personal corpora. | `cathal.gurrin@dcu.ie`. DCU EMPOWER (4 Feb 2027), subject to priority-area fit. |
| **Prof Gareth J. F. Jones** | DCU, School of Computing / ADAPT | Information retrieval, conversational/multilingual/multimedia search; co-supervised the same RAG + reasoning-LLM lifelog PhD. | `gareth.jones@dcu.ie`. DCU EMPOWER (4 Feb 2027). |
| **Assoc Prof Mingming Liu** | DCU, School of Electronic Engineering | LLM-based agents, retrieval-augmented generation, explainable AI, privacy-preserving learning, AI assurance and human-centred decision support. | `mingming.liu@dcu.ie`. DCU EMPOWER (4 Feb 2027); check the engineering-school route and priority fit. |
| **Dr Selja Seppälä** | UCC, Business Information Systems | Combines LLMs with curated ontologies for data quality, transparency and trustworthiness; legal, biomedical and public-sector applications; co-supervises PhDs. | `selja.seppala@ucc.ie`. UCC 2027 central call closed; contact for co-supervision/project funding. |
| **Dr Susan Leavy** | UCD, School of Information & Communication Studies / Rinn AI | NLP, AI ethics, AI auditing, bias and trustworthy AI; co-leads Rinn AI's Trustworthy AI group; Irish AI Advisory Council and OECD GPAI experience. | `susan.leavy@ucd.ie`. UCD EMPOWER (3 Feb 2027); she is in ICS, not CS, so check the appropriate PhD programme. |
| **Dr Haithem Afli** | MTU, Computer Science / ADAPT | Head of Human-Centred AI group; NLP, machine translation, LLM robustness to evolving knowledge, right-to-be-forgotten/privacy, cultural reasoning. | `haithem.afli@mtu.ie`. Contact directly for MTU/ADAPT project funding; check current 2027 vacancies. |
| **Dr Mohammed Hasanuzzaman** | MTU, Computer Science / ADAPT | Trustworthy AI for healthcare, causal machine learning, NLP systems; ADAPT funded investigator. | `Mohammed.Hasanuzzaman@mtu.ie` (or `mohammed.hasanuzzaman@adaptcentre.ie`). Contact directly for project funding. |
| **Dr Conor Ryan** | University of Limerick, Computer Science & Information Systems / Lero | Evolutionary computation; current PhD student works on personalised LLMs and hallucination mitigation. Better as co-supervisor for LLM adaptation/hallucination than as a pure-LLM PI. | `conor.ryan@ul.ie`. UL Changemakers, 19 Feb 2027. |
| **Dr Rejwanul Haque** | SETU, Department of Computing (Carlow) | Agentic RAG for terminology translation in NMT/LLMs; machine translation, NLP. A 2026 SETU President's Scholarship project was advertised on this topic. | `Rejwanul.Haque@setu.ie`. The 2026 call closed 22 Apr 2026; watch the next SETU call or ask about project funding. |
| **Dr Robert Ross** | TU Dublin, School of Computer Science / ADAPT / CeADAR | Dialogue systems, NLP, deep learning, human–robot interaction; supervises a large PhD group. | `robert.ross@tudublin.ie`. Contact directly; TU Dublin/ADAPT project funding. |
| **Prof Sarah Jane Delany** | TU Dublin, School of Computer Science / ML-Labs | ML, NLP, bias in AI, concept drift, case-based reasoning; co-director of the Research Ireland Centre for Training in Machine Learning. | `sarahjane.delany@tudublin.ie`. Contact directly; good for bias/evaluation framing. |
| **Dr Muhammad Atif Qureshi** | TU Dublin, School of Business Technology / Centre for eXplainable AI | NLP, explainable/responsible AI, disinformation, social media analytics, knowledge graphs. | `atif.qureshi@tudublin.ie`. Contact directly; TU Dublin/CeXAI route. |
| **Dr Frank Glavin** | University of Galway, School of Computer Science | AI/ML, synthetic media, deepfakes, multimodal AI; a 2027 EOI is advertised by a third-party listing (deadline 8 Jan 2027)—confirm with him. Less LLM-specific than the main list. | `frank.glavin@universityofgalway.ie`. Galway GoI Scholarships EOI by 8 Jan 2027. |
| **Prof Brian Mac Namee** | UCD, School of Computer Science / Rinn AI | Interactive/human-in-the-loop machine learning; co-lead of Rinn AI. Adjacent rather than LLM-specific. | `brian.macnamee@ucd.ie`. UCD EMPOWER (3 Feb 2027). |
| **Prof Georgiana Ifrim** | UCD, School of Computer Science / ML-Labs | Scalable/explainable ML for sequential and text data; director of ML-Labs. Adjacent rather than LLM-specific. | `georgiana.ifrim@ucd.ie`. UCD EMPOWER (3 Feb 2027). |

## Existing tailored target: Nikolaos Papakostas

`PhD/tailored/nikolaos-papakostas-ucd-ie/` already targets **Assoc Prof Nikolaos Papakostas** at UCD's School of Mechanical and Materials Engineering (`nikolaos.papakostas@ucd.ie`). His profile is simulation, control and scheduling of manufacturing systems, digital manufacturing/CAx/PLM, engineering knowledge management and big-data analytics; it does **not** list LLM research. He is therefore not an AI/LLM primary supervisor on the evidence available. Keep him as:

- a **domain co-supervisor** for a CS-led LLM-for-CAD/engineering project (e.g. LongCAD-QA extension), or
- a domain-led manufacturing/digital-twin option only if he confirms an AI/CAD project and a CS co-supervisor.

Do not assume the existing tailored CV makes him an LLM supervisor.

## Funding calendar for 2027 entry

Verified from university pages on 28 December 2026; project-funded deadlines were rechecked on 30 December 2026 (see the direct-positions section above). Most calls require a supervisor to endorse or submit; contact well before the deadline.

| University / call | Deadline | Funding and notes |
|---|---|---|
| **TCD EMPOWER** | 12:00, 29 Jan 2027 | €25k stipend + up to €5,750 fees + €3k research; supervisor submits. Separate **TCD ARIA (CKDelta)** project is rolling until filled. |
| **UCD Empower** | 13:00, 3 Feb 2027 | €25k stipend + up to €5,750 fees + €4,500 research; supervisor submits; additional non-EU fee support may be available. |
| **DCU Empower** | 4 Feb 2027 | Full EU/non-EU fees + €25k stipend + ~€3.5k research; applicant submits with signed supervisor endorsement; priority areas listed—check LLM project fit. |
| **University of Galway GoI Scholarships** | EOI to supervisor by 17:00, 8 Jan 2027; forms to supervisor by 2 Feb; supervisor submits by 5 Feb 2027 | €25k stipend + full fee waiver + at least €5k research; start 1 Sep 2027. **OLLMHÓR** is separate: apply by 22 Jan 2027, start 1 Mar 2027, €25k + EU-rate fees. |
| **UL Changemakers** | 17:00, 19 Feb 2027 | €25k stipend + €5,750 fee contribution (UL waives remaining non-EU differential) + €5k research; applicant and supervisor submit separate forms. |
| **Maynooth Hume** | Opens 12:00, 12 Jan; closes 12:00, 23 Feb 2027 | €25k stipend + €4k research + EU fees; non-EU applicants may apply for a full fee waiver; must be resident in Ireland during award. **One application only** (submitting more than one makes applications ineligible); contacting multiple supervisors is allowed if disclosed; supervisor max two applicants, so **confirm capacity**; **AI is not permitted to write the research proposal**. |
| **UCC Futures Scholars** | 2027 call closed 5pm, 11 Dec 2026 | Next call not yet confirmed; a third-party summary points to autumn 2027 for 2028 entry—check with UCC. In the meantime contact UCC supervisors directly about Rinn AI or project funding. |
| **MTU / TU Dublin / SETU** | No matching central 2027 Empower call found | Use supervisor-led projects (TU RISE, Research to Impact, ADAPT, Rinn AI, SETU President's Scholarship, etc.); ask the supervisor directly. |

Research Ireland's Empower programme replaced the old nationally administered Irish Research Council postgraduate award. Institutional calls use different names (EMPOWER, Hume, Changemakers, Futures Scholars), and some awards remain subject to Research Ireland confirmation.

## Efficient workflow

Do not write a tailored application for every supervisor. Run a three-pass funnel and only expand after a supervisor replies positively.

### Pass 1 — build three reusable modules (once, about 2–3 hours)

1. **Verifiable LLM evaluation**: take one benchmark/result from LongCAD-QA or EngineerBench and write a 1-page proposal skeleton around executable ground truth, tool use and failure analysis.
2. **Evidence-grounded document/audit AI**: use RunAudit and the clinical-trial POC to write a 1-page skeleton around source-anchored extraction, provenance, conflict surfacing and evaluation against a hand-curated baseline.
3. **Agentic LLM reliability**: a 1-page skeleton around tool-using/coding/document agents, execution checks, task success and failure taxonomy.

For each supervisor, reuse the relevant skeleton and rewrite only: (a) two sentences showing you read their current work, and (b) the proposed research question/call fit. Keep the two-page CV and one-page outline ready to attach from day one.

### Pass 2 — contact in deadline batches

Do **20–30 minutes per supervisor**: 10 minutes reading one current project/paper, 10–15 minutes tailoring and sending, 5 minutes logging the row.

| Batch | Contact by | Supervisors | Notes |
|---|---|---|---|
| 0 — act now | 30 Dec–3 Jan | Gregory O'Hare (TCD ARIA); John McCrae (Galway OLLMHÓR) | Rolling and 22 Jan deadlines; confirm O'Hare call is still open. |
| 1 — Galway EOI | 5 Jan | Pick one: Paul Buitelaar or Bharathi Raja Chakravarthi (Galway GoI); Frank Glavin only as backup | Hard EOI date 8 Jan 2027; do not send the same generic proposal to all three. |
| 2 — TCD EMPOWER | 10 Jan | Yvette Graham, John Kelleher (or Anthony Ventresque as a niche alternative) | TCD EMPOWER closes 29 Jan; pick at most two in the school and mention if you are speaking to another TCD supervisor. |
| 3 — UCD + DCU | 15 Jan | Mark Scanlon, David Lillis or Derek Greene (max two UCD); Anya Belz (DCU) | UCD closes 3 Feb; DCU closes 4 Feb. Confirm DCU priority-area fit before investing. |
| 4 — UL + Maynooth | 25 Jan | Abdul Razzaq and/or James Patten (UL); pick **one** of Abhishek Kaushik / Kevin Casey / Mansoor Ahmed / Kolawole Adebayo (Maynooth) | UL closes 19 Feb; Maynooth closes 23 Feb and permits only one application; can contact several supervisors to check capacity if disclosed. Maynooth forbids AI-written proposals. |
| 5 — backups | only after replies/no replies | Enkhbold Nyamsuren, Harry Nguyen, Selja Seppälä (UCC); Ruairí O'Reilly, Haithem Afli, Mohammed Hasanuzzaman, Cemalettin Ozturk (MTU); TU Dublin/SETU contacts | No matching central 2027 call; ask about project funding, co-supervision or next call. |

### Pass 3 — reply triage

- **Positive/enthusiastic**: within 24 hours send the tailored 1-page outline, ask for a 15-minute call, and offer to develop the full proposal for their call. Only now spend serious proposal time.
- **"Maybe / check after X"**: log the date, reply briefly, and set a reminder; do not keep emailing.
- **No reply**: one short follow-up after 5 working days; if still silent, move on.
- **Negative / no capacity**: ask for one referral to a colleague, then move on.
- **Cap**: no more than 45–60 minutes on any supervisor before a positive reply. Aim to contact the six core targets within the first 10 days, not to finish the whole list.

Use **`PhD/positions-tracker.csv`** for advertised positions (TCD ARIA, Galway OLLMHÓR, UL Wave, UCD NetsLab, TCD COINLab, UCD ViroSense, Galway Robotics, UCD ASEADOS) and **`PhD/applications-tracker.csv`** for scholarship applications (Galway GoI, TCD/UCD/DCU Empower, UL Changemakers, Maynooth Hume) and speculative direct contacts with no advertised call (UCC/MTU). Update `status`, `contacted_on`, `follow_up_on`, `reply` and `next_action` as you go. A row is "done" when it is contacted and either has a follow-up date or a clear no; for applications, also record the chosen supervisor and submission outcome.

## Recommended sequence

**This week / first week of January**

1. Email **Gregory O'Hare** (TCD ARIA) with CV, short letter, and a two-paragraph proposal angle on graph-grounded LLM reasoning with provenance/temporal validity over engineering/regulatory documents. Confirm the rolling call is still open.
2. Email **John McCrae** (Galway OLLMHÓR) for the tokenisation or neurosymbolic synthetic-data PhD; deadline 22 Jan 2027. Mention LongCAD-QA/EngineerBench as evidence you can build and evaluate datasets, and connect to LLM evaluation for under-resourced languages.
3. Email **Yvette Graham** (TCD EMPOWER) with a specific evaluation/efficiency proposal; deadline 29 Jan 2027.
4. Apply to **UL Wave** (Prof Tiziana Margaria) by 15 Jan and email **Madhusanka Liyanage** (UCD NetsLab) and **Viet Quoc Pham** (TCD COINLab PROTECT); the latter two are rolling but open now.

**By 8 January**

4. Choose one Galway GoI supervisor — **Paul Buitelaar**, **Bharathi Raja Chakravarthi**, or **Frank Glavin** as backup — and send the EOI before 17:00 on 8 Jan. Do not send the same generic proposal to all three.

**By mid-January**

5. Email **Mark Scanlon** and/or **David Lillis** at UCD (3 Feb deadline) and **Anya Belz** at DCU (4 Feb; check DCU priority fit). At most one or two per school, and tell each supervisor if you are speaking to someone else in the same school.
6. Email **Abdul Razzaq** and/or **James Patten** at UL (19 Feb) and **Abhishek Kaushik** / **Kevin Casey** / **Mansoor Ahmed** at Maynooth (23 Feb). Maynooth only allows one application; contact the candidates to check fit/capacity (disclose parallel contacts), then choose one supervisor.
7. If the biosensing/AI-algorithms angle appeals, email **Jufan Zhang** about the UCD ViroSense AI algorithms PhD before 31 Jan; keep UCD ASEADOS only as a backup unless you have a first-author top-venue paper.

**Backup / rolling**

7. UCC: **Enkhbold Nyamsuren**, **Harry Nguyen**, **Selja Seppälä**. MTU: **Ruairí O'Reilly**, **Haithem Afli**, **Mohammed Hasanuzzaman**, **Cemalettin Ozturk**. Contact for project funding and next calls.

## Outreach checklist

- Subject: `PhD inquiry — <specific topic> (2027 entry)`.
- First paragraph: MSc AI at NCI (First-Class predicted), Dublin/Stamp 4, one sentence on the exact fit to their work.
- Second paragraph: one or two concrete research questions and the artifact you bring (LongCAD-QA, EngineerBench, RunAudit evidence traceability, clinical POC quote verification).
- State the call and deadline you are targeting; ask whether they are accepting a 2027 student and can support that call.
- Attach a two-page CV and a one-page proposal outline; link the public LongCAD-QA/traces instead of attaching huge files.
- Do not claim LongCAD-QA is peer-reviewed, do not call the clinical POC validated, and keep the ~$90K Nyle figure labelled as colleague-reported.
- At Maynooth, do not use AI to write the research proposal; use AI only for your own research/notes.

## Sources checked

- TCD AI faculty and people: <https://www.tcd.ie/scss/research/artificial-intelligence>, <https://www.tcd.ie/scss/people/academic-staff/ygraham>, <https://www.tcd.ie/scss/people/academic-staff/kellehj3>, <https://www.tcd.ie/scss/people/academic-staff/ohareg>, <https://www.tcd.ie/scss/people/academic-staff/ventresa>
- TCD ARIA project PDF: <https://www.tcd.ie/media/tcd/scss/pdfs/Graph-PhD-ARIA-AI-Research-in-Action-Revised.pdf>
- TCD EMPOWER: <https://www.tcd.ie/graduatestudies/awards/empower>
- UCD staff and profiles: <https://www.ucd.ie/cs/staffresearchinterests>, <https://people.ucd.ie/david.lillis>, <https://people.ucd.ie/derek.greene>, <https://people.ucd.ie/mark.scanlon>, <https://people.ucd.ie/mark.connor>, <https://people.ucd.ie/susan.leavy>, <https://people.ucd.ie/nikolaos.papakostas>
- UCD Empower: <https://www.ucd.ie/research/empower/phdscholarships>
- DCU profiles and Empower: <https://www.adaptcentre.ie/experts/anya-belz>, <https://www.dcu.ie/empower-signup>, <https://research.dcu.ie/p/en/persons/04f04e2e-3308-4f32-97af-488eb69cca8e>, <https://research.dcu.ie/p/en/persons/e67e5632-69db-4cdf-bf63-f87bf0ac7658>
- Maynooth Hume call, supervisor booklet and profiles: <https://www.maynoothuniversity.ie/graduate-research-academy/hume-government-of-ireland-doctoral-awards>, <https://maynoothuniversity.ie/sites/default/files/assets/document/Call%20Document%20and%20General%20Information%20for%20Hume%20-%20GoI%20Doctoral%20Awards%202027-2028.pdf>, <https://www.maynoothuniversity.ie/sites/default/files/assets/document/Computer%20Science%20v2.pdf>, <https://www.maynoothuniversity.ie/faculty-science-engineering/our-people/abhishek-kaushik>, <https://www.maynoothuniversity.ie/faculty-science-engineering/our-people/kolawole-j-adebayo>, <https://www.maynoothuniversity.ie/faculty-science-engineering/our-people/mansoor-ahmed>, <https://www.maynoothuniversity.ie/faculty-science-engineering/our-people/kevin-casey>
- University of Galway scholarships and profiles: <https://universityofgalway.ie/galwayphd>, <https://research.universityofgalway.ie/en/persons/peter-paul-buitelaar>, <https://research.universityofgalway.ie/en/persons/bharathi-raja-asoka-chakravarthi>, <https://research.universityofgalway.ie/en/persons/john-mc-crae>, <https://research.universityofgalway.ie/en/persons/frank-glavin>
- Galway OLLMHÓR recruitment post: <https://www.linkedin.com/posts/john-mccrae-6653471b_ollmh%C3%B3r-phd-positions-activity-7538987988022726658-NQer> and listing <https://www.owlindex.com/academic-research-opportunities/fully-funded-phd-morphology-aware-tokenisation/bb3d365a-3447-4c32-8a00-9d9529f41621/> (verify with Dr McCrae; also cross-checked via Owlindex/ApplyKite)
- Galway synthetic-media EOI listing: <https://phdfinder.com/2026/12/04/ireland-phd-position-in-synthetic-media-and-ai-at-university-of-galway> (third-party listing; confirm with Dr Glavin)
- UCC profiles and Rinn advert: <https://research.ucc.ie/en/persons/enkhbold-nyamsuren>, <https://research.ucc.ie/en/persons/selja-sepp%C3%A4l%C3%A4>, <https://research.ucc.ie/en/persons/hoang-d-nguyen>, <https://www.iasil.org/wp-content/uploads/2026/06/Rinn-AI-at-University-College-Cork-PhD-Advert.pdf>, <https://www.ucc.ie/en/doctoral-institute/empower/ucc-futures-scholars/>
- UL profiles and Changemakers: <https://pure.ul.ie/en/persons/abdul-razzaq>, <https://pure.ul.ie/en/persons/james-patten>, <https://pure.ul.ie/en/persons/martin-cunneen>, <https://pure.ul.ie/en/persons/conor-ryan>, <https://www.ul.ie/changemakers/phd-scholarships>, <https://www.rdor.eu/about>
- MTU profiles and projects: <https://www.adaptcentre.ie/experts/haithem-afli>, <https://www.adaptcentre.ie/experts/mohammed-hasanuzzaman>, <https://www.rdor.eu/about>, <https://pet.mtu.ie/cemalettin-ozturk>
- TU Dublin and SETU: <https://www.tudublin.ie/explore/faculties-and-schools/computing-digital-data/school-of-computer-science/people/academic-staff/robert-ross.php>, <https://www.tudublin.ie/explore/faculties-and-schools/computing-digital-data/school-of-computer-science/people/academic-staff/sarah-jane-delany.php>, <https://www.tudublin.ie/research-innovation/research/discover-our-research/research-centres/centre-of-explainable-artificial-intelligence/people/academic-staff/dr-m-atif-qureshi.php>, <https://www.setu.ie/Craft/assets/ctas/Agentic-Retrieval-Augmented-Generation-for-Terminology-Translation.pdf>
- Funding landscape summary checked 24 Dec 2026: <https://www.discoverphds.com/advice/funding/irish-research-council-scholarships>
- Direct-position sweep (30 Dec 2026): <https://euraxess.ec.europa.eu/jobs/489907>, <https://www.linkedin.com/posts/bartsiniarski_if-youre-looking-for-a-phd-opportunity-in-activity-7533520984793088000-svd2>, <https://www.scss.tcd.ie/viet.pham/PDF/Recruitment/COINLab_RII_PROTECT_PhDStudents_Recruitment.pdf>, <https://www.findaphd.com/phds/project/phd-student-in-ai-algorithms?p204622>, <https://euraxess.ec.europa.eu/jobs/490435>, <https://www.linkedin.com/posts/panpan-zhou-924950309_i-am-hiring-a-fully-funded-phd-candidate-activity-7507419483918196736-9jOI>, <https://aseados.ucd-cs.ie/vacancies>, <https://pure.ul.ie/en/persons/tiziana-margaria>, <https://people.ucd.ie/madhusanka>, <https://www.scss.tcd.ie/viet.pham>, <https://people.ucd.ie/jufan.zhang/about>, <https://research.universityofgalway.ie/en/persons/panpan-zhou>, <https://people.ucd.ie/an.lekhac>
