# Investment Memo: Stably AI / Orca

**Company:** Stably AI -- Orca (onorca.dev)
**Batch:** W22 (YC Winter 2022)
**Stage:** Early growth -- free/open source with enterprise offering
**Team Size:** 4
**Location:** San Francisco, CA
**Sector:** Developer Tools, AI, Agentic Development Environment

---

## 1. Industry Reality and Underlying Pain

Software development is undergoing a phase transition. AI coding agents -- Claude Code, OpenAI Codex, Google Gemini, Cursor CLI -- are capable of writing production-quality code for entire features given a well-formed prompt. The engineering practices that have governed how software teams work for decades (one engineer, one editor, one codebase at a time) are being rendered obsolete by the ability to run many agents simultaneously on parallel workstreams.

The problem this creates is an orchestration and management challenge that the existing IDE ecosystem was not built for. VS Code, JetBrains, and similar tools were designed around the assumption that one engineer is working on one branch of one codebase at a time. Adapting them to orchestrate ten agents working in ten parallel git worktrees -- each with its own terminal session, its own file changes, its own diff to review -- is not a configuration problem. It requires a fundamentally different environment built from the ground up around the agent-first workflow.

The specific friction points are real and well-documented among power users of AI coding agents. Managing multiple terminal sessions across parallel worktrees is chaotic in a standard terminal multiplexer. Reviewing AI-generated diffs seriously requires a UI that makes the diff the primary artifact, not the code editor. Switching between ten agents' work contexts -- understanding what each was asked to do, what it changed, and whether the change is safe to merge -- has no native tooling. And for teams, the security and auditability requirements around AI-generated code (who approved what, which model produced which commit) have no standard answer.

---

## 2. Why This Problem Deserves a Company Now

The inflection point is 2024-2025: AI coding agents crossed the threshold from experimental to production-grade. Claude Code, released by Anthropic in early 2025, is capable of executing multi-step engineering tasks autonomously. Codex (OpenAI) and similar tools from other labs are at comparable capability levels. Engineers who have adopted these tools report order-of-magnitude improvements in output velocity -- but only if they can manage the resulting parallelism effectively.

The analogy is useful: in the early days of cloud computing, engineers needed new tools (Terraform, Kubernetes, AWS consoles) to manage infrastructure that had previously been managed one server at a time. The tooling for AI agent orchestration is at a similar moment -- the underlying capability exists, but the management layer has not caught up.

Orca is building into that gap at exactly the right time. The download count, Discord community, and feature velocity (new features shipped daily) suggest they have captured early adopter engineers who are already running multi-agent workflows and need a better environment to manage them.

---

## 3. What Customers Did Before

Before Orca, engineers running multiple AI coding agents managed this with improvised approaches:

- **Multiple terminal windows or tmux sessions:** Running three Claude Code sessions in three terminal windows, manually switching between them to check progress, with no unified view of what each agent is working on.
- **Multiple Cursor instances:** Opening multiple Cursor/VS Code windows for different worktrees, each with its own agent session -- context-switching overhead, no coordination layer.
- **Serial execution:** Running one agent at a time to avoid complexity -- dramatically underutilizing the parallelism that makes AI coding agents powerful.
- **Custom scripts and automation:** Power users writing shell scripts to manage worktrees, monitor agent status, and coordinate work -- ad hoc, not reusable, not team-friendly.
- **Foregoing parallel agents entirely:** Engineering teams that find the orchestration overhead too high continue using AI coding tools only for one-off completions (Copilot-style) rather than autonomous multi-step agents.

The explicit positioning in Orca's docs -- you want three agents trying the same bug in parallel and to pick the winner -- describes a workflow that is genuinely not possible without tooling like Orca, or only possible at high personal overhead.

---

## 4. Product Mechanics

Orca is an Agent Development Environment (ADE) -- a desktop application that combines the components needed to orchestrate AI coding agents at scale:

**Parallel worktrees:** Each agent session runs in an isolated git worktree -- a separate checkout of the repository on its own branch, so agents cannot interfere with each other. Orca creates and manages these worktrees automatically, with a visual interface for tracking each one.

**Terminal environment:** A Ghostty-inspired terminal with split panes and good performance, designed for engineers who care about terminal quality. This is a first-class terminal, not an afterthought -- targeting engineers who have previously used iTerm2, Ghostty, or WezTerm.

**Bring-your-own agent:** Orca does not provide a model or agent -- it orchestrates whatever agent CLIs the engineer already has subscriptions to: Claude Code, Codex, OpenCode, Grok, Cursor CLI. This is a deliberate design choice: engineers keep their existing subscriptions and Orca becomes the management layer on top.

