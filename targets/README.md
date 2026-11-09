# US companies in Ireland that hire ML or backend engineers

Built for two CVs: `AI_Engineer/tailored/ml-focused/` and
`AI_Engineer/tailored/backend/`. Date: November 2026.

Companion data: `targets/us-companies-ireland.csv` (one row per company).

**Scope.** "American company" means US-headquartered, and the list is
restricted to companies with an Irish site — the CV carries a Stamp 4, so
Ireland is where an application can actually land. AmCham Ireland counts
almost 1,000 US foreign affiliates in Ireland (Irish Times, March 2026) and
245,000 people directly employed by US companies. That ~1,000 is the
population; this file is the slice that plausibly employs ML or
backend/full-stack engineers, which is much smaller.

**139 companies** — 31 with live Irish requisitions, 69 with a
documented Irish engineering hub, 39 with an Irish site but an
unconfirmed engineering function.

By CV: **38 ML-first**, **67 backend-first**, **26 either**, and
**8 to verify** — engineering site confirmed, but the Irish roles are
design/verification/process work, not ML or product backend.

The CSV carries two extra columns since the FindAll pass: `source`
(`curated`, `findall`, or `curated+findall`) and `citation` (the URL that
evidences the Irish engineering presence). 65 rows now have a citation.
Every company here is comfortably above 200 employees globally, so size does
not narrow the list — the Irish engineering function does.

## Start here (highest chance of a reply)

Ordered by fit to the CV that exists today, not by company prestige.

**Send `backend`:**
1. Susquehanna International Group — 74 Irish roles, Python/SQL heavy, hires graduates
2. Stripe — 90 Irish roles, Python/Go backend
3. MongoDB — 63 roles, Dublin is an engineering and product hub
4. Datadog — Dublin is a European engineering hub, Go/Python
5. Squarespace — Senior SWE Backend, Database req live
6. Telnyx — Senior SWE (Python) req live
7. JPMorganChase — Python and agentic-AI platform roles live
8. Fidelity Investments — full-stack, platform and AI-engineering roles live
9. ServiceNow — 600+ Dublin staff, product development
10. Fiserv — Technical Lead req live

**Send `ml-focused`:**
1. DocuSign — ML and Lead ML Engineer reqs live, repeated postings
2. Intercom — AI Infrastructure team behind Fin
3. PayPal — Staff ML Engineer live
4. Workday — Applied AI Engineer reqs live
5. Etsy — ML for search systems
6. Anthropic — Dublin engineering presence
7. Analog Devices — edge AI / robotics simulation in Limerick
8. 2K — ML for games
9. Sirius XM — senior ML roles
10. Dun & Bradstreet — AI Engineer req live

Two finds from the FindAll pass that the hand-built list missed: **Rent the
Runway** runs a 60-person engineering, data and ML team in Galway, and
**eBay** has a Dublin engineering office. Both are cited in the CSV.

## How the confidence levels work

- **A** — the company had live Irish requisitions when this list was built
  (November 2026), and the evidence names the role or the board showed a
  current Irish count. Some counts are Ireland-wide, so filter to
  engineering before you spend an evening on the application.
- **B** — the company has a documented Irish engineering or product hub.
  A req may or may not be open today; check the careers page filtered to
  Ireland before spending time.
- **C** — an Irish site is confirmed but the engineering function there is
  not. Treat as a lead, not a target.

A and B are worth an application. C is worth a five-minute check.

### What the `CV` column does and does not mean

`ML` / `Backend` says which CV fits the work that company does in Ireland,
based on the evidence in the row. `Verify` means the Irish site is real but
the role there is design, verification or process engineering — a chip site
hiring "AI" usually means RTL/UVM verification, not LLM agents. Intel, AMD
and onsemi were checked directly in November 2026 and had no ML roles.

## Tier A — live requisitions (November 2026)

