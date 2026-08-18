# Hatchet — Investment Memo

**Batch:** W24 | **Founded:** 2023 | **Location:** New York City | **Team:** 7 | **Stage:** Seed

---

## 1. Industry Reality and Underlying Pain

Modern software applications — particularly those being rebuilt around AI agents and LLM-driven workflows — require reliable background execution. A web request finishes in milliseconds, but an AI pipeline may fan out into dozens of parallel sub-tasks, call external APIs, wait on human review, retry failed steps, and run for minutes or hours. Every production engineering team eventually discovers this gap: the frameworks and queues that handle simple async jobs break down under the demands of complex, stateful, observable workflows.

The pain is acute for three reasons. First, AI adoption has dramatically expanded the surface area of background work. Teams that previously had a handful of cron jobs and email queues now orchestrate multi-step agent loops, embeddings pipelines, document processors, and inference chains — all of which need durability, retry logic, timeout handling, rate limiting, and observability. Second, existing tools were not built for this. Redis-backed queues like Sidekiq, BullMQ, and Celery handle discrete jobs but offer no primitives for DAGs, fan-out/fan-in, or long-running durable execution. Legacy workflow engines like Airflow and Prefect were designed for data engineers, not application developers, and impose heavyweight infrastructure. Third, operational visibility is nearly absent: when a background task silently fails or stalls, developers have no structured way to find out why or replay the event.

The result is that engineering teams either stitch together brittle, bespoke orchestration from queues and state machines — spending months reinventing reliability primitives — or they accept unreliable, opaque background execution as a fact of life.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged in 2023-2024 to make this the right moment.

**AI agents drove order-of-magnitude growth in orchestration complexity.** The shift from single LLM calls to multi-step agent loops fundamentally changed the requirements for background execution. An agent that autonomously browses the web, writes code, and calls external APIs cannot tolerate the fire-and-forget semantics of a simple job queue. It needs durable state, step-level retries, timeouts at every layer, and an audit trail. Application developers found themselves without a suitable abstraction.

**Developer-led infrastructure adoption matured.** The success of companies like Vercel, PlanetScale, and Neon demonstrated that infrastructure products win by meeting developers where they work: open-source SDKs, a generous free tier, local development experience, and a managed cloud option. The go-to-market playbook is now proven.

**Open-source as a distribution moat.** The GitHub-first developer increasingly evaluates tools by examining source code. An orchestration engine that is open-source and self-hostable can be vetted for security and compliance — a prerequisite for regulated industries and enterprise IT — while the managed cloud offering monetizes the operations overhead that most teams would rather not own.

---

## 3. What Customers Did Before

Before Hatchet, teams addressed background orchestration through one or more of the following inadequate paths:

- **Simple job queues (BullMQ, Celery, Sidekiq, Resque):** Handled discrete tasks but provided no native support for multi-step workflows, fan-out, conditional branching, or durable state across restarts. Visibility was minimal; debugging required log diving.
- **Home-built state machines:** Teams stored workflow state in their primary database, polling for status and advancing state via cron. This created serious scaling and observability problems and was expensive to maintain.
- **Apache Airflow / Prefect / Temporal:** Airflow was designed for data pipelines, not application workflows, and carries heavy DevOps overhead. Temporal is powerful but imposes significant operational complexity and a steep learning curve. Neither has a compelling managed offering at seed-stage price points.
- **Vendor-specific platforms (AWS Step Functions, GCP Workflows):** Cloud-native orchestration locked teams into a single cloud and required unfamiliar configuration languages rather than code-first SDKs in the developer primary language.
- **Nothing:** For many teams building AI features quickly, the first iteration simply had no durable orchestration — tasks were called inline, failed silently, and required manual intervention. Technical debt accumulated rapidly.

---

## 4. Product Mechanics

Hatchet is a two-component system: an orchestration engine and client workers.

**Workers** run inside the customer own infrastructure — containers, Kubernetes pods, serverless functions. Workers register with the Hatchet engine using SDKs available in TypeScript, Python, and Go. Each worker declares steps, their dependencies, retry policies, timeouts, concurrency limits, and rate limits. Application logic stays in the developer codebase and language; Hatchet provides the reliability envelope around it.

**The orchestration engine** is responsible for scheduling, durability, and observability. It maintains the state of every workflow run as a persistent DAG. If a worker process crashes mid-execution, the engine detects the failure via heartbeat and re-dispatches the remaining steps. It enforces concurrency limits, rate limits to external APIs, and global timeouts. The engine is available as Hatchet Cloud (managed SaaS with a free tier and usage-based paid plans) or self-hosted (open-source on GitHub at hatchet-dev, deployable on any infrastructure — critical for enterprises with data residency or compliance constraints).