**Mobile companion app:** An iOS and Android app that lets engineers monitor agent status, check usage, switch accounts, and approve or redirect agent work from their phone. For engineers running long-running agents, the ability to check in from mobile without opening a laptop is a real workflow improvement.

**Design Mode:** Visual diff review and annotation for AI-generated code changes, making the review workflow a first-class experience rather than a console-level afterthought.

**Enterprise features:** SSH remote worktrees (agents run on remote machines or VMs), Orca CLI for agents to control the environment, GitHub and Linear native integration, account management and usage tracking, and security/compliance positioning (local-first, no code storage on Orca servers, self-hostable).

The product is free, open source, and available on macOS, Windows, and Linux. Revenue comes from enterprise licensing.

---

## 5. Key Wedge and Differentiation

The primary wedge is being the first purpose-built ADE with enough product quality to attract engineers who care about tool quality. The terminal quality (Ghostty-inspired) and the bring-your-own-agent model are both signals that Orca is built for engineers who have strong opinions about their environment -- a different target than tools built for non-technical users or companies trying to abstract away the engineering environment.

The secondary differentiation is the open source / bring-your-own-subscription model. By not requiring engineers to use a specific model provider, Orca is model-agnostic and avoids the lock-in concerns that make engineers reluctant to adopt opinionated coding tools. This is philosophically similar to how VS Code's plugin ecosystem won over engineers who had previously been attached to vim or Emacs configurations.

The mobile companion is a small but meaningful differentiator for the target user: engineers running agents overnight, between meetings, or on long automation tasks who want to monitor and redirect work without sitting in front of a terminal.

