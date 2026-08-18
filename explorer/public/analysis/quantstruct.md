# Investment Memo: Quantstruct

**Batch:** W25 | **Stage:** Pre-seed | **Location:** San Francisco, CA | **Team:** 2
**Website:** https://quantstruct.com | **YC Partner:** Garry Tan

---

## 1. Executive Summary

Quantstruct is an AI documentation engineer that automatically creates, tests, and continuously improves technical documentation for API and SDK products, enterprise web software, and internal applications. The company deploys multi-agent workflows to identify knowledge gaps from product releases or unresolved customer queries, then generates and validates docs -- including embedded screenshots and video recordings produced by a browser-operating agent -- against existing style guidelines. Founded in 2025 by two ex-Moveworks engineers with direct operational knowledge of the problem, Quantstruct is attacking a high-friction, perpetually under-resourced function inside every software company. The primary risk is competition from broadly capable coding and writing agents that could absorb this workflow.

---

## 2. Company Overview

Quantstruct automates the full documentation lifecycle: discovery of gaps triggered by releases or unfulfilled support queries, research across existing knowledge sources, validity and style testing of existing docs, and generation of new documentation with embedded media. It is offered as a cloud service targeting technical writers, content teams, professional services, and product teams. The company was founded in 2025 and participated in YC Winter 2025 with Garry Tan as group partner.

Note: The public website (quantstruct.com) at the time of research displayed content related to a robotic housekeeping product, inconsistent with the YC listing and founders' backgrounds. This may reflect a domain acquisition, staging environment artifact, or site rebuild. All analysis below is grounded in the YC listing and founders' bios, which are internally consistent.

---

## 3. Problem and Market Opportunity

Technical documentation is expensive to produce, expensive to maintain, and chronically out of date. Every API change, every SDK release, and every new enterprise software configuration requires documentation updates, yet technical writing headcount rarely scales with engineering output. For API-first and enterprise software companies, stale docs generate disproportionate support costs.

The global technical writing services market is estimated at several billion dollars annually. At a fully-loaded cost of approximately USD 100K per technical writer and typical ratios of one writer per 10-20 engineers, a mid-sized 200-person engineering organization spends USD 1-2M per year on documentation labor before accounting for wasted support cycles. The total addressable market across software companies worldwide is plausibly USD 5-10B annually in combined labor and support costs attributable to documentation quality failures.

---

## 4. Product and Technology

Quantstruct addresses two known failure modes of existing solutions:

**Hallucination in generative approaches:** Pure LLM or RAG-based systems risk inventing API fields or configuration options that do not exist. Quantstruct grounds generation in actual product behavior by having agents interact with the software directly via browser automation, producing documentation from observed behavior rather than from inference.

**Unpredictability in pure agentic approaches:** Unconstrained agent outputs diverge from desired documentation standards and organizational workflows. Quantstruct layers process constraints and style validation to keep outputs within acceptable tolerances.

The core product involves multiple coordinated agents: a gap-identification agent triggered by releases or query analysis; research agents querying existing knowledge sources; validation agents testing docs against style guidelines and correctness criteria; and generation agents producing docs with embedded screenshots and video recordings. Integration with company-specific review and publishing workflows is positioned as a key differentiator.

---

## 5. Business Model

Quantstruct is launching as a cloud SaaS service. The natural monetization model is subscription-based, likely tiered by the number of documentation projects, API surfaces covered, or pages generated and maintained per month. Enterprise customers with complex publishing workflows represent a natural upsell motion. Professional services for onboarding and workflow customization may be an initial revenue lever. Pricing details are not public at this stage.

---

## 6. Traction and Metrics

As a W25 company, Quantstruct is in early stages. No specific customer counts, revenue, or usage metrics are publicly available. The YC launch titled "Improve Your Technical Docs 24x7 with AI Agents" indicates an active product presence. Garry Tan's personal involvement as group partner adds validation but should not substitute for quantitative traction data.

---

## 7. Team

**Sarthak Srinivas (Co-founder):** Former product lead at Moveworks where he scaled an agent developer platform from zero to mid-seven figures in ARR while onboarding multiple Fortune 100 companies. He directly managed thousands of documentation guide updates and identified the agent-based automation opportunity from that operational experience. Kleiner Perkins fellow. Published research with the inventor of Google Glass at Georgia Tech. This is a canonical founder-market fit profile: a domain expert who lived the problem at scale.

**Newman Hu (Co-founder):** Former search infrastructure engineer at Moveworks and Replit (YC W18), where he built mission-critical platforms powering Gen AI experiences for Fortune 500 companies. EECS degree from UC Berkeley. His background is directly applicable to building robust retrieval systems that underpin the documentation gap-identification and generation pipeline.

The team is two people with complementary skills -- product/GTM versus infrastructure/ML -- and exceptional domain credibility. Both founders come from the same prior employer, reducing interpersonal risk.

