# F2 (f2.ai) — VC Analyst Investment Memo

**YC Batch:** S25
**Headquarters:** New York City, NY
**Category:** AI Platform / Private Markets / Fintech
**Team:** 15
**Website:** http://f2.ai
**Funding:** Backed by NFX, Left Lane Capital, Y Combinator
**YC Partner:** Jared Friedman
**Data Confidence:** Medium-High — strong description and case studies available; no public ARR; platform behind login wall

---

## The Industry Reality and Underlying Pain

Private markets investing — private credit, private equity, and commercial banking — is one of the last major knowledge-work industries that has not been systematically automated. The reason is structural: unlike public markets where data is standardized and machine-readable, private markets are built on unstructured information. A deal team evaluating a private credit opportunity receives a confidential information memorandum written in prose, a set of financial models in bespoke Excel formats, a management presentation in PowerPoint, a data room with 200 files of varying relevance, and an earnings history that exists only in quarterly reports sent by the company over email.

The volume of this unstructured data is not the problem — experienced analysts are trained to read and interpret it. The problem is what that reading requires: enormous amounts of junior analyst time spent organizing, extracting, and synthesizing information before any actual investment judgment can be applied. A typical deal team in private credit spends 60-70% of the evaluation process on information logistics — figuring out where the relevant data is, pulling it into a consistent format, and assembling it into a memo structure — and only 30-40% on actual underwriting analysis. At private credit firms managing hundreds of deals annually, this ratio creates a compounding throughput bottleneck: more deals means more analyst hours, not more analytical leverage.

The competitive pressure is intensifying this problem. As private credit has grown into a $1.7 trillion asset class, more capital is chasing fewer quality credits. Firms that can evaluate deals faster without sacrificing analytical depth have a material competitive advantage in winning allocations and responding to time-sensitive opportunities. Deals that previously had a two-week diligence window now require a response in 48 hours.

General-purpose AI tools have not solved this problem. ChatGPT and Claude can read documents and generate summaries, but they do not understand the domain-specific vocabulary of private markets underwriting: EBITDA add-backs, covenant compliance, waterfall structures, leverage ratios, PIK toggle mechanisms, enterprise value multiples by sector. They also have no memory — every new deal starts from scratch, with no institutional context from previous deals, portfolio benchmarks, or learned firm preferences. For a private markets firm that has evaluated 500 deals over five years, that institutional knowledge has enormous value that generic AI tools cannot access or leverage.

---

## Why This Problem Deserves a Company, and Why Now

The moment for a specialized private markets AI platform is defined by three converging forces.

First, the private credit market has undergone a structural expansion that shows no sign of reversing. As banks retreated from middle-market lending post-2008 and interest rates normalized post-2021, private credit stepped into the gap. Assets under management in private credit have grown from approximately $400 billion in 2012 to over $1.7 trillion today. This scale means more deal flow, more portfolio companies to monitor, more reporting to process — and the same human headcount trying to keep up.

Second, the AI capability threshold for financial document analysis has only recently been crossed. Large language models as of 2022 could read a CIM and produce a vague summary. Models as of 2024-2025 can parse a credit agreement, identify covenant definitions, trace cross-references, and flag material provisions with sufficient reliability to reduce rather than increase analyst workload.

Third, there is no incumbent. The private markets data and workflow software market (Allvue, Chronograph, Cobalt, iLevel) addresses portfolio administration and reporting — the back-office after a deal is done. Nothing currently addresses the front-office evaluation, underwriting, and memo-generation workflow with purpose-built AI. The white space is large, the buyer is clear (deal teams at private credit funds and PE firms), and switching costs once integrated are high.

Don Muir's background as an ex-PE investor who co-founded Arc (a fintech company in business banking and treasury management) is an unusually strong founder-market fit signal. He has lived the pain of private markets analysis as a practitioner and has previously built a financial services technology company to meaningful scale.

## What Customers Did Before

The private markets professional evaluating deals before F2 had three options, all structurally inadequate:

1. **Junior analyst manual labor.** The standard approach. Associates and analysts read every document, build financial models manually, write memos from scratch, and spend 60%+ of their time on information assembly rather than investment judgment. This is expensive (junior PE/credit talent costs $150,000-250,000 in total compensation), slow, error-prone, and does not benefit from institutional knowledge — each analyst re-derives conclusions a previous analyst already reached.

2. **General-purpose AI (ChatGPT, Claude, Gemini) with custom prompting.** Engineering-forward firms have experimented with general LLMs directly. The results are inconsistent: models hallucinate specific financial details, do not understand deal-specific terminology, produce memos that look professional but contain factual errors in the numbers, and require significant analyst time to verify and correct. The liability from an incorrect memo presented to an investment committee is not theoretical.

3. **Internal build.** A handful of the largest alternative asset managers (Blackstone, Ares, Apollo) have invested millions in building internal data and AI teams. This is not a realistic option for the thousands of mid-market private credit funds, regional commercial banks, and boutique PE firms that represent the bulk of the market.

