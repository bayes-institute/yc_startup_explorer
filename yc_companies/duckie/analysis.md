# Investment Memo: Duckie

**YC Batch:** W24
**Stage:** Seed
**Location:** San Francisco, CA
**Team Size:** 4
**Founded:** 2023
**Website:** duckie.ai

---

## 1. Executive Summary

Duckie is an agentic platform that enables customer support teams to build and deploy AI agents that resolve support tickets end-to-end — from answering technical questions to processing refunds, investigating issues, and triaging escalations. Support teams build and own the agents themselves without engineering resources, using a visual canvas and runbook-based workflow definition. Duckie has demonstrated strong early commercial traction: Grid (a fintech app) achieved 90% ticket automation across 70,000+ monthly tickets and an 87% reduction in cost per resolution. The founding team brings exceptional pedigree from Netflix, LinkedIn, and C3 AI.

---

## 2. Problem

Customer support is one of the largest operational cost centers in any consumer or mid-market B2B company. For high-volume businesses — particularly in fintech, SaaS, and e-commerce — support ticket volume scales linearly with user growth, creating a recurring decision point: hire more agents or accept degrading response times and customer experience. Neither answer is acceptable at scale.

Existing approaches have significant limitations:

**Simple chatbot deflection (Intercom, Zendesk bots):** Handles a narrow band of simple queries. Typical deflection rates of 15-30% on trivial queries; cannot handle anything requiring system access, multi-step logic, or judgment.

**AI-assisted human agents (Assembled, Klaus):** Reduces handle time but does not replace the agent. Cost per ticket improves modestly but headcount still scales with volume.

**Custom AI development:** Effective but expensive, slow to iterate, and creates dependency on engineering bandwidth that support teams cannot access on demand.

The gap Duckie targets: sophisticated, multi-step ticket resolution that touches backend systems — payment processing, account changes, refunds, complex eligibility logic — executed reliably at scale, owned and maintained by the support team rather than engineering.

---

## 3. Solution and Product

Duckie provides a no-code agentic platform purpose-built for support use cases:

**Runbook-Based Agent Building:** Support teams define agents through runbooks — structured descriptions of how to handle specific ticket types. Duckie's self-training AI ingests historical ticket data and drafts runbooks automatically, reducing setup time from quarters (as competitors quoted) to weeks.

**Backend Integration:** Agents are wired into the customer's tooling — Stripe for billing, internal databases for account state, CRM systems for customer history — and can take actions, not just answer questions. Processing a refund, changing a subscription tier, resetting account credentials, and reading a full transaction ledger are all within scope.

**Multi-Model Architecture:** Supports every frontier model with the ability to switch at any time, reducing vendor lock-in risk and allowing cost-quality optimization as the model landscape evolves.

**Centralized Agent Management:** A visual canvas for orchestrating multiple agents — a triage agent routes tickets to specialized agents (billing, technical, escalation), each with defined runbooks and success criteria.

**Self-Training AI:** The system continuously evaluates its own performance and refines runbooks over time, reducing ongoing maintenance burden.

Named use cases: billing disputes, plan changes, password resets, cash advance eligibility (Grid fintech), technical troubleshooting, issue investigation triggering engineering tickets, and membership cancellations.

---

## 4. Market Opportunity

Customer support software is a $15-20B annual market, but the relevant opportunity for Duckie is the labor cost it replaces rather than the software budget it competes in. U.S. companies spend an estimated $300-400B annually on customer service operations, the majority of which is human labor.

The immediate TAM is companies running high-volume support operations — fintech, SaaS, e-commerce, and marketplace businesses with 10,000+ monthly tickets and support teams of 5 or more agents. In the U.S., there are approximately 50,000-100,000 such companies. At average contract values of $50,000-$200,000/year, the addressable market is well north of $5B.

The long-term platform vision (support teams become AI builders) implies expansion beyond ticket resolution into broader customer operations — proactive outreach, customer health monitoring, product analytics from support signal — which further expands the addressable market.

