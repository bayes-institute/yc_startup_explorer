# Mastra — VC Investment Memo

**Batch:** W25 (Winter 2025) | **Stage:** Early Growth | **Location:** San Francisco, CA
**Team Size:** 30 | **Raised:** $22M Series A (April 2026) | **Status:** Active, open-source

---

## 1. Industry Reality and Underlying Pain

Every product team building AI agents in 2025–2026 faces the same cluster of problems: how do you give an agent durable memory across sessions? How do you compose multi-step workflows reliably with retries and error handling? How do you integrate external tools without brittle glue code? How do you evaluate agent output quality before it reaches production? And how do you observe what the agent is actually doing in production without building a custom logging layer? These are not research problems — they are engineering infrastructure problems that every team reinvents from scratch. Python dominates AI research tooling (LangChain, LlamaIndex, CrewAI), leaving the large and fast-growing TypeScript/JavaScript product development community — the majority of web and full-stack developers — without a first-class, production-grade framework. Teams building AI products in Next.js, Node, or React are forced to either use Python tooling awkwardly through API calls, build their own agent infrastructure, or use SDKs that solve only piece of the problem.

## 2. Why This Problem Deserves a Company Now

The AI agent wave is real and accelerating. Every software product is being rebuilt with agent capabilities — customer support, code generation, data analysis, document processing. The question is no longer whether to build AI agents but how to build them reliably at production scale. The TypeScript ecosystem is where the majority of product developers live: Next.js has tens of millions of downloads per week; Node.js powers a plurality of production backends. A first-class TypeScript AI framework from a team with a proven track record of building developer infrastructure at scale — the Gatsby.js founders — is a category-defining opportunity. The timing is right because the underlying AI primitives (LLM APIs, embedding models, vector stores) have matured enough to build reliable production systems around. Building this framework a year earlier would have been premature; waiting another year cedes significant adoption to alternatives.


## 3. What Customers Did Before

Teams building AI agents in TypeScript had fragmented, painful options. They could use LangChain.js — a JavaScript port of Python's LangChain — which developers frequently describe as opaque, hard to debug, and abstracting away too much. They could use raw LLM API SDKs (Anthropic, OpenAI) and build their own memory, workflow, and observability layers from scratch — which works but requires every team to solve the same infrastructure problems. They could use Python-based frameworks through API microservices — functional but introducing cross-language complexity and runtime overhead that slows iteration. Or they could use no-code agent builders, sacrificing the flexibility needed for production-grade customization. None of these paths provided a TypeScript-native, production-ready, opinionated but modular framework with built-in memory, workflow orchestration, eval, and observability. Every team was reinventing infrastructure rather than building product.

## 4. Product Mechanics

Mastra is an open-source TypeScript framework (Apache 2.0 license) with five core primitives: Agents (typed agent definitions with instructions, models, tools, and runtime behavior), Workflows (typed multi-step pipelines with retries, branches, and human-in-the-loop support), Memory (durable agent context with observational memory, semantic recall, and thread-aware storage), a Server (register agents and workflows for local development and cloud deployment), and a Gateway (LLM API routing, token management, and bring-your-own-key support). The framework integrates with React, Next.js, and Node.js natively. MCP (Model Context Protocol) support is built in for tool integration. The Mastra Platform adds a managed cloud layer on top of the open-source framework: observability (metrics, logs, traces for every agent run), Studio (team collaboration and deployment management), and managed databases (LibSQL and Postgres). Observable traction: 240K+ copies of the agent principles book distributed, 100K+ copies of the patterns book, and a Series A of $22M raised in April 2026. Enterprise customers include Replit, Sanity, SoftBank, Factorial, and Counsel Health.


## 5. Key Wedge and Differentiation

**Team pedigree with proven distribution playbook.** The Gatsby.js team scaled an open-source developer framework to $5M ARR and sold it to Netlify. They know how to build developer community, drive GitHub stars, convert open-source users to paid products, and manage the open-source-to-enterprise transition. Most AI framework startups are research-to-product transitions; Mastra is a developer-infrastructure-to-product transition with a team that has done it before.

**TypeScript-native in a Python-dominated space.** LangChain, LlamaIndex, and CrewAI are Python-first. The TypeScript/JavaScript developer ecosystem — Next.js, Node.js, React — is larger by raw developer count. Being the best-in-class TypeScript option in a market where Python alternatives are the only mature options is a structural advantage.

**Full-stack AI primitives under one roof.** Mastra provides agents, workflows, memory, observability, and a managed cloud platform as one integrated system. This reduces integration tax compared to stitching together multiple point solutions (an agent framework + a separate eval tool + a separate observability platform + a separate deployment service). The integrated platform is also stickier: switching cost increases with each primitive a team adopts.

## 6. Customer Profile

Mastra targets product engineers at companies building AI-powered products in TypeScript. The adoption pattern is bottoms-up: individual engineers discover Mastra through the open-source framework, build internal projects, and drive platform adoption. Named enterprise customers include Replit (AI-powered coding), Sanity (CMS-integrated content agents), SoftBank (white-collar productivity automation in Japan), Factorial (HR software with multi-product agent), Counsel Health (clinical capacity multiplication), Orange Collective, Index, Cedar, and Kestral. This is a cross-vertical customer base united by a common technology choice (TypeScript) and a common problem (building production AI agents). The buying decision at enterprise scale is made by engineering leadership (VP Engineering, CTO) but initiated by individual engineers.


## 7. Business Model and Pricing

Mastra operates a dual model: open-source framework (Apache 2.0, free) + Mastra Platform (managed cloud, paid). The platform pricing has three tiers:

