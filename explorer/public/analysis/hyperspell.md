# Investment Memo: Hyperspell

**Batch:** F25 | **Stage:** Early | **Location:** San Francisco, CA
**Date:** August 2026 | **Analyst:** VC Research Team

---

## 1. Executive Summary

Hyperspell is building the "Company Brain" — a persistent, permission-aware context graph that
ingests data from 50+ enterprise tools (Slack, Gmail, HubSpot, Notion, Linear), synthesizes it
in real time, and exposes it as a filesystem-style API that any AI agent can read from and write
back to. Founded in 2024 and part of YC F25, the company is led by Manu Ebert (4x founder,
2 exits, 15 years in AI/ML) and Conor Brennan-Burke. With 8 people, SOC 2 certification, GDPR
compliance, and a deep technical content program, Hyperspell is positioning itself as the
enterprise memory layer for the agentic era. The core investment thesis: enterprise AI agents
without company context are useless, and stitching that context together is a deep infrastructure
problem incumbents solve only shallowly. Primary risk is a crowded market with Mem0, Zep, and
others competing for the same "agent memory" budget.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2024 |
| YC Batch | F25 |
| Status | Active |
| Team Size | 8 |
| Headquarters | San Francisco, CA |
| Website | hyperspell.com |
| GitHub | github.com/hyperspell |
| Key Investors | YC |
| YC Partner | Tom Blomfield (Monzo founder) |

Hyperspell builds a "Company Brain" — a live, permissioned knowledge graph of an enterprise that
AI agents can query like a filesystem. It differentiates from traditional RAG or search products
by maintaining a continuously updated, relationship-aware context model.

---

## 3. Problem and Market Opportunity

**The Problem**

Enterprise AI agents are "brilliant and clueless" — they ace any benchmark but have no idea how
a specific company works. Company knowledge lives in Slack threads, Linear tickets, Google Docs,
meeting transcripts, and the heads of employees who just quit. Current AI tools retrieve text
fragments via vector search; they don't understand how information connects, what changed
yesterday, or what actually matters for a given task. Agents hallucinate, give stale answers,
lose context across sessions, and violate data permissions — making them unreliable for
enterprise deployment.

**The Market**

Enterprise knowledge management is a multi-billion dollar segment. More precisely: enterprises
deploying AI agents will pay for reliable context and memory as a service. Gartner estimates
80% of enterprises will have deployed AI agents by 2026 — each deployment requires context to
be useful. Hyperspell targets the context/memory infrastructure layer, which sits above vector
databases and below the agent orchestration layer.

**Why Now**

The shift from AI chat tools to AI agents is the defining trend of 2025-2026. Agents need
persistent memory and company-specific context to complete multi-step tasks. The problem
Hyperspell solves is the #1 reason enterprise agent pilots fail to move to production.

---

## 4. Product and Technology

**Core Architecture**

1. **Connectors (50+):** OAuth-based integrations with Slack, Gmail, HubSpot, Notion, Linear.
   Permissions are inherited automatically.
2. **Context Graph:** Synthesizes raw data into a live, permissioned knowledge graph modeling
   people, projects, decisions, and relationships — not just document text.
3. **Continuous Learning:** The graph updates in real time. Relevance improves with each query.
4. **Universal API / SDK:** Agents query the context graph via a filesystem-like interface.
   Compatible with Claude Code, Codex, Cursor, and custom agents.
5. **Permission-Aware Retrieval:** Every retrieval respects the source system's permission
   model. A user only retrieves information they were authorized to see in the original system.

**Content Moat**

Hyperspell has invested in 20+ long-form technical posts on agent memory architecture, context
engineering, connector maintenance, schema design, and retrieval benchmarks. This is a deliberate
developer acquisition strategy — content compounds as SEO, thought leadership, and ICP education.

**Technical Depth**

Published blog content demonstrates real engineering depth: temporal knowledge graphs (citing
arXiv research), hybrid retrieval benchmarks, OAuth complexity analysis, and build-vs-buy
economics grounded in actual engineering cost data.

---

## 5. Business Model

B2B SaaS infrastructure product. Expected monetization: subscription tiers based on data sources
connected, team size, or query volume; enterprise contracts with custom pricing and dedicated
infrastructure; usage-based components for query volume and agent API calls. Target buyer is
the AI platform team or CTO at enterprises deploying internal AI agents — a technical buyer
with budget authority, shorter sales cycles than traditional enterprise software, and high
willingness to pay for infrastructure that makes agents work.

---

## 6. Traction and Metrics

*Note: Specific revenue and customer metrics are not disclosed.*

**Signals of Traction**