---

## 5. Business Model and Pricing

Duckie's pricing is not publicly disclosed, but the Grid case study provides key signals. The case study notes pricing is per-ticket against Duckie's throughput — a usage-based model that creates a compelling ROI story: as automation rate increases, cost per resolved ticket drops, and as volume grows, savings compound.

This model aligns Duckie's revenue with customer success metrics and creates natural expansion as customer ticket volumes grow. A company scaling from 30,000 to 90,000 monthly tickets sees Duckie's value (and contract size) triple automatically. For enterprise accounts, this translates to annual contracts with volume commitments, supplemented by platform fees for dedicated support and custom integrations.

---

## 6. Traction and Customers

Duckie's traction is the strongest signal in this memo:

**Grid (Fintech) Case Study:**
- 90% ticket automation rate (up from a 72% launch target)
- 70,000+ tickets per month processed
- 87% reduction in cost per resolution
- Response time under 2 minutes on 75% of tickets
- 60% of the human support team redeployed to other functions
- Went live in weeks versus quarters quoted by competitors

These are enterprise-grade outcome metrics. A 90% automation rate on 70,000 monthly tickets — including complex fintech use cases like payment allocation, cash advance eligibility, and multi-step cancellations — is exceptional and significantly above industry baseline for chatbot-style deflection tools.

Additional named customers: Warner Bros. Discovery, Snowplow, Webgility, Mudflap, Automox. A diverse base spanning entertainment, analytics infrastructure, e-commerce, logistics, and IT security — indicating the platform generalizes across industries.

The Grid PM quote: "If Duckie disappeared right now, I think we'd be in a lot of trouble" — as strong a retention signal as a case study can produce.

---

## 7. Team

**Valerie Li (CEO/Co-Founder):** 6+ years as a senior engineer, including 3 years as Tech Lead at Netflix where she led the project that stopped password sharing — credited with adding 8M new subscribers and $200M in revenue. Prior to Netflix, engineer at LinkedIn. BS in CS from USC. Her Netflix experience represents a rare credential: delivering a product change at scale with measurable, high-stakes business impact. The password sharing project required technical execution and cross-functional coordination across Netflix's payment, identity, and product systems — directly relevant to building reliable multi-system integration for support automation.

**Joel Ritossa (CTO/Co-Founder):** Princeton CS class of 2020. Former AI Software Engineer at C3 AI, building enterprise AI solutions. C3 AI operates in high-complexity enterprise environments (defense, energy, healthcare) where reliability and integration depth are non-negotiable — exactly the engineering profile needed for an agentic platform making real-time backend calls against production systems.

Brad Flora (YC Group Partner) is the primary YC partner. The team of 4 is small relative to product scope but the founding team's credentials are unusually strong for a W24 company.

---

## 8. Competitive Landscape

- **Intercom Fin AI:** Prominent competitor, strong mid-market SaaS share. Ecosystem-locked and lacking deep backend integration depth.
- **Zendesk AI:** Native features target deflection and agent assist. Ecosystem-locked, lacks runbook-based customization.
- **Forethought:** AI for support operations, focused on triage and routing. More established but not fully agentic.
- **Sierra (OpenAI / Bret Taylor):** Well-funded ($110M Series B, $4.5B valuation). Most formidable potential competitor — well-resourced and AI-native. However, Sierra appears enterprise-focused with a more services-heavy delivery model. Duckie's self-serve, team-owned positioning is differentiated.

Duckie's differentiation: (1) support teams build and own the agents directly with no vendor-implementation dependency, (2) faster time to value from self-training AI ingesting historical tickets, (3) true multi-step backend action capability validated by a live fintech case study, (4) model-agnostic architecture.

---

## 9. Key Risks

**Enterprise sales complexity with a small team:** Duckie is closing enterprise-grade accounts but with a 4-person team, founders are likely running sales, customer success, and product simultaneously. Pipeline capacity is constrained.

