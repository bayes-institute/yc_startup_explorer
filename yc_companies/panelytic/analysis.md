# Panelytic — Investment Memo

**Batch:** W24 | **Stage:** Seed | **Location:** New York City, NY | **Team Size:** 2
**Tagline:** Payment infrastructure for machines

---

## 1. Executive Summary

Panelytic is building payment infrastructure for autonomous machines — providing payments, identity, and financial controls for the emerging class of AI agents, robots, and automated systems that are beginning to transact independently in the economy. This is an early-stage, high-conviction bet on a structural shift: as AI agents proliferate and are given the ability to take actions in the world (booking services, purchasing resources, executing contracts), the existing payments and identity stack — built for humans with credit cards and bank accounts — will be inadequate. Panelytic is building the financial rails designed for machine counterparties. The founding team is small (2 people) but has relevant technical and product backgrounds. The concept is pre-product-market-fit, but the market opportunity, if the thesis plays out, is enormous.

---

## 2. Problem & Market Opportunity

### The Problem

The current financial system is designed for human actors. Identity verification relies on government-issued IDs, biometrics, and social security numbers. Payment authorization relies on human-held credit cards, bank accounts, and approval workflows. Financial controls (spending limits, compliance, audit trails) are built around human organizational hierarchies.

As AI agents become capable of executing complex tasks — booking travel, purchasing cloud compute, paying contractors, managing inventory — they need a financial identity and payment capability of their own. An AI agent cannot open a bank account, cannot pass KYC/AML in the traditional sense, and cannot hold a credit card. Yet increasingly, autonomous systems need to spend money, receive payment, and operate within financial controls.

The problem compounds in multi-agent systems: when an AI agent spawns sub-agents to complete tasks, each sub-agent may need to transact. Tracking, controlling, and auditing these financial flows with existing infrastructure is effectively impossible.

### Market Size

This is a nascent market without established size benchmarks. Frameworks for sizing it:

- **AI agent market:** AI agent spending is projected to reach $47B by 2030 (various analyst estimates). If even 10% of agent activity involves financial transactions, the GMV through machine payment rails is $5B+
- **B2B payments infrastructure:** The global B2B payments market is $120T+ annually; autonomous systems will increasingly participate in this market
- **API economy precedent:** Stripe grew from zero to $50B+ GMV in ~10 years by building payment infrastructure for internet businesses; Panelytic is making a similar bet on autonomous agents as the next class of internet-native actors

The market does not exist at scale today — this is an enabling-infrastructure bet on where the economy is heading within 3–7 years.

---

## 3. Product & Technology

Public information on Panelytic's product is limited. Based on the company description — "Payments, identity, and financial controls for autonomous machines" — the product likely includes:

- **Machine identity:** A system for assigning cryptographically verifiable identities to AI agents, enabling counterparties (payment processors, vendors, APIs) to authenticate the agent as an authorized actor
- **Agent payment accounts:** Custodial or non-custodial financial accounts that autonomous agents can hold and transact from, with programmable spending controls
- **Financial controls:** Policy-based spending limits, category restrictions, approval workflows for large transactions, and real-time monitoring — applied to machine actors rather than human employees
- **Audit trail:** Immutable transaction logs suitable for enterprise compliance and regulatory reporting

The technical challenge is significant: integrating with existing payment rails (card networks, ACH, bank APIs) while adding a machine-readable identity and authorization layer on top. Regulatory compliance (who is the legal entity behind the agent?) is a fundamental unsolved problem.

---

## 4. Business Model

Panelytic's likely revenue model mirrors B2B payments infrastructure:

- **Transaction fees / interchange:** A small percentage or flat fee on each transaction processed through the platform
- **Subscription / platform fee:** Monthly or annual fee for access to the identity and controls infrastructure
- **Enterprise contracts:** Larger enterprises deploying many agents may pay ACV-based contracts for volume and compliance features

The economics of payments infrastructure can be very attractive at scale — Stripe, Brex, and Ramp all demonstrate that controlling the payment layer creates a high-margin, scalable business.

---

## 5. Traction & Metrics

Public information is extremely limited. The company has no disclosed customers, revenue, or product details on its website. This is consistent with an early-stage company in stealth or pre-launch phase, approximately 18 months post-YC.

Key questions for diligence: Do they have any pilot customers or design partners? What is the current product maturity? Have they processed any real transactions? What is the regulatory strategy?

---

## 6. Competitive Landscape

**Emerging competitors in machine payments / agent infrastructure:**
- **Skyfire** — agent payment infrastructure, raised $8.5M in 2024; most directly comparable competitor
- **Payman** — AI agent payment infrastructure
- **AgentPay** — similar positioning
- **Stripe / Brex / Ramp** — existing payment infrastructure companies that could extend to agent use cases; Stripe has already announced agent payment capabilities
- **Visa / Mastercard** — card networks exploring machine-to-machine payment credentials

**Panelytic differentiation (asserted, not yet proven):**
- Focused specifically on identity and financial controls, not just payment processing
- B2W24 positioning suggests earlier market entry than some competitors
- NYC location provides proximity to financial services enterprise customers

The key competitive risk is that Stripe or another well-resourced incumbent decides this is a strategic priority and builds it natively. Stripe's API-first approach and existing developer trust make it a formidable potential competitor in this space.

---

## 7. Team Assessment