| Company | HQ | Sector | Irish site(s) | CV | Evidence |
|---|---|---|---|---|---|
| 2K (Take-Two) | New York, NY | Gaming | Dublin | ML | Senior ML Engineer live |
| Abbott | Abbott Park, IL | Medtech | Sligo, Longford, Clonmel, Cootehill | ML | Senior Data Engineer (Sligo) live, Data/AI team |
| Amazon | Seattle, WA | E-commerce / cloud | Dublin | Either | 99 open Irish roles |
| Amazon Web Services | Seattle, WA | Cloud | Dublin | Either | 163 open Irish roles |
| Analog Devices | Wilmington, MA | Semiconductors | Limerick | ML | Principal AI/ML Robotics Simulation Engineer live |
| Anthropic | San Francisco, CA | AI lab | Dublin | ML | Dublin engineering / research roles open |
| Bank of America | Charlotte, NC | Banking | Dublin | Either | 12 open Irish roles, technology-heavy |
| Citi | New York, NY | Banking | Dublin | Either | Director of GenAI Engineering live |
| DocuSign | San Francisco, CA | SaaS / e-signature | Dublin | ML | ML Engineer + Lead ML Engineer live (careers.docusign.com) |
| Dun & Bradstreet | Jacksonville, FL | Data & analytics | Dublin | ML | AI Engineer (R-20123) live |
| Etsy | Brooklyn, NY | Marketplace | Dublin | Either | Senior SWE, ML Search Systems live |
| Fidelity Investments | Boston, MA | Financial services | Dublin, Galway | Either | AI Engineering, full-stack and platform roles live |
| Fiserv | Milwaukee, WI | Payments | Dublin | Backend | Technical Lead live |
| Google | Mountain View, CA | Technology | Dublin | Either | 97 open Irish roles; EU HQ + engineering |
| Intercom | San Francisco, CA | Customer-service AI | Dublin | ML | Senior Product Engineer, AI Infrastructure live |
| JPMorganChase | New York, NY | Banking | Dublin, Cork | Either | Cloud Agentic AI, Senior Lead SWE Python live |
| McKesson | Irving, TX | Healthcare distribution | Cork | ML | Sr Specialist, ML Engineering live |
| Microsoft | Redmond, WA | Technology | Dublin | Either | 48 open Irish roles |
| MongoDB | New York, NY | Database | Dublin | Backend | 63 roles; Dublin is an engineering + product hub |
| Oracle | Austin, TX | Technology | Dublin | Backend | Principal Network Reliability Engineer live |
| PayPal | San Jose, CA | Payments | Dublin, Dundalk | ML | Staff ML Engineer live |
| Salesforce | San Francisco, CA | SaaS | Dublin | Either | 221 open Irish roles (most on the board) |
| ServiceNow | Santa Clara, CA | Enterprise SaaS | Dublin | Either | 14 Irish roles; 600+ person Dublin product hub |
| Sirius XM | New York, NY | Media / audio | Dublin | ML | Senior ML Engineer, Senior Staff ML Engineer live |
| Sonatus | Sunnyvale, CA | Automotive software | Dublin | ML | Staff ML Engineer live |
| Squarespace | New York, NY | Website SaaS | Dublin | Backend | Senior SWE Backend, Database live |
| Stripe | South San Francisco, CA | Payments | Dublin | Either | 90 open Irish roles |
| Susquehanna International Group | Bala Cynwyd, PA | Trading | Dublin | Either | 74 open Irish roles; heavy Python/quant |
| Telnyx | Chicago, IL | Telecom API | Dublin | Backend | Senior Software Engineer (Python) live |
| Toast | Boston, MA | Restaurant SaaS | Dublin | Either | 120-job AI R&D expansion announced |
| Workday | Pleasanton, CA | HR & finance SaaS | Dublin | ML | Senior Applied AI Engineer, Applied AI Engineer live |

## Tier B — documented Irish engineering or product hub