The RevTek Capital case study — 2x deal throughput with the same team — and the Decathlon Capital case study — faster pre-screening and diligence synthesis, 1,238+ files uploaded, 38 reports generated — provide concrete evidence that the workflow improvement is real and measurable.

---

## Product Mechanics

F2 is a purpose-built AI platform for the full private markets investment lifecycle. The core workflow it addresses spans three phases:

**Diligence and pre-screening:** F2 ingests the raw deal package — CIM, financial statements, management presentations, data room contents — and produces structured analysis. This includes financial summary, key metrics extraction, risk identification, and competitive positioning, formatted in the output conventions that the specific firm uses. The "60% faster" claim applies to this phase: what previously took a junior analyst two days now takes hours.

**Memo generation:** F2 turns synthesized diligence into polished investment memos in the format and style expected by the firm's investment committee. The memo is not a generic template — it reflects the firm's specific investment criteria, risk tolerance, and analytical framework.

**Portfolio monitoring:** Post-close, F2 processes quarterly and annual portfolio company reporting, flags covenant compliance issues, tracks KPI trends, and generates monitoring summaries. This is the phase where institutional memory becomes most valuable: F2 can compare current portfolio performance against the original underwriting thesis and against comparable companies.

**Institutional memory:** The most strategically important feature is that F2 retains historical context across deals. Every memo written, every deal analyzed, every company evaluated becomes part of the firm's knowledge base. Future analysis can reference: "this is similar to the Acme deal in Q3 2023, which had the same supply chain concentration issue." This is the feature that creates compounding value over time and switching costs that increase with use.

---

## Key Wedge: Domain Depth Plus Institutional Memory

F2's durable advantage is the combination of domain expertise and institutional memory that generic AI tools structurally cannot replicate.

Domain expertise means F2 understands private markets vocabulary, concepts, and analytical conventions that general models get wrong. It knows what a cov-lite credit agreement implies, what the market standard is for leverage multiples in a given sector, how to read a waterfall to assess equity return scenarios. This is built through training data, fine-tuning, and prompt engineering that only a team with deep private markets experience can construct correctly.

Institutional memory creates compounding returns for each customer. The more deals a firm evaluates through F2, the more value F2 provides — it knows the firm's preferences, can benchmark against the firm's own portfolio, and can retrieve context from any previous deal. A firm that has used F2 for 18 months has an AI platform that is dramatically more valuable to them than on day one, and dramatically more valuable than any generic AI tool they could switch to. This is the mechanism that makes F2 a high-retention, high-net-dollar-retention business if the product works.

---

## Customer Profile

**Primary buyer:** Investment principals and partners at private credit funds ($100M-$5B AUM), middle-market private equity firms, and commercial banking divisions with active deal origination. The decision-maker is typically a Managing Director or Partner who controls the budget and is responsible for deal throughput.

**Primary user:** Deal team members — Vice Presidents, Associates, and Analysts — who do the day-to-day document processing and memo writing.

**Customer segments:**
- **Private credit funds:** Revenue-based financing lenders (RevTek Capital), direct lending funds, mezzanine funds, specialty finance. Deal volume is high, document processing is repetitive, and memo standardization creates clear value.
- **Private equity:** Middle-market buyout firms where due diligence is intensive and time-sensitive. Particularly valuable for firms doing 50+ initial reviews per year.
- **Commercial banking:** Bank lending divisions evaluating commercial loans, with regulatory compliance requirements that create additional documentation needs.
- **Growth-stage venture debt:** Decathlon Capital (case study) as an example of a fund for which pre-screening speed and full diligence synthesis are both critical.

---

## Business Model and Pricing

F2 is a SaaS subscription business targeted at high-value workflow tools for financial professionals.

**Pricing model:** Likely per-seat or per-firm subscription, with possible deal-volume tiers for high-throughput users. At a tool that saves senior investment professionals multiple days of work per deal, pricing in the range of $5,000-25,000/month per firm is commercially supportable and consistent with what private markets teams pay for data services (Bloomberg Terminal: ~$25,000/year per seat).

**Upsell path:** Base tier covers memo generation and diligence acceleration. Higher tiers unlock deeper portfolio monitoring, longer institutional memory retention, more integrations with data room providers and fund administration systems, and dedicated customer success.

**Gross margin:** High. The product is fundamentally software and AI inference. Once trained and deployed, marginal cost per additional deal is low relative to the value delivered and the price charged.

**Backing from NFX and Left Lane Capital** — both funds with expertise in fintech and high-velocity consumer/SMB products applied to enterprise — suggests institutional validation of the growth potential. Three open job postings at 15 employees indicates active scaling, particularly in go-to-market.

## Competitive Landscape

