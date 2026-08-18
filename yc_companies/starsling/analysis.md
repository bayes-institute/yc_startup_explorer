# StarSling -- VC Investment Memo

**Batch:** P25 (Spring 2025) | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 3
**Tagline:** Self-Driving CI
**Website:** https://starsling.dev

---

## 1. Industry Reality and Underlying Pain

Continuous Integration is the invisible tax on every software organization. Every commit triggers a pipeline that runs tests, builds artifacts, and checks quality -- a loop that engineering teams execute tens or hundreds of times per day. GitHub Actions, launched in 2019, became the dominant platform for this work by virtue of its tight GitHub integration and generous free tier, capturing an estimated majority of net-new CI adoption by 2022.

The core pain is deceptively simple: CI is slow, expensive, and nobody owns fixing it. Average GitHub Actions pipelines for mid-size teams run between 10 and 30 minutes. Queuing adds further latency. Engineers sit waiting for feedback, or they context-switch away and lose the flow state that makes them productive. At scale, those minutes translate into six-figure annual cloud spend with virtually no ROI visibility -- just a cost center that grows proportionally with team size and shipping velocity.

The irony is acute: AI coding tools (Cursor, GitHub Copilot, Claude) have collapsed the time from idea to pull request. A task that took two hours now takes twenty minutes. Yet the feedback loop after the PR is opened -- the CI pipeline -- remains unchanged. StarSling quantifies this starkly: before AI coding tools, CI consumed roughly 8% of the total development cycle; with AI-accelerated coding, CI now consumes 67% of it. The bottleneck has migrated entirely downstream, and nobody has solved it.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge in 2025 to make this the right moment.

**AI coding acceleration is mainstream.** Cursor alone reported millions of active users in 2024. When coding speed increases 10x, the CI bottleneck becomes intolerable, not merely annoying. Engineering leaders who tolerated 15-minute pipelines in 2022 cannot tolerate them in 2025 because the ratio of wait-to-work has inverted.

**LLMs can now reason about infrastructure code.** CI configuration files (YAML workflows, Dockerfiles, caching strategies, test sharding) are dense but bounded in scope. Modern LLMs can read workflow history, identify inefficiencies, and generate correct YAML patches with high reliability. The surface area for AI optimization is well-defined, making hallucination risk manageable.

**GitHub Actions runner market is commoditizing.** Third-party hosted runner providers (Buildjet, Namespace, WarpBuild) proved the market exists: teams will pay for faster, cheaper runners. But hardware performance alone is a commodity race. The differentiation layer -- automated optimization -- requires AI capability that these incumbents have not shipped. StarSling enters as hardware is cheapening and the differentiation surface is shifting to intelligence.

---

## 3. What Customers Did Before

Before StarSling, teams faced three unsatisfying options.

**Do nothing.** Accept slow CI as a fixed cost of doing business. Most teams landed here by default. CI optimization is high-value but low-urgency work that loses every sprint prioritization to feature development. As one customer noted: when it comes down to priorities, the product always comes first so CI just did not make the cut.

**Throw hardware at it.** Upgrade to larger GitHub-hosted runners or switch to faster third-party runners. This reduces some latency but does not address structural inefficiencies like missing caches, sequential jobs that could run in parallel, or redundant test steps. Cost scales linearly with the machines purchased.

**Hire or task an engineer.** Assign a DevOps engineer or senior developer to audit and optimize pipelines. This produces one-time improvements that degrade as the codebase and team evolve. It is expensive in opportunity cost, rarely repeatable, and creates a knowledge dependency on whoever did the work. The optimization is static; the codebase is dynamic.

---

## 4. Product Mechanics

StarSling is a two-layer product.

**Layer 1: Drop-in Runners.** Teams replace ubuntu-latest with starsling-ubuntu-24.04 in their workflow YAML -- a literal one-line change. StarSling's runners use 5th Gen AMD EPYC processors, approximately 30% faster than GitHub's equivalent hardware. Pricing is $0.008/min vs. GitHub's $0.012/min (33% cheaper). Queue time is never billed. This layer delivers immediate value on Day 1 with zero engineering effort.

**Layer 2: AI Optimization Agents.** After connecting via GitHub App, StarSling's agents continuously analyze workflow run history and open pull requests with specific, reviewable CI improvements. The agents target: caching (detect missing or misconfigured caches), dependency installation (frozen lockfiles, parallel installs), build steps (parallelize and remove redundant steps), test optimization (slow sleep() calls replaced with dynamic polling, parallelization), and workflow structure (job splitting, matrix strategies, dependency ordering).