**Colin Holter (CEO/Co-founder)**
Studied at Duke after matriculating at the University of Washington at age 14 — indicating exceptional academic ability. Previously a technical lead at IncQuery. Has product and engineering background; the early university enrollment suggests high intellectual capacity.

**Amith Vanmane (CTO/Co-founder)**
Master's in Computer Science from University of Chicago, previously a software development engineer at Amazon. Strong technical execution background; Amazon SDE experience provides enterprise-grade engineering discipline.

**Assessment:** A 2-person technical team with solid but not exceptional credentials for the stated ambition. The problem they are tackling — machine identity and payment infrastructure — is deeply technical but also deeply regulatory and partnership-dependent. The team lacks obvious financial services or payments industry experience, which is a gap for a company trying to build payment infrastructure. Key missing profile: someone with deep payments/banking regulatory knowledge or existing relationships with card networks and banking partners.

---

## 8. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Market timing — AI agent adoption with payment needs may be 3-5 years away at meaningful scale | High | Early infrastructure positioning means first-mover advantage if thesis plays out; risk is capital efficiency in the interim |
| Regulatory uncertainty — who is the legal entity behind an AI agent's financial activity? AML/KYC for machine actors is unresolved | High | Must partner with banking sponsors and legal counsel early; regulatory sandbox engagement critical |
| Stripe/incumbent competition — existing payment companies have the infrastructure, distribution, and trust to build this natively | High | Speed and focus on the identity/controls layer (not just payments) may create a defensible niche |
| Team depth — 2 people is insufficient to execute on payments infrastructure, enterprise sales, and regulatory compliance simultaneously | High | Must raise and hire; payments infrastructure requires banking partnerships that take months to establish |
| Limited public traction data — hard to assess product-market fit from available information | Medium | Requires deep diligence to uncover actual product state |

---

## 9. Go-to-Market Strategy

The logical GTM for Panelytic is to target early enterprise AI adopters — companies already deploying AI agents for business processes — as design partners and first customers. These are likely:

- Technology companies with large AI/ML teams already deploying agents
- Financial services firms using AI agents for back-office automation
- Large enterprises with agentic procurement or expense management workflows

The sales motion is likely top-down (enterprise) given the compliance and trust requirements of financial infrastructure. Distribution via AI platform partnerships (connecting into agent orchestration platforms) could accelerate adoption.

---

## 10. Financial Projections / Unit Economics

*Note: Panelytic is pre-revenue or very early revenue. Projections are highly speculative.*

**Scenario: 2028 (3-year horizon)**
- 50 enterprise customers with 1,000 agents each = 50,000 agents on platform
- Average 100 transactions/month per agent at $50 average transaction = $250M GMV annually
- 0.5% take-rate on GMV = $1.25M revenue
- Platform fee: $500/month per enterprise customer = $300K additional revenue
- Total 2028 revenue (base case): approximately $1.5M — modest but growing

The bull case requires either (a) very rapid enterprise adoption, (b) significantly higher transaction volumes per agent, or (c) a higher take-rate due to value-added compliance/identity services.

---

## 11. Investment Thesis

Panelytic is a high-risk, high-reward bet on a genuine structural shift in how financial systems will need to work when AI agents become first-class economic actors. The thesis is sound — the existing payment and identity stack was not designed for machines, and as agents proliferate, this gap will become increasingly painful. The question is entirely about timing and team execution.

The investment case is strongest as part of a diversified portfolio of "enabling infrastructure for the agentic economy" bets, where the option value of being right on timing is very high. The team is technically capable but needs to demonstrate regulatory strategy, banking partnerships, and at least one design-partner customer before a conviction position is warranted.

**Key diligence items:** Regulatory strategy and banking partner relationships, current product state and any live transactions, specific design partners or customers, competitive positioning vs. Skyfire and emerging agent payment tools, and the team's plan for key hires (payments/regulatory expertise).

---

## 10 Questions for the Founders

1. What does the product look like today — can you walk us through a live demo of an AI agent making a real payment through your infrastructure?

2. The regulatory question is fundamental: when an AI agent transacts through your platform, who is the legal entity responsible for that transaction from an AML/KYC perspective? What is your regulatory strategy, and have you engaged with any banking sponsors?

3. Skyfire, Payman, and several other companies are building in the same space, and Stripe has announced agent payment capabilities. What is your specific differentiation — not just on payments, but on identity and financial controls — and why will you win against better-resourced competitors?

4. Who are your current design partners or customers, and what specific problems are they trying to solve that they cannot solve with existing corporate cards or API keys today?

5. The market for AI agent payments is nascent. What is your 18-month plan to generate revenue while the market develops — do you have a bridge product or adjacent application that generates near-term cash flow?

6. Colin, you have a product and engineering background; Amith comes from Amazon engineering. Neither of you has an obvious payments or financial services background. How are you navigating banking partnerships, card network relationships, and regulatory compliance without that institutional knowledge?

7. What is the unit of identity in your system — is it the agent, the agent owner (enterprise), or some hierarchy of both? How do you handle the case where an agent spawns sub-agents that also need to transact?

8. How do you think about the security model for machine payment credentials? If an agent is compromised or behaves unexpectedly, what controls exist to limit blast radius?

9. What would it take for Stripe to build what you are building? What is your window of competitive advantage, and what do you need to accomplish before that window closes?

10. Walk us through your fundraising plan — how much are you raising, what milestones will that capital take you to, and what does the business look like at the end of that runway?
