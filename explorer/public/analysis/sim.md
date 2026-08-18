# Investment Memo: Sim (YC P25)

**Date:** August 2026
**Batch:** Spring 2025
**Stage:** Series A
**Location:** San Francisco, CA
**Website:** https://sim.ai

---

## 1. Executive Summary

Sim is an open-source AI workspace that enables technical teams to build, deploy, and manage AI agent workflows across 1,000+ integrations and every major LLM. The company has grown to 100,000+ builders - including 70,000+ developers - with remarkable velocity for a Spring 2025 batch company. In November 2025, Sim raised a $7M Series A, an unusually fast institutional round for a company at this stage. The open-source GTM strategy has generated strong top-of-funnel, while the platform's visual builder, code interface, and SOC2 compliance position it for enterprise adoption. Founders Emir Karabeg and Waleed Latif combine prior experience building AI products at scale (300k MAU learning app, 1M+ TPS infrastructure at Amazon) with deep technical credibility. Sim is competing in the fast-moving AI orchestration market against well-funded incumbents, but has carved out a developer-first, open-source positioning that differentiates.

---

## 2. Company Overview

| Field | Details |
|---|---|
| Founded | 2025 |
| YC Batch | P25 (Spring 2025) |
| Team Size | 6 |
| Headquarters | San Francisco, CA |
| Funding | $7M Series A (November 2025) |
| Users | 100,000+ builders; 70,000+ developers |

Sim provides a unified workspace where teams can build agent workflows visually (drag-and-drop), conversationally (natural language description), or via code; integrate with 1,000+ tools including Slack, HubSpot, Salesforce, and Notion; provide context via knowledge bases (tables, files, semantic memory); and monitor every agent run with live traces, logs, and cost tracking. The platform is open-source (GitHub: simstudioai/sim), SOC2 compliant, and production-ready for teams of all sizes.

---

## 3. Problem Statement

As AI models have matured from prototypes to production infrastructure, teams face a compounding set of operational challenges:

1. **Building complexity:** Connecting LLMs to tools, APIs, and data sources requires significant boilerplate engineering. Prompt engineering, retry logic, error handling, and state management consume disproportionate developer time.
2. **Multi-LLM fragmentation:** Different use cases demand different models. Managing multiple provider APIs from a single codebase is painful.
3. **Observability gap:** AI agent runs are non-deterministic and difficult to debug. Understanding why an agent failed requires tracing through tool calls, LLM responses, and context windows.
4. **Integration proliferation:** Enterprise AI agents need to act across dozens of SaaS tools. Each integration is a custom engineering project without a standardized abstraction layer.
5. **Collaboration friction:** Technical and non-technical stakeholders need to collaborate on agent design. Code-only tools exclude product managers; no-code tools exclude engineers for complex workflows.

---

## 4. Solution

Sim addresses these problems with a multi-modal development environment:

**Visual Builder:** A block-based workflow composer where agents, tools, LLMs, and data sources connect graphically. Non-technical stakeholders can understand and modify workflows; engineers can build complex logic.

**Natural Language Builder:** Describe the automation in plain English - Sim constructs the appropriate agent graph, connecting models and integrations into a working workflow ready for review and customization.

**Code Interface:** For engineers who prefer programmatic control, workflows are also expressible in code.

**1,000+ Integrations:** Pre-built connectors for the SaaS stack (Slack, HubSpot, Salesforce, Notion, etc.) eliminate per-integration engineering work.

**Semantic Memory:** Knowledge bases where teams store data (tables, files, documents) that agents can reason over - grounding agent outputs in current, customer-specific context.

**Observability:** Block-by-block live traces with full logs and real cost attribution, enabling debugging and cost optimization.

**Open Source Core:** The platform is open-source, lowering adoption friction and enabling community contributions to the integration catalog.

---

## 5. Market Opportunity

The AI agent orchestration market is nascent but growing at extraordinary speed. Reference points:

- **Developer tools market:** Estimated at $30-50B globally and growing with AI adoption
- **Workflow automation market (Zapier, Make, n8n):** $10B+ and accelerating as AI makes automation more capable
- **AI infrastructure market:** Projected to exceed $100B by 2030 across model serving, orchestration, and observability layers

Sim occupies the intersection of all three. The open-source model gives Sim a potential distribution advantage that paid-only competitors cannot replicate - community adoption drives integration contributions, which drives enterprise discovery, which converts to paid seats. With 100,000+ builders already, the top-of-funnel is established.

---

## 6. Business Model

The open-source, self-hosted tier drives developer adoption and community growth. The commercial model likely operates on:

1. **Cloud-hosted SaaS subscriptions** for teams wanting managed infrastructure, uptime SLAs, and enterprise support
2. **Seat-based or usage-based pricing** on active user or agent run volume
3. **Enterprise contracts** with SOC2 compliance, SSO, advanced RBAC, and dedicated support
4. **Potential marketplace revenue** as the integration catalog grows

