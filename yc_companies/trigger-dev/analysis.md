# Trigger.dev -- VC Investment Memo

**Batch:** W23 | **Stage:** Active | **Team:** 9 | **Location:** London, UK
**Tagline:** Build and deploy fully-managed AI agents and workflows
**Website:** https://trigger.dev
**GitHub:** https://github.com/triggerdotdev/trigger.dev

---

## 1. Industry Reality and Underlying Pain

Modern software applications require an ever-growing class of operations that cannot execute synchronously within a standard HTTP request: AI agent workflows that call multiple LLM APIs and take minutes to complete, data processing pipelines that transform and load millions of records, third-party integrations that must handle unreliable external APIs with retries and dead letter queues, scheduled jobs that fan out into thousands of parallel operations.

Cloud infrastructure (AWS Lambda, Vercel, Cloudflare Workers) has default execution time limits measured in seconds to minutes, and standard web frameworks provide no native primitives for long-running jobs with persistence, retry semantics, or distributed tracing. Developers who need reliable background job infrastructure have historically had two bad choices: bolt together a DIY stack of queues (SQS, Redis/BullMQ), workers, and monitoring tools--which is 2-4 weeks of plumbing work per team that adds no business value--or use Zapier or Make for no-code automation, which is too rigid and opaque for complex, code-driven workflows.

The AI agent era has intensified this pain sharply. An agent that orchestrates multiple AI calls, file operations, API integrations, and conditional logic across a multi-minute workflow needs precisely the infrastructure primitives that do not exist in standard developer tooling: durable execution, distributed state, automatic retry with backoff, and full observability over multi-step processes.

---

## 2. Why This Problem Deserves a Company Now

The explosion of AI agent development has created a massive new cohort of developers who need long-running, retryable, observable workflows--not for data pipelines but for AI workflows that combine LLM calls, tool use, and state management over extended execution periods. The infrastructure primitives required are identical for AI agents and traditional background jobs, meaning Trigger.dev directly addresses this new demand without requiring a product pivot.

The company positioned itself as a developer-first Zapier alternative in 2023, then correctly pivoted the framing to AI agents and workflows as the market demand signal emerged. This timing alignment--W23 batch, initial launch in early 2023, pivot framing to AI agents--positions the company as an early incumbent in developer infrastructure for agentic applications.

The open-source model creates a distribution advantage that does not depend on a sales team: a developer who discovers Trigger.dev through GitHub or Hacker News can self-host, get immediate value, and then convert to the managed cloud product as usage scales. This mirrors the distribution playbook of successful developer infrastructure companies like Vercel, PlanetScale, and Railway.

---

## 3. What Customers Did Before

Developers built custom background job infrastructure using one of three approaches. Redis plus BullMQ for Node.js apps works but requires running and maintaining Redis, building retry logic from scratch, and adding separate monitoring tooling with no workflow orchestration layer. AWS SQS plus Lambda scales but is complex to configure, expensive at low volumes, and lacks built-in workflow coordination. Temporal.io for complex workflows is powerful but requires significant learning curve and infrastructure investment, aimed at large-scale enterprise use cases with dedicated platform teams.

For AI specifically, developers were hacking together solutions using LangChain or custom orchestration loops, running them synchronously on Vercel until hitting timeout limits, or building custom durable execution layers from scratch. These approaches are brittle, unobservable, and fail in production in ways that are difficult to debug without purpose-built tooling.

---

## 4. Product Mechanics

Trigger.dev is a TypeScript SDK plus a managed cloud platform. Developers define tasks as TypeScript functions decorated with Trigger.dev primitives, which handle durable execution (tasks survive server restarts and timeouts), automatic retry with configurable backoff, fan-out parallelism, typed payloads and output, and a visual run explorer for debugging.

The cloud platform handles the queue infrastructure, worker scaling (elastic, supporting multi-minute or multi-hour task durations), and full observability (traces, logs, replay of failed runs). The SDK integrates directly with TypeScript codebases--a developer can add a background job without leaving their existing stack or learning a new paradigm.

The open-source nature means the entire orchestration engine is auditable, self-hostable, and contributor-extensible. A prior product (JSON Hero, an open-source JSON viewer used by over 35,000 developers per month) demonstrates the founding team ability to build developer tools that generate organic adoption and community--an important capability signal for a product whose distribution depends on developer community resonance.

---

## 5. Key Wedge and Differentiation

Four differentiation vectors distinguish Trigger.dev in the background job and workflow orchestration space.

TypeScript-first: unlike Temporal (language-agnostic but operationally complex) or Celery (Python), Trigger.dev is built for the TypeScript and Node.js developer who dominates web and AI application development. Tasks are defined in the same language and toolchain the developer already uses, eliminating the context switch to a separate orchestration language or paradigm.

Developer experience: tasks are defined in code, run locally against a real Trigger.dev cloud instance, and debugged with full trace visibility. The product feels like a natural extension of a TypeScript codebase rather than a separate infrastructure concern requiring a dedicated DevOps investment.

Open source: GitHub presence and OSS community create bottom-up adoption independent of a sales team, and developer trust is higher for infrastructure that can be inspected and self-hosted.

AI agent orientation: the product is explicitly positioned for AI agent workflows, catching the wave of developers building with LLMs who discover synchronous execution limitations immediately upon trying to build multi-step agent workflows.