| Company | HQ | Sector | Irish site(s) | CV | Evidence |
|---|---|---|---|---|---|
| Adobe Inc. | San Jose, CA | Creative SaaS | Dublin | Backend | Adobe's office directory lists a Dublin, Ireland office. A current Adobe Software Engineer profile is located in Dublin, County Dublin, Ireland, supporting at least one qualifying  |
| AMD | Santa Clara, CA | Semiconductors | Dublin | Verify | Checked Nov 2026: no ML roles in Dublin; site is CPU/GPU design and verification |
| Amgen | Thousand Oaks, CA | Biotech | Dublin | ML | Dun Laoghaire facility + Dublin office |
| Apple | Cupertino, CA | Technology | Cork | Either | Cork is a 6,000+ person campus with engineering and ops |
| Asana | San Francisco, CA | Productivity SaaS | Dublin | Backend | Dublin presence cited by Built In |
| Autodesk, Inc. | San Rafael, CA | Design software | Dublin | Backend | Autodesk describes its Dublin office as having engineering functions. Current professional profiles identify at least two Autodesk employees in Dublin with software-engineering tit |
| Boston Scientific | Marlborough, MA | Medtech | Galway, Clonmel | ML | Galway R&D |
| Bristol Myers Squibb | New York, NY | Pharma | Dublin | ML | Cruiserath + Dublin |
| Broadcom (incl. VMware) | Palo Alto, CA | Semiconductors / software | Cork | Backend | Cork campus |
| Cisco | San Jose, CA | Networking | Dublin | Backend | Dublin engineering presence |
| Clearwater Analytics | Boise, ID | Fintech / investment ops | Dublin | Backend | Enfusion Dublin office (acquired) |
| Cohesity, Inc. | San Jose, CA | Data management | Cork, Dublin | Backend | The Dublin office is described as supporting product development. Public professional profiles identify a Cohesity principal software engineer in Dublin and a current Cohesity soft |
| Datadog | New York, NY | Observability | Dublin | Backend | Dublin is a European hub |
| Datavant | San Francisco, CA | Healthcare data | Galway | Either | Datavant’s announcement identifies Galway as its Global R&D Centre and says it was recruiting engineering roles focused on experienced software professionals. The cited professiona |
| Dell | Round Rock, TX | Hardware / infrastructure | Cork | Backend | Cork campus, engineering and support |
| DraftKings | Boston, MA | Sportsbook / gaming | Dublin | Backend | Dublin engineering team |
| eBay Inc. | San Jose, CA | E-commerce | Dublin | Backend | eBay’s Ireland careers listing identifies engineering roles in Dublin, and an engineering job posting specifies work at the Dublin office. Public professional profiles identify at  |
| Eli Lilly | Indianapolis, IN | Pharma | Limerick, Kinsale | ML | New Limerick and Kinsale sites |
| Expedia Group, Inc. | Seattle, WA | Travel | Dublin | Backend | Expedia Group's careers page identifies its Dublin office. A current professional profile lists an Expedia Group machine learning engineer in Dublin, County Dublin, Ireland. That s |
| GitLab | All-remote, US | Developer tools | Remote Ireland | Backend | All-remote; hires in Ireland |
| Goldman Sachs | New York, NY | Banking | Dublin | Backend | Dublin engineering |
| Guidewire Software, Inc. | San Mateo, CA | Insurance software | Dublin | Backend | Guidewire lists its Dublin office in Blanchardstown, and a Dublin Software Engineer II role is posted for a product-development team, supporting that qualifying engineering work is |
| HubSpot | Cambridge, MA | Marketing / CRM SaaS | Dublin | Backend | Dublin office; check engineering reqs |
| IBM | Armonk, NY | Technology | Dublin | Either | IBM Research Dublin + software |
| Indeed, Inc. | Austin, TX | Job marketplace | Dublin | Either | The Dublin office directory gives the office location and lists staff with software-engineering titles. Additional Dublin-based Indeed professional profiles identify software engin |
| Integral Ad Science, Inc. | New York, NY | Adtech | Dublin | ML | IAS lists an office in Dublin, County Dublin. Eight public professional profiles identify current IAS software-engineering roles located in Dublin or County Dublin, establishing at |
| Intel | Santa Clara, CA | Semiconductors | Leixlip | Verify | Checked Nov 2026: no ML roles at Leixlip; site is fab/process engineering |
| Johnson & Johnson | New Brunswick, NJ | Medtech / pharma | Cork, Limerick | ML | Cork and Limerick sites |
| Klaviyo | Boston, MA | Marketing SaaS | Dublin | Backend | 2025 Dublin office; 100+ roles planned |
| LinkedIn | Sunnyvale, CA | Technology | Dublin | Either | Engineering + EMEA HQ roles |
| Mastercard | Purchase, NY | Payments | Dublin | Either | Dublin is the European Technology Hub + R&D Foundry |
| Medtronic | Minneapolis, MN | Medtech | Galway, Dublin | ML | Galway is a major R&D and manufacturing hub |
| Merck & Co (MSD) | Rahway, NJ | Pharma | Dublin, Cork, Tipperary, Kildare | ML | Large manufacturing + data science footprint |
| Meta | Menlo Park, CA | Technology | Dublin | Either | Engineering roles in Dublin; recheck which |
| Morgan Stanley | New York, NY | Banking | Dublin | Backend | Dublin technology |
| Motorola Solutions | Chicago, IL | Public safety tech | Cork | Backend | The source identifies Motorola Solutions' Global R&D Centre in Cork and says nearly 200 employees are based at Navigation Square, with roles spanning software engineering and other |
| Nasuni Corporation | Boston, MA | Cloud storage | Cork | Backend | Nasuni lists an office in Cork. Current professional profiles identify a Principal Software Engineer, a Senior Software Engineer, and a Consulting Software Engineer working for Nas |
| NETGEAR, Inc. | San Jose, CA | Networking | Cork | Backend | NETGEAR describes its Cork office as an engineering hub. Four current professional profiles identify software-engineering roles at NETGEAR in Cork, County Cork; this supports at le |
| NextRoll | San Francisco, CA | Adtech / ML | Dublin | ML | Dublin is one of four international hubs |
| Northern Trust | Chicago, IL | Custody | Limerick | Backend | Limerick technology centre |
| Notion | San Francisco, CA | Productivity SaaS | Dublin | Backend | Dublin presence cited by Built In |
| onsemi | Scottsdale, AZ | Semiconductors | Limerick | Verify | Checked Nov 2026: no ML roles in Limerick; site is analog/mixed-signal design |
| Optum (UnitedHealth) | Minnetonka, MN | Healthcare | Dublin, Letterkenny | Either | Two Irish sites, engineering and data |
| Palantir | Denver, CO | Data platforms | Dublin | Either | Dublin office; forward-deployed engineering |
| Palo Alto Networks, Inc. | Santa Clara, CA | Security | Dublin | Backend | The company lists its Dublin office at an address in the Republic of Ireland. A current public professional profile places its Director of Data Engineering and Platforms in Dublin, |
| Pfizer | New York, NY | Pharma | Dublin, Cork | ML | Digital/data roles across Irish sites |
| Pluralsight | Draper, UT | Edtech | Dublin | Backend | Grand Canal Dock office |
| Proofpoint, Inc. | Sunnyvale, CA | Security | Cork | Backend | Proofpoint announced a Cork office and said it would house engineering and R&D functions. Seven public professional profiles identify people in Cork with qualifying software engine |
| Qualcomm | San Diego, CA | Semiconductors | Cork | Verify | Unverified; Cork is design/R&D, expect verification not ML |
| Qualtrics | Provo, UT | Experience management SaaS | Dublin | Backend | The Qualtrics Ireland address is in Dublin, and the company states that its Dublin office has a strong engineering presence and an R&D innovation centre. Five distinct current prof |
| Quest Software | Aliso Viejo, CA | IT management software | Cork | Backend | Quest says its Cork teams work across AI engineering and software development, and a professional profile identifies a Quest Staff Software Engineer in Cork, County Cork. The repor |
| Qumulo, Inc. | Seattle, WA | Data storage | Cork | Backend | Qumulo’s announcement confirms an R&D hub in Cork. Current Cork-based Qumulo technical profiles with software-engineering experience support an approximate count of 8; this is a pr |
| Rapid7, Inc. | Boston, MA | Security | Dublin, Galway | Backend | Rapid7 lists Dublin and Galway offices in Ireland. A current Dublin-based Senior Software Engineer profile and a Dublin-based Senior Principal Software Engineer profile support at  |
| Regeneron | Tarrytown, NY | Biotech | Limerick | ML | Industrial operations + data |
| Rent the Runway, Inc. | New York, NY | Fashion rental / e-commerce | Galway | ML | The 10-K reports a 60-person Galway team, primarily in engineering and data analytics. The company’s Ireland site lead also describes the Galway office as having Engineering, Produ |
| Rippling | San Francisco, CA | HR / IT SaaS | Dublin | Backend | Dublin office; mostly GTM roles seen |
| Smartling | New York, NY | Translation SaaS | Dublin | Backend | Dublin office |
| Sojern | Omaha, NE | Travel adtech | Dublin | ML | Dublin office |
| State Street | Boston, MA | Custody / asset servicing | Dublin, Kilkenny | Backend | Large Irish technology footprint |
| Stryker | Kalamazoo, MI | Medtech | Cork, Limerick | ML | Cork and Limerick |
| Thermo Fisher | Waltham, MA | Life sciences | Cork | ML | Cork site |
| ThreatLocker, Inc. | Orlando, FL | Security | Dublin | Backend | The company identifies its Dublin office, and its Dublin listing for a Kernel Software Developer describes coding and maintaining kernel systems. This supports an engineering-devel |
| Uber | San Francisco, CA | Mobility | Limerick | Backend | Limerick centre of excellence |
| Udemy | San Francisco, CA | Edtech | Dublin | Backend | Dublin office |
| UL Solutions Inc. | Northbrook, IL | Testing / compliance | Dublin | Verify | A current public profile lists a Senior Machine Learning Engineer at UL in Dublin, County Dublin. A current UL Solutions AI Laboratory head is also listed in Greater Dublin, and UL |
| Wayfair Inc. | Boston, MA | E-commerce | Galway | Backend | Wayfair’s corporate-office listing includes Galway, Ireland. A public professional profile identifies a Wayfair software engineer in Galway, supporting at least one person in a qua |
| Workhuman | Framingham, MA | HR SaaS | Dublin | Backend | Dublin is the engineering base |
| Yahoo | Sunnyvale, CA | Media / internet | Dublin | Either | Yahoo's announcement identifies its Dublin office and says it supports engineering and research-and-development roles. Four distinct current professional profiles identify Yahoo so |
| Zendesk | San Francisco, CA | Customer support SaaS | Dublin | Backend | Dublin product/engineering, cited by IDA |