The $7M Series A was raised approximately 6-8 months after YC graduation, suggesting investors saw strong early commercial signals beyond developer adoption metrics.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. Sim |
|---|---|---|
| LangChain / LangGraph | Python framework for LLM applications | Code-only; no visual builder; no integrated deployment infrastructure |
| n8n | Open-source workflow automation | Not AI-native; limited LLM orchestration; weaker multi-agent support |
| Zapier | No-code automation | Proprietary; not AI-native; limited for technical teams building complex agents |
| Relevance AI | No-code AI agent builder | Less developer-centric; smaller integration catalog |
| Vertex AI Agent Builder / AWS Bedrock Agents | Hyperscaler orchestration | Cloud-vendor locked; less flexible multi-LLM support |

Sim's differentiation: (1) open-source distribution generating authentic community momentum; (2) multi-modal development (visual + conversational + code); (3) LLM-agnostic architecture; (4) 1,000+ pre-built integrations lowering time-to-value. Primary competitive risk is LangChain brand dominance and hyperscalers bundling orchestration into AI platforms.

---

## 8. Team

**Emir Karabeg - Co-founder and CEO:** Berkeley Data Science and Cognitive Science graduate. Conducted NLP research for machine translation. Built WorkNinja - an AI learning platform with 300,000+ MAUs - and deployed one of the first LLM chain-of-thought applications at scale in December 2022. This early-mover instinct and proven ability to grow an AI product to significant scale is directly relevant to Sim's GTM.

**Waleed Latif - Co-founder and CTO:** Berkeley CS and Cognitive Science graduate. Led engineering and publications for Neurotechnology at Berkeley. Built core backend infrastructure for Ring at Amazon - a system processing 1M+ transactions per second. This infrastructure-at-scale pedigree is directly applicable to operating a high-throughput agent orchestration platform.

**Assessment:** Strong, complementary founding pair. Emir's product and growth instincts and Waleed's infrastructure engineering depth are well-matched to the challenge of scaling a developer platform. Neither has a pure enterprise sales background, which may slow the community-to-enterprise conversion motion.

---

## 9. Traction and Milestones

- **100,000+ builders** on the platform (including 70,000+ developers)
- **$7M Series A** raised in November 2025 - approximately 6-8 months post-YC graduation
- **1,000+ integrations** - a catalog depth rivaling Zapier and n8n
- **SOC2 compliant** - enterprise security certification enabling Fortune 500 conversations
- **Open-source** (GitHub: simstudioai/sim) with community contributions accelerating integration development
- **5 open job postings** at time of analysis - active hiring across engineering and product
- YC group partner: Aaron Epstein

---

## 10. Risks

1. **Monetization rate of free users:** Developer-community-to-enterprise-conversion rates in open-source infrastructure historically run 0.5-3%. Revenue may lag user metrics significantly.
2. **Hyperscaler bundling:** AWS, Google, and Microsoft are aggressively embedding agent orchestration into their AI platforms. If default cloud tooling is "good enough," converting developers becomes harder.
3. **LangChain entrenchment:** LangChain has deep mindshare among Python developers and has launched LangSmith and LangGraph - a well-resourced incumbent with developer brand loyalty.
4. **Integration maintenance burden:** 1,000+ integrations is a significant ongoing maintenance obligation. Third-party API changes can break integrations at scale.
5. **AI orchestration commoditization:** As model providers build better native tool-use and multi-step reasoning into their APIs, the need for external orchestration layers could diminish.
6. **Team size vs. ambition:** 6 people managing 100,000 users, 1,000+ integrations, SOC2 compliance, and Series A scaling pressure is extremely lean.

---

## 11. Investment Recommendation

**Verdict: Positive with Monitoring**

Sim has demonstrated exceptional top-of-funnel velocity - 100,000 users in a short time with a $7M Series A already closed - and the open-source GTM strategy is the right approach for developer infrastructure. The founding team has complementary strengths and prior track records of building AI products at scale.

The primary question is conversion: how efficiently does Sim turn its developer community into paying enterprise customers, and what is the emerging ARR trajectory post-Series A? For a follow-on investment at Series B, key thresholds are $3-5M ARR, 10+ enterprise contracts, and net revenue retention above 110%.

---

## 10 Questions for the Founders

1. You have 100,000+ builders - what is the conversion rate from free users to paying customers, and what does the current ARR or MRR look like post-Series A?
2. WorkNinja reached 300k MAUs but Sim is targeting enterprise. How different is the enterprise sales motion, and what have you had to learn or hire to make it work?
3. The 1,000+ integration catalog is impressive - how do you manage integration quality and reliability at that scale? What percentage are community-contributed vs. internally maintained?
4. LangChain is deeply entrenched among Python developers. What is your specific response to a developer who says "we are already using LangChain, why switch"?
5. AWS Bedrock Agents, Vertex AI Agent Builder, and Azure AI Foundry are all adding agent orchestration natively. What is your pitch to a company that already has an enterprise agreement with one of those clouds?
6. What enterprise-grade features are still on the roadmap (SOC2 Type II, HIPAA, enterprise SSO, RBAC), and what is the timeline?
7. What is the breakdown of active users across the visual builder, natural language builder, and code interface modalities, and which is showing the strongest enterprise retention?
8. Your observability layer competes with dedicated AI observability companies like LangSmith, Helicone, and Braintrust. Is this a core product or a means to an end?
9. With $7M raised and a team of 6, what are your top 3 hiring priorities and how does the headcount plan translate to ARR targets required for a Series B?
10. The open-source model creates a risk that larger companies fork and self-host without contributing back. How do you structure the license to protect commercial interests while maintaining community goodwill?