Key primitives include: durable workflow runs (persist across restarts), fan-out/fan-in (spawn child workflows and aggregate results), scheduled and cron-triggered execution, event-driven triggers, step-level retries with backoff, and an observability dashboard for real-time and historical task inspection.

As of the time of this memo, Hatchet reports 374 million tasks run daily on Hatchet Cloud, with sub-4ms average start latency and over 5,000 active projects.

---

## 5. Key Wedge and Differentiation

Hatchet primary wedge is developer experience combined with open-source credibility.

Most competing orchestration tools force a choice: simple queues (easy to adopt, breaks at scale) or enterprise workflow engines (powerful, painful to operate). Hatchet sits in the gap: it provides enterprise-grade durability and observability with an SDK-first, code-first interface that a developer can be productive with in a single afternoon.

The open-source self-hosted path eliminates the trust barrier for security-conscious engineering teams. They can audit the code, test it locally, and deploy it in their own environment before ever touching the managed cloud. Once a team is operationally dependent on Hatchet managed cloud, switching costs are significant — the workflow definitions, retry policies, and monitoring tooling are all built around Hatchet API surface.

The AI agent use case is a particularly strong wedge. Agent frameworks (LangChain, LangGraph, CrewAI, AutoGen) provide the agent logic but nothing about reliable background execution. Hatchet integrates at the infrastructure layer, meaning it is framework-agnostic. As agent workloads become production-critical, the reliability and observability requirements grow, pulling teams toward a dedicated orchestration layer.

Competitor Temporal requires developers to adopt a new programming model (workflow and activity functions with specific constraints); Hatchet allows developers to write normal async functions and add orchestration as a thin wrapper. This dramatically lowers onboarding friction.

---

## 6. Customer Profile

**Primary buyer:** Software engineers and engineering leads at technology-forward companies building AI-powered applications, data pipelines, or high-throughput SaaS products.

**Ideal initial profile:**
- 5-50 engineer organizations building with Python, TypeScript, or Go
- Already running background workers but experiencing reliability or observability problems
- Actively building AI agents or LLM-powered product features
- Frustrated with the operational burden of self-managing Temporal, Airflow, or Prefect

**Signals of fit:** High task volume (thousands to millions of tasks per day), multi-step workflows with dependencies, external API calls requiring rate limiting, and engineering teams who have had a production incident caused by a silent background task failure.

**Early logos:** Oneleet (security/compliance software) and Motion (productivity software) are visible on the website, suggesting strong developer-tool and SaaS verticals as early adopters.

---

## 7. Business Model and Pricing

Hatchet uses a cloud-hosted SaaS model with a self-hosted open-source option.

**Cloud tiers:**
- Free: First 100,000 runs at no cost. No credit card required. Designed to drive bottom-up product-led growth.
- $500/month: Entry paid tier.
- $1,000/month: Growth tier.
- Enterprise: Not publicly priced; likely custom contracts with SLAs, dedicated support, and private cloud deployment options.

The pricing model is consistent with consumption-based developer tools: the free tier removes friction for evaluation, paid tiers scale with task volume, and enterprise contracts capture large-account revenue. Revenue expansion is driven by increasing task volume within accounts, addition of new services by existing enterprise customers, and upsell from self-hosted to managed cloud — the operational burden of maintaining a self-hosted instance is the natural conversion trigger.

---

## 8. Competitive Landscape

**Temporal** offers the most technically credible durable execution but imposes significant operational complexity, a steep learning curve, and requires expensive infrastructure. **Airflow and Prefect** were designed for data engineers and do not map well to application developer workflows or AI agent use cases. **Simple job queues** (BullMQ, Celery, Sidekiq) handle discrete tasks but lack DAG support, durable state, and meaningful observability. **AWS Step Functions and GCP Workflows** create cloud lock-in and use configuration languages rather than code-first SDKs. **Inngest** is the closest modern competitor — serverless background jobs with a developer-friendly API — but has narrower scope, a weaker open-source play, and is primarily TypeScript-focused. **Windmill** targets less technical users with a visual builder approach and has a lower performance ceiling.

Hatchet clearest differentiation across this field: code-first SDK (not config or DSL), true open-source self-hosting, multi-language support (TypeScript/Python/Go), AI-native use case positioning, and a generous free tier enabling product-led growth.

