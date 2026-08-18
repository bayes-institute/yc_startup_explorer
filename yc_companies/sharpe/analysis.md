# Investment Memo: Sharpe

**Batch:** S24 (Summer 2024)
**Stage:** Early-stage / Seed
**Location:** San Francisco, CA
**Sector:** AI, Quantitative Finance, Data Engineering
**Team Size:** 3
**Analyst:** [VC Analyst]
**Date:** August 2026

---

## 1. Executive Summary

Sharpe is building an AI research agent purpose-built for quantitative finance. The platform ingests petabyte-scale market datasets, applies rigorous statistical methodology, and surfaces publication-ready Jupyter notebooks with cited data and fully reproducible code—compressing the research cycle for quants from weeks to minutes. The founding team carries rare dual credentials: elite quantitative finance pedigree (Jane Street, HFT) combined with cutting-edge AI research (Palantir AIP, NeurIPS publications). The problem is acutely felt, the workflow pain is deep, and the team is uniquely credentialed to solve it. This is a high-conviction early bet at the intersection of two of the strongest secular tailwinds in technology: AI automation and the financialization of data.

**Recommendation:** Strong interest. Proceed to diligence.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Company | Sharpe |
| Website | https://sharpe.sh |
| YC Batch | S24 |
| Tagline | Agents for quantitative research and financial data science |
| Founded | 2024 |
| Status | Active |

Sharpe's core product is an AI agent that automates the most time-intensive phases of quantitative research: sourcing and cleaning petabyte-scale market data, forming and testing hypotheses, applying statistical rigor, and generating reproducible research artifacts. The agent produces Jupyter notebooks that function as the deliverable—something a quant could share internally or submit for publication. A secondary product, Solar, appears to be an infinite canvas for vibe-coding production apps, suggesting the team is exploring a broader developer infrastructure angle alongside the core quant research product.

---

## 3. Problem Statement

Quantitative research is bottlenecked by data infrastructure, not intellect. A typical quant at a hedge fund or asset manager spends the majority of their time on:

- **Data sourcing and normalization**: identifying which datasets to use, acquiring access, cleaning and aligning time series across sources
- **Hypothesis scaffolding**: writing boilerplate statistical testing code for each new idea
- **Reproducibility overhead**: ensuring that prior research can be rebuilt and extended without institutional knowledge loss

The result is that a single alpha idea may take weeks to fully test and document. At multi-strategy funds and quantitative boutiques, this throughput constraint is a material competitive disadvantage. The problem is not lack of ideas—it is the friction between idea and rigorous validation.

---

## 4. Solution & Product

Sharpe's agent operates on top of petabytes of market data, acting as both a data scientist and a research engineer. The user interaction model is query- or prompt-driven: a researcher describes a hypothesis or a data question, and the agent returns a notebook with:

- Relevant dataset selection and citation
- Statistical testing with methodology notes
- Reproducible, runnable code
- Results narrative ready for human review

This is differentiated from generic coding assistants (Copilot, Cursor) because it is domain-specialized: the agent understands quant concepts, data provenance, and statistical correctness in a financial context. The bundling of petabyte-scale data infrastructure with the AI layer is a critical moat—competitors would need to replicate both sides simultaneously.

---

## 5. Market Opportunity

The addressable market spans several buyer segments:

- **Tier 1 hedge funds and quant shops**: 500-1,000 firms globally, each potentially spending $500K-$5M+ annually on data and research infrastructure
- **Asset managers building internal quant capabilities**: thousands of firms globally, most underserved by current tooling
- **Proprietary trading firms**: highly price-sensitive but deeply reliant on research velocity
- **Financial data science teams at banks and insurers**: large institutions with significant quant research budgets

The global financial data market is estimated at $35-40 billion annually and growing. A vertical AI agent that displaces even a fraction of manual quant researcher hours—at $200-$500K per analyst per year fully loaded—represents an enormous value creation opportunity.

---

## 6. Business Model

Business model details are not publicly disclosed. Likely paths:

- **SaaS subscription**: per-seat or per-team pricing, likely targeting $50K-$500K ARR per enterprise customer
- **Usage-based pricing**: compute and data access bundled and metered by query or notebook
- **Data marketplace**: potential to monetize proprietary or aggregated datasets as a revenue stream

The data infrastructure bundling strategy creates switching costs and recurring revenue through data access. If Sharpe controls the data layer, customers cannot easily migrate to a competitor without losing research history and data integrations.

---

## 7. Competitive Landscape

| Competitor | Approach | Gap vs. Sharpe |
|---|---|---|
| Bloomberg Terminal | Incumbent data terminal, scripting tools | No AI agent layer; expensive; not agentic |
| FactSet / Refinitiv | Data and analytics platforms | Legacy architecture; no generative AI |
| Kensho (S&P) | AI for financial analytics | Acquisition play; not agentic research |
| Daloopa / Visible Alpha | Financial data automation | Narrow scope; not quant research |
| Cursor / GitHub Copilot | General coding assistants | No financial domain knowledge or data bundling |