The agents ship improvements as mergeable PRs -- engineers review and merge, preserving human oversight. Over time, these optimizations compound. Customers have seen individual workflows drop from 15 minutes to under 2 minutes. The cited headline numbers are up to 6x faster and 13x cheaper, with Partcl's Rust CI running 2x faster within 24 hours of install.

---

## 5. Key Wedge and Differentiation

StarSling's wedge is frictionless entry followed by compounding value. The one-line installation removes the switching-cost argument. Pricing below GitHub Actions eliminates the cost objection. Day-1 hardware speed improvement creates immediate satisfaction before the agents have produced a single PR.

The durable differentiation is the flywheel between data and optimization quality. Every workflow run on StarSling's infrastructure generates telemetry (step durations, cache hit rates, queue times, failure patterns) that the agents use to identify improvements. As more teams join, the agents gain pattern recognition across diverse tech stacks and workflow shapes. This creates a compounding moat: Buildjet or Namespace cannot easily ship an equivalent AI layer without the run-level telemetry that comes from operating the runners themselves. GitHub could ship this natively, but their incentive to reduce compute minutes -- their primary revenue driver -- is inverted.

The agent-opens-PR mechanic is strategically clever: it keeps the product visible to engineering leadership (not just the developer who set it up), creates a recurring proof-of-value event, and makes it politically easy to justify the subscription.

---

## 6. Customer Profile

**Current ICP:** Small-to-mid-size engineering teams (2-50 engineers) that use GitHub Actions, move fast, and have meaningful CI spend but lack dedicated DevOps headcount to optimize pipelines. Companies post-product-market-fit where CI spend is real and growing but below the threshold that justifies a full-time platform engineering hire.

**Named customers (public):** Better Auth (authentication library), Mastra (AI framework), Partcl (chip design and simulation software). All three are developer-tool companies -- a natural beachhead given StarSling's YC network.

**Expanding ICP:** Mid-market and enterprise engineering organizations with dedicated platform teams. These teams have material CI spend ($50K-$500K/year), have experienced the pain acutely, and have procurement budgets. The enterprise tier (custom pricing, SSO/SAML, under 1-hour incident response) signals StarSling is already thinking about this expansion.

---

## 7. Business Model and Pricing

StarSling operates a usage-based model tied to compute minutes consumed.

| Tier | Price | Notes |
|------|-------|-------|
| Free Trial | $0 | 2,000 minutes first month, no credit card |
| Usage-Based | $0.008/min | 33% below GitHub Actions $0.012/min |
| Enterprise | Custom | Volume discounts, SSO, dedicated support, custom SLAs |

Runner pricing scales linearly across sizes (2 vCPU to 64 vCPU), maintaining a consistent 20-33% discount to GitHub Actions equivalents at each tier.

This model suits the ICP: developers self-serve without procurement approval, cost scales with actual usage, and high-volume customers see meaningful dollar savings that motivate enterprise conversations. The continuous agent-generated savings function as a retention mechanism -- the product literally reduces its own bill while delivering value. The absence of seat fees is intentional positioning against competitors who charge per developer on top of compute costs.

---

## 8. Competitive Landscape

**GitHub Actions (native):** The default and the benchmark. GitHub has structural incentive to keep teams on their runners (compute revenue). GitHub has the integration advantage but has not shipped autonomous optimization agents. Their scale means they could, eventually -- this is the central competitive risk.

**Third-party runner providers (Buildjet, Namespace, WarpBuild):** Compete on hardware speed and price. None have shipped AI optimization agents. These are the clearest commodity competitors -- StarSling differentiates on the intelligence layer they lack.

**CircleCI, Travis CI, Jenkins:** Legacy CI platforms losing share to GitHub Actions. Mostly irrelevant to StarSling's target customer who is already on Actions.

**Depot:** Another GitHub Actions runner provider with remote Docker layer caching. Competes on runner performance, not AI optimization.

**Internal platform engineering teams:** The build-vs-buy alternative at larger companies. StarSling must outperform what a senior DevOps engineer would do if given a sprint to optimize CI. The agent's ability to continuously re-optimize as the codebase evolves is the core differentiator -- a human's work is a snapshot; StarSling's is continuous.

