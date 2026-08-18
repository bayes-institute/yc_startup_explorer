# Capy — VC Analyst Investment Memo

**YC Batch:** F24 | **Location:** San Francisco, CA | **Category:** AI / Developer Tools
**Team:** 6 (Nalin Semwal, Co-founder; Justin Sun, Co-founder) | **Founded:** 2024 | **Website:** https://capy.ai
**Data Confidence:** Medium — active website with detailed feature and pricing documentation; no ARR, customer count, or named customers publicly available; company previously launched under the brand Scrapybara

---

## Industry Reality and Underlying Pain

Software engineering organizations have a structural throughput problem that is not primarily about individual developer productivity — it is about parallelism. A software engineer can only work on one task meaningfully at a time. A sprint's worth of work serializes: ticket A blocks ticket B, a bug fix interrupts feature development, a code review sits for hours awaiting the one senior engineer who understands the relevant subsystem. Backlogs grow not because developers are slow but because the mental context-switching cost of parallelism is prohibitive for humans.

The emergence of capable coding agents (Devin, GitHub Copilot, Cursor, Claude Code) in 2023–2024 introduced a new variable: individual AI coding assistance. But individual AI assistance still serializes through the developer's attention. The developer becomes the orchestration bottleneck: they can direct one agent at a time because managing multiple concurrent threads of autonomous code generation exceeds what a human can supervise in parallel.

Capy's thesis is that the bottleneck is now orchestration, not generation. The models exist. The agent capability exists. What does not exist is production-grade infrastructure for running 25+ concurrent agents on different tasks, with the coordination, review, and integration tooling that a real engineering team needs to trust and ship parallelized output.

## Why This Problem Deserves a Company Now

The F24 batch timing reflects a specific threshold crossing: by late 2024, frontier models (Claude 3.5+, GPT-4o) had become capable enough at code generation and modification that the incremental gain from human-directed assistance was being outpaced by the potential gain from autonomous parallel execution. The SWE-bench scores that were 1–2% in 2023 reached 50%+ by mid-2024. Terminal-Bench, which Capy explicitly references as a benchmark for their harness performance, measures exactly the long-horizon autonomous task execution that defines whether an agent can be trusted on a real codebase without moment-to-moment supervision.

The key insight is that multi-agent orchestration is a qualitatively different product problem than single-agent assistance: it requires conflict detection (agents on parallel branches stepping on each other), review coordination (surfacing agent outputs for human approval without creating a new review bottleneck), session management (keeping 25+ agent contexts organized), and integration tooling (merging parallel output back into a single codebase). None of the single-agent tools (Cursor, GitHub Copilot) are designed for this, and building it naively creates chaos rather than leverage.

## What Customers Did Before

Before multi-agent orchestration tools existed, engineering teams handled parallelism through staffing. Sprint throughput was a function of headcount: more developers meant more concurrent tasks. The backlog existed because it was economically rational — the cost of another developer exceeded the cost of deferring lower-priority work.

Teams that used AI coding assistance (Copilot, Cursor) saw individual productivity gains — code suggestions, autocomplete, boilerplate generation — but the sprint model remained fundamentally serial. An engineer using Cursor still works on one ticket at a time; they just write faster code. The backlog problem persists.

More recently, some engineering teams have experimented with running multiple Claude Code or Cursor sessions manually, but without coordination tooling this creates merge conflicts, duplicated effort, and review overhead that consumes the time savings.

## Product Mechanics

Capy provides a managed cloud environment for running multiple coding agents concurrently on different tasks, with a dashboard for orchestration and supervision:

- **Multi-agent orchestration**: run 25+ concurrent agents on different tasks simultaneously, with agents coordinating across branches to avoid conflicts
- **Fast, flexible VMs**: isolated virtual machine environments with snapshotting support (pre-built stacks so agents boot ready-to-code with dependencies installed and repos cloned); Docker-in-Docker support
- **Native review UI**: create and review PRs directly in Capy without context-switching to GitHub
- **Model agnostic**: supports Claude, GPT-4, Gemini, and other providers; enterprise customers can bring their own API keys (BYOK)
- **Native integrations**: Slack (tag @Capy in a Slack message to kick off an agent), Linear (tag @Capy in an issue), GitHub (import repo context, file PRs), Sentry (import error reports)
- **Terminal-Bench performance**: the product explicitly benchmarks harness performance on long-horizon tasks, signaling that the core infrastructure is optimized for complex multi-step autonomous execution rather than simple autocomplete

Pricing tiers run from $20/month (entry-level individual) to $2,000/month (high-volume individual), with custom enterprise pricing. The pricing model appears usage-based with monthly credit allotments.

## Key Wedge and Differentiation

The wedge is the multi-agent orchestration layer — specifically, the session management and conflict avoidance that makes running 25+ concurrent agents tractable rather than chaotic. This is an infrastructure problem that requires significant engineering investment to solve reliably, and it is the capability that single-agent tools (Cursor, GitHub Copilot) structurally cannot offer without rearchitecting their product.

Differentiation from Devin (Cognition) is the team-centric, multiplayer model: Capy is explicitly designed for engineering teams to collaborate with and supervise agent fleets, not for individual autonomous agent deployment. The Slack and Linear integrations mean agents live in existing team workflows rather than requiring developers to adopt a new interface.

Differentiation from GitHub Copilot and Cursor is the parallelism primitive — Capy's value proposition is sprint-level throughput, not individual coding speed.

## Customer Profile

The ICP appears to be software engineering teams at growth-stage companies (Series A to Series C) with 5–50 engineers, where the backlog is a genuine constraint and the team is already comfortable with AI coding assistance tools. The buyer is the Head of Engineering or Engineering Manager; the user is the individual developer or tech lead.

