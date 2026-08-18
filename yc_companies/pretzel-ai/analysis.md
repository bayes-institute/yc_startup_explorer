# Investment Memo: Pretzel AI

**Batch:** W24 | **Location:** Berlin, Germany | **Team:** 2 | **Stage:** Early seed
**Founders:** Prasoon Shukla, Ramon Garate

---

## 1. Industry Reality and Underlying Pain

Software development is bounded by human coding bandwidth in ways that constrain every technology company's output. Even with the proliferation of AI coding assistants--GitHub Copilot, Cursor, Codeium, and similar tools--the dominant paradigm remains synchronous human-supervised code generation: a developer sits in an IDE, prompts the AI, reviews each suggestion, accepts or rejects, and repeats. This model works well for line-level and function-level completions but breaks down for tasks requiring sustained, multi-step execution over long durations: large-scale refactors, implementing a detailed specification across dozens of files, running iterative test-fix loops, or executing systematic code migrations. These tasks require a developer to remain actively focused on the agent's work rather than switching to more valuable activities. The result is that engineering teams either handle high-toil, time-consuming work themselves--at high opportunity cost--or push it to the backlog indefinitely.

## 2. Why This Problem Deserves a Company Now

Agentic AI crossed a practical capability threshold in 2023 to 2024. Modern LLMs can navigate large repositories, write coherent multi-file changes, interpret test failures, read documentation, and iterate toward working implementations--capabilities that only a few years ago required substantial human scaffolding. Cloud execution environments (GitHub Actions, Modal, E2B, and similar sandboxed compute platforms) have matured to enable safe, isolated background agent execution without requiring special infrastructure on the customer's side. The missing product layer is not model capability but developer workflow design: how to give an agent a sufficiently constrained and well-specified task, run it safely in the background, and surface the result in a format that integrates into existing review and deployment processes. Pretzel AI, with Cord, is betting that this workflow problem is the near-term bottleneck and that solving it for a specific use case creates durable defensibility before general-purpose agent platforms commoditize the space.

## 3. What Customers Did Before

Developers handled high-toil coding tasks one of three ways. They wrote the code themselves, which is the dominant approach but the most expensive use of senior engineering time. They used synchronous AI assistants (Copilot, Cursor) which require constant human supervision and block the developer from other work during execution. They delegated to junior engineers or contractors, which introduces coordination overhead, ramp-up time, and quality variability. None of these approaches allow a developer to submit a well-specified coding task and return to other work while the task executes autonomously in the background.

## 4. Product Mechanics

Cord is described as a cloud background coding agent. The core value proposition is asynchronous execution: developers submit coding tasks--via specification, issue reference, or PR description--and Cord runs the work in a cloud environment, returning completed results rather than requiring active supervision. The cloud qualifier suggests execution is remote rather than local-IDE-bound, which enables longer-running jobs, access to CI/CD infrastructure, and parallelism across multiple tasks simultaneously. Specific technical details on the interface (CLI, web dashboard, IDE plugin, or GitHub integration), the agent's toolset (file navigation, shell execution, test running, web search), and context management approach for large repositories are not publicly available.

## 5. Key Wedge and Differentiation

The primary differentiation is the asynchronous execution model itself--the ability to kick off a coding task and have it return a completed pull request or changeset without developer supervision. Both founders' backgrounds in fintech data science and payments engineering at Stripe and Klarna are likely shaping an initial ICP around data engineering and analytics code, where tasks are naturally batch-oriented (ETL pipeline rewrites, schema migrations, test suite generation for data models) and well-suited to background execution. Cloud execution also means the agent can potentially access production-like environments, run real integration tests, and interact with services in ways that local IDE agents cannot safely do. The GitHub presence (github.com/pretzelai) suggests some level of open-source component or developer community strategy, which could serve as a bottom-up acquisition channel into engineering teams.

## 6. Customer Profile

Based on the founders' backgrounds and the product positioning, the most likely early adopter profile is data engineers, ML engineers, and senior software engineers at fintech or B2B SaaS companies who have high volumes of well-specified, high-toil coding tasks and strong familiarity with agentic AI tools. At the team level, platform engineering teams responsible for maintaining large legacy codebases--running migrations, updating dependencies, standardizing patterns at scale--represent a high-pain segment with tasks well-suited to background execution. The Berlin location and W24 timing suggest an initial go-to-market focused on European tech companies, where privacy-conscious buyers may appreciate a European base.

## 7. Business Model and Pricing

