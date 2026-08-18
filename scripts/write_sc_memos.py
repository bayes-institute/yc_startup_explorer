import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

memos = {}

# ------------------------------------------------------------------
# SCAPE
# ------------------------------------------------------------------
memos["scape"] = r"""# Investment Memo: Scape

**Batch:** YC S24 | **Stage:** Seed | **Location:** Stockholm, Sweden | **Team Size:** 5
**Website:** https://scape.app | **YC Partner:** Gustaf Alstromer

---

## 1. Executive Summary

Scape is building an AI-native email inbox that replaces passive email clients with a proactive agent. Rather than requiring users to read and respond to every message, Scape surfaces only emails that need attention and prepares drafted responses ready to review and send. Founded in 2024 in Stockholm by Melvin Hagberg, the company went through YC S24 with Gustaf Alstromer as partner. The company has moved unusually fast on enterprise compliance: GDPR-compliant, ISO 27001 certified, and SOC 2 Type II compliant, with zero customer data used for model training. A Business Insider feature in July 2026 named Scape a credible Gmail challenger. The core investment question is whether an AI-enhanced email client is a durable standalone product or a feature that Google and Microsoft will absorb into their free offerings.

---

## 2. Company Overview

| Attribute | Detail |
|-----------|--------|
| Founded | 2024 |
| Batch | YC S24 |
| Headquarters | Stockholm, Sweden |
| Team | 5 |
| Website | scape.app |
| Tagline | The intelligent inbox that works for you |
| Social | Twitter: @scapeinbox, LinkedIn: getscape |

Scape was founded by Melvin Hagberg and went through Y Combinator Summer 2024. The product is a standalone email inbox that uses AI to triage incoming mail, surface high-priority items, and pre-draft replies. The trust center documents enterprise compliance: GDPR, ISO 27001, and SOC 2 Type II, with zero customer data used for model training. This compliance posture is atypically mature for a year-old startup and is a deliberate wedge into regulated enterprise buyers.

---

## 3. Problem Statement

Email remains the dominant professional communication channel, yet the core inbox experience has barely changed in 30 years. The average knowledge worker spends 2-4 hours per day in email, much of it on low-value triage: scanning threads, deciding what to read, composing routine replies. Existing AI add-ons from Google and Microsoft bolt AI onto legacy paradigms and still require users to invoke AI actively. The deeper problem is attention fragmentation: inboxes treat every message as equally urgent, creating cognitive load that degrades focus. No existing product has solved proactive prioritization and response drafting at professional scale.

---

## 4. Solution and Product

Scape is a ground-up AI-first inbox replacement with two core capabilities:

- **Proactive triage:** Surfaces only emails requiring attention, filtering noise autonomously.
- **Pre-drafted replies:** Prepares a reply draft for actionable emails, reducing composition to seconds.

Three pricing tiers exist: a 7-day Trial, a Plus plan for individuals, and an Enterprise plan with custom pricing. Zero customer data used for training is a key differentiator when selling into regulated industries. An active early-access waitlist suggests controlled growth and continued product refinement.

---

## 5. Market Opportunity

Roughly one billion knowledge workers globally use email as their primary work tool. The serviceable addressable market for an AI-first, security-compliant inbox includes tens of millions of enterprise professionals in regulated verticals where SOC 2 and ISO 27001 are procurement prerequisites.

At modest SaaS ARPU of $15-30 per user per month, 1% enterprise penetration represents a $2-4B+ annual revenue opportunity. Superhuman demonstrated willingness to pay for a meaningfully better email experience, reaching approximately $30M ARR with around 75K paid users. That benchmark establishes both market existence and the scale ceiling for a focused premium inbox.

---

## 6. Business Model and Pricing

SaaS subscription with three tiers: Trial (7 days), Plus (individual), Enterprise (custom). Specific prices are not publicly disclosed. The model is straightforward seat-based SaaS. Enterprise contracts require ACV negotiation; the compliance certifications are direct enablers of enterprise procurement. Gross margins should be strong given minimal variable costs per user beyond LLM inference.

---

## 7. Traction and Milestones

- YC S24 acceptance with Gustaf Alstromer as partner.
- ISO 27001 and SOC 2 Type II certifications achieved within one year of founding.
- Business Insider feature, July 2026: The Quest to Kill Gmail Finds a New AI Challenger.
- Active early-access waitlist indicating product is live but in controlled rollout.
- Plus and Enterprise plans listed publicly, implying paying customers exist.

Traction signals are qualitatively strong but quantitatively undisclosed. The compliance certifications are disproportionately mature for a 5-person team, suggesting prior enterprise software experience or exceptional early prioritization.

---

## 8. Competitive Landscape

| Competitor | Approach | Weakness vs. Scape |
|-----------|----------|-------------------|
| Gmail with Gemini | AI features in Gmail | Not a replacement; Google trains on data |
| Outlook with Copilot | AI features in Outlook | Bolt-on; not proactive |
| Superhuman | Premium speed-first inbox | Minimal AI agency; no compliance focus |
| Hey by Basecamp | Opinionated inbox with triage | No AI generation; limited enterprise appeal |
| Shortwave | AI email for Google Workspace | Consumer-focused; weaker compliance story |

Scape combines proactive AI agency (not just search or summarize), enterprise compliance stack, and a standalone product rather than a plug-in. The key competitive threat is Google and Microsoft embedding comparable features for free.

---

## 9. Team Assessment

**Melvin Hagberg -- Founder and CEO**

Stockholm-based founder in a Nordic ecosystem that has produced strong B2B SaaS companies. Gustaf Alstromer as YC partner (former Airbnb growth lead) implies product-quality conviction and enterprise distribution guidance. The single-founder structure is a risk factor. Limited public biographical information is available beyond the founder role.

---

## 10. Key Risks

1. **Feature vs. product risk.** Google and Microsoft can replicate proactive AI triage as a free feature, eliminating the rationale for a standalone inbox for most users. The window to establish switching costs is narrow.

2. **Single-founder concentration.** Parallel product development and enterprise sales demands are difficult for one founder to sustain.

3. **Distribution moat.** Email clients benefit from network effects via calendar integrations and shared threads. Acquiring users away from embedded Gmail and Outlook is high-friction.

4. **Pricing pressure.** The premium email market is smaller than it appears; most users resist paying separately for an inbox when Gmail and Outlook are effectively free.

5. **AI commoditization.** Foundation model improvements rapidly narrow the quality gap between boutique AI inboxes and platform-native features.

6. **Team scale.** Five people pursuing enterprise sales, product development, and compliance maintenance simultaneously is a significant execution strain.

---

## 11. Investment Thesis

**Bull case.** Email has not been fundamentally reinvented despite being a $100B+ software category. Scape has an unusually mature compliance posture for a seed-stage company, unlocking enterprise procurement channels that consumer AI inboxes cannot access. If the team signs 5-10 enterprise logos in regulated industries, they establish a data-governance moat that Google cannot easily replicate inside Gmail due to its own data use policies. Gustaf Alstromer provides credibility and go-to-market counsel from prior scaling experience.

**Bear case.** Google and Microsoft have unlimited distribution, free bundling leverage, and are investing billions in the same AI-triage features. Superhuman has not achieved escape velocity after a decade. Scape faces a steeper hill with fewer resources.

**Recommendation.** Conditional interest. We would seek evidence of enterprise revenue, paying customer count, and founder background before committing. Diligence focus: ARR, enterprise pipeline, and prior enterprise sales experience.

---

## 10 Founder Questions

1. **Revenue and growth.** What is your current ARR, MRR, and month-over-month growth rate? How many paying customers do you have today, split between individual and enterprise?

2. **Enterprise pipeline.** Which industries are your top enterprise prospects in, and how long is your average sales cycle from first contact to signed contract?

3. **Moat articulation.** How do you respond to the objection that Google and Microsoft will add proactive AI triage directly into Gmail and Outlook within 12 months, eliminating the need for a standalone client?

4. **Founder background.** What prior experience does Melvin have in enterprise software, AI, or consumer productivity? What draws him specifically to the email problem?

5. **Compliance ROI.** ISO 27001 and SOC 2 Type II are expensive for a 5-person team. What specific enterprise deals or procurement requirements necessitated this investment, and what has been the conversion lift?

6. **AI infrastructure.** Which foundation models power triage and drafting? What is your unit economics on LLM costs per user per month, and how do you maintain quality as base models evolve?

7. **Churn and retention.** What is your monthly churn rate on Plus subscribers? What are the most common cancellation reasons?

8. **Distribution strategy.** Beyond press coverage and the YC network, what is your primary acquisition channel? What is your blended CAC and LTV?

9. **Product roadmap.** Email triage and drafting will be table stakes in 18 months. What capabilities make Scape defensibly different in 2027 -- meetings, calendar, cross-platform integrations?

10. **Team expansion.** Where are the next 3-5 hires going? Do you plan to hire a co-founder or an experienced enterprise sales lead, and on what timeline?
"""

