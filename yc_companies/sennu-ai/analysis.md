# Investment Memo: Sennu AI

**Batch:** W25 | **Stage:** Pre-seed | **Location:** San Francisco, CA
**Analysts:** Internal VC Team | **Date:** August 2026

---

## 1. Executive Summary

Sennu AI is a YC W25 AI consulting firm that transforms traditional businesses into AI-native companies by designing, building, and operating custom AI systems around their most expensive workflows. The company enters engagements through a paid two-week discovery audit, then scales into ongoing AI system development and operations. Founders Sriman Gaddam (ex-Confluent) and Sukhjit Singh (ex-Brex) bring credible enterprise software pedigrees. The business model is part services, part recurring infrastructure — a positioning that creates near-term revenue clarity but raises long-term scalability questions.

**Verdict: Conditional interest. Strong founders, validated demand, but scalability of services model is the central risk.**

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2025 |
| Batch | YC W25 |
| Team Size | 2 |
| Location | San Francisco, CA |
| Business Model | Services + recurring AI ops |
| Primary Partner | Tyler Bosmeny (YC) |
| Website | sennu.ai |

Sennu AI positions itself as the AI-native consulting firm for enterprises and mid-market companies that need custom AI but lack internal engineering capability to build it. The engagement model starts with a paid workflow discovery audit (two weeks), followed by integration, agent development, security hardening, training, and ongoing operations. The firm claims 25+ AI delivery projects since 2023, predating the current AI tooling wave.

---

## 3. Problem & Market Opportunity

**The Problem:** Most companies want to deploy AI but cannot. Off-the-shelf AI tools create surface-level adoption without transforming operations. Custom AI — integrating Salesforce, Snowflake, Stripe, and proprietary systems — requires engineering expertise most businesses lack. The result is a massive implementation gap between AI potential and AI reality.

**The Market:** The global AI services market is projected to exceed $150B by 2028. The enterprise AI implementation market is estimated at $35-50B in 2025 alone.

**The Insight:** Sennu correctly identifies that the bottleneck is not AI models (commoditizing rapidly) but workflow-level implementation. The paid audit-first model de-risks customer acquisition and ensures engagements start from real business pain.

**Sizing:** If Sennu converts 0.1% of the $35B implementation TAM with recurring operations revenue, annual revenue potential exceeds $35M.

---

## 4. Product & Technology

Sennu delivery follows a six-stage methodology:

1. **Workflow Discovery Audit** (2 weeks, paid) — maps the most expensive workflow, quantifies cost, designs the AI system
2. **Systems Integration** — wires AI into CRM, ERP, warehouse, and proprietary tools (Salesforce, HubSpot, GitHub, Jira, Slack, NetSuite, 50+ connectors)
3. **Custom Agents and Automations** — builds workflow agents tuned to the client's real cases, deployed into existing tools
4. **Security and Governance** — SSO, RBAC, audit logs, PII controls, and compliance guardrails
5. **Training and Adoption** — embedded champions, usage tracking
6. **Ongoing Operations** — model monitoring, upgrades, spend optimization

**Technology differentiators:**
- Model-agnostic architecture (not locked to any single LLM provider)
- Proprietary connector library (50+ integrations, handles auth, scopes, retries, and edge cases)
- Custom agent framework built on top of Claude Code and Cursor, tuned to client codebases
- The team uses agents internally to build agents — dogfooding creates quality advantages

**Use cases delivered:**
- Natural language Salesforce/Snowflake/Stripe querying for revenue teams (5x speed, 7 days to production)
- Financial document extraction and automated spreading for lender marketplaces
- AI-driven reconciliation for utilities (routes only genuine exceptions to humans)
- AI chief of staff for organizational knowledge and task management
- AI SDR for lead sourcing and automated outreach
- AI CRM replacement for loan officers
- Email triage and escalation agents
- Slack-based natural language querying across millions of data rows

---

## 5. Business Model

**Revenue Structure:**
- **Discovery Audit:** Paid fixed-fee engagement (est. $15,000-$50,000 depending on complexity)
- **Build Phase:** Project-based fees for integration, agent development, and rollout (est. $100K-$500K+)
- **Ongoing Operations:** Monthly recurring revenue for model monitoring and maintenance (est. 15-20% of build cost annually)

**Economics:**
- The paid audit model is a smart acquisition funnel — clients self-select, Sennu retains the roadmap regardless of whether the engagement proceeds
- Services businesses at 2-person scale typically plateau at $500K-$1.5M ARR before capacity constraints bind
- The transition from services to recurring AI operations revenue is the key value inflection
- GP margins on services: 40-60%; on recurring ops: 70-80%

---

## 6. Traction and Validation

- **25+ AI delivery projects** since 2023, pre-YC, including production deployments
- **Case studies:** Vertical SaaS (5x revenue team speed), lender marketplace (automated financial spreading), utility reconciliation, corporate chief of staff implementations
- **Claimed metrics:** +92% revenue per person, -54% operations spend, +38% repeat revenue for unnamed clients
- **Three YC launches** showing product evolution: AI Sales Agent for Tech Consulting Firms > Hands-off Salesforce QA > AI Code Review for Salesforce Development — signals a Salesforce-ecosystem productization path

**Flags:**
- No public customer names disclosed
- Metrics presented as illustrative rather than validated averages
- Two-person team at W25 — client capacity is tightly constrained
- Launch sequence suggests the product wedge is still being refined

---

