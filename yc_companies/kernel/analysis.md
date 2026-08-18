# Kernel — Investment Memo

**Batch:** S25 | **Location:** San Francisco, CA | **Team:** 6 | **Status:** Active | **Founded:** 2025
**Tagline:** Crazy fast, open source infra for AI agents to use the Internet

---

## 1. Industry Reality and Underlying Pain

AI agents — autonomous software systems that use large language models to plan and execute multi-step tasks — are transitioning from research curiosity to production workloads at pace. A defining characteristic of most useful AI agents is that they need to interact with the web: browsing sites, clicking through web UIs, extracting information, filling forms, logging into services, and navigating applications built for human users rather than programmatic access.

The bottleneck is infrastructure. Running a browser is fundamentally unlike running a typical computational workload. Browsers are stateful, resource-intensive, visually complex, and hostile to automation — because the web has evolved equally rapidly in the opposite direction, with sophisticated anti-bot systems designed to detect and block non-human traffic. Every AI agent team that needs web access must either (a) build and maintain their own browser infrastructure, or (b) use existing cloud browser services designed for human-driven web testing and scraping rather than for AI agent workflows at scale.

Both paths are painful. Self-hosted browser infrastructure with Playwright or Puppeteer requires dedicated DevOps capacity, produces slow cold starts (30+ seconds with Docker-based architectures), generates high per-instance resource costs, and offers no built-in CAPTCHA solving or anti-detection. Existing browser-as-a-service tools were architecturally designed before the AI agent use case existed — meaning their performance envelope and API design reflect the scraping and testing use cases, not the high-concurrency, latency-sensitive agent orchestration use case.

The specific pain Kernel addresses: when an AI agent invokes a browser action, the latency between the agent calling for a browser and receiving a live, usable browser session is the dominant friction. At 30+ seconds cold start, complex multi-step agent workflows become unusably slow. At sub-150ms, browser sessions become effectively immediate — changing the economics and user experience of web-interactive agents fundamentally.

---

## 2. Why This Problem Deserves a Company Now