| Competitor | Type | Gap vs. F2 |
|---|---|---|
| ChatGPT / Claude / Gemini | General AI | No domain expertise, no institutional memory, hallucination risk on financial details |
| Luminance | Legal AI | Contract-focused, not underwriting or memo generation |
| Canoe Intelligence | Alt data extraction | Data aggregation, not deal analysis or memo writing |
| Chronograph | Portfolio monitoring | Post-close reporting, not front-office deal evaluation |
| Allvue / Cobalt / iLevel | Fund administration | Back-office operations, not deal workflow |
| Internal builds (Blackstone, Apollo) | In-house tools | Not available to the broader market |
| Junior analysts | Human labor | 60% slower, higher cost, no institutional memory |

The most significant competitive risk is that a well-funded incumbent — a Bloomberg, a Refinitiv, or a data room provider like Datasite or Intralinks — decides to build AI-powered deal analysis into their existing platform. These companies already have the document data and the customer relationships. F2's defense is the depth of its domain-specific model quality and the institutional memory flywheel: an incumbent building generic AI on top of a data room will not match the analytical depth of a purpose-built private markets model.

---

## What Is Missing from Public Data

- **ARR and growth trajectory** — the S25 batch and limited public launch history suggest this is early, but deal throughput metrics (RevTek: 2x deals; Decathlon: 38 reports generated) suggest product-market fit is emerging.
- **Number of firms using the platform** — the case studies name two customers; total customer count is unknown.
- **Don Muir's Arc details** — Arc was a business banking and treasury management company; understanding its scale and how Muir's experience informs F2's go-to-market would be valuable.
- **Data security and compliance** — private markets firms are extremely sensitive about document confidentiality. How F2 handles data security, whether documents are retained, and what SOC 2 certifications exist are critical enterprise requirements.
- **Additional founders** — Don Muir is the only named founder. Whether there are co-founders and their backgrounds would clarify team depth at 15 people.
- **Pricing** — no public pricing; enterprise deal size is unknown.

---

## Expansion Path

**Phase 1 (current):** Establish a reference customer base in private credit (highest immediate pain, clearest ROI from deal speed) and expand within those firms across deal types.

**Phase 2:** Move up-market to larger PE firms (buyout, growth equity) where diligence complexity is higher and deal value is larger, justifying higher contract values. Simultaneously expand into commercial banking divisions, which have similar document-heavy underwriting workflows and large IT budgets.

**Phase 3:** The institutional memory layer becomes a platform for private markets intelligence broadly. F2 has seen more private deal data than any other system; aggregated (anonymized) benchmarks, sector comps, and historical deal outcomes become a proprietary data asset. This creates a second revenue stream from market intelligence products.

**Phase 4:** International expansion — European private credit, Asian private equity — where the same deal-flow pressure exists and where no competitor currently has deep domain-specific AI tooling.

**Product expansion:** AI agents that can autonomously conduct first-pass diligence (make calls to data providers, request clarifications from bankers, cross-check information across sources) represent the next generation of the product, moving from analysis acceleration to autonomous deal evaluation.

---

## Ten Founder Interview Questions

1. RevTek Capital achieved 2x deal throughput with the same team. What was the baseline throughput before F2, how many weeks did it take to reach that outcome, and how much of the gain came from memo generation versus diligence synthesis versus portfolio monitoring?

2. Private markets document data is extremely sensitive. How do you handle confidentiality — do you train on customer documents, and if so, what are the contractual and technical safeguards that prevent deal information from one client from ever influencing outputs for a competing firm?

3. You are positioned as purpose-built for private markets, but general-purpose models are improving rapidly. What specifically in your domain expertise will not be commoditized by GPT-6 or Claude 4? Is your moat the model quality, the institutional memory, or the workflow tooling?

4. Don, you co-founded Arc, which was in business banking. How did that experience shape how you are approaching F2's go-to-market and product? What specifically did you learn about selling to financial institutions that you are applying here?

5. The institutional memory feature is compelling on paper. How does it work in practice — if a firm has been on F2 for 12 months and has processed 200 deals, can you demonstrate concretely how the 201st deal analysis is better than the first? What are the technical mechanisms?

6. Commercial banking is in your description alongside private credit and PE. These are very different buyers — bank credit officers vs. fund investors — with different regulatory requirements and memo conventions. How do you serve both without the product becoming too generic?

7. What is the current state of data room integration? Can F2 ingest directly from Datasite, Intralinks, or DocSend data rooms, or does the customer still need to download and upload files manually?

8. At 15 people, where is the team primarily concentrated — engineering, AI/ML research, or sales/customer success? What is the current sales motion — inbound from YC reputation, outbound, or referral from the PE/credit network?

9. What is the biggest failure mode you have seen so far — a case where F2 produced analysis that was wrong in a consequential way? What did you learn from it, and how do you communicate accuracy limitations to investment committees who need to trust the output?

10. Private markets is a relationship-driven business where reputation is everything. How are you using the RevTek and Decathlon case studies, and Don's network from the PE world, to win the reference customers that give permission for the next tier of firms to adopt?