# ------------------------------------------------------------------
# SCILOOP
# ------------------------------------------------------------------
memos["sciloop"] = r"""# Investment Memo: Sciloop

**Batch:** YC F25 | **Stage:** Seed | **Location:** San Francisco, CA | **Team Size:** 6
**Website:** https://sciloop.dev | **YC Partner:** Aaron Epstein

---

## 1. Executive Summary

Sciloop creates expert-level STEM problems that frontier AI models cannot solve, then sells the resulting datasets to AI labs for model training, evaluation, and reinforcement learning. Founded by Bilal Asmatullah and Osman Siddique -- both International Physics Olympiad medalists from MIT -- the company has assembled a global network of IMO, IPhO, IChO, and IBO gold medalists to produce genuinely hard problems. On Sciloop's internal benchmark (OLYMPIAD-M), GPT-5.4 Thinking scores 30.2%, Claude Opus 4.6 scores 23.8%, and Gemini 3.1 Pro scores 22.1% -- far below the near-100% scores these models achieve on public benchmarks. The market timing is excellent: frontier AI labs have largely exhausted public training data and are actively seeking hard, expert-verified reasoning problems. Key risks are customer concentration (a small number of labs are the buyers), in-house substitution (labs hiring olympiad medalists directly), and benchmark saturation.

---

## 2. Company Overview

| Attribute | Detail |
|-----------|--------|
| Founded | 2025 |
| Batch | YC F25 |
| Headquarters | San Francisco, CA |
| Team | 6 |
| Website | sciloop.dev |
| Tagline | Expert STEM reasoning data for frontier AI labs |
| Social | Twitter: @SciloopAI, LinkedIn: sciloop-labs |

Sciloop (YC F25) was founded in 2025 by two MIT students who are both International Physics Olympiad medalists. The company sits at the intersection of two durable trends: the demand from frontier AI labs for ever-harder training and evaluation data, and the scarcity of human experts capable of producing problems that modern AI cannot shortcut through memorization or pattern-matching.

---

## 3. Problem Statement

Frontier AI labs have largely exhausted publicly available training data. The next phase of reasoning model improvement depends critically on high-quality, hard, verifiable problems that models cannot solve through memorization or shallow pattern-matching. Three sub-problems make this hard to solve internally:

- **Supply scarcity.** The population capable of creating genuinely novel olympiad-grade problems is tiny -- IMO and IPhO medalists number in the hundreds globally per year.
- **Quality verification.** Problems must be novel (not on the internet), correct (expert-verified), and calibrated to the right difficulty tier to generate useful training signal.
- **Contamination risk.** Models performing well because test data leaked into training is a growing credibility crisis. Labs need continuously refreshed, never-before-published problems.

Public benchmarks like MATH, MMLU, and GPQA are now largely saturated. Models scoring 90%+ on these datasets need harder evaluation infrastructure to differentiate frontier from near-frontier capability.

---

## 4. Solution and Product

Sciloop operates a two-sided marketplace with four enterprise product categories.

**Supply side -- Expert contributors:** A global network of olympiad gold medalists and top competitive programmers across math, physics, chemistry, biology, and CS. Compensation at $225 per problem with flexible, no-deadline submission. Planned expansion into law, economics, medicine, and humanities.

**Demand side -- AI lab datasets:**

1. **Reasoning model evaluation sets.** Olympiad-style tasks tracking multi-step mathematical and scientific reasoning; frontier models score 0-30% on the hardest tier.
2. **SFT and post-training data.** Verified solutions with structured rationales for supervised fine-tuning to improve chain-of-thought quality.
3. **Preference and reward model data.** Pairwise comparisons with expert adjudication on correctness, novelty, and reasoning depth for RLHF and reward model training.
4. **Custom frontier benchmark design.** Bespoke benchmark construction with anti-contamination controls, domain targeting, and operational delivery specs.

The OLYMPIAD-M benchmark scores (GPT-5.4 Thinking at 30.2%, Claude Opus 4.6 at 23.8%) demonstrate both working product and powerful sales messaging -- every competing lab seeing those scores wants to improve them.

---

## 5. Market Opportunity

The global AI training data market was estimated at $2-4B in 2024, growing 25-35% annually as labs shift from compute-scaling to data-quality-scaling. The specialized reasoning data segment is a premium sub-market with limited suppliers and concentrated demand.

There are approximately 10-15 frontier AI labs globally. Each lab annual training data budget runs into hundreds of millions of dollars. Even modest contracts of $1-5M per lab per year for specialized reasoning data represent a significant market for a lean team.

Benchmark economics add a separate driver: AI capability benchmarks drive billions in enterprise sales, recruiting, and investor attention. Labs have strong incentives to pay for evaluation data that credibly tracks frontier progress, as proprietary hard benchmarks become competitive differentiators in their own right.

TAM for specialized reasoning evaluation and training data: $500M-$2B annually at current lab spending levels, growing with model training budgets.

---

## 6. Business Model and Pricing

Sciloop operates a B2B data supply model:

- **Ready-now datasets.** Pre-curated evaluation, SFT, RLHF, and reward model data sold on a per-dataset or volume basis.
- **Built-to-spec datasets.** Custom benchmark and training set construction for specific lab requirements, priced on scope and volume.
- **Expert contributor compensation.** $225 per problem publicly posted, establishing a clear supply-side cost structure.

The business has a marketplace margin structure: the difference between lab-facing prices and contributor compensation. Given the scarcity of olympiad-level experts and lab demand urgency, gross margins on custom builds should be 60-80%. Revenue is likely project or contract-based at this stage rather than recurring SaaS, creating lumpy but potentially large cash flows.

---

## 7. Traction and Milestones

- YC F25 acceptance with Aaron Epstein as partner, known for technical and data-infrastructure bets.
- OLYMPIAD-M benchmark published with disclosed model scores -- GPT-5.4 Thinking at 30.2%, Claude Opus 4.6 at 23.8%, Gemini 3.1 Pro at 22.1%.
- Expert network operational with live batches in progress (14 of 25 problems in a visible batch) and a $225 per problem compensation structure.
- Dedicated enterprise page at sciloop.dev/enterprises with detailed product descriptions and direct contact at team@sciloop.dev.
- Blog content: The Art of Breaking Frontier AI Models, establishing thought leadership in AI evaluation.
- YC launch post: Sciloop: The AI Scientific Researcher.

Specific revenue or signed customer information is not publicly available. Given YC F25 batch timing, the company is at pre-revenue or very early revenue stage.

---

## 8. Competitive Landscape

| Competitor | Approach | Position vs. Sciloop |
|-----------|----------|---------------------|
| Scale AI | Broad data labeling and annotation | Generalist; limited olympiad-expert supply chain |
| Turing | Crowdsourced developer and math problems | Lower quality ceiling; less curated |
| Epoch AI | Benchmark research and analysis | Research-oriented, not a data supplier |
| Internal lab teams | OpenAI and Anthropic hire PhD researchers | High cost, limited scale; a potential customer |

Sciloop differentiates through its olympiad-medalist supply chain that is extremely hard to replicate quickly, focus on problems AI cannot already solve (verified difficulty), and end-to-end dataset products covering eval, SFT, RLHF, and reward modeling rather than raw problem sets. The most credible competitive threat is Scale AI moving upmarket into expert reasoning data.

---

## 9. Team Assessment

**Bilal Asmatullah -- Co-founder**

International Physics Olympiad 2022 medalist. MIT student on leave. ML research experience at MIT CSAIL. The ability to personally solve the hardest problems Sciloop sells is a rare founder advantage -- he understands the product quality bar from the inside.

**Osman Siddique -- Co-founder and CTO**

International Physics Olympiad 2022 medalist and two-time highest national scorer. CS student at MIT on leave. ML research experience at MIT CSAIL. Technical lead on platform and benchmark infrastructure.

The founding team is exceptionally credentialed in exactly the domain they are selling into. MIT CSAIL ML research experience means they understand what AI labs actually need from training data as practitioners who have worked with models. Their olympiad backgrounds mean they personally know the population of potential expert contributors -- a supply-side moat that cannot be quickly replicated by a well-funded competitor without these relationships.

---

## 10. Key Risks

1. **Customer concentration.** If revenue comes from 2-3 AI labs, losing one contract is potentially existential. Labs may shift priorities or reduce vendor spending.

2. **In-house substitution.** Large labs may hire olympiad medalists directly and build internal problem-creation pipelines. Sciloop must be cheaper and faster than internal teams to sustain the relationship.

3. **Benchmark saturation.** If labs achieve high performance on Sciloop hardest benchmarks within 18-24 months, the company must continuously produce harder problems -- an arms race with its own customers.

4. **Supply-side quality control.** As Sciloop scales beyond the founders personal networks, maintaining the quality ceiling becomes operationally challenging.

5. **Pricing power.** Labs have strong procurement leverage and may seek to license perpetually for a one-time fee or negotiate de facto exclusivity at unfavorable terms.

6. **IP and legal risk.** The legal status of AI training data and ownership of expert contributor outputs is unsettled. Labs may demand indemnification rights that are difficult to provide.

---

## 11. Investment Thesis

**Bull case.** The reasoning data market is one of the most defensible niches in AI infrastructure. Frontier model improvement increasingly depends on hard, expert-authored problems, and the supply of qualified problem-creators is genuinely scarce. Bilal and Osman are among the roughly 50-100 people in the world who can personally produce this content, know the people who can produce it at scale, and understand what AI labs need from a technical standpoint. If they can sign 2-3 lab contracts and demonstrate recurring refresh cycles, this becomes a high-margin data business with near-zero customer acquisition cost. The benchmark scores published are exceptional marketing: showing that GPT-5.4 Thinking scores 30% on their problems is an effective sales pitch to every competing lab.

**Bear case.** Market is small with 10-15 customers globally, customer leverage is extreme, and the substitution threat from well-resourced labs building internal teams is real. Benchmark data businesses can be one-time buys rather than recurring subscriptions.

**Recommendation.** High conviction. The founding team credentials are exceptional and directly relevant. The market timing is near-perfect -- labs are actively seeking this type of data right now. We would seek a meeting to understand the revenue pipeline with specific labs, pricing structure, and exclusivity arrangements before committing.

---

## 10 Founder Questions

1. **Lab pipeline.** Which AI labs are you in active commercial discussions with today? Are any deals signed or in final negotiation, and what is the typical contract size and term?

2. **Exclusivity dynamics.** Do labs request exclusive rights to datasets or benchmarks? How do you price exclusivity vs. multi-lab licensing, and how does exclusivity affect your ability to serve multiple labs simultaneously?

3. **Contamination lifecycle.** Once a lab trains on a Sciloop dataset, how long before that benchmark becomes contaminated and useless for evaluation? What is the refresh cadence and economics?

4. **Supply chain scaling.** How many active expert contributors do you have today? What fraction of applicants pass your quality filter, and what is the pipeline to grow to 500+ contributors without diluting problem quality?

5. **In-house threat.** OpenAI reportedly has internal problem-creation initiatives. How do you prevent labs from replicating your supply chain by hiring medalists directly?

6. **Pricing model.** How do you price datasets today -- per problem, per dataset, or annual contract? What is the blended gross margin after contributor compensation, verification, and infrastructure?

7. **Data IP and indemnification.** What IP ownership terms govern the problems created by contributors? Do you indemnify labs against contributor claims? Have any labs raised IP concerns in diligence?

8. **Expansion into non-STEM domains.** The website mentions law, economics, and medicine as future expansion areas. What is your theory for why olympiad-medalist networks translate into these domains?

9. **Revenue to date.** What is your total revenue to date, and what is the revenue trajectory month-over-month? Are contracts recurring vs. one-time project-based?

10. **Competition from Scale AI.** Scale AI has existing lab relationships and operational infrastructure. How specifically does Sciloop win against a well-resourced Scale AI push into expert reasoning data?
"""

