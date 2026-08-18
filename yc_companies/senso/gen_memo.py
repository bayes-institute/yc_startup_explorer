
import os
base = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

senso = r"""# Investment Memo: Senso
**Control What AI Says About You**
*YC W24 | Toronto, Canada | Founded 2024 | Team: 8*

---

## 1. Executive Summary

Senso is building the infrastructure layer for brand representation in the agentic web -- the set of tools that allows enterprises to control, verify, and publish the ground truth that AI agents consume when making decisions about their products, services, and policies. The company's core insight is that as AI agents replace search engines and websites as the primary interface for discovery and commerce, brand representation shifts from SEO rankings to AI-generated answers. Senso provides the "System of Record for Verified AI" -- a platform to evaluate how AI models represent your brand, remediate misrepresentations by generating verified structured content, and publish that content to agent-readable surfaces. With 8 team members, a Toronto base, Tom Blomfield (Monzo founder) as YC partner, and a developer-ready CLI already published, Senso is moving at speed in an emerging category it helped define. The core risk is whether GEO (Generative Engine Optimization) solidifies as an enterprise budget line or remains a marketing experiment, and whether Senso can establish category leadership before large incumbents (Semrush, Brandwatch, Adobe) absorb this function into existing platforms.

---

## 2. Company Overview

| Field | Details |
|---|---|
| Company | Senso (senso.ai) |
| Batch | YC W24 |
| Founded | 2024 |
| HQ | Toronto, Canada |
| Team Size | 8 |
| Industries | Artificial Intelligence, Generative AI, AI Assistant |
| YC Group Partner | Tom Blomfield |
| Job Postings | 3 active (as of August 2026) |

Senso positions itself as infrastructure for the agentic web -- specifically, the layer that enterprises use to register agent-first domains, ingest first-party data, and publish verified structured ground truth that AI agents can safely draw from when reasoning and transacting on behalf of users.

---

## 3. Problem

The emergence of AI agents as the primary interface between users and brands creates a structural problem that no existing tool solves:

- **AI models describe brands inaccurately, incompletely, or not at all.** When ChatGPT, Claude, Gemini, or Perplexity answers a user query about a company's products, pricing, policies, or competitive positioning, that answer may be wrong, outdated, or biased by third-party sources. The brand has no direct mechanism to correct this.
- **Discovery is migrating from search to AI conversation.** Users ask AI agents what to buy, who to trust, and which product fits their needs. Brands not represented accurately in AI-generated answers are effectively invisible at the moment of decision.
- **Traditional SEO does not translate to AI visibility.** Search engine optimization optimizes for keyword ranking in link-based results. AI systems generate answers from semantic synthesis of trusted sources -- a fundamentally different mechanism requiring a different content strategy.
- **Compliance and regulated industries face elevated risk.** In financial services, healthcare, and insurance, an AI agent giving incorrect product information or policy details creates legal and regulatory exposure. First-party verified content is not just a marketing concern -- it is a compliance requirement.
- **There is no established workflow for AI brand governance.** Marketing teams lack tooling to track how AI models represent their brand, evaluate gaps, generate corrective content, and measure improvement over time.

---

## 4. Solution & Product

Senso's platform operates as a closed-loop system with four components:

**Evaluate**
Senso runs tracked prompts across ChatGPT, Claude, Gemini, and Perplexity, capturing how each model represents the brand. It converts these answers into structured visibility signals: Mentions (is the brand cited?), Share of Voice (what fraction of the answer is devoted to the brand vs. competitors?), Sentiment (is the representation favorable?), and Citations (are the sources the brand's owned properties or third-party content?). Visibility Trends and Model Trends enable teams to track performance over time and across models.

**Remediate**
When gaps are identified -- missing mentions, low share of voice, negative sentiment -- Senso's Content Remediation workspace generates structured content drafts optimized to close those gaps. Two modes: Auto Remediation (AI-selected template and draft) and manual remediation (team-selected template). The Template Library provides structured formats optimized for Awareness, Consideration, and Decision funnel stages.

**Publish**
Senso deploys verified content to an agent-first domain -- a machine-facing publishing surface optimized for AI retrieval rather than human browsing. Content on this domain is structured, verified by human reviewers, and continuously refreshed. AI models cite it autonomously.

**Developer Layer**
A CLI (`npm install -g @senso-ai/cli`) and developer docs allow technical teams to integrate Senso's verified context into their own AI pipelines, making it infrastructure rather than just a SaaS tool. This is a strong architectural decision: positioning Senso as a platform, not just a dashboard.

---

## 5. Market Opportunity

**TAM:** The global digital marketing software market is approximately $65B annually (2024). The AI visibility / GEO market does not yet exist as a discrete category, but the relevant spending pools -- SEO tools, brand monitoring, content marketing platforms, PR tech -- represent $10-15B in annual enterprise spend. If GEO becomes the new SEO, Senso is competing for a multi-billion dollar category.

**SAM:** In the near term, the addressable market is enterprises in compliance-sensitive verticals (financial services, healthcare, insurance, retail) with meaningful AI-driven discovery risk. Global Fortune 2000 companies in these verticals represent thousands of potential accounts. At $50K-$500K annual contracts for enterprise GEO infrastructure, 500 enterprise customers implies $25M-$250M in ARR.

**SOM:** Senso's immediate SOM is mid-market and enterprise brands in regulated industries that already have AI governance conversations underway -- perhaps 200-500 accounts in the near term.

**Category creation risk:** Senso is simultaneously building a product and creating the category. This is a double-edged sword: early category leaders often win (Salesforce in CRM, HubSpot in inbound marketing), but category creation is expensive and uncertain.

---

## 6. Business Model & Revenue

Senso's likely revenue structure:

- **SaaS subscription** tiered by number of tracked prompts, models evaluated, and team seats -- the core platform offering
- **Enterprise contracts** for large organizations with compliance requirements, dedicated onboarding, and human review workflows
- **Developer/API tier** for teams integrating Senso context into custom AI pipelines
- **Professional services** for regulated industries requiring custom knowledge base setup and ongoing content governance

The developer CLI and free audit offering suggest a product-led growth motion with a clear upgrade path to paid tiers. This is a smart GTM for a platform product: developers adopt, then push into enterprise procurement.

**Gross margins** should be high (80%+) for the SaaS components; lower for any managed services or human-review elements. The platform architecture skews toward software margins.

---

## 7. Traction & Metrics

**Known:**
- 3 active job postings as of August 2026 (suggesting active growth investment)
- Developer CLI published and available (npm package live)
- Free Audit offering live -- a strong inbound lead generation mechanism
- Customer-facing FAQ, developer docs, and multi-page website indicate significant product maturity
- YC W24 placement with Tom Blomfield as partner

**Indicators of product maturity:**
- Detailed FAQ coverage spanning GEO, knowledge management, AI Overviews, agentic commerce, and content remediation -- suggests real customer conversations driving documentation
- Template Library, Auto Remediation, and Model Trends features are specific enough to be shipped, not roadmap items

**Unknown (must diligence):**
- ARR and customer count
- Logos (which specific brands are live on the platform?)
- NPS and churn rate
- How many prompts are tracked across the customer base?
- What is Senso's own share of voice and citation performance (can they show their own tool working on themselves?)

---

## 8. Team

**Saroop Bharwani -- Co-Founder**
Tech entrepreneur and AI thought leader. Background described as generative AI solutions for enterprise. The positioning as "AI thought leader" suggests strong go-to-market and narrative-building skills, which are exactly what a category-creation company needs. Specific prior company history and technical background are not disclosed in available materials -- this is a key diligence gap.

**Thomas Nelson -- Co-Founder**
Background in computer science and neuroscience (unusual and interesting combination). Experience in startups and tech development. The neuroscience background is potentially relevant for understanding how AI models process and weight information. Specific prior roles need clarification.

**YC Partner: Tom Blomfield**
Founder of Monzo (UK neobank, valued at $5B+) -- brings deep product and go-to-market expertise in building trusted brand relationships at scale in regulated (financial services) industries. His background is directly relevant to Senso's target market. This is an unusually strong and relevant YC partner match.

**Assessment:** The team composition is less technically deep than Sensei but more commercially oriented -- appropriate for a platform company. The Tom Blomfield connection through YC is a genuine asset for opening financial services accounts. The primary unknowns are the founders' specific prior roles and any technical depth on the AI/ML side that would underpin the evaluation engine quality.

---

## 9. Competitive Landscape

| Competitor | Approach | Threat |
|---|---|---|
| Semrush / Moz | SEO-first, adding AI visibility features | Incrementally adding GEO features -- brand distribution moat is formidable |
| Brandwatch / Sprinklr | Brand monitoring, adding AI coverage | Large incumbents, slow to move, enterprise relationships valuable |
| Mention / Brand24 | Media monitoring tools | Too shallow for structured AI visibility management |
| Profound / Peec Analytics | Pure-play GEO startups | Direct competitors -- space is emerging with multiple players |
| Adobe / Salesforce | Marketing cloud incumbents | Platform risk -- could absorb GEO into existing suites |

**Senso's differentiation:**
- Developer-first positioning (CLI, API) vs. dashboard-only competitors
- Agent-first domain publishing (infrastructure) vs. monitoring-only products
- Compliance-aware workflows specifically targeting regulated industries
- The "verified ground truth" framing positions Senso as infrastructure, not just analytics

**Key risk:** If Semrush or Adobe moves quickly to acquire a GEO startup or build native capabilities, they will leverage existing enterprise relationships to commoditize this function.

---

## 10. Key Risks

**Category Maturity Risk:** GEO is still an emerging concept. If enterprises do not allocate discrete budget to AI brand visibility management within 12-24 months, Senso may be selling into a discretionary line item that disappears during budget cuts.

**AI Model Risk:** Senso's value depends on AI models being meaningfully influenced by published structured content. If leading LLMs reduce their reliance on crawled web content (e.g., by using proprietary RAG or training data pipelines), Senso's publishing surface loses efficacy.

**Incumbent Absorption:** Semrush, Adobe, HubSpot, and Salesforce all have the distribution, budget relationships, and engineering capacity to build or acquire GEO capabilities. Senso must win market share fast and build switching costs before incumbents show up.

**Measurement Uncertainty:** If enterprises cannot clearly attribute revenue impact to improved AI visibility metrics (Mentions, Share of Voice, Citations), the product becomes a cost center rather than a growth investment. Senso must build clear ROI attribution.

**Regulatory Tailwind Risk:** Compliance-sensitive positioning is a strength, but if regulators require AI companies to be more transparent about training data or citation practices, the mechanism by which Senso influences AI outputs may change.

---

## 11. Investment Recommendation

**Verdict: High Conviction -- First-Mover in an Emerging Essential Category**

Senso is building the right product at the right time. The shift from search-based to AI-driven discovery is real and accelerating. Enterprises in regulated industries face genuine risk from AI misrepresentation and lack the tools to manage it. The developer-first architecture, agent-first domain publishing, and closed-loop evaluation-remediation-publish workflow are exactly the right product anatomy for this problem.

The Tom Blomfield partnership provides a genuine unfair advantage for financial services outreach. The team appears commercially sophisticated, the product is clearly shipped (not vaporware), and the market is large.

**Primary uncertainties:** Founders' technical backgrounds and depth of current customer traction. A handful of enterprise logos with measurable outcomes would significantly increase conviction.

**Recommended Next Steps:**
- Request current ARR, customer count, and 3 referenceable enterprise logos
- Understand the AI evaluation engine's technical approach -- how does Senso objectively measure AI representation accuracy?
- Test the product: run a real brand through the free audit and assess depth of insight vs. competitor tools
- Assess competitive positioning vs. Profound and other pure-play GEO startups

**Conviction Level:** High -- pending confirmation of enterprise traction

---

## 10 Founder Questions

1. **What is your current ARR, and which specific enterprise logos are live on the platform?** Can you share 2-3 customer case studies with measurable outcomes (e.g., Share of Voice improvement, reduction in AI misrepresentation incidents)?

2. **How does the AI evaluation engine work technically?** How do you ensure that your Mentions, Share of Voice, and Citations metrics are accurate and reproducible across model updates?

3. **What is your go-to-market motion?** Is it primarily inbound (free audit funnel), outbound (direct enterprise sales), or partner-led (agencies, consultancies)? What does CAC look like vs. ACV?

4. **How do you maintain efficacy as AI models update?** If GPT-5 or Claude 4 changes how it weights published web content, does Senso's publishing surface remain effective?

5. **What is the regulatory angle?** Are any of your customers adopting Senso specifically to satisfy a compliance requirement (e.g., financial product accuracy in AI contexts)? Is there a path to being a compliance-mandated tool?

6. **Who is the champion buyer in your deals?** Is it the CMO, the Head of Brand, the CTO, the Chief Compliance Officer, or the General Counsel? What does the enterprise procurement cycle look like?

7. **What is your competitive moat vs. Semrush or Adobe if they build natively into their platforms?** What switching costs are you building now to retain customers when incumbents catch up?

8. **How do you think about the developer vs. enterprise motion?** Is the CLI a top-of-funnel acquisition tool, or do you expect meaningful direct revenue from the developer tier?

9. **What metrics do your customers track to justify ongoing investment in Senso?** Have you seen measurable revenue impact from improved AI visibility -- e.g., more inbound leads, higher conversion from AI-driven queries?

10. **What does the path to $10M ARR look like?** How many enterprise customers at what ACV, and what is the realistic timeline given current pipeline?
"""

path = os.path.join(base, "senso", "analysis.md")
with open(path, "w", encoding="utf-8") as f:
    f.write(senso)
print(f"Written: {path}")