## Tier C — Irish site, engineering to verify

| Company | HQ | Sector | Irish site(s) | CV | Evidence |
|---|---|---|---|---|---|
| Airbnb | San Francisco, CA | Travel marketplace | Dublin | Backend | Dublin office; engineering unconfirmed |
| Akamai | Cambridge, MA | CDN / security | Dublin | Backend | Dublin site |
| American Express | New York, NY | Payments | Dublin | Backend | Dublin office |
| Baxter | Deerfield, IL | Medtech | Mayo | ML | Castlebar site |
| BD | Franklin Lakes, NJ | Medtech | Drogheda | ML | Drogheda site |
| Biogen | Cambridge, MA | Biotech | Dublin | ML | Dublin office |
| BlackRock | New York, NY | Asset management | Dublin | Backend | Dublin office |
| Block (Square) | Oakland, CA | Payments | Dublin | Backend | Dublin office |
| Bloomberg | New York, NY | Financial data | Dublin | Backend | Dublin office |
| BNY | New York, NY | Custody | Dublin | Backend | Dublin office |
| Broadridge | Lake Success, NY | Fintech | Dublin | Backend | Dublin office |
| Cadence Design Systems | San Jose, CA | EDA | Cork | Verify | Unverified; EDA R&D, not applied ML |
| Carrier | Palm Beach Gardens, FL | HVAC / industrial | Cork | Backend | Cork site |
| Cloud Software Group (Citrix) | Fort Lauderdale, FL | Software | Dublin | Backend | Dublin site |
| Cloudflare | San Francisco, CA | Security / edge | Dublin | Backend | Dublin office |
| Confluent | Mountain View, CA | Data streaming | Dublin | Backend | Check Irish reqs |
| CrowdStrike | Austin, TX | Security | Dublin | Backend | Dublin office |
| Databricks | San Francisco, CA | Data / AI platform | Dublin | Either | Check Irish reqs |
| Dropbox | San Francisco, CA | SaaS | Dublin | Backend | Dublin office |
| Elastic | San Francisco, CA | Search / observability | Dublin | Backend | Distributed employer; check Ireland |
| Emerson | St. Louis, MO | Industrial automation | Dublin | Backend | Irish site; check software roles |
| Equifax | Atlanta, GA | Credit data | Dublin | Backend | Dublin office |
| FIS | Jacksonville, FL | Fintech | Dublin | Backend | Dublin office |
| GE HealthCare | Chicago, IL | Medtech | Cork | ML | Cork site |
| Gilead Sciences | Foster City, CA | Biotech | Dublin | ML | Dublin office |
| Honeywell | Charlotte, NC | Industrial | Dublin | Backend | Irish site; check software roles |
| Merit Medical | South Jordan, UT | Medtech | Galway | ML | Galway site |
| Microchip Technology | Chandler, AZ | Semiconductors | Cork | Verify | Unverified; expect design/verification, not ML |
| Okta | San Francisco, CA | Identity | Dublin | Backend | Dublin office |
| OpenAI | San Francisco, CA | AI lab | Dublin | ML | Dublin office announced; check engineering reqs |
| Organon | Jersey City, NJ | Pharma | Dublin | ML | Dublin office |
| Snowflake | Bozeman, MT | Data cloud | Dublin | Either | FindAll evaluated and did not match (Nov 2026); check Irish reqs before applying |
| Synopsys | Sunnyvale, CA | EDA | Dublin | Verify | Unverified; EDA R&D, not applied ML |
| Teleflex | Wayne, PA | Medtech | Athlone | ML | Athlone site |
| Twilio | San Francisco, CA | Communications API | Dublin | Backend | Dublin office |
| Viatris | Canonsburg, PA | Pharma | Dublin | ML | Dublin office |
| Visa | San Francisco, CA | Payments | Dublin | Backend | Dublin office |
| Zimmer Biomet | Warsaw, IN | Medtech | Galway | ML | Galway site |
| Zoom | San Jose, CA | Communications | Dublin | Backend | Dublin office |