# ------------------------------------------------------------------
# SCISPOT-IO
# ------------------------------------------------------------------
memos["scispot-io"] = r"""# Investment Memo: Scispot

**Batch:** YC S21 | **Stage:** Series A | **Location:** Kitchener, Canada | **Team Size:** 16
**Website:** https://scispot.io | **Series A:** $8M (June 2026)

---

## 1. Executive Summary

Scispot is the operating system for modern biotech labs -- a unified platform combining Electronic Lab Notebook (ELN), Laboratory Information Management System (LIMS), Laboratory Information System (LIS), Quality Management System (QMS), data integration middleware (GLUE), and AI agents (Scibot) in a single configurable product. Founded in 2020 by Guru Singh and Satya Singh, the company graduated from YC S21 and has grown to 16 employees with 100+ biotech customers. In June 2026, Scispot closed an $8M Series A. The AI layer -- including Scibot, an MCP integration with Claude, and Smart Actions for instrument data processing -- positions Scispot at the intersection of biotech digitization and the AI-in-science wave. Key risks are the breadth-vs-depth trade-off for a 16-person team, slow biotech procurement cycles, and competition from well-funded incumbents such as Benchling and Labvantage.

---

## 2. Company Overview

| Attribute | Detail |
|-----------|--------|
| Founded | 2020 |
| Batch | YC S21 |
| Headquarters | Kitchener, Canada |
| Team | 16 |
| Website | scispot.io |
| Tagline | The Best Data Infrastructure for Biotechs |
| Series A | $8M (June 2026) |
| Customers | 100+ biotechs |

Scispot was founded by Guru Singh (CEO, biotech researcher turned entrepreneur) and Satya Singh (CPO/COO, former Hotels.com and Expedia product leader). The company thesis is that biotech labs need an integrated data platform rather than a patchwork of disconnected tools, and that the winning product will be the most configurable platform that does not require engineering resources to set up.

---

## 3. Problem Statement

Biotech labs operate with fragmented, disconnected data infrastructure. A typical mid-size biotech stitches together 15-30 separate software tools: a separate ELN, LIMS, sample tracking system, inventory system, QMS, instrument-specific software, and point integrations between them. This creates data silos where experiment data lives in incompatible formats, making cross-analysis and AI/ML impossible without bespoke engineering. Regulatory readiness for FDA 21 CFR Part 11, GLP, and GMP requires audit trails across systems that were never designed to interoperate. Existing solutions -- Benchling for ELN, Labvantage for LIMS, Veeva for QMS -- are expensive, require months of IT implementation, and lack native integration.

---

## 4. Solution and Product

Scispot offers a modular, no-code-configurable lab operating system.

**Core platform:** Lab Operating System (LabOS) as the unified data and workflow layer; GLUE as integration middleware connecting instruments, third-party apps, and data streams; alt-ELN for wet and dry labs; alt-LIMS with no-code and API configuration; alt-LIS; and alt-QMS with full compliance support.

**Technology layer:** Labflows for sample-centric workflow automation; Labsheets for scientific databases with templates; Labspace for collaborative experiment design; Computational Toolkit with APIs, Jupyter Notebook, R Studio, and GPT-4 integration; Smart Actions to convert instrument file outputs into structured review-ready data.

**AI layer:** Scibot AI lab assistant; MCP integration with Claude for governed access to lab data; GLUE Robo for lab automation with robots and instruments; Plato, a multi-well plate AI agent.

The key differentiator is configurability without engineering resources -- a principal scientist can set up Scispot through a GUI rather than waiting 6-12 months for an IT-led LIMS implementation.

---

## 5. Market Opportunity

The global LIMS market was valued at approximately $1.5B in 2023, growing at 7-9% annually. Including adjacent ELN (~$500M), QMS (~$1B), and lab automation software markets, the total lab software opportunity is $3-5B annually. The AI-in-biotech infrastructure market is growing at 40%+ annually.

Scispot targets labs that have outgrown Excel and paper but cannot afford or implement enterprise LIMS. This middle market is estimated at $500M-$1B in annual software spend and is underserved by expensive enterprise vendors. With 100+ customers and an $8M Series A, Scispot has demonstrated repeatable sales into this segment.

---

## 6. Business Model and Pricing

Scispot operates on a SaaS subscription model with pricing available via demo request, indicating a sales-led model. Revenue is driven by platform subscription fees, implementation and onboarding services, and enterprise contracts. With 100+ customers and a 16-person team, the implied revenue range is $2-6M ARR based on typical LIMS/ELN ACV of $20K-$60K per customer per year. Gross margins in SaaS LIMS businesses typically run 65-75%; implementation services compress blended margins to 55-65%.

---

## 7. Traction and Milestones

- 100+ biotech customers publicly stated, corroborated by named testimonials across multiple companies.
- $8M Series A closed June 2026 -- institutional validation of business model and growth trajectory.
- YC S21 graduation.
- Seven product launches on YC including Scibot, MCP integration, GLUE Robo, and Smart Actions, demonstrating consistent product velocity.
- AWS Marketplace listing for Lab Operating System and GLUE (January 2024), enabling co-sell with AWS enterprise relationships.
- Press coverage: BetaKit Series A announcement, GeekWire profile, PRWeb product launches.
- Named customer testimonials from Directors, Computational Biologists, Application Architects, and CEOs.
- Two open job postings.

---

## 8. Competitive Landscape

| Competitor | Focus | Weakness vs. Scispot |
|-----------|-------|---------------------|
| Benchling | ELN-first enterprise biotech | High cost; slow implementation; weaker LIMS/QMS integration |
| Labvantage | Enterprise LIMS | Expensive; IT-heavy; limited AI layer |
| Veeva Vault | QMS and regulatory, pharma | Not a lab-operations tool; pharma-focused |
| Thermo Fisher SampleManager | LIMS for large pharma | Overkill for mid-size biotech; not configurable |
| Airtable and Notion | General-purpose databases | Not compliance-ready; no instrument integration |

Scispot differentiates through breadth of integrated modules, no-code configurability, and a native AI layer at a price point accessible to small and mid-size biotechs. The primary risk is Benchling, the well-funded incumbent targeting the same market.

---

## 9. Team Assessment

**Guru Singh -- Co-founder and CEO**

Biotech researcher by training. Founded biotech communities, a cancer foundation, and a biotech trade association in India. Prior experience scaling life science startups including Scientist.com, Science Exchange, and LabTwin. Deep domain expertise in biotech operations and data infrastructure with a personal network in the biotech founder and operator community.

**Satya Singh -- Co-founder, Chief Product and Operating Officer**

Engineer turned product manager. Prior experience at Hotels.com and Expedia building large-scale consumer platforms. Expertise in product UX, growth marketing, and platform products.

The founding team is complementary: Guru brings biotech domain credibility and customer relationships; Satya brings product and platform execution discipline from scaled tech companies. This is a strong combination for vertical SaaS where both customer trust and product quality must be high.

---

## 10. Key Risks

1. **Product breadth vs. depth.** Building ELN, LIMS, LIS, QMS, GLUE, and AI agents simultaneously is an enormous surface area for a 16-person team. Focused competitors may execute deeper features faster.

2. **Benchling competition.** Benchling has raised $200M+ and has deep relationships with major biotechs. If Benchling expands downmarket, it could squeeze the Scispot core customer base.

3. **Sales cycle length.** Biotech lab software purchases involve scientific staff, IT security review, compliance officers, and procurement -- cycles of 3-9 months are common.

4. **Regulatory complexity.** Labs operating under GLP, GMP, or FDA 21 CFR Part 11 require validated software. Maintaining validation status across continuous product updates is operationally expensive.

5. **Churn from biotech funding volatility.** Small biotech customers are highly sensitive to funding cycles. Correlated churn during biotech funding downturns is a real risk.

6. **AI differentiation durability.** If Benchling and Thermo Fisher integrate LLMs with equivalent data governance, the Scispot AI edge erodes.

---

## 11. Investment Thesis

**Bull case.** Scispot has executed a credible lab-operating-system strategy in a market that desperately needs it. Fragmentation of biotech lab software creates a genuine wedge for an integrated, configurable platform. With 100+ customers, an $8M Series A, and six product launches including an AI agent, the company has demonstrated product-market fit across multiple modules. The founding team is uniquely credentialed -- domain expert CEO paired with platform product leader. The AI wave in biotech is just beginning; Scispot MCP integration with Claude puts it ahead of legacy LIMS vendors who have no AI roadmap. If Scispot becomes the default data layer for 1,000+ mid-size biotechs, it is worth $500M+ at scale.

**Bear case.** The product is very broad for a 16-person team. Benchling is a well-funded, focused competitor with stronger brand recognition. Biotech customer churn during funding downturns could be severe.

**Recommendation.** Positive. The Series A close validates the business model. We would seek detailed ARR, NRR, and churn data before committing. Key diligence areas: customer NRR, CAC/LTV by segment, and competitive displacement wins vs. Benchling.

---

## 10 Founder Questions

1. **ARR and growth.** What is your current ARR and YoY growth rate post-Series A? What is your net revenue retention across the 100+ customer base?

2. **Benchling competition.** How often do you compete directly with Benchling, and what is your win rate? What is your primary winning argument against a well-funded competitor?

3. **Churn and biotech funding risk.** How has customer churn correlated with biotech funding downturns in 2022-2023? What percentage of customers are Series A+ biotechs vs. seed-stage?

4. **AI differentiation.** Scibot and the MCP Claude integration are differentiated today, but incumbents can add AI features quickly. What is the sustainable AI moat?

5. **Module depth vs. breadth.** With six or more products, which modules generate 80% of your ARR? Where are you deepest vs. thinnest?

6. **Compliance validation.** How do you maintain FDA 21 CFR Part 11 and GLP validation status across continuous product releases? Does this cap your release velocity?

7. **Enterprise expansion.** Post-Series A, are you targeting larger pharma or CRO customers? What does the ACV look like at the enterprise tier vs. your current average?

8. **GLUE and instrument integration.** How many instruments and third-party apps are natively supported today, and what does the integration pipeline look like for the next 12 months?

9. **Use of Series A proceeds.** How are the $8M being deployed -- headcount, sales, product, or compliance infrastructure? What milestones will this capital fund you to?

10. **International expansion.** What percentage of customers are outside North America? Is the EU regulatory compliance stack roadmapped, and if so, what is the timeline?
"""