**Reliability for mission-critical systems:** Duckie takes actions inside customers' production systems — processing payments, changing account states, writing to CRM records. A bug that incorrectly processes a refund or cancels an account has immediate, highly visible consequences. The reliability bar for backend-action agents is significantly higher than for knowledge-answer bots.

**Competition from well-funded entrants:** Sierra's valuation and resources, combined with Intercom and Zendesk's distribution, represent serious competitive pressure. The window to build a durable market position is real but not unlimited.

**Model dependency:** While Duckie advertises model-agnosticism, the quality of agentic reasoning for complex runbooks depends on frontier model capability. Rapid model improvements or failures from Anthropic, OpenAI, and Google directly affect Duckie's product quality and cost structure.

**Runbook brittleness:** Complex runbooks encoding multi-step business logic can fail at edge cases not covered during training. As customers deploy Duckie for increasingly complex use cases, maintaining runbooks current with product changes increases the maintenance burden.

**Customer concentration risk:** If a large portion of current ARR comes from one or two accounts, near-term retention and growth are concentrated in a small number of relationships.

---

## 10. Investment Thesis

Duckie has what most early-stage enterprise AI companies lack: a concrete, large-scale, quantified proof point. Grid's 90% automation rate on 70,000 monthly tickets with an 87% cost reduction is a production outcome — not a beta metric. Combined with a diverse customer roster spanning fintech, entertainment, and SaaS, Duckie has demonstrated that the platform generalizes.

The founding team is outstanding. Valerie Li's Netflix credential demonstrates she can design and execute a high-stakes, technically complex, cross-functional product initiative at massive scale. Joel Ritossa's C3 AI background brings exactly the enterprise AI engineering rigor that agentic backend-action systems require.

The market is large, the problem is urgent, the product has a defensible design (team-owned, self-training, backend-integrated), and the early evidence is compelling.

Bull case: Duckie becomes the platform that defines how support teams are structured in the AI era — support managers managing AI systems rather than human agents, with the support queue as a product intelligence feedback loop rather than a cost center. That transformation is already happening at Grid.

Bear case: Sierra and better-resourced competitors close the gap before Duckie scales to enough customers to become entrenched.

---

## 11. Overall Assessment

**Conviction:** High
**Recommended Action:** Lead or co-lead the next round. Request full metrics disclosure (ARR, customer count, net retention, Grid contract value), reference calls with Grid PM and at least two other customers, and detailed competitive differentiation discussion against Sierra.

Duckie is the strongest conviction opportunity in this batch based on the combination of team quality, early evidence of transformative customer outcomes, and a product architecture that addresses the actual failure modes of prior support automation approaches.

---

## Founder Questions

1. What is your current ARR, and how many customers are live at production scale vs. pilots? What does the ACV distribution look like across the customer base?

2. What is your net revenue retention rate? As customer ticket volumes grow and automation rates improve, how does contract value expand — automatically (volume-based) or through renegotiation?

3. Walk us through the Grid relationship in detail — what was the initial contract value, how has it grown, and what is the renewal or expansion trajectory?

4. You support every frontier model. What is the actual distribution of model usage among customers today, and how does model choice affect resolution quality and cost?

5. How do you think about reliability and error handling for backend-action agents? When an agent takes an incorrect action (wrong refund, incorrect account change), what is the detection, notification, and remediation process?

6. Sierra has raised $110M+ at a $4.5B valuation targeting similar use cases. How do you win head-to-head against Sierra in an enterprise evaluation, and have you already competed against them directly?

7. The self-training AI that drafts runbooks from historical tickets is a key differentiator. How accurate are the auto-generated runbooks, and what is the typical human review effort required before a runbook goes live?

8. What does your GTM motion look like today — inbound vs. outbound, product-led vs. sales-led — and which channel is producing the best-quality customers?

9. With a team of 4, how are you managing the combination of active product development, enterprise sales, and customer success? When do you expect to hire your first dedicated sales and customer success hires?

10. If you could only execute on one strategic priority over the next 12 months, what would it be, and why?
