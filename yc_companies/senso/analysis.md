# Investment Memo: Senso

**Batch:** W24 | **Stage:** Seed | **Location:** Toronto, Canada
**Analysts:** Internal VC Team | **Date:** August 2026

---

## 1. Executive Summary

Senso is building the infrastructure layer for brand visibility in the agentic web — a Generative Engine Optimization (GEO) platform enabling enterprises to control how AI models describe, cite, and recommend them. As AI agents replace search engines as the primary discovery interface, Senso gives companies a structured way to publish verified ground truth that LLMs can confidently answer from. Founded in W24, the company evolved from an AI knowledge base for credit unions to a broader enterprise AI visibility platform with 8 team members and 3 open roles. The market timing is strong, but the category is crowded with emerging competitors.

**Verdict: Interesting category, credible pivot, but competitive dynamics and monetization clarity are the key diligence questions.**

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2024 |
| Batch | YC W24 |
| Team Size | 8 |
| Location | Toronto, Canada |
| Business Model | SaaS — enterprise AI visibility platform |
| Primary Partner | Tom Blomfield (YC) |
| Website | senso.ai |
| Open Roles | 3 |

Senso started as an AI-powered knowledge base for credit unions (its YC launch) and has since evolved into a broader enterprise platform for AI visibility — helping companies track, manage, and optimize how they appear in AI-generated answers across ChatGPT, Claude, Gemini, and Perplexity.

---

## 3. Problem & Market Opportunity

**The Problem:** AI models are rapidly displacing traditional search as the primary interface through which consumers and business buyers discover brands, compare products, and make decisions. When a user asks ChatGPT for the best CRM for a mid-market SaaS company, the AI answer becomes the decision — not a list of links. Enterprises currently have no systematic way to influence, track, or verify how AI models represent their brand. The result is AI-generated descriptions that are outdated, inaccurate, or missing the brand entirely.

**The Shift:** Traditional SEO optimized for blue-link rankings — a well-understood discipline with a clear playbook. GEO (Generative Engine Optimization) optimizes for AI answer inclusion, citation, and share of voice. This is a new category with no established leader.

**Market Scale:** The SEO tools market is approximately $80B globally. GEO represents a parallel, potentially larger opportunity because AI answers synthesize across sources, creating more surface area for brand management.

**The Regulatory Angle:** Senso specifically targets compliance-sensitive industries. In financial services, healthcare, and pharma, AI misrepresentation is not just a marketing problem — it is a compliance and liability risk, creating a procurement pathway through risk and legal teams in addition to marketing.

---

## 4. Product & Technology

Senso platform operates as a continuous loop across four stages:

**1. Evaluate**
- Runs tracked prompts across ChatGPT, Claude, Gemini, and Perplexity
- Captures AI-generated answers and converts them into structured visibility signals: Mentions (brand appears at all), Citations (AI references your owned sources), Share of Voice (percentage of answer about your brand vs. competitors)
- Tracks metrics over time via Visibility Trends and Model Trends dashboards

**2. Remediate**
- Content Remediation workspace surfaces gaps (missing citations, low Share of Voice, inaccurate descriptions)
- Template Library provides structured content formats matched to funnel stage
- Auto Remediation automatically selects the best template and generates structured draft content

**3. Publish**
- Human review layer approves content before it goes live
- Publishes to an agent-first domain — a machine-facing content surface optimized for AI retrieval rather than human browsing
- Content is deployed as structured, verified ground truth that LLMs can cite

**4. Knowledge Base**
- Central repository of structured enterprise content
- Supports evaluation and draft generation
- Enables ingestion from diverse first-party sources

**Developer tooling:** npm CLI (`@senso-ai/cli`) indicates API-first architecture and developer-friendly adoption path.

---

## 5. Business Model

**Revenue Model:** SaaS subscription tiers based on number of tracked prompts, AI models evaluated, frequency of evaluation runs, number of users, and compliance/audit features.

**Pricing signals:**
- Free audit offered for teams (lead generation)
- Developer tier (npm CLI access)
- Enterprise tier (compliance, regulated industry, and knowledge management features)

**Expansion revenue:** Platform grows with the customer — more prompts, brands, markets, models = higher contract value. Compliance angle enables expansion into legal and risk teams in addition to marketing.

**Unit economics hypothesis:**
- Target customer: mid-to-large enterprise with meaningful online brand presence and AI visibility concerns
- ACV estimate: $30K-$150K/year for enterprise (comparable to Brandwatch, Mention, or enterprise SEO tools)
- Gross margins on SaaS: 70-80% at scale

---

## 6. Traction and Validation

**Positive signals:**
- Evolved from credit union knowledge base to a broader enterprise GEO platform — team responded to market feedback and found a larger wedge
- 8-person team at W24 vintage suggests meaningful revenue or fundraising to support growth
- 3 open job postings — actively scaling
- YC partner Tom Blomfield (Monzo founder, deep fintech/compliance expertise) — well-suited for the regulated industry angle
- Developer-facing CLI suggests technical customer acquisition path alongside enterprise sales
- FAQ depth and content sophistication suggests active customer conversations shaping the product

**Concerns:**
- No disclosed ARR, customer names, or specific metrics
- Original credit union launch appears deprioritized or absorbed — creates ICP clarity questions
- Competitive category emerging rapidly — differentiation durability is uncertain

---

## 7. Competitive Landscape