---

## 6. Customer Profile

Primary customers are TypeScript developers at Series A-C SaaS companies building AI-powered applications that require background processing. The ICP is a 5-50 engineer team with a strong TypeScript stack, likely already deployed on Vercel, Railway, or AWS, that is hitting execution time limits on AI workflows or other long-running operations.

Secondary customers are individual developers and small teams building AI applications who need reliable execution infrastructure without running their own queue infrastructure. The open-source community serves as a massive top-of-funnel for both segments. The product is used by teams building everything from AI research pipelines and document processing workflows to scheduled data sync jobs and event-driven automation.

---

## 7. Business Model and Pricing

Trigger.dev operates on a usage-based pricing model standard for infrastructure-as-a-service, likely charging based on task execution time, number of runs, or concurrency. The open-source self-hosted tier is free; the managed cloud product captures users who prefer not to operate their own infrastructure.

The $3M seed raised in August 2023 implies the company is in the growth phase but pre-profitability. A 9-person team suggests deliberate capital efficiency. Infrastructure products with strong developer adoption typically monetize via a cloud-hosted managed version with usage tiers that scale with customer usage, creating revenue that grows alongside the customer product rather than requiring annual renegotiation.

---

## 8. Competitive Landscape

Direct competitors: Temporal.io (raised $100M+, enterprise-focused, strong for complex workflows but high operational complexity), Inngest (similar TypeScript-first background jobs, the most direct competitor in the same market segment), Railway (infrastructure platform), Windmill.dev (OSS workflow engine). No-code automation: Zapier, Make, n8n (OSS Zapier alternative). AI agent orchestration frameworks: LangChain, LlamaIndex, Autogen (frameworks, not infrastructure).

The most dangerous direct competitor is Inngest, which operates in essentially the same space (TypeScript, durable background jobs, AI workflows) with a similar developer experience philosophy. The differentiation between Trigger.dev and Inngest is not obvious from public information and would be a critical diligence question.

Temporal remains the go-to for high-complexity enterprise workflows but its TypeScript SDK experience is inferior and its operational complexity is a meaningful barrier for smaller teams. This leaves a clear opportunity for a developer-experience-first alternative in the TypeScript ecosystem.

---

## 9. Expansion Path

Near-term: deeper AI agent support (built-in LLM call management, prompt versioning, agent state persistence), Python support (given Python dominance in AI and ML development), and enterprise features (SSO, role-based access, advanced observability and audit logging).

Medium-term: becoming the de facto orchestration layer for AI agent applications, analogous to what Stripe is for payments--every TypeScript AI app that needs durable execution should use Trigger.dev as a default rather than a considered choice. This requires winning enough mindshare in the developer community that Trigger.dev appears in starter templates, boilerplates, and tutorials.

Long-term: a marketplace of pre-built workflow templates for common AI agent patterns (research agents, code review agents, customer support workflows, document processing pipelines), creating a network effect that compounds adoption and creates switching costs through accumulated workflow logic and community contributions.

---

## 10. What Is Missing from Public Data

Revenue is not disclosed. The $3M seed in August 2023 may have been the last disclosed funding round, and it is unclear whether additional capital has been raised. The competitive differentiation against Inngest--the most similar product--is unclear and would require hands-on product comparison and customer reference calls.

GitHub stars are a proxy for developer adoption but do not translate directly to paid customers. The 9-person team size suggests the company has grown modestly since inception but is not in hypergrowth. The pivot from "Zapier alternative" to "AI agents platform" may indicate early product-market fit challenges in the automation space, though the AI agent framing is clearly the right direction given current market demand.

With 4 founders on a 9-person team, the founder-to-employee ratio raises questions about team structure, equity distribution, and decision-making efficiency at scale.

---

## 11. Founder Interview Questions

1. What is your current ARR and monthly growth rate, and what is the split between self-hosted (free) users and paying cloud customers?

2. Inngest appears to be the most direct competitor in the TypeScript background jobs space--how do customers who have evaluated both products describe the difference, and in which scenarios does Trigger.dev win or lose the evaluation?

3. The product has evolved from "Zapier alternative" to "AI agents and workflows"--was there a meaningful paying customer base in the workflow automation use case, or has the AI agent framing driven most of your commercial traction?

4. How does the managed cloud pricing work, and what is the average ACV per paying customer? What do the unit economics look like at your current customer mix?

5. Python dominates AI and ML development--are you seeing demand from Python developers, and is there a roadmap to support Python tasks in addition to TypeScript?

6. Open-source developer tools face a common challenge in converting free users to paid customers--what is your free-to-paid conversion rate and what are the primary triggers that push a team from self-hosting to the managed cloud product?

7. What is the largest single workflow (in terms of task count, execution duration, or complexity) that Trigger.dev has successfully run in a production environment, and what were the technical challenges at that scale?

8. Temporal has raised $100M+ and has deep enterprise penetration--are you seeing Temporal in competitive evaluations, and is there a cohort of teams migrating from Temporal to Trigger.dev?

9. With 4 founders on a 9-person team, how is equity and decision-making authority structured, and has the founding team remained stable since the W23 batch?

10. What would the product need to look like in 18 months to justify a Series A at a $20-30M valuation, and what are the 2-3 specific metrics you are managing toward?
