# Investment Memo: Collar AI

**YC Batch:** Fall 2026 | **Stage:** Pre-seed | **Location:** Singapore | **Team Size:** 2
**Website:** https://usecollarai.com | **YC Profile:** https://www.ycombinator.com/companies/collar

---

## 1. Company Overview

Collar AI is building the operating system for AI-native private market investors. The platform connects a fund's inboxes, conversations, and proprietary deal history to construct a "company brain" — a continuously updated knowledge base drawn from every past deal, LP mandate, and investment thesis the firm has ever worked on. Autonomous agents then execute the full pre-investment workflow: sourcing new deals every morning from platforms like PitchBook and Bloomberg, conducting outbound outreach, ingesting and analysing datarooms, chasing founders for missing information, and drafting IC memos and presentation decks — all in the voice and style of the fund, not a generic template. Critically, the entire platform deploys inside the fund's own cloud architecture, meaning each fund owns both its platform and its data. The company is backed by Y Combinator (F26) and is in active customer development with >$1B AUM asset managers, private market firms, and individual investors.

---

## 2. Problem & Market Opportunity

Private market deal teams — venture funds, growth equity firms, family offices, PE boutiques — operate at an information disadvantage. Deal flow arrives via fragmented channels: inbound email, LinkedIn, warm intros, event conversations, and third-party data providers. Due diligence requires synthesising hundreds or thousands of dataroom documents. IC memos must reflect each fund's specific investment criteria, risk appetite, and prose style. And analysts must constantly chase founders for updates.

The result: highly paid investment professionals spend the majority of their time on low-judgment information work — sourcing triage, document reading, memo drafting — rather than on relationship building and investment decisions. A seasoned analyst can process two to three new deals per week at serious depth. An AI-augmented analyst on Collar's platform could handle an order of magnitude more.

The addressable market spans global private markets AUM, which crossed $15 trillion in 2024 (Preqin). With 10,000+ active VC and PE firms globally, even modest per-seat or AUM-basis pricing creates a large revenue opportunity. The individual investor segment (family offices, angel syndicates) adds further breadth. Data and research software for investment management is a proven SaaS category: PitchBook (acquired by Morningstar for $225M in 2016 and now a $1B+ revenue business), Bloomberg Terminal ($6B+ ARR), and a wave of newer entrants validate willingness to pay. Collar's differentiation is agentic automation across the full deal funnel rather than passive data provision.

---

## 3. Solution & Product

Collar's product has four integrated capability layers:

**Sourcing.** Agents scan PitchBook, Bloomberg, and other data sources each morning against the fund's configured investment criteria. Matching opportunities are surfaced automatically; non-matching deals are filtered out. The agent then automates outreach to targets, coordinates dataroom access, and books intro calls.

**Diligence.** Once a fund advances a deal, Collar ingests the full dataroom (1,000+ files) and runs structured due diligence against the fund's criteria, risk lines, and historical patterns. Missing information triggers automatically drafted chaser emails sent directly from the analyst's inbox.

**Memory.** Every analysed deal enriches the fund's proprietary company brain. Past deal notes, partner commentary, and LP mandate context inform every future analysis — so the platform becomes more valuable the longer a fund uses it. This creates compounding institutional memory that cannot be replicated by a competitor starting fresh.

**Output generation.** One click produces the full IC package: dataroom summary, diligence report, financial model, IC memo, and IC slide deck — written in the fund's voice. All investment judgement remains with the human.

**Deployment model:** On-premises or private cloud deployment within the fund's own infrastructure. No data leaves the firm's environment, addressing the primary data sensitivity concern for institutional investors.

---

## 4. Business Model

Collar has not publicly disclosed pricing. Based on comparable deal-intelligence and workflow platforms, the likely model is SaaS subscription on a per-seat or per-fund basis, potentially with a usage tier based on deal volume or AUM. Comparable benchmarks:

- PitchBook: ~$24,000-$30,000 per seat per year
- Bloomberg Terminal: ~$25,000 per terminal per year
- Kira Systems / Luminance (legal AI diligence): $50,000-$200,000+ per firm per year