The local-first architecture is increasingly a competitive advantage for enterprise teams who cannot send code to third-party cloud services. If Orca's code never touches Orca's servers (agent traffic goes directly to the lab's APIs, repository stays on the engineer's machine or company's VMs), the security review is much simpler than cloud-hosted alternatives.

---

## 6. Customer Profile

**Primary (current):** Individual engineers and small engineering teams who are already using AI coding agents at high intensity and are hitting the orchestration ceiling of their current setup. These are early adopters -- likely at startups, AI companies, or technically progressive engineering organizations -- who are comfortable with alpha/beta software, contribute to Discord communities, and spread tools through word-of-mouth.

**Secondary (near-term):** Engineering teams at companies that have adopted AI coding agents as a standard part of their development workflow and need a managed, secure, auditable orchestration layer. These are the enterprise accounts -- organizations with 10-100+ engineers, IT security requirements, and a need for SOC 2 alignment.

**Tertiary (emerging):** AI-native companies where engineering velocity is a primary competitive advantage -- the type of company where running 10 agents in parallel is not an advanced use case but a standard operating procedure.

The YC-listed company name is Stably AI and the product has history as an AI testing platform (Stably). The current Orca product appears to be a significant pivot from the original Stably testing product.

---

## 7. Business Model and Pricing

The core product is free and open source. Revenue comes from enterprise licensing:

- **Enterprise tier:** Bespoke pricing for organizations that want managed deployment, security controls (SOC 2 alignment, role-based access, approved model provider configuration), and dedicated support. The enterprise page explicitly states deployment and security conversations happen directly with our team -- confirming a sales-led, not self-serve, enterprise motion.

- **Cloud compute / hosted environments:** The docs mention on-demand VM and per-workspace environments as ways to run Orca -- suggesting a possible future cloud compute offering where Orca manages the compute substrate as well as the orchestration layer.

The free/open source strategy is a deliberate acquisition funnel: engineers who discover and love Orca as individual contributors bring it to their organizations, creating bottom-up enterprise demand without a large sales force. This is the VS Code and Homebrew playbook: give the tool to engineers for free, monetize when organizations need enterprise features.

---

## 8. Competitive Landscape

**Direct competitors:**

- **tmux + standard terminal:** The manual status quo. Still used by many engineers; Orca competes on UX quality and purpose-built agent workflow support.
- **Cursor:** The dominant AI-native IDE, but Cursor is designed around single-agent completions and in-editor AI assistance rather than parallel worktree orchestration with bring-your-own-agent. Orca is not really competing with Cursor for the same use case.
- **Amp (Sourcegraph):** An emerging ADE-like product focused on agentic coding, but with different architecture and model opinions.
- **Claude Code's native interface:** Anthropic's own Claude Code CLI has some multi-agent capability (spawning sub-agents), but no unified visual orchestration layer, no mobile companion, and no enterprise deployment tooling.
- **GitHub Copilot Workspace / Devin / SWE-agent:** Fully hosted, cloud-native agent systems that handle orchestration server-side. These are a different product philosophy (hosted vs. local-first) and serve a different risk tolerance tier.

The key competitive observation is that Orca's design philosophy -- local-first, bring-your-own-agent, open source -- is meaningfully different from all the cloud-hosted alternatives. It serves engineers who want control and do not want to route their code through another company's cloud.

---

## 9. Expansion Path

1. **Deepen the power user base:** Win the engineers who run the most agents, at the fastest velocity, at the most technically progressive companies. These are the advocates who spread the tool.

2. **Enterprise deployment and compliance:** Build the organizational controls (SAML, audit logging, policy management, approved agent provider lists) that allow large engineering organizations to standardize on Orca. This is the monetization path.

3. **Remote compute as a service:** As SSH worktrees and per-workspace cloud VMs become a natural extension, Orca could become the managed compute layer for AI coding agents -- ephemeral VMs that spin up for each agent session, billed per hour.

4. **Agent observability and analytics:** Tracking what agents are working on, what they produce, how often their output is accepted versus rejected, and where they get stuck is valuable data for both individual engineers and engineering organizations. An analytics layer on top of the orchestration data is a natural product extension.

5. **Integration into CI/CD pipelines:** Orca as the agent orchestration layer that runs inside CI -- spinning up agents to fix failing tests, review security vulnerabilities, or update dependencies -- moves Orca from a developer workstation tool to infrastructure.

---

## 10. What Is Missing from Public Data

- **Revenue and growth rate:** No disclosed ARR, MRR, or enterprise customer count. The free/open source model makes it difficult to infer commercial traction from usage data.
- **GitHub star count and download metrics:** Public repository visibility would be useful for assessing community traction. The company lists GitHub in the links but specific community size was not captured.
- **Original Stably product and pivot rationale:** The company appears to have pivoted from Stably (AI testing platform) to Orca. Understanding the pivot timeline, what was learned, and what triggered it is essential context.
- **Enterprise pipeline:** How many enterprise conversations are in progress and what the typical enterprise ACV would be is completely opaque from public sources.
- **Competitive moat depth:** The open source strategy creates distribution but not defensibility. If Anthropic decides to build a first-class multi-agent orchestration layer into Claude Code itself, what does Orca's value proposition look like?
- **Team composition:** Four people total building a desktop application with mobile companion, enterprise features, and daily releases is ambitious. What is the team composition and how are they sustaining this velocity?

---

## 11. Founder Interview Questions

1. You originally went through YC as Stably (an AI testing platform). What did you learn from that product, what caused the pivot to Orca, and how does the prior Stably work -- if any -- inform what you are building now?

2. Orca is free and open source. What does your current enterprise pipeline look like -- how many organizations have reached out about enterprise deployments, and what is the typical reason they need the enterprise tier rather than self-hosting?

3. Claude Code already has some multi-agent capability built in, and Anthropic is actively developing the orchestration layer. If Anthropic ships first-class parallel worktree orchestration natively into Claude Code, what is Orca's value proposition for an engineer who primarily uses Claude Code?

4. The bring-your-own-subscription model means Orca has no revenue dependency on any specific model provider. What is the current distribution of which agents Orca users are actually running -- is it primarily Claude Code, Codex, or something else?

5. Daily feature releases is an extraordinary velocity claim. How do you maintain product stability and backward compatibility while shipping every day, and what does your testing and release process look like?

6. The mobile companion app for monitoring agents is an interesting product surface. What are the most common actions engineers take from the mobile app -- monitoring status, approving changes, or something else?

7. Jinjing, you were a senior engineer at Google Chrome before this. How does experience building a browser -- a local-first, performance-critical application at massive scale -- inform how you think about building Orca?

8. Your enterprise pitch is local-first, no code on Orca servers, self-hostable. How do you win against cloud-hosted competitors like GitHub Copilot Workspace or Devin for enterprise accounts that would prefer not to manage local infrastructure?

9. What is the biggest thing Orca does not do today that your most advanced users are asking for most loudly?

10. You are a team of four building a cross-platform desktop application (macOS, Windows, Linux), a mobile app (iOS, Android), enterprise features, and an open source community, all simultaneously. What is the prioritization framework you use to decide what to ship next, and what have you deliberately chosen not to build yet?