Sharpe's defensible differentiation lies in: (1) vertical specialization with deep financial domain knowledge, (2) proprietary data infrastructure at petabyte scale, and (3) a founding team with direct experience building production quant systems at elite trading firms. No direct competitor combines all three elements.

---

## 8. Team Assessment

**Daniel DiPietro (Co-founder)** — Rare profile. Built capital allocation optimizations at Jane Street deployed on billions of AUM, and options execution tools handling >$100M in annual trades. Published first-author papers at NeurIPS and CoRL. Dartmouth CS.

**Vivek Hazari (Co-founder)** — Two years at Palantir, including a founding role on the AIP (Palantir LLM platform) team. AIP is one of the most complex enterprise AI deployments in existence. Dartmouth CS and Philosophy; LLM research background.

**John McCambridge (CTO)** — Former high-frequency trading engineer. HFT requires extreme performance engineering—sub-millisecond latency, massive data throughput—directly applicable to building the data infrastructure layer Sharpe requires.

**Team Verdict**: One of the strongest technical founding teams for this specific problem. The combination of quant finance production experience, enterprise AI platform building, and HFT infrastructure engineering is exceptionally rare and precisely aligned with product requirements.

**Gap**: No clearly identified go-to-market or sales leader. At team size 3, this is expected but must be addressed as the company scales into enterprise sales.

---

## 9. Traction & Milestones

- Admitted to YC S24—strong selection signal
- Product live at sharpe.sh
- Solar product launch suggests active product iteration
- No public ARR, customer count, or revenue data available

Key validation milestones to watch: first paying enterprise customers, ARR exceeding $500K, and evidence of stickiness (renewal or expansion contracts).

---

## 10. Risks & Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Enterprise sales cycle length in financial services | High | Team network at Jane Street, Palantir, and trading firms compresses early sales cycle |
| Data licensing and compliance complexity | High | Financial data is heavily licensed; team industry experience helps navigate |
| AI output reliability in finance (hallucination risk) | High | Financial decisions require reproducibility; product prioritizes cited, reproducible notebooks |
| Product focus (Solar vs. core quant agent) | Medium | Risk of premature diversification at 3-person team size |
| Incumbent response (Bloomberg, FactSet launching AI agents) | Medium | Incumbents are slow; Sharpe has meaningful head start |
| Regulatory exposure (AI in financial research) | Medium | Institutions may face compliance requirements around AI-generated research |
| Team completeness (no GTM leader) | Medium | Must be solved before Series A |

---

## 11. Investment Thesis & Recommendation

Sharpe is attacking one of the clearest workflow bottlenecks in quantitative finance—the gap between having a testable hypothesis and having a rigorous, reproducible research artifact—with a team that has personally felt and solved versions of this problem in production at elite institutions. The data infrastructure moat is real and expensive to replicate. The market is large, premium-priced, and underserved by current AI tooling.

The primary uncertainties are enterprise go-to-market execution and product reproducibility at the standard financial institutions require. Both are solvable with the right capital and hires.

**Conviction level**: High
**Recommended action**: Proceed to customer reference calls and product demo. Explore lead investor role at seed round.

---

## 10 Founder Questions

1. **Traction**: How many paying customers do you have today, and what is your current ARR? What does the earliest customer's usage look like—are they running this on real research workflows?

2. **Data infrastructure**: Which data providers do you have licensing agreements with today? How are you handling the legal and compliance complexity of ingesting petabyte-scale financial datasets?

3. **AI reliability**: How do you ensure the statistical methodology applied by the agent is correct and auditable? Have you had cases where the agent produced a result that a quant found to be statistically flawed?

4. **Product scope**: Solar appears to be a different product from the core quant agent—what is the relationship between the two, and how are you allocating engineering bandwidth at a team of three?

5. **Customer profile**: Who is your ideal first customer—a hedge fund quant, a data science team at a bank, or an independent researcher? Who has been easiest to close and why?

6. **Pricing**: How are you thinking about pricing—per seat, usage-based, or enterprise license? What does a typical deal look like in size?

7. **Moat**: If Bloomberg announced tomorrow that they were releasing an AI research agent, what would you do? What makes your data layer defensible over a 5-year horizon?

8. **Regulatory**: Have any customers raised compliance concerns about using AI-generated research in investment decision-making? How are you addressing that?

9. **Team**: What is the most important hire you need to make in the next 12 months, and what role would they own?

10. **Runway and raise**: How much capital have you raised to date, what is your current runway, and what milestones will you hit with your next round?