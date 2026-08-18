# Investment Memo: Salus

**Batch:** W26 | **Stage:** Pre-Seed / Seed | **Location:** San Francisco / Palo Alto, CA | **Team Size:** 2
**Raised:** Undisclosed (YC standard) | **YC Partner:** Ankit Gupta

---

## 1. Executive Summary

Salus is building runtime guardrails for AI agents -- a safety layer that sits between an agent and its tools, validating each action before it executes, blocking incorrect ones, and providing immediate feedback to guide retries. The company targets what is arguably the most consequential unsolved problem in AI deployment today: the gap between an AI agent intending to do something and that intention being correct before irreversible real-world consequences occur. Founded by two Stanford CS roommates (Vedant Singh and Kevin), Salus is at the earliest stage -- a two-person team in the W26 batch -- but occupies a structurally important position in the emerging AI agent infrastructure stack. If the agentic AI wave is real, the guardrails layer will be indispensable. The investment thesis is a bet on timing and team at an exceptionally early stage; execution risk is high, but the upside is substantial if Salus can establish itself as the standard safety layer for tool-calling agents.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2026 |
| Batch | W26 (Winter 2026) |
| Website | usesalus.ai |
| Tagline | Guardrails to validate your agent's actions before they execute |
| Core Industries | AI infrastructure, developer tools, agent safety |
| Business Model | API-based, B2B developer tool |

Salus addresses a specific failure mode that is becoming increasingly costly as AI agents are deployed in production: the agent takes an irreversible action that was wrong. A refund processed without the right order ID. A record written to the wrong account. A booking made for the wrong patient. A claim filed with incorrect data. These errors are not hypothetical -- they are occurring in production AI deployments today. Existing observability and evaluation tools catch them after the fact, not before. The right intervention point is at the action boundary, before execution.

---

## 3. Problem & Market Opportunity

**The Problem**

The AI agent deployment stack has developed sophisticated tooling at every layer except one: the moment an agent is about to act. Current solutions:

- Evals and output scoring: measure agent quality offline, before deployment or in batch review. Do not prevent a specific bad action in real time.
- Observability tools: log what happened. Do not prevent bad actions from executing.
- Prompt engineering and system instructions: reduce the likelihood of bad outputs. Do not guarantee correct actions at runtime.
- Human-in-the-loop: prevents bad actions but eliminates the latency and scale benefits of automation.

The result: developers deploying AI agents in production are flying partially blind. The error cost is borne after execution -- in customer complaints, financial losses, regulatory exposure, or reputational damage.

**Market Opportunity**

