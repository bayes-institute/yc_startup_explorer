# Investment Memo: Doe

**Batch:** S25 | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 4
**Website:** https://doe.so | **YC Profile:** https://www.ycombinator.com/companies/doe
**Founders:** Adrian Barbir (CEO), Richard Ou (CTO) | **YC Partner:** Jared Friedman

---

## 1. Company Overview

Doe is an AI agent platform for enterprise business teams. It provides a cloud-based infrastructure layer called Doe Agent Cloud that lets companies deploy company-native AI agents capable of understanding institutional knowledge, integrating with existing tools (Salesforce, Gong, Jira, Figma, Slack, and others), and returning finished work artifacts with source citations. The platform spans 87 documented use cases across Sales, Finance, Legal, Marketing, Customer Success, Ops, Data and Analytics, and Strategy.

Doe positions between a general-purpose productivity AI (ChatGPT, Gemini) and a narrow point solution. It targets the enterprise layer where work actually happens across systems of record, aiming to automate high-ROI repetitive tasks while meeting enterprise security requirements: SOC 2, RBAC, scoped credentials, audit receipts, and approval gates.

---

## 2. Problem and Solution

**The Problem:** Enterprise knowledge work is fragmented across dozens of SaaS tools. AI chat assistants offer advice but do not take action. Point-solution AI tools (e.g., Gong AI, Salesforce Einstein) are siloed to a single system. Building custom agent workflows requires significant engineering resources most businesses cannot afford.

**The Solution:** Doe acts as the orchestration layer that connects across tools and executes end-to-end tasks autonomously. A sales rep triggers a Post-Call Deal Package from Slack; Doe reads the Gong transcript, updates Salesforce, drafts a follow-up, and notifies the team without a human touching each system. Critically, Doe positions governance (RBAC, approval gates, audit trails) as a first-class feature, which is the unlock for enterprise adoption.

**Core differentiator:** Doe is use-case-led rather than infrastructure-first. Rather than asking customers to define their own agent workflows, it offers 87 pre-built, business-logic-encoded tasks that immediately map to recognizable work. This lowers time-to-value dramatically compared to build-your-own platforms.

---

## 3. Market Opportunity

Enterprise software spending on productivity, CRM, analytics, and workflow automation exceeds $200B annually. The relevant competitive frame is intelligent workflow automation, previously served by UiPath, Workato, and Zapier, all being disrupted by LLM-native agents.

**TAM:** Knowledge worker productivity software is a $100B+ global market. Enterprise buyers are actively budgeting for AI in FY2026.

**SAM:** Mid-market and enterprise companies with 50 to 5,000 employees who use multiple SaaS tools and have identifiable high-ROI repetitive workflows.

**Key risk:** Every major SaaS vendor is embedding AI agents natively. The multi-system orchestration gap remains wide today but may compress within 24 months as Microsoft, Salesforce, and ServiceNow invest aggressively.

---

## 4. Business Model and Monetization

Doe targets enterprise customers with a platform subscription model. The ROI pitch is time-savings on high-cost knowledge worker tasks: at $150K+ per year fully-loaded cost per enterprise employee, automating even 5 hours per week generates a compelling payback period.

The enterprise motion ("Book a walkthrough with our team") suggests ACV-based contracts rather than self-serve PLG, appropriate for the compliance-forward positioning. Upsell vectors include seat count expansion, additional tool integrations, and volume-based usage tiers.

Revenue model clarity is medium. The enterprise sales motion is clear, but absence of public pricing, customer count, or ARR limits visibility at this stage.

---

## 5. Competitive Landscape

| Competitor | Positioning | Doe Differentiation |
|---|---|---|
| Microsoft Copilot | Native to M365 ecosystem | Multi-system, system-agnostic |
| Salesforce Einstein/Agentforce | CRM-native | Cross-functional, not CRM-locked |
| Zapier/Make AI | Low-code workflow automation | Higher-level task abstraction, enterprise grade |
| Glean | Enterprise search and knowledge | Action-oriented, not search-only |
| Harvey (Legal AI) | Single-function vertical AI | Horizontal across all functions |
| Custom GPT/Claude builds | DIY enterprise agent builds | Turnkey use-case library with governance |

Doe's core moat claim is pre-built use-case depth (87 tasks with embedded business logic) plus enterprise governance. The threat is that Microsoft, Salesforce, and ServiceNow have enormous distribution advantages and are building similar capabilities aggressively.

---

## 6. Traction and Social Proof

**Evidence available:**
- YC S25 (Jared Friedman as group partner, a strong conviction signal)
- 87 documented use cases implying significant customer-informed product iteration
- Enterprise demo-request motion suggests active sales pipeline
- Product updates reference memory that learns and website publishing capabilities, indicating ongoing development velocity

**Evidence unavailable:** No disclosed ARR, customer names, user count, or growth metrics. Given the S25 batch, early-revenue status is expected as of mid-2026.

**Assessment:** Traction signal is limited at stage. The product breadth (87 use cases) for a 4-person team in under 12 months suggests high development velocity. Width without depth is a risk in enterprise sales.

---

## 7. Team Assessment