| Competitor | Type | Overlap |
|---|---|---|
| Goodie AI | GEO platform | Direct competitor |
| Profound | AI brand monitoring | Direct competitor |
| Peec | AI search analytics | Direct competitor |
| Semrush AI Overview tracking | SEO giant adding GEO features | Indirect bundled threat |
| Yext | Structured data / knowledge graph | Adjacent |
| Brandwatch, Mention | Brand monitoring | Adjacent |

**Key competitive dynamics:**
- GEO category is moving from 0 to 1 rapidly — multiple startups building in adjacent positions simultaneously
- SEO giants (Semrush, Ahrefs) are adding AI overview tracking — their distribution advantage is significant
- Senso differentiation lies in the remediation-and-publish loop (not just monitoring) and the compliance angle in regulated industries

**Sustainable moat:** Data network effects from aggregate brand performance across LLMs, plus compliance workflow integration that creates painful switching costs once embedded in legal/risk review processes.

---

## 8. Team Assessment

**Saroop Bharwani (Co-Founder)**
- Tech entrepreneur and AI thought leader — generalist entrepreneurial profile
- Active on Twitter/X — suggests thought leadership and marketing orientation

**Thomas Nelson (Co-Founder)**
- Background in computer science and neuroscience — unusually relevant for AI/knowledge management
- Experience in startups and tech development; hands-on technical role

**Assessment:** The team profile is less immediately distinguished than some other W24 companies. Neither founder has a marquee exit. The edge likely comes from early insight into the GEO category and operational execution. Tom Blomfield as YC partner is a strong mentorship asset given his experience building Monzo in a compliance-heavy, trust-critical environment.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Category commoditizes as LLM providers add native brand controls | High | Build switching costs through compliance workflows and data moats |
| SEO giants bundle GEO features, removing need for a point solution | High | Depth of remediation and publish workflow; compliance requirements |
| LLMs change retrieval in ways that break approach | Medium | Model-agnostic evaluation layer; continuous adaptation is core product |
| Enterprise sales cycle length | Medium | Free audit funnel plus developer bottoms-up motion |
| ICP confusion after pivot from credit unions | Medium | The pivot appears resolved; need confirmation of primary ICP |
| Founders lack enterprise sales credibility for large contracts | Medium | Tom Blomfield mentorship; build reference customers aggressively |

---

## 10. Investment Thesis

**Bull case:** The shift from search to AI as the primary consumer discovery interface is one of the most significant platform transitions in 20 years. Every brand that spent the last decade investing in SEO now needs to reinvest in GEO — and the playbook does not yet exist. Senso is building the infrastructure layer for this transition. Its evaluate-remediate-publish loop is genuinely novel, its compliance angle opens regulated industries as a high-value vertical, and its developer-first API creates a bottoms-up adoption path. If Senso wins 200 enterprise accounts at $50K ACV, that is $10M ARR.

**Bear case:** GEO is a real category but the winner may not be a point solution. If Semrush or a major marketing cloud ships native GEO tracking, Senso is competing against platforms with existing customer relationships, sales teams, and distribution. Differentiation on remediation and publishing is real but may not be enough to justify a standalone enterprise relationship.

**Key milestones:**
1. 10+ enterprise customers on annual contracts at $30K+ ACV
2. Integration partnership with a major CMS or SEO platform
3. Published case study showing measurable improvement in AI mention rates
4. Expansion into a second regulated vertical (healthcare, pharma)

---

## 11. Verdict and Recommendation

**Rating: 3.5 / 5 — Conditional Interest**

Senso is building in a real and emerging category with strong market timing. The evaluate-remediate-publish loop is more sophisticated than simple monitoring, and the compliance angle is a genuine differentiator in regulated industries. The concerns center on competitive crowding, team pedigree at the enterprise level, and ICP clarity post-pivot. We recommend a meeting focused on: (1) current ARR and customer names, (2) evidence that the workflow drives measurable outcomes, and (3) competitive win/loss data. A $500K+ ARR trajectory with strong net revenue retention would make this investable at the right valuation.

---

## Founder Questions

1. **ARR and customer composition:** What is your current ARR, average contract value, and number of enterprise customers? What percentage are on annual contracts?

2. **From credit unions to enterprise:** Your original YC launch was an AI knowledge base for credit unions. How did the ICP evolve, and who is your primary target customer today — marketing teams, compliance teams, or both?

3. **Outcome measurement:** Can you share an anonymized case study where a customer saw measurable improvement in AI mention rates, citation rates, or share of voice? What timeframe does improvement typically take?

4. **Competitive displacement:** Have you won deals against Profound, Goodie, or Peec? What is your primary differentiation in a competitive evaluation?

5. **LLM provider risk:** OpenAI, Google, and Anthropic could build brand verification features natively. How do you think about this risk, and what would your response be?

6. **The publish layer:** How do agent-first domains work technically? Do LLMs crawl and index them, or does Senso have partnerships with model providers to ensure content is retrieved?

7. **Compliance monetization:** You mention compliance-sensitive industries prominently. Do you have a specific product tier for legal/risk teams? How does the compliance buying center differ from marketing?

8. **Net revenue retention:** For customers on the platform for 12+ months, what is the net revenue retention rate? Are customers expanding usage over time?

9. **Developer motion:** How many developers are actively using the API, and does developer adoption convert to enterprise contracts?

10. **Category formation:** Are you actively investing in defining the GEO category — analyst relations, content marketing, industry associations? Who else is shaping the GEO narrative, and how do you plan to win it?