The AI agent market is in the middle of a phase transition. In 2023, "AI agents" primarily meant demos and prototypes. In 2024, production agent deployments began appearing in enterprise software. In 2025, major technology companies (Anthropic Computer Use, OpenAI Operator, Google's agent frameworks) have productized agent capabilities, and every AI developer building an application must now decide how to give their agent web access.

This is a classic infrastructure timing problem: the wave arrives, developers encounter the infrastructure bottleneck, and the window opens for a company to own that infrastructure category before the market segments or incumbents catch up. Kernel is positioned precisely at this inflection — YC S25 cohort, launched into a market where demand for browser infrastructure is outpacing supply.

The technical enabler is unikernel architecture. Unikernels are stripped-down operating system environments specialized to run a single application — in this case, a browser. Unlike container-based approaches (Docker plus Chromium), which carry the overhead of a full Linux userspace and runtime layers, unikernels boot the minimal environment needed. This is why sub-150ms cold starts are achievable: the runtime overhead is eliminated. Building production-quality unikernel infrastructure is non-trivial, and it gives Kernel a performance envelope that container-based competitors cannot easily match by optimization alone.

---

## 3. What Customers Did Before

AI agent developers building web-interactive applications had three options before Kernel:

**Self-hosted Playwright/Puppeteer with Docker:** The default for technically capable teams. Significant setup and maintenance burden. Cold starts of 30+ seconds for container spin-up. No built-in anti-detection, CAPTCHA solving, or observability. Teams spend engineering cycles on infrastructure that is not their core product.

**Browserless.io:** A browser-as-a-service platform focused on the scraping and automated testing use case. Not designed for the high-frequency, low-latency browser invocation pattern that AI agents require. Limited observability and session management.

**Browserbase:** A more recent entrant also targeting the developer infrastructure market for browser automation. Better positioned than Browserless for modern use cases, but still container-based and without Kernel's unikernel performance advantage.

The common failure mode across all these alternatives: they require the developer to think about browser infrastructure when they should be thinking about their agent's task logic.

---

## 4. Product Mechanics

Kernel's product is a browser-as-a-service API for AI agents and web automations. Core features:

**Sub-150ms cold starts on managed headful browsers:** Achieved via unikernel architecture. For context, a typical Docker-based browser cold start is 20-40 seconds. This is not an incremental improvement — it is qualitatively different and enables agent workflows that are simply not viable with container-based alternatives.

**Built-in stealth mode with residential proxies:** Anti-bot detection systems fingerprint non-human browser traffic using dozens of signals — TLS fingerprints, rendering behavior, timing patterns, IP reputation. Kernel provides built-in evasion. Residential proxies route traffic through real consumer IP addresses, dramatically reducing the probability of IP-based blocking.

**Automatic CAPTCHA solving:** Integrates CAPTCHA solving so agents do not get stuck on human verification gates.

**Full observability:** Session recording, live view, and full logs. For AI agent developers debugging why an agent failed a task, the ability to replay the exact browser session is invaluable. This is an often-underestimated differentiator — observability in browser automation is extremely difficult to build well.

**Persistent sessions:** Sessions that maintain cookies and authentication state across multiple agent invocations. Essential for agents that need to log into services and maintain state between tasks.

**Native support for all frameworks:** Compatibility with Playwright, Puppeteer, Selenium, and computer use frameworks (Anthropic Computer Use, OpenAI Operator). This removes lock-in concerns and allows teams to adopt Kernel without rewriting existing browser automation code.

**Open source:** The open-source positioning builds developer trust, reduces sales friction, and creates an ecosystem around the platform.

**Compliance:** SOC 2 compliant and HIPAA-ready. Critical for enterprise buyers in healthcare, financial services, and other regulated industries.

---

## 5. Key Wedge and Differentiation

The primary wedge is speed. Sub-150ms cold starts vs. 30+ seconds is a 200x improvement. At this level of performance difference, browser sessions become effectively instantaneous from the agent's perspective — which changes what kinds of agent architectures are possible. High-frequency agent loops, parallel browser workers, and real-time interactive agents are feasible with Kernel in a way that is not economically or experientially viable with alternatives.

The unikernel architecture is the source of this advantage and represents a meaningful technical moat. Building production-quality unikernel infrastructure for browser workloads is genuinely hard engineering. It is not something a competitor can replicate by tuning Docker configurations — it requires a fundamental architectural commitment and significant systems engineering expertise.

The second wedge is the open-source positioning. Open-source infrastructure tools tend to win developer categories because developers trust tools they can inspect, extend, and contribute to. The GitHub repository creates community gravitational pull that proprietary competitors cannot easily overcome.

The third wedge is founder pedigree. Rafael Garcia co-founded Clever (S12), which exited for $500M, and served as CTO through the entire journey. He has deep infrastructure engineering experience and YC network density. Catherine Jue co-founded Sway Finance (S16). Both founders have demonstrated ability to build and scale companies from zero — they can recruit, raise, and execute, not just build a compelling MVP.

---

## 6. Customer Profile

**Primary buyers:** Engineering leaders and developers at companies building AI agent products. This includes:

- AI agent startups building autonomous workflow automation (scheduling, research, outreach, customer service, e-commerce operations)
- Enterprise software companies adding AI agent capabilities to existing products
- AI application developers using frameworks like LangChain, CrewAI, or Anthropic Claude to build web-interactive agents

**Current disclosed customers:** Cash App (large-scale fintech) and Rye (e-commerce API platform). The diversity of these two customers suggests Kernel works across use cases and company sizes.

**Scale:** 1,000+ customers disclosed. At S25 (early 2025 cohort), this suggests strong product-led growth with meaningful developer adoption.

**Buying trigger:** Developers hit the performance or reliability limitations of self-hosted browser infrastructure or existing services and need a solution that does not require ongoing maintenance. Or they encounter bot detection blocking their agent workflows.

---

## 7. Business Model and Pricing

Pricing is not detailed publicly, but browser infrastructure products typically price on consumption:

**Most likely model:** Per-session or per-minute pricing for browser usage. Developers pay for compute consumed when browsers are running. This aligns cost with value and scales naturally with customer usage.

**Secondary model:** Tiered plans for teams with predictable usage based on monthly session volume or concurrency limits. Enterprise contracts with volume commitments and SLAs.

**Open-source to commercial funnel:** The open-source product drives developer discovery and adoption. Commercial hosted service captures value from teams that want managed infrastructure without the operational burden of self-hosting.

The $22M Series A (Accel plus YC) provides capital to invest in infrastructure scale, sales, and enterprise go-to-market. At 1,000+ customers with disclosed enterprise relationships (Cash App), the company has demonstrated willingness to pay.

---

## 8. Competitive Landscape

**Browserbase:** The most directly positioned competitor. Similar developer infrastructure positioning for browser automation. Container-based architecture limits cold start performance. Has raised significant venture capital. The primary question for Kernel is whether the 200x speed advantage translates into consistently winning competitive evaluations.

**Browserless.io:** Legacy browser service provider. Primarily serves scraping and testing use cases. Less directly competitive for the AI agent use case but still present in developer tooling budgets.

**Steel.dev:** Newer entrant in browser infrastructure for AI agents. Similar positioning to Kernel but less publicly disclosed traction.

**AWS Lambda with Chromium / Playwright on serverless:** Self-managed approach used by technically sophisticated teams. The reference implementation that Kernel beats on performance, reliability, and operational burden.

**ScraperAPI, Apify:** Web scraping infrastructure. Adjacent market. Apify in particular has enterprise adoption and could extend toward agent infrastructure.

**Cloud browser providers from hyperscalers:** Google, AWS, and Azure could theoretically offer browser infrastructure. Historically these providers have been slow to build developer-specific infrastructure products at speed.

The critical competitive question: can Browserbase or another well-funded competitor replicate Kernel's unikernel performance? This determines whether the speed advantage is a durable moat or a temporary lead.

---

## 9. Expansion Path

**Phase 1 (current):** Browser infrastructure for AI agents. API-first, developer-centric, open-source. Dominated by web browser sessions.

**Phase 2:** Computer use infrastructure. As AI agents expand beyond web browsers to desktop applications, OS-level interaction, and file systems (Anthropic Computer Use, OpenAI Operator for desktop apps), Kernel can extend its infrastructure to full virtual desktop environments. The technical foundations transfer directly.

**Phase 3:** Integrated agent orchestration layer. As Kernel accumulates context about what agents are doing in browser sessions, it can offer higher-level abstractions: pre-authenticated sessions for common web services, shared proxy pools optimized for specific sites, and agent-specific browser profiles that persist knowledge across sessions.

**Phase 4:** Enterprise contracts and compliance verticals. Healthcare, financial services, and legal verticals have high-value use cases for web-interactive agents but require SOC 2, HIPAA, and data isolation guarantees. Kernel's existing compliance posture positions it for premium enterprise contracts.

**Geographic expansion:** Web agent use cases are global; most major technology markets have strong demand.

---

## 10. What Is Missing from Public Data

- **Revenue and ARR:** With 1,000+ customers, the question is what revenue per customer looks like. Understanding the distribution between long-tail individual developers and higher-paying enterprise customers matters significantly for evaluating the business.
- **Cold start benchmarks in production:** The sub-150ms claim is compelling. Independent benchmarks or customer testimonials quantifying this in production conditions would strengthen the investment case.
- **Competitive win/loss data:** How does Kernel perform head-to-head against Browserbase in competitive evaluations? What reasons do customers give for choosing or not choosing Kernel?
- **Unit economics:** What is the infrastructure cost to deliver a browser session vs. the revenue per session? Browser workloads are compute-intensive; the margin structure is important for understanding long-term economics.
- **Enterprise pipeline:** Cash App is a large enterprise logo. Are there other Tier 1 logos in the pipeline, and what is the sales cycle and ACV at the enterprise end?
- **Open source vs. closed source dynamics:** What percentage of customers self-host vs. use the managed service? This ratio determines how well the open-source strategy converts to commercial revenue.
- **Unikernel operational risk:** What is the team's plan for maintaining unikernel infrastructure across browser version updates, security patches, and evolving anti-bot detection techniques?

---

## 11. Founder Interview Questions

1. Your sub-150ms cold start claim is the core technical differentiator. Give me the full picture — what is the p50, p95, and p99 cold start latency in production, under what concurrency conditions, and how does that degrade as you scale from 100 to 100,000 concurrent sessions?

2. Unikernel architecture is non-trivial to maintain, especially across Chromium version updates and security patches. What is the operational cost of maintaining the unikernel layer, and what breaks when Chromium releases a major update?

3. Browserbase is well-funded and competing directly. Where have you gone head-to-head with Browserbase for a specific deal, what happened, and what did you learn about where your product wins and where it does not?

4. Rafael, you built Clever from S12 to a $500M exit. What do you believe is the single biggest mistake you made in the early stages of Clever that you are explicitly avoiding with Kernel?

5. You have 1,000+ customers. What does the distribution look like — are you heavily long-tail individual developers, or is your revenue concentrated in a small number of higher-paying customers? What is the ARR and what does the top-10 customers represent as a percentage of revenue?

6. Anti-bot detection is an arms race. Cloudflare, DataDome, and others continuously update their detection algorithms. What is your technical strategy for maintaining stealth effectiveness over time, and how do you manage the cost of this ongoing R&D?

7. Cash App is a disclosed enterprise customer. What does that relationship look like in practice — what are they using Kernel for, what is the contract structure, and what would it take to lose that relationship?

8. The open-source strategy is unusual for an infrastructure company at this stage. What conversion rate are you seeing from open-source self-hosters to managed service customers, and do you have a theory for why developers choose managed vs. self-hosted?

9. Computer use (full desktop automation, not just browser) is where the agent market appears to be heading. What does Kernel's product roadmap look like for supporting desktop-level agent interactions, and what new technical challenges does that introduce?

10. You raised a $22M Series A from Accel and YC less than a year after founding. What are the specific milestones you committed to hit with that capital, and where do you stand against those milestones today?