## The FindAll pass (November 2026)

The hand-built list above was checked against a Parallel FindAll run, which
discovers candidates from the web and validates each one against explicit
match conditions with citations.

- Run: `findall_de5dedfec1384d439e1a7dc5b656f80a`, generator `base`,
  `match_limit` 1000.
- Conditions: US HQ; more than 200 employees; an Irish office where at
  least one software, data, ML or product engineer works.
- **108 candidates generated, 70 matched, 38 rejected.**
- Cost: $0.25 fixed + 70 × $0.03 = **$2.35**.
- It added **23 companies** the hand-built list had missed (mostly
  security, e-commerce and storage firms with Dublin or Cork engineering)
  and attached citations to **42** existing rows.

The city-partitioned expansion (Dublin / Cork / Galway / Limerick runs,
which would surface a different candidate pool each time) was not run: the
API returned `Insufficient credit in account` once the first run finished.
To finish it, `base` costs $0.25 + $0.03 per match, so four city runs are
roughly **$10–15** for another 200–400 candidates; `pro` at $1 per match is
the thorough option if the register is the goal.

**Entity resolution is manual.** FindAll returns legal names, so `Alphabet
Inc.` and `Google LLC`, `Broadcom (CA) Ireland` and `VMware LLC`, and
`ON Semiconductor Corporation` and `onsemi` arrive as separate rows and
have to be folded together. Consultancies (`Slalom`, `Ascendion`) satisfy
the conditions without being product-engineering employers, so they were
dropped. `CA Technologies` was dropped as a defunct entity now inside
Broadcom.