No public pricing is available. The natural monetization model for a background coding agent is usage-based: per task executed, per compute-time consumed, or per pull request generated. Enterprise contracts with included usage volumes and committed annual spend are the typical path to predictable revenue in developer tooling. A freemium or free-tier component is likely given the GitHub presence and developer-community acquisition strategy. Compute costs (running agent execution in the cloud) are a direct COGS driver, making gross margin improvement a function of model efficiency and task completion speed rather than purely pricing power.

## 8. Competitive Landscape

The background and autonomous coding agent space is receiving significant investment and attention. Cognition's Devin was among the first to demonstrate autonomous software engineering. GitHub Copilot Workspace extends Microsoft's dominant market position into agentic territory. Factory.ai, Augment Code, and SWE-agent (open-source) are all attacking adjacent positions. The open-source OpenHands project provides a free alternative for self-hosted deployment. Against this competitive set, Cord's differentiation would need to come from one or more of: measurably higher task completion reliability on real-world engineering work, a specific vertical depth (fintech, data engineering) that creates specialized capability, a superior workflow integration with existing developer tools (GitHub, Linear, Jira), or a cost structure that makes autonomous coding economically accessible to smaller teams. The two-person team and lean public profile suggest Cord is in an early experimental phase rather than a fully formed product with defensible market position.

## 9. Expansion Path

Near-term: establish a repeatable use case where Cord reliably completes a specific category of coding task--most likely data engineering transformations or test generation--with high enough quality that developers trust the output without extensive review. Use this to anchor the first paying customers and generate the testimonial evidence needed to expand. Medium-term: expand task types as reliability improves, integrate with CI/CD pipelines to handle automated code quality tasks (dependency updates, security patches, lint fixes), and build team-level orchestration for managing multiple concurrent background tasks across an engineering organization. Long-term: become the autonomous engineering layer that sits between product specifications (from Linear, Jira, or GitHub Issues) and merged code--reducing the human-in-the-loop requirements for an expanding class of well-specified software work.

## 10. What Is Missing from Public Data

The public data for Pretzel AI is almost entirely absent. The YC company description is null. The website is a single paragraph describing Cord as cloud background coding agents. No customers, revenue, pricing, technical specifications, or traction metrics are public. This is consistent with either a pre-launch stealth posture in a competitive space where sharing product details is risky, or a company that has not yet achieved sufficient traction to publicize. The founders' backgrounds are strong and relevant, but the absence of any product detail, customer evidence, or market traction makes this one of the harder investment cases to evaluate from public data alone. The W24 cohort timing means the company has been operating for roughly two years at the time of this memo--long enough that some evidence of product-market fit should be emerging.

## 11. Founder Interview Questions

1. Cord is described as "cloud background coding agents"--what specifically can Cord complete autonomously today on real production codebases, and what is your measured task success rate on the work categories where you are most confident?

2. Both founders come from fintech data science backgrounds at Stripe and Klarna. Is Cord's initial ICP data engineers or backend engineers, and does the product have specific capabilities tailored to the data infrastructure use case--dbt transformations, Airflow DAG updates, schema migrations?

3. How do you differentiate Cord from Devin, Factory, GitHub Copilot Workspace, and OpenHands, all of which are attacking the background autonomous coding agent space with substantially greater resources and market presence?

4. What is the execution environment for Cord agents--does the agent run in the customer's own cloud environment, your hosted cloud, or a hybrid? How do you handle secrets, credentials, and access to internal services that the agent needs to complete real engineering tasks?

5. The YC company description is null and the website is minimal. Have you pivoted from a prior product or approach, and if so, what did you learn from that experience that shaped Cord's current design?

6. What does your current customer acquisition look like--are developers finding you organically through the GitHub presence, through direct outreach to your network, or through YC-facilitated introductions?

7. Cloud compute for running agentic coding tasks is not cheap, especially for long-running jobs with multiple LLM calls. What is your current gross margin on completed tasks, and what is your path to reaching sustainable unit economics as model inference and compute costs evolve?

8. What is the biggest technical bottleneck limiting Cord's reliability today--is it context window management for large repos, accuracy of code generation on novel tasks, handling of multi-service dependencies, or something else?

9. The developer tooling market is notoriously difficult to monetize: developers gravitate toward free open-source options, and enterprise procurement cycles are long. What evidence do you have that developers or engineering teams are willing to pay for Cord at a price point that supports a venture-scale business?

10. Two-person team, Berlin base, two years into the company: what does your first three hires look like, and what would you need to see from the business in the next six months to feel confident you have found product-market fit?
