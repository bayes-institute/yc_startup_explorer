# Capitol AI — VC Analyst Investment Memo

**YC Batch:** S24 | **Location:** Washington, DC | **Category:** AI / Workflow Automation / Enterprise Software
**Team:** 11 (Shaun Modi, CEO; Thomas Hallaran, Co-founder) | **Founded:** 2021 | **Website:** https://www.capitol.ai
**Data Confidence:** Medium — active website with features documentation, one published case study (Politico), and a substantive blog post; no ARR, specific customer count, or pricing publicly available

---

## Industry Reality and Underlying Pain

Regulated, high-stakes institutions — investment banks, law firms, consulting firms, government agencies, large financial services organizations — are drowning in data while simultaneously being unable to extract reliable, auditable intelligence from it. The problem is not a lack of AI tools; it is a lack of AI tools they can actually use. Three constraints define the category:

First, **sovereignty**: financial services firms, law firms, and government agencies handle highly sensitive proprietary and client data that cannot touch external APIs. Standard deployments of ChatGPT, Claude, or Gemini require sending data to third-party infrastructure — a non-starter for most regulated institutions without extensive legal review and data processing agreements.

Second, **auditability**: in professional services, the artifact (the diligence report, the regulatory memo, the executive brief) must be traceable. Every claim must be sourced. Every output must be reproducible. Generic AI tools produce plausible text that may or may not be grounded in the cited source, and they cannot tell you whether they would produce the same output tomorrow. This is a fundamental mismatch with institutional requirements.

Third, **repeatability**: the same analysis — vendor due diligence, competitive intelligence, regulatory impact assessment — is rebuilt from scratch repeatedly by different teams. There is no institutional memory, no standardized workflow, no mechanism for compounding institutional expertise into a governed process.

The result is a market full of sophisticated institutions running expensive experiments with AI tools that produce outputs they cannot defend, from data they should not have shared, in workflows that will not be repeatable.

## Why This Problem Deserves a Company Now