**Evaluated and did not match:** Snowflake (still on the C list, now
flagged), Gartner, HP Inc., Agilent, Turnitin, MSD Ireland (local entity;
the US parent is counted elsewhere), PwC Ireland (not US-headquartered).
The remaining 31 rejected candidates were engineering consultancies,
construction firms and entity-resolution noise. A rejection is evidence,
not proof: `base` is the cheap generator, so a company can be real and
simply outside the pool it searched.

## Why this is not 1,000 rows

The ~1,000 US affiliates include manufacturing plants, shared-service
centres, sales offices and fund administrators. A pharma plant in Sligo with
900 staff may employ two data engineers; a payments company in Dublin with
400 staff may employ 150 engineers. Counting companies rather than
engineering headcount is the wrong filter for a job search, so this file is
weighted toward engineering density, not toward the register.

If you want the register anyway, the enumeration path is:

1. **AmCham Ireland** — `amcham.ie` publishes the member base only through
   the annual US-Ireland Business Report and the members' portal; there is no
   public A–Z list. The report PDF is at
   `amcham.ie/media/tkzjs4y4/amcham-2026-us-ireland-business-report-digital.pdf`.
2. **IDA Ireland** — `idaireland.com` publishes sector pages and success
   stories rather than a client list. The annual report gives the totals
   (~1,800 clients, 312,468 employees) but not names.