The most credible long-term threat is Temporal, which has the deepest enterprise relationships and the most mature durability model. However, Temporal complexity creates a recurring opportunity for Hatchet to win teams who want 80% of the capability with 20% of the operational overhead.

---

## 9. Expansion Path

**Near-term (0-18 months):**
- Deepen AI agent integrations: native connectors for LangChain, LangGraph, CrewAI, and other major agent frameworks to make Hatchet the default reliable execution layer for agent applications.
- Expand language SDK coverage (Rust, Java) to open enterprise verticals with different language preferences.
- Add enterprise features: SSO, audit logs, RBAC, private cloud deployment, SLA-backed support contracts.

**Medium-term (18-48 months):**
- Become the observability layer for AI agent workloads, not just the execution layer. If Hatchet owns the real-time trace of every agent step, it becomes a natural location to add alerting, anomaly detection, and cost analytics.
- Horizontal expansion into workflow automation beyond developer-defined code — visual workflow builders for less technical operators within engineering organizations.
- International enterprise expansion, particularly into European companies with data residency requirements where the self-hosted option provides a natural compliance path.

**Long-term:**
- Platform play: Hatchet as the backbone for a broader developer operations cloud encompassing scheduling, background compute, event streaming, and observability in a unified control plane.
- Marketplace of pre-built workflow templates for common AI use cases (document processing, web scraping, data enrichment), further driving PLG growth.

The primary land-and-expand motion is bottom-up: a single developer adopts Hatchet for one service, the company observes reliability improvements, and Hatchet expands to additional services and teams until it becomes infrastructure-layer standard.

---

## 10. What Is Missing from Public Data

- **Revenue and ARR:** No public revenue figures. The 374M daily tasks metric is a usage signal but does not translate directly to revenue without knowing the mix of free vs. paid vs. enterprise accounts.
- **Churn and retention:** Usage growth metrics say nothing about whether early paying customers are expanding or churning.
- **Enterprise contract size:** Whether any enterprise contracts exist above the published $1,000/month tier, their size, and their expansion trajectory are not disclosed.
- **Self-hosted vs. cloud revenue split:** What percentage of the 5,000+ projects are paying cloud customers vs. self-hosted only?
- **AI agent workload composition:** What fraction of daily tasks are AI/LLM-related vs. traditional background processing? The AI-native positioning may be aspirational while traditional workloads drive current revenue.
- **Competitive win/loss data:** Against whom is Hatchet winning and losing, and at what deal sizes and in which verticals?
- **Founder-market fit depth:** Both founders have prior YC companies (Porter S20, ClearMix S20) but neither was an orchestration product. What specific insight drove the Hatchet thesis?

---

## 11. Founder Interview Questions

1. You report 374 million tasks per day across 5,000+ projects — what is the breakdown between free-tier, paid cloud, and self-hosted accounts, and what does the revenue run rate look like today?

2. Your prior companies (Porter S20 and ClearMix S20) were in cloud infrastructure and audio respectively — what specific pain from those experiences made you confident that orchestration was the right independent company to build, and did you have committed design partners before writing the first line of Hatchet?

3. Temporal is the most technically credible incumbent. When you lose a deal to Temporal, what is the buyer stated reason, and how does your sales motion differ for organizations already evaluating or running Temporal?

4. The open-source repository is central to your distribution strategy. What percentage of new paid customers first discovered Hatchet through GitHub versus other channels, and what is the median time from first star or clone to first paid dollar?

5. You describe Hatchet as AI-native, but background job queues have been a mature category for years. What portion of your active workloads are actually AI or LLM-driven today, and how does the economics of an AI agent run (duration, retry frequency, cost per run) differ from a traditional background task?

6. The managed cloud pricing tops out at a visible $1,000/month tier. Are there enterprise contracts above that level today, and if so, what does the structure look like — run-volume-based, seat-based, or custom?

7. Self-hosting is a trust and compliance tool but means some customers never pay you. What is your strategy to convert self-hosted users to cloud, and do you have data on what triggers that conversion?

8. Your SDKs cover TypeScript, Python, and Go. Enterprise buyers in financial services and healthcare often run Java or .NET. Has SDK coverage been a reason you have lost deals, and what is the roadmap for expanding language support?

9. Both founders came from prior YC-backed startups. What mistakes from Porter and ClearMix are you deliberately not repeating at Hatchet, and what lessons did you carry forward into how you are building this company?

10. As AI agent frameworks mature and potentially build their own durable execution primitives, what is Hatchet moat that prevents being commoditized by the agent layer itself?