---

## 9. Expansion Path

**Near-term (0-18 months):** Deepen optimization capabilities -- support more ecosystems (languages, monorepo tools like Nx and Turborepo, more test frameworks), add cost dashboards and analytics for engineering managers, expand runner options (macOS, Windows, ARM). Each new tech stack supported expands the addressable customer set.

**Medium-term (18-36 months):** Move up-market to mid-market engineering organizations (50-500 engineers). These companies have material CI spend, have experienced the pain acutely, and are beginning to staff platform engineering. Enterprise contracts at this size change the revenue trajectory.

**Long-term:** The natural endpoint is a full developer platform layer -- StarSling as the intelligent infrastructure layer that observes all CI activity and optimizes the entire software delivery pipeline. The data moat built from runner telemetry is the foundation for increasingly sophisticated optimization. Adjacent moves include CD pipeline optimization, flaky test detection and remediation, and developer productivity analytics.

There is also a model-as-a-product angle: the optimization models trained on CI workflow telemetry could eventually be licensed or productized separately for the enterprise DevOps tooling market.

---

## 10. What Is Missing from Public Data

- **Revenue and growth rate.** No ARR or MRR disclosed. Understanding whether the usage-based model is generating meaningful recurring spend matters.
- **Agent success rate and quality.** PRs opened by the agent are compelling marketing, but what fraction are merged? What fraction require significant editing? The quality bar of the agent's output directly determines the product's defensibility.
- **Churn dynamics.** Does StarSling lose customers back to GitHub Actions native runners, or to other third-party runners? Usage-based churn is hard to measure without cohort data.
- **GitHub dependency risk.** StarSling is 100% dependent on GitHub Actions as the CI platform. Any policy change by GitHub is an existential risk.
- **Unit economics.** Gross margin on a usage-based compute business is hardware-cost-dependent. Understanding the infrastructure cost per minute and how it scales is critical to evaluating the business model at scale.
- **Pivot framing.** The company shows two YC launches (one for AI Agents for Developers That Ship and one specifically for Self-Driving CI Runners), suggesting some iteration in go-to-market framing if not product direction.

---

## 11. Founder Interview Questions

1. What is your current monthly recurring revenue, and what does the growth curve look like over the past six months -- specifically, how does net revenue retention behave as cohorts mature and the agents compound their optimizations?

2. Of all the agent-generated CI optimization PRs opened to date, what percentage have been merged by customers without modification, modified then merged, or closed without merging -- and what does that distribution tell you about where the agent's judgment is reliable versus where it still needs improvement?

3. GitHub Actions is your entire distribution surface. What is your contingency plan if GitHub prices against third-party runners, ships a native CI optimization product, or changes the GitHub App permissions framework in ways that limit what your agents can observe?

4. The hardware-speed layer is a commodity race. What is your actual infrastructure cost per runner-minute today, and what does gross margin look like on the compute side of the business before any AI optimization value is layered in?

5. Your current customers are developer-tool companies -- largely within your own YC and startup network. What is your outbound motion for acquiring customers outside of that warm network, and what does conversion look like from cold outreach versus community and inbound?

6. The CEO's prior company StackShare built a developer community of 1.5M users and sold to FOSSA. What lessons from that experience -- specifically about developer community monetization and enterprise sales motion -- are you applying directly at StarSling, and where do you see the model breaking down?

7. You describe the product as self-driving but the agents open PRs for human review rather than merging autonomously. Is that a deliberate trust-building strategy with a roadmap toward autonomous merges, or do you see human-in-the-loop as a permanent design constraint? What would you need to demonstrate to safely remove the human review step?

8. The CTO built Netflix's internal developer portal for 3,000+ engineers. What specific technical insights from that experience -- about how large engineering organizations manage CI at scale -- are embedded in your product architecture, and how does that differ from what a smaller-company CTO might have built?

9. What is your strategy for supporting non-GitHub CI platforms (GitLab CI, Bitbucket Pipelines, CircleCI)? Is multi-platform support on your roadmap, and if not, why is the GitHub-only TAM sufficient for the business you are building?

10. At what point does the continuous optimization flywheel plateau -- is there a ceiling on how much faster or cheaper you can make a given team's CI? And when you hit that ceiling, what is the ongoing retention mechanism that keeps customers paying rather than switching to whoever has the lowest per-minute rate?