Collar's deeper automation (active agents vs. passive data) justifies premium positioning. An AUM-basis component (e.g., basis points of assets managed, similar to fund administration software) could also be commercially viable for larger institutions. The private-cloud deployment model removes a major procurement objection for regulated institutions but likely requires a higher contract value to cover infrastructure complexity.

---

## 5. Traction & Metrics

The company is YC F26 — extremely early. Available signals:

- Live deployments with >$1B AUM asset managers, private market firms, and individual investors (per marketing copy)
- SOC 2 Type II and ISO 27001 certified infrastructure already in place — a meaningful commitment for a 2-person team and a strong signal of institutional sales intent
- 1 active job posting, suggesting early hiring

No revenue figures, customer counts, or ARR data are publicly available at this stage. The team is effectively pre-traction by institutional standards and should be evaluated on founder-market fit, product clarity, and initial customer feedback.

---

## 6. Team

**Kazel Koh En Yang (Co-Founder):** Singapore-based; listed as "Inventor" alongside the co-founder title. Specific prior role or domain background not publicly detailed beyond the YC profile.

**Jamie Yau (Co-Founder):** Singapore-based; background not publicly detailed in available sources.

**Assessment:** The team is young and light on disclosed track records relative to the institutional buyer they are targeting. Fund managers and CIOs are sophisticated, skeptical buyers. The absence of a founder with prior experience inside a fund, as an LP, or in institutional financial technology is a meaningful gap to probe. The Singapore base is a non-trivial factor given that the primary competitive market is North America and Europe, though Singapore has a growing private markets ecosystem (GIC, Temasek, family office hub). YC partner Grey Baker's involvement is a mitigating signal — Baker has deep experience in software infrastructure and enterprise tooling.

---

## 7. Competitive Landscape

The deal intelligence and PE/VC workflow space is increasingly crowded:

| Competitor | Positioning | Weakness vs. Collar |
|---|---|---|
| PitchBook / Crunchbase | Data aggregation, passive | No agentic automation, no fund-specific memory |
| Harmonic | AI-powered sourcing | Sourcing only, no diligence or memo generation |
| DealCloud / Affinity | CRM for deal teams | Workflow management, not AI-autonomous execution |
| Visible / Edda | Portfolio monitoring | Post-investment focus |
| Hebbia / Skim AI | Document AI for finance | Diligence only, no sourcing or output generation |
| Cascade / Synaptic | Institutional data platforms | Data layer only |

Collar's differentiation is end-to-end agentic coverage: sourcing through IC memo, with persistent institutional memory, in a private-cloud deployment. No single competitor covers all four layers today. The risk is that larger players (e.g., PitchBook, Bloomberg, or a well-funded startup) build or acquire into the same workflow.

---

## 8. Go-to-Market Strategy

The initial beachhead appears to be boutique private market firms and individual investors (family offices, angel syndicates) where procurement cycles are shorter and the founder-CEO is the decision maker. Larger institutional managers ($1B+ AUM) provide credibility for marketing but are likely longer-cycle sales requiring security review, legal procurement, and IT infrastructure integration.

The Singapore base provides access to the Asia-Pacific private markets ecosystem, which is a genuine greenfield: most comparable tools are built for US/European markets, creating a defensible initial wedge before the company competes head-on in North America.

Key GTM levers:
- YC network for initial customer introductions
- Word of mouth within LP/GP communities (high-trust, relationship-driven networks)
- Thought leadership (case studies demonstrating time savings and deal quality improvements)
- Potential channel partnerships with fund administrators or placement agents

---

## 9. Technology & Moat

The core moat thesis rests on **institutional memory accumulation**. As a fund uses Collar, every deal — pursued and passed — becomes training signal. The company brain becomes a proprietary asset that is fund-specific and non-transferable to a competing platform. This creates switching costs that increase with tenure, analogous to how Bloomberg Terminal creates lock-in through data history and workflow habituation.

Secondary moat factors:
- Private-cloud deployment capability (technically and operationally complex; most AI startups default to shared multi-tenant SaaS)
- Deep integration with fund-specific criteria and voice (customisation depth that is difficult to replicate quickly)
- SOC 2 + ISO 27001 certification at founding stage (signals ability to pass institutional security review)