3. **LinkedIn** — the only practical enumeration: Companies → filter
   Location = Ireland, Industry = Software Development / IT Services /
   Financial Services / Biotechnology, Company size = 201+.
   `linkedin.com/company/...` also shows "headquarters" so you can keep only
   US-HQ firms.
4. **Job boards with employer counts** — the fastest way to see who is
   actually hiring engineers right now:
   - `eurotoptech.com/jobs/country/ireland` (1,840 roles, employer counts)
   - `techjobs.ie` (281 roles, full-stack / data / AI split)
   - `hiringnow.ie/careers/machine-learning-engineer/` (21 ML roles)
   - `dreamworkhq.com/jobs/machine-learning-engineer/dublin`
   - `ie.indeed.com` with `q=machine+learning+engineer&l=Ireland`

## How to use this with the two CVs

| Segment | CV to send | Why |
|---|---|---|
| AI labs, adtech, gaming, observability | `ml-focused` | The ML bullets (evaluation, orchestration, LLM pipelines) lead |
| Banks, payments, custody, enterprise SaaS | `backend` | The platform/API/durable-workflow skills lead |
| Medtech and pharma | `ml-focused` | Data/AI teams sit closer to the science than to the product API |
| Trading (SIG) and quant-adjacent fintech | `backend` | Python/Go/SQL and data plumbing beat ML framing |
| Chip design and verification | neither, usually | Irish sites are RTL/UVM, physical design and fab process; ML teams sit at HQ. Check the req names ML before sending either CV |

Per application, change only: the title line, the first sentence of the
summary, and which two bullets lead. Everything else stays.

## Caveats

- Company sizes are all well over 200 employees globally; the filter is not
  the differentiator, the Irish engineering function is.
- "Irish site" means the company has a registered Irish operation, not that
  the site does engineering. Tier B and C exist to make that distinction
  explicit.
- Postings expire. Tier A was true in November 2026 and should be rechecked
  before applying.
- Deliberately excluded: Irish-headquartered or Irish-incorporated companies
  (Accenture, Kerry, CRH), non-US multinationals (SAP, Siemens, Philips,
  Atlassian, Canva, AstraZeneca), and Chinese-owned firms with Dublin offices
  (TikTok, Huawei, JD.com) even where they hire heavily.