- **Starter:** Free base tier. Includes 100K observability events, 10GB data egress, 24 CPU hours, 100K memory tokens, 250MB retrieval storage, 1GB database, 15-day thread retention.
- **Teams:** Mid-tier with higher limits. 1M observability events, 100GB egress, 250 CPU hours, 1M memory tokens, 1GB retrieval storage, 100GB platform storage, 6-month thread retention.
- **Enterprise:** Custom pricing. On-prem deployment option, SSO/RBAC, dedicated Slack support, SLA support, hands-on training, architecture reviews.

Additional usage-based pricing: observability at $10/100K events (Starter) or $8/100K (Teams); CPU time at $0.35/hr (Starter) or $0.25/hr (Teams); LLM gateway at market rate plus 5.5%; persistent servers at $100/project; database storage at $1/GB-month. The LLM gateway margin (5.5% markup on model costs) is a high-volume revenue stream as agent usage scales. The open-source framework creates a large developer funnel; the managed platform captures revenue from teams that want reduced infrastructure overhead.

## 8. Competitive Landscape

- **LangChain/LangSmith:** The dominant Python framework with a JavaScript port (LangChain.js). Strong in Python; JS version has developer complaints about opacity and abstraction overhead. LangSmith is the observability layer. Most direct competitor overall.
- **LlamaIndex:** Strong for RAG-focused applications; less comprehensive for agent workflow orchestration. Python-first.
- **CrewAI:** Multi-agent orchestration focused; Python-first.
- **Vercel AI SDK:** Provides AI hooks for Next.js and React; focused on streaming UI patterns rather than full agent infrastructure. Complementary but increasingly overlapping.
- **Inngest:** Workflow orchestration for TypeScript. Not AI-specific but overlaps on the workflow primitive.
- **Temporal:** Distributed workflow platform; used by some teams as the workflow layer under AI agents. Higher infrastructure complexity.

Mastra's positioning is: "the TypeScript framework that gives you everything LangChain gives Python developers, plus production observability and a managed cloud." The competitive risk is that Vercel (via AI SDK) or an OpenAI/Anthropic SDK expansion subsumes the lower layers of the stack.


## 9. Expansion Path

The expansion logic follows the classic open-source-to-enterprise playbook, with the AI platform layer as the monetization vehicle:

1. Continue growing the open-source framework community — GitHub stars, npm downloads, developer mindshare — as the top of funnel for platform adoption.
2. Deepen enterprise relationships with current customers (Replit, SoftBank, Factorial, Counsel Health) to expand ACV through additional seats, higher observability tiers, and on-prem enterprise deployments.
3. Build the Mastra Cloud platform into the default deployment target for TypeScript AI agents, capturing infrastructure revenue (CPU time, data egress, database) alongside observability.
4. Expand into model evaluation and quality assurance tooling — the "evals" primitive is a durable product category as enterprise AI teams struggle with output quality measurement.
5. Add enterprise security, compliance, and governance features (RBAC, audit logs, data residency) to unlock regulated industry verticals (financial services, healthcare).
6. Potential platform move: become the default developer platform for AI agents the way Vercel became the default deployment platform for Next.js.

## 10. What Is Missing from Public Data

- ARR and revenue trajectory: no revenue figures are public beyond the $22M Series A announcement.
- Conversion rate from open-source to paid platform: how many GitHub users convert to paying platform customers?
- Churn and expansion revenue: once a company adopts Mastra Platform, what is the NRR?
- Competitive win/loss data: in head-to-head evaluations vs. LangChain or raw SDK usage, what is the win rate and key decision factor?
- Open-source traction metrics: GitHub stars, npm downloads, contributor count — the inputs to the developer funnel.
- Enterprise contract structure: are current named customers on monthly platform billing or annual enterprise contracts?
- Team composition and hiring plan: with $22M raised, what does the team grow to and where?


## 11. Founder Interview Questions

1. You raised a $22M Series A in April 2026. What is the current ARR, what was the growth rate over the past 12 months, and what are the top three metrics the Series A investors used to make the investment decision?

2. The open-source-to-enterprise conversion is the critical business model risk. What percentage of open-source users convert to paying platform customers, and what is the primary driver — observability, managed infrastructure, or enterprise features?

3. LangChain is the incumbent, and its failure modes are well-documented by developers. What specific technical or developer experience decisions in Mastra are designed to avoid those failure modes, and how do you know you are succeeding?

4. Replit is building agents that build Mastra agents — a recursive and powerful endorsement. What does your relationship with Replit look like in terms of contract structure and revenue, and what does it take to replicate that partnership with other developer platforms?

5. The LLM gateway (market rate plus 5.5% markup) is a significant revenue model — it scales with model usage. What percentage of your platform customers route LLM calls through the Mastra gateway, and what prevents them from using their own API keys?

6. Vercel, which acquired Gatsby from your co-founders, is building the Vercel AI SDK into its core platform. How do you think about the relationship and competitive tension with Vercel, and is there a scenario where Vercel acquires or partners with Mastra?

7. The eval and observability category is being built by multiple companies simultaneously (LangSmith, Braintrust, Arize). What makes Mastra's observability layer durable when competitors are also shipping quickly?

8. SoftBank is restoring Japan's white-collar productivity using Mastra. What does that engagement look like in terms of scope, contract value, and whether it required any Japan-specific product development?

9. You mention TypeScript as the wedge against Python-first competitors. Is there evidence that TypeScript product teams choose Mastra over Python frameworks, or do most enterprise AI teams use Python regardless of their frontend stack?

10. What is the three-year company vision — are you building the developer framework that everyone uses to build agents (pick-and-shovel infrastructure), or are you building the managed platform that companies run their agent workloads on (cloud infrastructure), and how do you resolve the tension between those two models?