Technology risk: The core AI capabilities (document parsing, LLM memo generation, web scraping) are available via commodity APIs. The differentiation is orchestration, prompting quality, and the proprietary memory architecture. If OpenAI, Anthropic, or Microsoft builds native deal-workflow agents, the commodity AI risk becomes significant.

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Founder-market fit gap (no prior fund experience disclosed) | High | Early customer advisory board from finance; YC partner guidance |
| Institutional procurement cycles (12-18 months for large funds) | High | Lead with boutique/individual investor segment first |
| Commodity AI threat (OpenAI Operator, Microsoft Copilot for Finance) | Medium-High | Institutional memory moat; private-cloud deployment |
| Data privacy/security breach risk | Medium | Private-cloud architecture; ISO 27001; SOC 2 |
| Singapore base vs. primary markets (US/Europe) | Medium | Remote sales feasibility; Asia-Pacific as initial wedge |
| 2-person team execution risk | High | YC support; near-term hiring (1 open role) |
| Regulatory risk (investment advice liability) | Low-Medium | Product explicitly disclaims investment advice; judgement stays with human |

---

## 11. Investment Thesis & Recommendation

**Thesis:** Private market deal teams are chronically under-tooled relative to public market counterparts. The pre-investment workflow — sourcing, diligence, memo writing — is high-cost, high-volume, and deeply repetitive. Collar's end-to-end agentic approach, combined with private-cloud deployment and compounding institutional memory, addresses the primary objections (data security, generic output, no fund-specific context) that have prevented AI adoption in this segment. If the team can establish a handful of reference customers in the first 12 months and demonstrate measurable deal throughput improvement, the product has a credible path to becoming the default operating layer for sub-$500M AUM private market firms globally.

**Recommendation: Conditional Pass / Monitor.**

At F26 stage, the company is pre-traction and the founders' backgrounds are not yet verifiable as domain-matched to the institutional buyer. The market opportunity is real and the product thesis is sound, but the team risk is high for a sales-intensive enterprise play targeting financially sophisticated, security-conscious buyers. Revisit at seed stage with evidence of at least 3-5 paying institutional customers, disclosed ARR, and a clear demonstration that the founders can navigate fund procurement cycles. Strong conviction on the market; moderate conviction on team at this stage.

---

## Founder Questions

1. **Domain depth:** Which of you has worked inside a fund, as a portfolio analyst, or as an LP? How did you develop conviction that the IC memo and deal-memory pain points are acute enough to drive budget allocation?

2. **Initial customers:** Who are your first paying customers today — are they individual investors, boutique firms, or institutional managers? What did they pay, and what metric convinced them to sign?

3. **Institutional memory architecture:** How do you store, structure, and retrieve deal memory in a way that is meaningfully better than a well-organised vector database a fund could build internally? What does the proprietary memory layer look like technically?

4. **Private-cloud deployment:** What does the typical deployment engagement look like — timeline, IT resources required from the customer, ongoing maintenance? How do you support 5-10 simultaneous enterprise deployments with a 2-person team?

5. **AI accuracy and liability:** When Collar's financial model or IC memo contains an error that influences a capital allocation decision, how is liability handled? What is your quality assurance and error detection architecture?

6. **Competitive displacement:** If a fund already has PitchBook, Affinity, and a capable analyst team, what is the concrete ROI case for adding Collar? Can you share a specific before/after example from a real customer?

7. **Singapore vs. target markets:** Most institutional private capital is managed from New York, London, and Hong Kong. How are you building a sales motion across time zones, and is there a near-term plan to relocate or hire in market?

8. **Data sourcing agreements:** Scraping PitchBook and Bloomberg data likely violates their terms of service. What is your legal posture on data sourcing, and have you engaged with these platforms about API or partnership arrangements?

9. **Revenue model:** What is your current pricing structure, and at what ACV does the business become capital-efficient given the private-cloud deployment overhead?

10. **18-month roadmap:** What does the product look like in 18 months, and what is the specific milestone that would tell you the company has product-market fit?