Secondary segment: platform and infrastructure teams with large amounts of repetitive, parallelizable work — migrations, backlog clearance, documentation updates, refactoring — where the ROI on parallel agent execution is most obvious.

Enterprise segment: larger organizations that need custom VM environments, SSO, BYOK, dedicated support, and SOC 2 compliance for security clearance. The enterprise pitch is unlimited concurrent agents without throttling or queue delays.

## Business Model and Pricing

The pricing model is usage-based SaaS with tiered credit allotments:
- Pro tiers: $20 to $2,000/month (four tiers) for individual or small team use
- Enterprise: custom pricing with unlimited parallel agents, SSO (Okta, Azure AD, Google Workspace), custom VM environments, VM snapshots, BYOK, dedicated support and Slack Connect channel

The BYOK model (bring your own API keys for Anthropic, OpenAI, Google) is notable: enterprise customers can run agents on their existing model contracts rather than paying Capy's inference markup. This reduces Capy's gross margin per enterprise customer but improves the value proposition and reduces the switching cost argument against a larger platform. An annual billing discount of 20% is offered as a standard SaaS incentive.

## Competitive Landscape

The competitive landscape is moving fast:
- **Devin (Cognition)**: the highest-profile autonomous coding agent; individual-focused, not team orchestration; different product philosophy (fully autonomous vs. supervised parallel)
- **GitHub Copilot Workspace**: GitHub's own attempt at agent-in-workspace; deeply integrated with the GitHub ecosystem but single-threaded and tightly constrained to GitHub-native workflows
- **Cursor**: the dominant AI coding editor for individual developers; single-session, not designed for parallelism or team orchestration
- **Windsurf (Codeium)**: similar positioning to Cursor; strong individual productivity tool, not multi-agent orchestration
- **Claude Code**: Anthropic's own CLI coding agent; powerful for individual use, no multi-agent orchestration layer
- **Modal / E2B / Daytona**: infrastructure for sandboxed code execution that underpins agent tooling

The most credible competitive risk is GitHub (Microsoft): they have the distribution (every developer already uses GitHub), the model partnerships (OpenAI, GitHub Copilot), and the incentive to expand GitHub Copilot from individual assistance to team orchestration. The counter is that Microsoft moves slowly, Capy's product is available now, and the integrations (Linear, Sentry, Slack) are not GitHub-native by design.

Note: the launch entry in the YC database references Scrapybara — A Computer for Your AI, suggesting the company pivoted from a general-purpose computer-use agent infrastructure to the current AI coding agent orchestration product.

## Expansion Path

Near-term: deepen the enterprise motion (SOC 2 is already achieved; FedRAMP for government engineering teams is a natural next step), and expand the integration surface (additional ticketing systems, observability tools, CI/CD pipelines).

Medium-term: expand from code generation to full software engineering lifecycle — requirements analysis, architecture decisions, automated testing, deployment monitoring. The agents that fix bugs today could eventually own on-call incident response end-to-end.

Long-term: the VM infrastructure and multi-agent orchestration layer built for software engineering could expand into other knowledge worker domains where parallel autonomous task execution creates leverage — data analysis, legal document review, financial modeling. This is a broader platform bet that requires careful timing.

## What Is Missing from Public Data

- ARR and growth trajectory
- Named customers or case studies
- Specific benchmark data for Terminal-Bench performance (referenced but not detailed)
- The full narrative of the pivot from Scrapybara to Capy
- How many concurrent agents current customers are actually running versus the 25+ theoretical maximum
- Churn and net revenue retention data
- Whether BYOK meaningfully reduces gross margins and what the unit economics look like at enterprise scale
- How the conflict detection and branch coordination actually works technically
- What percentage of agent-generated PRs are merged without human revision versus requiring significant rework

## Founder Interview Questions

1. You launched as Scrapybara (a computer-use agent infrastructure product) and are now Capy (an AI coding agent orchestration platform). Walk us through that pivot: what did Scrapybara teach you, what failed, and what made you confident that multi-agent coding orchestration was the right product?

2. The multi-agent conflict detection and branch coordination is the hardest part of the orchestration problem. How does it work technically, and what is the failure rate — how often do agents on parallel tasks create merge conflicts or tread on each other's work?

3. What does a typical customer's agent utilization look like — are people actually running 25 concurrent agents in production, or is the median deployment 3–5 concurrent agents? What does the distribution look like?

4. The BYOK model makes enterprise pricing more competitive but reduces your margin. What is the gross margin profile of an enterprise customer on BYOK versus a pro-tier customer using Capy's inference?

5. GitHub Copilot expanding into multi-agent workspace functionality is the obvious platform risk. What is your answer to that risk, and what do you have today that Microsoft cannot replicate in 12 months?

6. Terminal-Bench is referenced as a benchmark for your harness performance. What is your current score, how does it compare to running Claude Code or Cursor directly, and what specific architectural decisions drove the performance difference?

7. The Slack and Linear integrations position Capy as living in existing developer workflows rather than requiring a context switch to a new tool. How much of your activation and retention comes from the Slack integration specifically — are users who engage via Slack meaningfully stickier than those using the web UI?

8. SOC 2 compliance is listed as complete. What is the typical security review process at your enterprise prospects, and how long does it take from SOC 2 achieved to security approved for use at a Fortune 500 company?

9. For teams using Capy seriously, what is the actual sprint throughput change — do you have any customers who have measured tickets closed per sprint before and after adopting Capy, and what does that data show?

10. You offer a $1,000 credit program for YC companies. How many YC companies are using Capy, and what does the conversion from the YC credit program to paying customers look like — is it a meaningful acquisition channel or primarily a goodwill gesture?