---

## 8. Competition and Differentiation

The competitive landscape includes:

- **General-purpose AI coding and writing assistants** (GitHub Copilot, Cursor, Claude): Increasingly capable at generating documentation as a side effect of code understanding. The risk is that these platforms absorb the documentation use case without requiring a dedicated tool.
- **Dedicated documentation platforms** (ReadMe, Gitbook, Notion, Confluence): Workflow platforms adding AI generation features; entrenched in enterprise workflows with high switching costs.
- **Specialized doc automation** (Mintlify, Swimm): Developer documentation automation with varying degrees of AI integration.
- **AI writing tools** (Jasper, Copy.ai): Generic content generation, not specialized for technical validation.

Quantstruct's differentiation rests on: (1) browser-native agent execution that grounds documentation in observed software behavior rather than inference; (2) multi-step validation against style guidelines and factual correctness; and (3) deep integration with enterprise review and publishing workflows. The critical test is whether these advantages are defensible as general-purpose agents become capable of replicating browser-operating and validation steps autonomously.

---

## 9. Risks

**Market timing risk:** The core technical capabilities including browser agents, RAG, and multi-agent coordination are rapidly commoditizing. General-purpose AI assistants may absorb this use case before Quantstruct establishes a proprietary data moat or workflow lock-in.

**Enterprise sales cycle risk:** Documentation tooling decisions often involve IT, legal, and multiple internal stakeholders. Long sales cycles are misaligned with a two-person team's bandwidth.

**Scope creep risk:** Documentation spans a wide range of formats and systems. Without sharp segmentation, the product may try to serve too many surfaces simultaneously.

**Competitive moat uncertainty:** It is not clear what prevents a well-resourced competitor such as Atlassian or ServiceNow from replicating the agent stack with more distribution resources.

**Website anomaly:** The discrepancy between the YC listing and the company's public website content raises a question about current operational status that warrants direct verification before any investment decision.

---

## 10. Financial Considerations

Pre-seed stage; specific financial terms are not public. YC standard terms apply at the time of the batch. The relevant financial questions for follow-on investment are: (1) what is the cost to serve per documentation project given compute-intensive browser agent execution; (2) what is the willingness-to-pay among target buyers given that technical writers and product teams have modest budgets; and (3) whether the model can achieve gross margins above 60-70 percent with AI inference costs included.

---

## 11. Investment Recommendation

**Cautious interest -- monitor for traction signals before committing capital.**

Quantstruct addresses a real, large, and persistently under-served problem with a technically credible approach and founders who have lived the pain at scale. The Garry Tan group partner sponsorship is a positive signal. However, the risk that general-purpose AI agents absorb this use case is material and near-term. The website discrepancy warrants immediate clarification. For a follow-on investment decision, the critical milestones to watch are: (1) signed paying enterprise customers with documented ROI; (2) evidence of workflow lock-in through deep publishing system integration; and (3) a differentiated data or feedback loop that compounds over time. At pre-seed, the team quality justifies a small position with aggressive milestone gating.

---

## 10 Founder Questions

1. **Revenue and growth:** What is your current MRR or ARR? How many paying customers do you have, and what is your month-over-month growth rate since launch?

2. **Customer validation:** Which specific companies are using Quantstruct in production today, and what measurable documentation quality or support cost improvements have they reported?

3. **Technical defensibility:** Your browser-agent approach is a key differentiator. How do you handle enterprise software that requires VPN access, SSO, or complex authentication flows, and how do you plan to defend this capability as general-purpose agents commoditize browser automation?

4. **Hallucination mitigation:** What is your current false accuracy rate -- documentation that passes your validation but contains incorrect information -- and how are you measuring it in production?

5. **Go-to-market motion:** Are you selling top-down to VP or Director of Technical Writing, or bottoms-up through individual technical writers? What does your current sales cycle look like in terms of time and stakeholders?

6. **Website discrepancy:** The public quantstruct.com website currently shows content about a robotic housekeeping product rather than AI documentation. Can you clarify what we are observing and confirm the company's current operational focus?

7. **Unit economics:** What is your cost to produce a single documentation page or maintain a single API reference suite for one month, inclusive of compute costs? What gross margin are you targeting at scale?

8. **Workflow integration:** Which documentation publishing systems such as Confluence, Readme, Gitbook, and Zendesk Guide are you integrated with today, and what does the integration depth look like?

9. **Team and hiring:** With a two-person team, how are you splitting time between product, engineering, and sales? What are the first two hires you need, and what is your current runway?

10. **Three-year vision:** If everything goes right, what does Quantstruct look like in three years -- is this a point solution for technical documentation, or do you see a path to owning a broader category of AI-assisted knowledge management?

---

*Prepared by: VC Research Team | Date: August 2026 | Source: YC company profile, public website, founder bios*