**Adrian Barbir (CEO):** Limited disclosed prior operating track record. LinkedIn profile present; specific prior experience not detailed in available data. CEO enterprise GTM track record is the key open question.

**Richard Ou (CTO):** Strong signal. Previously at Vapi (AI voice infrastructure) and Wordware (AI workflow tooling), both directly relevant to agent infrastructure. Second-time founder. Youngest board advisor on Penn's Center for AI. Physics and CS background. High-quality technical co-founder with directly applicable domain experience.

**Team of 4:** Small for the scope being built. Likely implies significant reliance on AI-assisted development, consistent with the company's own product thesis.

**Overall:** CTO is the standout hire. Lean team with credible domain expertise. CEO track record is the primary diligence gap.

---

## 8. Technology and Moats

**Core tech (inferred):**
- Multi-model routing across LLM providers
- Tool integrations layer across Gong, Salesforce, Jira, Figma, Slack, and others
- Institutional knowledge indexing with memory that learns per tenant
- Governance layer: RBAC, scoped credentials, approval gates, audit receipts

**Moat analysis:**
- Integrations depth is a real moat: each additional tool integration increases switching costs
- 87 use cases with embedded business logic represent significant IP in prompt engineering, workflow design, and output formatting
- Enterprise governance is a differentiator today but will be table stakes within 18 months
- Per-tenant memory and learning is potentially the strongest long-term moat if proprietary institutional knowledge accumulates

**Technical risk:** LLM commoditization means underlying inference is not a durable moat. The race is in the integration layer and use-case library depth, both of which are replicable by well-funded incumbents.

---

## 9. Risks and Concerns

1. **Platform risk from incumbents:** Microsoft Copilot, Salesforce Agentforce, and ServiceNow are building cross-system agent capabilities with massive distribution advantages. Doe must establish enterprise contracts before these mature.

2. **Team size vs. scope:** 4 people building an enterprise platform with 87 use cases and enterprise security compliance is an extraordinary stretch. Quality control is a legitimate concern.

3. **Early-stage opacity:** No public metrics at S25 stage is normal, but diligence must validate that the 87 use cases reflect customer-informed product decisions, not speculative building.

4. **CAC and sales cycle:** Enterprise sales with compliance requirements runs 6 to 18 months. A 4-person team may lack the GTM horsepower to close deals at meaningful pace.

5. **Market crowding:** The horizontal AI agent market is intensely competitive. Differentiation may be harder to sustain than current positioning suggests.

6. **CEO experience:** Adrian Barbir's undisclosed prior experience is a risk in enterprise GTM, where relationships and credibility matter.

---

## 10. Investment Thesis

**Bull case:** Doe is building the Zapier for the agentic era, a horizontal workflow automation platform with pre-built business logic and enterprise-grade governance. If it can establish 20 to 30 enterprise anchor customers in the next 12 months, the integration depth and institutional knowledge accumulation create meaningful switching costs. Richard Ou's experience at Vapi and Wordware is directly applicable, and YC S25 plus Jared Friedman's sponsorship is a meaningful quality signal.

**Bear case:** Microsoft, Salesforce, and ServiceNow will commoditize this space within 24 months. Doe is 4 people trying to build an enterprise platform that multi-billion-dollar incumbents are funding at 100x the resource level. Without a defensible distribution wedge or vertical depth, horizontal breadth may be a liability.

**Most likely outcome:** Doe either finds a strong vertical wedge where its use-case depth and governance wins enterprise logos and positions it for Series A, or it struggles with enterprise sales cycles and gets compressed by incumbents.

---

## 11. Verdict and Recommendation

**Recommendation: Conditional Pass / Monitor**

Doe has a compelling product vision and a credible technical co-founder, but the investment case requires validation of paying enterprise customers. At the S25 stage, this is a high-quality YC bet on a real market. The key questions to answer before committing capital are ARR, pipeline composition, and CEO operating track record.

**Conviction level:** Medium-Low at this time. Revisit at Series A when enterprise traction data is available.

---

## 10 Founder Questions

1. What is your current ARR and month-over-month revenue growth rate? How many paying enterprise customers do you have and what is the average ACV?

2. Of the 87 documented use cases, which 5 drive the majority of actual customer usage, and what does that tell you about your real ICP?

3. How do you win against Microsoft Copilot when a prospect already has an M365 Enterprise license? What does the competitive displacement conversation look like?

4. What is your current sales cycle length from first contact to signed contract, and who typically signs: CIO, VP of Sales, or COO?

5. You have 4 team members. How are you managing enterprise security reviews, SOC 2 certification, and custom integration requests simultaneously? What is the primary growth constraint?

6. What is your customer acquisition cost and primary acquisition channel: inbound from content, outbound from founders, or referrals?

7. Where does your institutional knowledge memory live, is it per-tenant, and what happens when a customer off-boards? How defensible is the data layer?

8. What has been the biggest surprise in enterprise sales, the objection or blocker you did not anticipate before your first five customer conversations?

9. What is the 18-month product roadmap priority: depth in current integrations, breadth of new use cases, or the governance and compliance layer?

10. What is the use of proceeds for your current or planned raise, and what milestones will that capital allow you to hit before needing the next round?