- 8-person team in F25 batch suggests meaningful early progress
- SOC 2 Type II certification and GDPR compliance implies enterprise paying relationships
- Tom Blomfield (Monzo, ~$45B valuation) as YC partner is a strong batch quality signal
- 3 active job postings — actively scaling
- 20+ detailed technical blog posts demonstrating deep investment in developer community and SEO
- 50+ pre-built connectors described as live

**Key Unknowns:** ARR, customer count, ACV, connector reliability, enterprise pipeline.

---

## 7. Team Assessment

| Name | Role | Background |
|---|---|---|
| Conor Brennan-Burke | Founder | Context and memory for AI agents |
| Manu Ebert | Founder | 4x founder, 2 exits, 15 years in AI and ML |

Manu Ebert is the standout credential. Four startups with two exits and 15 years in AI/ML is
an unusual combination of founder experience and domain expertise. This is not a first-time
founder figuring out the space. YC partner Tom Blomfield brings operational expertise scaling
a technical product (Monzo) to enterprise and consumer scale. The team of 8 is appropriate
for F25, with 3 open roles signaling active growth.

---

## 8. Competitive Landscape

| Competitor | Positioning | Threat Level |
|---|---|---|
| Mem0 | Agent memory layer, developer-focused | High |
| Zep | Temporal knowledge graph for agents (open source + cloud) | High |
| Glean | Enterprise search with AI | Medium |
| Microsoft Copilot (Graph) | Native M365 context for Microsoft agents | Medium |
| Notion AI | In-product AI with company context | Low-Medium |
| Custom RAG (build) | Internal engineering teams building their own | Medium |

Hyperspell's differentiation from Mem0 and Zep: enterprise-grade permission model, 50+ connectors,
continuous synthesis (context graph vs. vector store). From Glean: agent-native rather than
human-search-centric. The "build vs. buy" competition is real, but the content strategy turns
this risk into an asset by educating buyers toward the buy decision.

---

## 9. Investment Thesis

**Bull Case**

Every enterprise deploying AI agents needs company context — it's the difference between agents
that work and agents that fail. Hyperspell is building the category-defining context layer:
permission-aware, relationship-modeled, continuously updated, and agent-agnostic.

The key insight: enterprise context is not a RAG problem, it's a knowledge graph problem.
Hyperspell's architectural choice to model relationships and not just retrieve text puts them
ahead of vector-only approaches in quality for complex agentic tasks.

Compounding moats: (1) data network effects as context assembly improves with every query;
(2) connector breadth — 50+ integrations is a high barrier; (3) enterprise trust signals
(SOC 2, GDPR, permission model); (4) content/SEO flywheel already in motion.

**Why This Team, Why Now**

Manu Ebert's repeat-founder profile with AI/ML exits is rare. The team is building at the exact
moment enterprises move from AI chatbot pilots to agent deployments — and discover that agents
without context are useless.

---

## 10. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Crowded agent memory market (Mem0, Zep) | High | Permission-aware graph + 50+ connectors |
| Microsoft / Google adding native agent context | High | Depth of multi-source synthesis; vendor-agnostic |
| Connector maintenance burden | Medium-High | Must be core engineering culture investment |
| Enterprise sales cycle length | Medium | SOC 2/GDPR acceleration; technical buyer affinity |
| Build-vs-buy competition | Medium | Content strategy converting engineers toward buy |
| Infinite context window objection | Medium | Graph relationships don't become irrelevant with scale |

---

## 11. Key Questions for Founders

1. **Customer evidence:** How many paying enterprise customers? ARR, ACV, and MoM growth?
2. **Context graph quality:** How do you measure retrieval accuracy and context freshness?
   Internal benchmarks vs. vector-only approaches?
3. **Connector maintenance:** Maintaining 50+ live connectors is expensive. What is connector
   uptime SLA, and how do you staff maintenance as APIs change?
4. **Permission model at scale:** What is your tenant isolation architecture? Where do you
   expect to hit limits at 10,000+ users?
5. **Competitive differentiation from Zep:** Zep uses Graphiti (temporal knowledge graph) and
   is open-source with a cloud offering. What are specific advantages for an enterprise buyer?
6. **Go-to-market motion:** Primary acquisition channel today — inbound SEO, outbound, or PLG?
   What is your ICP at this stage?
7. **Tom Blomfield involvement:** How actively is Tom involved? What specific advice has been
   most valuable for enterprise go-to-market?
8. **Agent framework partnerships:** Formal partnerships or integrations with LangChain,
   LlamaIndex, Claude Code, or Cursor?
9. **Data residency:** EU/regulated industry customers require data within specific regions.
   What is your infrastructure story for data residency?
10. **Long-term moat:** As LLM context windows continue to expand (2M+ tokens), does that
    reduce the need for external memory systems? How do you address the "infinite context
    window" objection?