# ------------------------------------------------------------------
# SCOOP
# ------------------------------------------------------------------
memos["scoop"] = r"""# Investment Memo: Scoop

**Batch:** YC F25 | **Stage:** Seed | **Location:** San Francisco, CA | **Team Size:** 2
**Website:** https://scooplabs.ai | **YC Partner:** Tom Blomfield

---

## 1. Executive Summary

Scoop is building AI agents that automate the manual document consolidation and preparation required for Investigational New Drug (IND) submissions -- the regulatory gateway biotechs must pass before beginning human clinical trials. Today, an IND submission requires months of manually stitching together reports from multiple contractors and internal teams; Scoop compresses this to days. Founded in 2025 by Vincent Park (ex-Persona, Dropbox) and Jay Kwon (ex-Google Search AI/Gemini CoT, Genentech, Corestem), Scoop has a rare founding team spanning enterprise software execution and deep biotech regulatory experience. The problem is real, the pain is acute (months of delay equals millions in capital costs), and the initial wedge is a well-defined, high-value, automatable workflow. Tom Blomfield (Monzo founder) as YC partner signals conviction in the regulatory-software-as-a-business thesis. Key risks are sales cycle length in biotech procurement, regulatory compliance as a product liability surface, and scope of expansion beyond IND to other submission types.

---

## 2. Company Overview

| Attribute | Detail |
|-----------|--------|
| Founded | 2025 |
| Batch | YC F25 |
| Headquarters | San Francisco, CA |
| Team | 2 |
| Website | scooplabs.ai |
| Tagline | Automating regulatory submissions for life sciences |
| YC Partner | Tom Blomfield |

Scoop was founded in 2025 and went through Y Combinator Fall 2025. The company initial product addresses a specific, well-defined pain point: the IND submission process, which is the first formal regulatory interaction a biotech has with the FDA before initiating human clinical trials. This first-in-human filing requires consolidation of preclinical data packages, manufacturing information, clinical protocols, and investigator information -- a process that has historically required months of manual document work.

---

## 3. Problem Statement

The path from drug candidate to first-in-human trial involves a mandatory FDA filing: the Investigational New Drug application (IND). A typical IND includes preclinical toxicology and pharmacology data packages, a Chemistry Manufacturing and Controls section, clinical protocol and investigator information, and sponsor organization information.

These sections are produced by different internal teams and external contractors using different formats, templates, and software. Consolidating them into a single FDA-compliant package currently requires a dedicated regulatory affairs team spending weeks to months on manual reformatting, cross-referencing, and quality review. External regulatory consulting support adds $50K-$500K in fees per submission.

Every month of delay in filing an IND is a month of burn rate with no clinical progress. Delays in reaching first-in-human are directly correlated with total development cost and competitive window. INDs are filed regularly -- each new indication, patient population, or route of administration may require a new IND or amendment. Biotech companies with active pipelines file multiple INDs and dozens of amendments annually.

---

## 4. Solution and Product

Scoop builds AI agents that automate the IND submission workflow. The core capability is automated consolidation of multi-source regulatory documents into an FDA-compliant IND package. The agent ingests reports from contractors and internal teams, normalizes formats, cross-references data for consistency, and produces a submission-ready document package.

The value proposition is compressing IND preparation from months to days, reducing regulatory affairs labor costs and accelerating time to clinical trial. The product is positioned as moving from static documents to living submissions -- implying a dynamic, updatable model that supports IND amendments, not just initial filings. The target customers are biotechs in IND-stage development, typically Series A-C companies preparing for Phase I trials, who have meaningful R&D budgets and acute regulatory urgency.

---

## 5. Market Opportunity

Approximately 1,500-2,000 IND applications are filed with the FDA annually. At an average cost of $50K-$500K per submission, the market for IND preparation services is $150M-$1B annually.

The broader regulatory information management (RIM) software market is estimated at $2-3B globally, growing at 8-12% annually. Adjacent expansion opportunities include IND amendments (weekly or monthly per active IND), NDA and BLA submissions, EMA submissions for EU approval, and pediatric study plans. The platform value grows with each submission type Scoop supports.

Capturing 5% of the IND submission market at $100K average contract value represents a $7-10M ARR business. The path to $50M+ ARR runs through IND amendments and NDA/BLA expansion.

---

## 6. Business Model and Pricing

Pricing is not publicly disclosed. Based on comparable regulatory software and the submission-based nature of the work, likely models include per-submission pricing ($20K-$100K depending on complexity), annual subscription with a volume of submissions per year, or success-based elements tied to FDA acceptance. The business benefits from a high-urgency buyer who is not price-sensitive when the product delivers reliable, compliant output. Gross margins should be high given minimal variable costs per submission after development.

---

## 7. Traction and Milestones

- YC F25 acceptance with Tom Blomfield (Monzo founder, now YC partner) as partner.
- YC launch post: Scoop: AI agents that speed up drug trials, starting with IND filings.
- Website live at scooplabs.ai with clear product positioning -- Submit INDs in Days, Not Months.

Scoop is very early stage. YC F25 implies the company has been operating for under a year. The team of 2 suggests the product is in early development or just reaching initial customers. Specific customer counts and revenue are not publicly available.

---

## 8. Competitive Landscape

| Competitor | Focus | Weakness vs. Scoop |
|-----------|-------|-------------------|
| Veeva Vault RIM | Enterprise regulatory submission management | Too expensive for early-stage biotechs; not AI-native |
| IDBS and Dotmatics | R&D data management | Not regulatory submission-focused |
| Traditional CROs | Regulatory consulting services | Human-delivered, expensive, not scalable |
| Certara | Regulatory strategy and software | Consulting-heavy; not agent-automated |
| General AI writing tools | Document drafting | Not FDA-compliant; no domain-specific regulatory logic |

Scoop competitive position is the combination of AI agent automation (not a document editor), regulatory domain expertise embedded in the product from Jay Kwon hands-on IND experience, and a focus on early-stage biotechs underserved by enterprise RIM vendors. The key competitive risk is Veeva or a well-funded regulatory tech player building a competing AI-native product.

---

## 9. Team Assessment

**Vincent Park -- Co-founder and CEO**

Previously at Persona (identity verification B2B SaaS) and Dropbox. Enterprise SaaS distribution and go-to-market experience. Persona experience is directly relevant: selling compliance-adjacent software to regulated industry buyers requires understanding procurement complexity and security review cycles.

**Jay Kwon -- Co-founder and CTO**

Ex-Google Search applied AI (Gemini Chain-of-Thought reasoning) with deep AI/ML technical depth. Hands-on IND and Phase III clinical trial design at Corestem (ALS therapy) -- direct regulatory submission experience. Prior experience at Genentech (large pharma) and CJ Bioscience. MS in Computer Science and Biotechnology from Penn.

The founding team is exceptional in its complementarity. Vincent brings enterprise software GTM and product execution; Jay brings direct IND filing experience (he has personally done the work Scoop automates), deep AI/ML expertise from Google, and large pharma knowledge from Genentech. Very few founding teams combine regulatory domain authority with frontier AI engineering capability.

---

## 10. Key Risks

1. **Regulatory liability.** If an AI-generated IND submission contains errors that result in clinical holds or FDA rejection, the legal and reputational exposure could be severe. The product must be positioned as AI-assisted with human review rather than autonomous filing, at least initially.

2. **Sales cycle.** Regulatory affairs decisions involve VP of Regulatory Affairs, General Counsel, and sometimes the CMO or CEO. Sales cycles of 3-6 months are typical, challenging a 2-person team.

3. **Scope creep.** If the product requires significant custom work for each customer, the agent becomes a professional services engagement -- bad for margins and scaling.

4. **Team size.** Two founders is extremely lean for both product development and enterprise sales simultaneously. The next 12-24 months require aggressive hiring.

5. **Regulatory change risk.** FDA workflow requirements evolve. The product must track regulatory changes continuously -- a compliance maintenance burden.

6. **Narrow initial wedge.** If Scoop cannot expand to IND amendments, NDA, BLA, or international submissions within 2-3 years, the ceiling on this business is relatively low.

---

## 11. Investment Thesis

**Bull case.** Regulatory submission automation is a high-value, defensible vertical AI application. Jay Kwon background -- having personally filed INDs at Corestem and built AI at Google -- is an extraordinarily rare combination that gives Scoop unique product insight and credibility with buyers. The IND wedge is elegant: specific enough to build a focused product, high-value enough to command significant contract sizes, and frequent enough to generate recurring revenue. If Scoop captures even 10-15% of the IND preparation market and expands to IND amendments and NDA/BLA filings, this is a $30-100M ARR business with strong gross margins and a regulatory compliance moat.

**Bear case.** The team is 2 people in an enterprise market with 3-6 month sales cycles and high liability tolerance requirements. The product is unproven at scale. The IND market alone may not be large enough for VC-scale returns without successful adjacent expansion.

**Recommendation.** High interest. The team credentials and problem specificity are compelling. We would prioritize a meeting to understand: whether any biotechs have used Scoop to file an actual IND, what the customer feedback has been on output quality and time savings, and the near-term hiring plan.

---

## 10 Founder Questions

1. **Customer validation.** Have any customers used Scoop to prepare and file an actual IND with the FDA? If yes, what was the outcome, and what was the time savings vs. their historical baseline?

2. **Liability and compliance positioning.** How do you position Scoop legally -- as a document preparation tool with human review, or as an autonomous agent? What indemnification does Scoop offer if a submitted document contains errors?

3. **Data ingestion.** IND submissions pull from toxicology reports, CMC packages, clinical protocols, and investigator bios in different formats. How does Scoop handle ingestion and normalization of heterogeneous documents? Is this fully automated or does it require customer configuration?

4. **Revenue.** What is your current MRR or ARR? How many paying customers do you have, and what is the average contract value?

5. **Sales motion.** Who is the primary buyer -- VP Regulatory Affairs, CMO, or CEO? What is your average sales cycle today, and how does Tom Blomfield network help with outreach?

6. **IND amendment volume.** INDs generate ongoing work (amendments, annual reports, safety reports). How does Scoop product extend to this recurring workflow, and is it priced as a subscription or per-filing?

7. **Expansion roadmap.** Beyond IND, which adjacent submission types are in the 12-24 month product roadmap -- IND amendments, NDAs, BLAs, EMA CTAs? What is the technical lift to add each?

8. **Jay regulatory background.** Jay filed INDs at Corestem for ALS therapy. How directly does that experience translate to the heterogeneous mix of oncology, rare disease, and biologics filings that comprise the bulk of IND volume?

9. **Hiring plan.** Two founders doing both product and enterprise sales is unsustainable. What are the next 3 hires, and on what timeline? Are you prioritizing regulatory affairs domain experts or sales and GTM hires first?

10. **FDA digitization.** Regulatory reform discussions could change eCTD and IND filing requirements. How do you monitor and adapt to regulatory changes, and does this create a product maintenance risk or a product opportunity?
"""