The timing argument is the collision of two trends. On the demand side, institutions are under board-level pressure to deploy AI — generic GenAI tools are being used ad hoc despite governance risk (Capitol's blog cites EY research that nearly all companies deploying AI have experienced AI-related risk events, largely from unmanaged tool usage). The pressure to deploy AI is creating a compliance and governance vacuum that purpose-built infrastructure can fill.

On the supply side, model capability has reached the point where producing decision-grade structured artifacts from proprietary document sets — not just retrieving relevant passages but synthesizing, structuring, and producing a finished document — is tractable. This is qualitatively different from the RAG retrieval use cases that dominated the 2023–2024 wave of enterprise AI tools.

Capitol's S24 vintage positions them ahead of the wave of enterprise AI governance concerns that have materialized in 2025–2026, and their Washington, DC location gives them natural proximity to the federal customer base.

## What Customers Did Before

Before Capitol, institutions addressed structured intelligence production through combinations of expensive human effort and generic tooling. An M&A due diligence team at a bulge-bracket bank would spend weeks with analysts manually pulling data from Bloomberg, CapIQ, and internal document repositories, building models in Excel, and writing narrative in Word — each time, from scratch, with no reuse of prior work product. A procurement team would rebuild vendor evaluation frameworks for every renewal. A law firm would have associates re-read prior case files rather than query an institutional knowledge base. A think tank or media company (like Politico) would have researchers manually building policy briefs from curated source sets.

The professional services workaround was to hire more junior staff for information assembly while senior staff focused on judgment — but AI was supposed to solve exactly that problem, not require more bodies.

## Product Mechanics

Capitol runs entirely inside enterprise infrastructure with no data egress. It transforms proprietary data into what it calls decision-grade artifacts — structured outputs like due diligence reports, regulatory documentation, and executive intelligence briefings.

The platform architecture has several layers:
- **Data ingestion**: connects to enterprise data sources (documents, databases, proprietary datasets) with no data leaving the customer environment
- **Workflow orchestration**: multi-step workflows where each step can be routed to the right model or tool, with model-agnostic execution (customers can bring their own models or use Capitol's defaults)
- **Governance layer**: full audit trail, lineage tracking on every output, approved data source enforcement, and reproducibility controls
- **Output production**: generates finished, structured artifacts (not drafts or fragments) in institutional formats — diligence reports, regulatory memos, executive briefs

The Politico case study documents a specific implementation: Capitol powers custom policy reports inside Politico Pro, grounded in Politico's own journalism. The headline metric is a 3x improvement (dimension not specified — likely speed or volume). This is significant: Politico Pro is a B2B intelligence product, and Capitol's integration means the output is a revenue-generating product feature, not an internal productivity tool.

## Key Wedge and Differentiation

The wedge is the combination of sovereign deployment (on-premises, no data egress) and auditability (full lineage, reproducibility). This is not a feature combination that general-purpose AI tools offer — it is an architectural constraint that they deliberately do not build to. Capitol's positioning as infrastructure rather than application means it can partner with domain-specific players (like Politico) who want to embed AI capability in their product without building AI infrastructure themselves.

The differentiation from other enterprise AI vendors is the no-data-egress constraint treated as a first-class product requirement rather than a roadmap item. The differentiation from pure infrastructure players is the structured artifact production focus — Capitol is not a data pipeline; it produces finished outputs.

## Customer Profile

Three distinct customer profiles emerge from the available data:

1. **Regulated enterprises generating structured intelligence**: investment banks, consulting firms, law firms — buyers are Chief Digital Officers, Heads of Innovation, or Managing Partners who need to deploy AI without violating data governance obligations. Primary use cases: due diligence, research, regulatory documentation.

2. **Media and information companies**: publishers like Politico who want to productize AI-generated content from their proprietary corpus without sharing that corpus with external models. This is a unique and underserved niche — the sovereign deployment constraint aligns perfectly with the proprietary content moat concern.

3. **Government agencies**: the DC location, the sovereign branding, and the founders' government software background all point to federal customer ambitions. Government agencies have acute AI governance requirements (no commercial cloud, full auditability, FedRAMP or equivalent) and enormous demand for automated intelligence production.

## Business Model and Pricing

No public pricing. Enterprise software sold to regulated institutions at this capability level typically prices in the $100K–$2M+ ARR range per enterprise customer. The Politico integration suggests a revenue-share or platform licensing model may be in play for customers who embed Capitol into their own products. Go-to-market is almost certainly top-down, account-based, with long sales cycles (three to twelve months) and high expansion potential.

## Competitive Landscape

The competitive map has several tiers:
- **Generic enterprise AI**: Microsoft Copilot for Microsoft 365, Google Workspace AI, OpenAI Enterprise — broad deployment but no sovereign option and no artifact production focus
- **AI document review**: Ironclad, Kira, Luminance (primarily legal); Harvey AI (legal, regulatory) — use-case specific, not general infrastructure
- **Enterprise AI platforms**: Glean, Moveworks — focused on search and assistance, not structured artifact production; lack sovereign deployment option
- **Build-it-yourself**: most large institutions have internal AI teams attempting to build this themselves — the risk is a well-resourced in-house build at a major bank or consulting firm; the counter is that those teams are slower and less product-focused than Capitol

Garry Tan's involvement as the YC group partner signals strong conviction from the YC partnership.

## Expansion Path

Capitol's model-agnostic, infrastructure-first approach enables geographic and vertical expansion with limited re-engineering. Near-term expansion vectors: federal government (DoD, intelligence community, regulatory agencies); law firms (Harvey AI proves the legal AI market is real); financial services M&A and trading research teams.

Longer-term, the institutional knowledge graph that builds up inside each customer's deployment — structured artifacts, workflow logic, approved data sources, historical outputs — becomes a proprietary asset that makes Capitol increasingly embedded and difficult to displace. This is the classic enterprise software moat: the value compounds inside the customer's walls.

## What Is Missing from Public Data

- ARR and customer count
- Specific pricing and packaging
- Named customers beyond Politico
- What the 3x metric in the Politico case study actually measures (speed? volume? cost?)
- Model-agnostic execution details: which models are supported, how routing decisions are made
- FedRAMP authorization status or roadmap
- Go-to-market motion: direct sales vs. channel vs. ISV/OEM
- Time-to-value for new enterprise deployments
- Whether the product is sold as SaaS (hosted in customer's cloud) or truly on-premises

## Founder Interview Questions

1. You were founded in 2021 but joined YC in S24 — walk us through the product evolution over those three years and what fundamentally changed that made S24 the right time to accelerate?

2. The Politico case study is compelling as a proof of concept for embedding Capitol into a B2B product. How many customers are using Capitol as infrastructure for their own products versus as an internal intelligence tool, and which motion has better economics?

3. No data egress is a strong architectural commitment. What does that mean operationally for deployment — how long does a typical enterprise deployment take from signed contract to first production workflow, and what does the customer's infrastructure team need to provide?

4. Shaun's background is as a designer (founding designer at Airbnb). How does a design-first perspective shape the product, and where specifically has it created a competitive advantage over technically-led alternatives?

5. The Politico integration suggests a potential OEM or embedded AI model. What does that business model look like — are you licensing the platform, taking a revenue share on Politico Pro AI-generated content, or something else?

6. The federal government is the most obvious high-value customer for a sovereign, fully-auditable AI platform. What is your current level of engagement with federal agencies, and what certifications (FedRAMP, IL4/IL5, DISA ATO) are you pursuing?

7. Your blog argues that generic AI creates governance risk, citing AI-related policy violations at enterprises. Have any of your enterprise customers come to you specifically because they had an incident with a generic AI tool, and what did that incident look like?

8. You describe the platform as model-agnostic. How do you handle the situation where a customer's preferred model is not good enough to produce a defensible artifact for a given workflow — who owns the accuracy guarantee?

9. What is your expansion motion within an existing customer — what does the land-and-expand playbook look like, and what is your average net revenue retention in the first two years?

10. Thomas's background is two decades of software engineering across academia, startups, and the federal government. What specifically from his government experience has shaped the architecture that a purely commercial software background would have missed?