## 7. Competitive Landscape

| Competitor Type | Examples | Sennu Position |
|---|---|---|
| Big consulting AI practices | Accenture, Deloitte, McKinsey Digital | Faster, cheaper, more technical |
| AI boutique consultancies | Numerous regional shops | YC-backed, stronger engineering pedigree |
| AI platform vendors | UiPath, Automation Anywhere | Custom-built vs. workflow automation |
| In-house AI teams | Enterprise AI departments | Cheaper than FTE, faster to deploy |
| Vertical AI SaaS | Glean, Writer, Moveworks | More customizable, not off-the-shelf |

**Moat assessment:** Near-term moat is execution — engineering pedigree (Confluent/Brex), battle-tested methodology, and proprietary connector library. Durable moat requires either a proprietary platform that scales delivery without linear headcount growth, or deep vertical specialization.

---

## 8. Team Assessment

**Sriman Gaddam (Founder)**
- Background: Confluent — streaming data infrastructure, one of the most technically demanding B2B environments
- Implication: Deep understanding of enterprise data pipelines, exactly what AI integration work requires

**Sukhjit Singh (Founder)**
- Background: Brex — high-growth fintech, product and engineering culture
- Implication: Familiarity with enterprise sales cycles, compliance, and scaling operational systems

Both founders have real enterprise software pedigrees and complementary skill sets. The Confluent + Brex combination provides genuine insight into the enterprise AI implementation problem. The key risk is that two people are simultaneously managing delivery, sales, and product.

**YC Partner:** Tyler Bosmeny — former founder of Clever (acquired by Kahoot), strong operator lens, well-suited for a services-to-SaaS transition story.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Services model does not scale without headcount | High | Productize delivery; develop reusable agent templates |
| Client concentration risk at 2-person scale | High | Paid audit funnel creates pipeline; recurring ops reduces churn |
| AI consulting market commoditizes as tools improve | Medium | Proprietary integration layer and institutional knowledge |
| Large consulting firms capture enterprise budget | Medium | Speed and cost advantage is real at mid-market |
| Model dependence on third-party LLMs | Low | Model-agnostic architecture |
| No disclosed customers or verifiable metrics | Medium | Request references and pipeline data in diligence |
| Narrow Salesforce pivot may limit TAM | Medium | Salesforce alone is a $35B+ ecosystem |

---

## 10. Investment Thesis

**Bull case:** Sennu sits at the inflection point where AI implementation demand far exceeds supply of qualified builders. The team has proven delivery at 25+ projects pre-YC. The paid audit model creates low-CAC, high-intent customer acquisition. Productizing around the Salesforce ecosystem — where they have demonstrated depth across multiple launches — could transition this from custom consulting to a repeatable SaaS or managed service layer. This trajectory mirrors the early Palantir playbook: services as a wedge to build platform moat.

**Bear case:** Two engineers doing custom AI work is a consulting business with a 4-6x revenue multiple ceiling. Unless they productize aggressively, the company plateaus at $2-5M ARR with thin margins and mounting delivery complexity.

**Key value creation milestones:**
1. Standardize delivery playbook into a repeatable framework (enables hiring)
2. Build a reusable agent platform layer clients can self-serve on
3. Focus on one vertical (Salesforce ecosystem, financial services) to build category authority
4. Achieve $1M+ ARR with 3+ enterprise clients on recurring ops contracts

---

## 11. Verdict and Recommendation

**Rating: 3.5 / 5 — Conditional Interest**

Sennu AI has strong ingredients: technically credible founders, demonstrated delivery capability, and a real market need. The central tension is whether this is a services business or a software company in disguise. The Salesforce-focused product launches suggest the founders see a productization path. We recommend a follow-on conversation to pressure-test: (1) pipeline and revenue figures, (2) the productization roadmap, and (3) the one workflow vertical they intend to own.

---

## Founder Questions

1. **Revenue and pipeline:** What is your current ARR, average contract value, and how many active clients are you serving? What does the sales pipeline look like over the next 90 days?

2. **Services vs. software:** The YC launches show an evolution toward Salesforce-specific products. Is the long-term vision a productized AI platform, or a premium managed services firm? How does that shape your hiring plan?

3. **Capacity constraints:** With two founders doing delivery, sales, and product, how are you managing bandwidth? What triggers your first engineering hire, and what does the org look like at $2M ARR?

4. **Customer retention:** Of the 25+ projects delivered, how many are on recurring operations contracts? What is the average contract length and net revenue retention rate?

5. **Proprietary vs. commodity:** How much of your agent and integration IP is reusable across clients versus custom-built per engagement? Do you have a platform layer that grows in value with each new client?

6. **The Salesforce wedge:** Three of your YC launches are Salesforce-specific. Is this intentional vertical focus? What is your share of wallet opportunity within a single enterprise Salesforce deployment?

7. **Competitive displacement:** Have you encountered or lost deals to large consulting firms (Accenture, Deloitte) or specialized AI boutiques? How do you position in competitive processes?

8. **Model agnosticism in practice:** When a client asks you to recommend a model, what is your framework, and have you ever switched models mid-engagement?

9. **The audit funnel:** What percentage of paid discovery audits convert to full build engagements? What is the most common reason a client completes the audit but does not proceed?

10. **Exit and scale vision:** Is the end state an acqui-hire by a Salesforce ecosystem player, a standalone SaaS business, or something else? Who are the strategic buyers, and are any of them already clients or partners?