# ------------------------------------------------------------------
# SCOUT-4
# ------------------------------------------------------------------
memos["scout-4"] = r"""# Investment Memo: Scout

**Batch:** YC W25 | **Stage:** Seed | **Location:** New York City, NY | **Team Size:** 8
**Website:** https://scoutforschools.com | **YC Partner:** Aaron Epstein

---

## 1. Executive Summary

Scout is an AI-powered Student Information System (SIS) for K-12 schools -- a direct replacement for the legacy systems that serve as the core system of record in every school district, tracking students, attendance, grades, schedules, enrollment, and staff. Legacy SIS providers (PowerSchool, Infinite Campus, Skyward) are decades-old platforms that school districts actively dislike but cannot easily replace due to state reporting lock-in and switching costs. Scout is built natively with AI to automate the administrative busywork -- attendance tracking, compliance reports, scheduling -- that consumes school staff time. Founded in 2024 by Noah Fichter and Max Bertfield and backed by YC W25 (Aaron Epstein), Scout is entering a market where incumbent pain is well-documented, buyer sentiment is frustrated, and there is no current AI-native competitor. Key risks are the complexity of government procurement, deep state and district data integration requirements, and the difficulty of displacing entrenched systems holding years of historical student data.

---

## 2. Company Overview

| Attribute | Detail |
|-----------|--------|
| Founded | 2024 |
| Batch | YC W25 |
| Headquarters | New York City, NY |
| Team | 8 |
| Website | scoutforschools.com |
| Tagline | AI-powered student information system for K-12 schools |
| YC Partner | Aaron Epstein |

Scout was founded in 2024 by Noah Fichter (CEO) and Max Bertfield (CTO) and graduated from Y Combinator Winter 2025. The company is building a replacement for the Student Information System -- the software layer every K-12 school uses to track students, attendance, grades, schedules, and staff. Rather than building another app to bolt onto an existing SIS, Scout replaces the SIS itself with an AI-native platform. The YC launch tagline -- the AI-powered student information system that schools actually enjoy using -- signals that user experience is a core differentiator against notoriously unusable legacy systems.

---

## 3. Problem Statement

The Student Information System is the foundational software layer of every K-12 school and district. It is the system of record for student enrollment and demographic data, attendance tracking, grades and academic progress, course scheduling, staff and class assignments, and state and federal compliance reporting such as ESSA, IDEA, and Title I.

The SIS market is dominated by three vendors -- PowerSchool, Infinite Campus, and Skyward -- all built 20-30 years ago with minimal UX or AI investment. School administrators and teachers routinely cite their SIS as among the most frustrating tools in their technology stack. The systems are administratively burdensome: attendance tracking, grade entry, and compliance reporting are largely manual processes. They are monolithic and slow, not built for mobile or API-first architecture. Federal and state reporting requirements generate dozens of annual reports requiring manual data compilation. Districts layer 15-30 additional tools on top of the SIS because it does not do enough, creating data silos.

Every hour a principal spends compiling an attendance report for the state is an hour not spent on instructional leadership. The administrative burden of legacy SIS systems is directly correlated with teacher burnout and district operational inefficiency.

---

## 4. Solution and Product

Scout is an AI-native SIS that automates the administrative functions consuming school staff time.

**Core SIS functions:** Student enrollment and demographic management, attendance tracking, grade and academic progress tracking, course scheduling, and staff and class management.

**AI-powered automation layer:**
- **Automated attendance.** AI reduces manual daily attendance processes.
- **Compliance report automation.** Annual and recurring state and federal reports generated automatically from live system data, eliminating manual compilation.
- **Workflow automation.** District-wide busywork (notifications, referrals, report cards) automated end-to-end.
- **Personalized instruction enablement.** The mission is to free up administrator and teacher time so districts can focus on high-quality, personalized instruction for every student.

The positioning -- AI-powered student information system that schools actually enjoy using -- implies strong UX investment on top of the AI automation layer, a direct contrast to the notoriously poor experience of legacy SIS platforms. Two open job postings suggest active expansion.

---

## 5. Market Opportunity

The global Student Information System market is estimated at $1.5-2.5B annually, with North America representing the majority of spending. There are approximately 13,000 public school districts in the US, each with its own SIS contract. Average district SIS spending ranges from $10K-$500K+ annually depending on enrollment size.

PowerSchool went public in 2021 at approximately $3.7B valuation before going private again, demonstrating the scale of the K-12 software market (55 million students globally).

Adjacent to SIS, districts also spend on LMS platforms, MTSS tools, parent communication platforms, and assessment software. A full-stack platform consolidating these layers represents a much larger TAM of $5-10B in K-12 software spend in the US alone.

Scout serviceable market: mid-size districts (500-10,000 students) with legacy SIS contracts coming up for renewal. At $30K-$150K ACV per district, capturing 1,000 districts represents $30M-$150M ARR.

---

## 6. Business Model and Pricing

Pricing is not publicly disclosed. Standard SIS pricing models in K-12 include per-student annual licensing (typically $5-$30 per student per year for legacy SIS; AI-native premium could command a 2-3x premium), per-district flat fee with implementation and support bundled, or tiered pricing by enrollment. Revenue figures are not publicly available. The team of 8 and two open job postings suggest either early revenue or external capital.

---

## 7. Traction and Milestones

- YC W25 graduation with Aaron Epstein as partner, who has K-12 edtech investment history.
- YC launch post: Scout: The AI-powered student information system that schools actually enjoy using.
- Team has grown to 8, suggesting early revenue or capital-efficient growth.
- Two open job postings indicating active hiring.
- NYC headquarters provides proximity to one of the largest US school markets -- the NYC DOE serves 1 million students.

Specific customer count, district names, or revenue figures are not publicly available.

---

## 8. Competitive Landscape

| Competitor | Market Position | Weakness vs. Scout |
|-----------|----------------|-------------------|
| PowerSchool | Market leader, 55M students | 20+ year old system; minimal AI; poor UX; PE-owned |
| Infinite Campus | Strong in Midwest and Southeast | Legacy architecture; no AI layer |
| Skyward | Smaller districts, Texas-heavy | Very old UX; limited modern integrations |
| Alma | Modern SIS, smaller districts | Growing but limited AI; smaller footprint |
| Aeries | California-focused | Regional; not AI-native |

The incumbent SIS market is dominated by companies with significant switching cost advantages but almost no product innovation. PowerSchool PE ownership (Francisco Partners, Vista Equity) creates an incentive structure that optimizes for cost extraction over product investment. This is a classic setup for disruption by a modern, AI-native entrant.

Scout competitive advantage: AI-native architecture vs. bolt-on AI, modern UX built for 2024 vs. systems designed in the early 2000s, and automation of compliance reporting -- the most painful incumbent failure mode.

---

## 9. Team Assessment

**Noah Fichter -- Co-founder and CEO**

Building the next generation of digital infrastructure for America schools (per bio). Based in NYC. Prior experience suggests K-12 digital infrastructure focus.

**Max Bertfield -- Co-founder and CTO**

Building software for educators (per bio). Technical lead on Scout AI-native architecture.

The founding team has directly relevant domain experience in K-12 software. NYC headquarters provides natural access to early pilot districts and the edtech community. Aaron Epstein backing signals YC partner conviction. Key open question is whether either founder has scaled enterprise software sales in government-adjacent markets -- a critical skill for K-12 district procurement that warrants diligence exploration.

---

## 10. Key Risks

1. **Government procurement complexity.** K-12 district procurement involves school board approval, IT security review, state data privacy compliance (FERPA, COPPA, state-specific student data laws), and often competitive RFP processes. Sales cycles of 9-18 months are common for SIS replacements.

2. **Data migration barrier.** Switching SIS vendors requires migrating years of student records, historical grades, and attendance data. This is technically complex and politically sensitive -- districts fear data loss and disruption.

3. **State reporting lock-in.** A new SIS must support all state reporting formats before a district can use it as its primary system. Scout must build coverage for all states it targets before winning a full SIS contract.

4. **Budget cycles and procurement timing.** School districts have annual budget cycles (July-June). The window to win new SIS contracts is narrow (typically winter-spring for July implementation), creating lumpy revenue recognition.

5. **Founder enterprise sales experience.** Scaling from early pilot districts to systematic district-by-district sales requires experienced enterprise GTM leadership that the current team may need to hire earlier than expected.

6. **Competition from PowerSchool modernization.** If PowerSchool invests in AI features or acquires an AI-native company, its incumbent relationships and state reporting integrations remain strong barriers.

---

## 11. Investment Thesis

**Bull case.** The K-12 SIS market is a textbook incumbent disruption opportunity: deeply frustrated customers, PE-owned incumbents optimizing for extraction over innovation, and a specific well-defined pain point (compliance reporting automation) where AI delivers immediate, measurable time savings. The entry point -- replacing the SIS itself -- is bold and creates a system-of-record position that every adjacent K-12 software product must integrate with. A winning SIS becomes the data platform for the entire district. If Scout can establish itself in 50-100 districts in the next 2-3 years, land-and-expand dynamics (more modules, larger districts) create a clear path to $50M+ ARR.

**Bear case.** Government procurement is brutally slow. A small founding team selling into school districts with 9-18 month sales cycles burns runway. State reporting complexity requires significant engineering investment before the product is a true SIS replacement. The switching cost barrier is real.

**Recommendation.** Conditional interest. The market thesis is sound and the timing is right. We would seek evidence of signed district customers, state reporting coverage, and the founders go-to-market plan before committing. Key diligence: district pipeline, actual sales cycle experience, and state reporting roadmap.

---

## 10 Founder Questions

1. **District customers.** How many school districts are currently using Scout as their primary SIS (not pilot or trial)? What are the district sizes (student enrollment), and which states are they in?

2. **State reporting coverage.** A SIS must submit state-required student data to each state Department of Education in specific formats. Which states does Scout currently support for automated state reporting, and what is the roadmap to broader coverage?

3. **Data migration.** How do you handle migration of historical student data from a legacy SIS (typically PowerSchool, Infinite Campus)? How long does a typical migration take, and what is the failure rate?

4. **FERPA and student data privacy.** How does Scout architecture ensure FERPA compliance, and which state-specific student data privacy laws (NY Ed Law 2-d, California AB 1584) have you already certified compliance with?

5. **Sales cycle.** From first conversation with a district administrator to signed contract, what is your actual average sales cycle? Who are the decision-makers in a district?

6. **Revenue.** What is your current ARR? What is the average ACV per district, and have you closed multi-year contracts?

7. **AI automation specifics.** Can you give a specific example of a compliance report (ESSA Title I reporting, SPED child count) that Scout automates today, and what is the time savings vs. manual process?

8. **Competitor displacement.** Have you displaced any existing SIS at a district, or are your current customers net-new? What was the deciding factor in the displacement?

9. **Team and hiring.** What are the next 3 hires and what skills are you prioritizing -- state reporting engineers, enterprise sales, or K-12 domain experts? Do you have a dedicated sales motion or are founders closing all deals?

10. **Expansion strategy.** After winning mid-size districts, do you target large urban districts or suburban and rural district networks? What is the playbook for moving upmarket?
"""

for slug, content in memos.items():
    path = os.path.join(BASE, slug, "analysis.md")
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Written: {path}")
    else:
        print(f"Skipped (exists): {path}")