- Enterprise agent deployment: Large enterprises are moving AI agents into production for customer service, finance operations, HR, and compliance workflows. Each deployment surface creates new action-boundary risk.
- Voice AI stacks: Companies like Retell and Vapi (explicitly named in Salus's compatible integrations) are deploying voice agents that take real-world actions (booking, filing, updating records) in real time.
- Regulatory pressure: Financial services, healthcare, and other regulated industries face increasing scrutiny of AI decision-making; runtime guardrails provide the audit trail and intervention mechanism regulators will eventually require.

The TAM is ultimately coextensive with the agentic AI market -- one of the largest software markets of the next decade.

---

## 4. Solution & Product

**Core Architecture**

Salus is an API that wraps around an agent's tool-calling interface. When an agent attempts to execute an action (send a wire, write a record, book an appointment, file a claim), the call passes through the Salus runtime, which:

1. Validates the action against a policy contract defined by the operator (e.g., "a refund action must include a verified order ID")
2. Blocks incorrect actions before they reach the downstream tool
3. Provides immediate feedback to the agent, enabling it to retry with corrected parameters or escalate to a human

**Compatibility**

Salus explicitly supports: OpenAI (function calling/tool use), Anthropic (tool use), LangChain, custom tool-calling agents, and voice stacks including Retell and Vapi. This breadth positions Salus as agent-framework-agnostic infrastructure, not a tool tied to a specific AI provider.

**The Policy Contract Model**

The "one contract on the action path, across your entire stack" framing is architecturally significant. Rather than configuring guardrails per-agent or per-tool, Salus envisions a centralized policy layer -- analogous to a firewall or API gateway -- that governs all agent actions from a single point of control. This is the right abstraction for enterprise deployment, where consistency and auditability across thousands of concurrent agent actions are required.

---

## 5. Business Model & Monetization

As a W26 company with a 2-person team, Salus's pricing model is nascent. The likely trajectory:

- API pricing: per-action validation calls, similar to how Stripe charges per API transaction or how Cloudflare charges per request
- Enterprise contracts: flat monthly/annual fees for high-volume customers with SLA guarantees and dedicated policy management tooling
- Compliance-tier features: premium pricing for regulated-industry customers (healthcare, finance) who need audit trails, regulatory reporting, and enhanced policy templates

The API model is capital-efficient and scales naturally with customer agent deployment volumes -- as companies deploy more agents, Salus validation volume grows automatically, creating a usage-based expansion revenue dynamic.

---

## 6. Traction & Metrics

| Metric | Data Point |
|---|---|
| Founded | 2026 |
| YC Batch | W26 (current) |
| Team | 2 founders |
| Active Job Postings | 1 |
| Public Product | YC Launch published |
| Supported Integrations | OpenAI, Anthropic, LangChain, Retell, Vapi |

Salus is at the concept-validation stage. There is no publicly disclosed revenue, customer list, or funding beyond YC. The company is building in public (Palo Alto launch announcement, August 9, 2026) with a functional product available for integration. The most important near-term signals will be first paying customers, the use cases they bring, and whether any design partners are from regulated industries where the compliance value proposition is highest.

---

## 7. Team

**Vedant Singh -- Co-Founder**

Stanford CS graduate; AI researcher. Twitter presence (@thevedants1) suggests technical credibility and community engagement. AI research background implies understanding of model behavior, failure modes, and the limits of current alignment techniques -- directly relevant to designing effective runtime guardrails.

**Kevin -- Co-Founder**

Stanford CS; roommate of Vedant at Stanford. Technical co-founder. The founding duo met and built together at Stanford, suggesting a well-tested working relationship.

**Assessment:** The founding team is technically credible (Stanford CS, AI research) but thin by the standards required to win enterprise customers in regulated industries. The W26 stage is appropriate for this team composition. Critical near-term hires will be a go-to-market lead with enterprise experience in AI infrastructure or compliance tooling, and potentially a regulatory/legal advisor for the healthcare and financial services verticals.

---

## 8. Competitive Landscape

| Competitor Type | Example | Salus Differentiation |
|---|---|---|
| Observability/logging | LangSmith, Arize, Weights and Biases | Post-hoc analysis; do not block bad actions at runtime |
| Eval frameworks | RAGAS, TruLens, PromptFoo | Offline evaluation; not a runtime intervention layer |
| Human-in-the-loop tools | Various | Adds latency; Salus preserves automation while adding safety |
| AI firewall/guardrails | LLM Guard, NeMo Guardrails | Focus on input/output content filtering, not action-boundary validation |
| Provider-native tools | OpenAI function calling validation | Platform-specific; no cross-framework policy enforcement |

Salus occupies a specific position that no existing tool addresses: real-time, action-level validation across a heterogeneous agent stack. The closest analogies are API gateways (Kong, Apigee) and web application firewalls (Cloudflare WAF), which intercept and validate requests before they reach backend systems.

---

## 9. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Market timing -- enterprises may not yet have enough agentic deployments to need this | High | Voice AI stacks (Retell, Vapi) are already in production at scale; the early customer base exists today |
| Latency introduced by runtime validation | Medium | API validation latency must be sub-100ms to be acceptable for synchronous agent actions |
| Team depth -- two founders at earliest stage | High | Standard W26 risk; YC de-risks the immediate period, but fundraising and hiring must accelerate quickly |
| Provider platforms building native guardrails | High | OpenAI, Anthropic, and Google could build action-validation features into their APIs directly |
| Definition of correct action is hard | High | Who defines the policy contract? The policy definition interface is the hardest part of the product to build |

---

## 10. Investment Thesis

Salus is a bet on three claims:

1. AI agents will be deployed at massive scale in production for consequential tasks. This is already underway in voice AI, customer service, and back-office automation.

2. The current tooling gap at the action boundary is real and will be felt acutely as deployments scale. Observability, evals, and prompt engineering all fail to prevent bad actions in real time -- this is technically correct and a genuine market gap.

3. The right time to build this infrastructure is now, before the market consolidates. Being early in an AI infrastructure category is risky, but companies that establish the standard abstraction (API gateway, service mesh, security token service) capture durable value.

The highest-conviction path to scale is through regulated industries -- healthcare (patient booking, claims), financial services (payments, refunds, account operations) -- where the cost of a bad agent action is measurable and high, and where compliance requirements create willingness to pay for a certified guardrails layer.

---

## 11. Recommendation

**Conviction Level: Medium -- High Potential, High Risk**

Salus is a compelling concept at an extremely early stage. Appropriate for pre-seed or seed funds that take a portfolio approach to AI infrastructure bets. Diligence priorities: (1) first customer or design partner engagements -- who is using this and for what use case, (2) the policy definition interface -- how are guardrails specified and managed, (3) latency benchmarks at the action validation layer, and (4) the team's fundraising plan and hiring roadmap.

---

## 10 Questions for the Founders

1. **Who are your first design partners or early customers, and what specific action-boundary failure drove them to you?** The specific failure mode that motivated adoption reveals the highest-value initial use case and the beachhead customer profile.

2. **How is a policy contract defined in Salus -- what does the developer experience look like for specifying what a correct action is?** This is the hardest part of the product to build; the interface for encoding business rules into validation logic will determine whether the product is usable for non-trivial use cases.

3. **What is the latency overhead introduced by a Salus validation call, and what is your target SLA?** For synchronous agent actions (especially in voice AI), even 50ms of latency is noticeable; we need to understand your performance envelope.

4. **How do you handle edge cases -- actions that are ambiguous rather than clearly correct or incorrect?** The binary block/pass model works for well-defined rules, but most real-world agent actions involve judgment calls; your handling of the gray zone is critical.

5. **What is the failure mode of Salus itself -- if your API goes down, what happens to your customers' agents?** As infrastructure in the critical path of agent execution, your availability SLA and graceful degradation behavior are existential questions for enterprise adoption.

6. **How do you differentiate from a scenario where OpenAI or Anthropic builds native function-call validation directly into their APIs?** Your cross-framework value is the strongest answer; we want to understand how you maintain relevance in a world where individual AI providers add guardrails features.

7. **Which vertical are you targeting first -- healthcare, financial services, or something else -- and why?** The choice of initial vertical reveals your understanding of where the action-boundary problem is most acute and where compliance-driven willingness-to-pay is highest.

8. **What does your pricing model look like -- per validation call, per seat, or enterprise license?** Understanding the unit economics at the action level is important for modeling the business's capital efficiency at scale.

9. **Kevin -- what is your specific technical background, and what are you building in the core product?** The second founder's profile and ownership area are important for evaluating team completeness and technical risk distribution.

10. **What does success look like at 12 months from now, and what do you need from your seed investors beyond capital?** Understanding the founders' near-term milestones and what kind of support would be most valuable reveals their maturity and self-awareness as early-stage operators.
