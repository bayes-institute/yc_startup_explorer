# Vibe Kanban — Investment Memo

**Batch:** Summer 2021 (S21) | **Stage:** Growth (Pivot) | **Location:** London, UK | **Team:** 10

---

## 1. Industry Reality and Underlying Pain

AI coding agents — Claude Code, OpenAI Codex, Gemini CLI, Amp, and others — have crossed a threshold where they can write substantial amounts of production-quality code autonomously. Development teams that have adopted these tools are discovering a new and unexpected bottleneck: the human work of planning what agents should build and reviewing what they produce.

In traditional software development, the bottleneck was sequential code production — a developer could only work on one task at a time, so the pipeline was inherently serial. AI coding agents break this constraint. A single developer can now run multiple agents in parallel across different tasks, features, or bug fixes simultaneously. The agents write code faster than humans can review it.

The result is an inversion of the classical constraint. The new bottleneck is human cognitive capacity for planning and review, not code production. Developers using parallel coding agents find themselves switching context between agent outputs, unclear on what state each agent's work is in, struggling to track which changes need review, and losing the overview of the project architecture that is required to make good review decisions. Without structured tooling for this new workflow, parallel agent development creates chaos faster than it creates productivity.

---

## 2. Why This Problem Deserves a Company Now

This is a problem that could not have existed three years ago. AI coding agents capable of producing multi-file, multi-step code changes that require substantive human review are a 2023-2025 phenomenon. The workflow problem Vibe Kanban solves is therefore both new and growing in urgency as agent capability improves.

Several factors make the timing compelling:

**Agent capability is accelerating:** Each new model generation (Claude 3.5/3.7 Sonnet, GPT-4.5/o3, Gemini 2.0) extends the length and complexity of agentic coding sessions. Longer agent sessions mean longer periods where a developer is waiting for review material to arrive — amplifying the idle time problem and making parallel operation not just possible but necessary.

**Developer adoption of coding agents is mainstream:** Cursor has millions of users. Claude Code, launched in 2024, has rapidly become a primary workflow for a large segment of professional developers. GitHub Copilot is in daily use at enterprise scale. The base of developers who could benefit from parallel agent orchestration tooling is large and growing.

**Infrastructure gap:** No purpose-built project management or orchestration tool for agentic development workflows existed before tools like Vibe Kanban. Developers were improvising with combinations of GitHub Issues, Notion boards, terminal multiplexers, and mental context-switching — an ad hoc, friction-heavy approach.

**30,000 active users and 100,000 PRs created:** Vibe Kanban has already achieved meaningful traction that validates the problem and their solution. These are real usage numbers in a product that is early in its commercial lifecycle.

---

## 3. What Customers Did Before

Before Vibe Kanban, developers running AI coding agents managed their workflow through improvised combinations of existing tools:

1. **Linear / Jira / GitHub Issues for task tracking:** Traditional project management tools designed for human developers working sequentially. These tools have no concept of an AI agent session, cannot show which agent is working on which task, and do not integrate with agent outputs for review.

2. **Terminal multiplexers (tmux, iTerm panes):** Running multiple Claude Code or Codex sessions in parallel terminal windows. This works technically but provides no overview, no structured task management, and no review workflow — just multiple simultaneous command lines.

3. **GitHub PRs as the review surface:** Waiting for agents to open pull requests, then reviewing diffs in the GitHub interface. This is a useful review surface but provides no planning structure and no visibility into in-progress agent work.

4. **Manual context-switching:** Keeping track of agent states mentally or in a scratchpad. This approach collapses above 2-3 parallel sessions and requires constant mental overhead to maintain.

Vibe Kanban replaces this improvisation with a structured, purpose-built interface that integrates planning, agent session management, and code review into a single workflow.

---

## 4. Product Mechanics

Vibe Kanban is a project management and orchestration tool specifically built for workflows involving AI coding agents. It is installed locally via npx vibe-kanban and operates as a local-first application with cloud collaboration capabilities.

**Core workflow:**

**Plan:** A Kanban-style board where developers create and organize tasks. Tasks are structured to be agent-promptable — written as clear, scoped specifications that can be handed directly to a coding agent. The planning interface is designed to encourage upfront thinking that reduces agent revision cycles.

**Prompt:** Tasks are dispatched to coding agents (Claude Code, Codex, and others via integration). Multiple tasks can be assigned to parallel agent sessions simultaneously. The tool shows agent session state — active, waiting, completed — across all parallel streams.

**Review:** When an agent completes a task and produces code changes, the review workflow is built into the tool. Developers see diffs, can run automated tests, and have a built-in browser for testing web changes — without switching to separate tools for each review step.

**Technical architecture:** Rust backend (memory-safe, performant), open source via GitHub (bloopai), local-first with privacy-by-design. Integrates with major coding agents rather than locking to one.

**Agent-agnostic design:** Explicitly designed to work with Claude Code, Codex, Gemini CLI, and others. This is a deliberate strategic choice — as the SOTA changes (the company's own acknowledgment), developers should not have to change their workflow tool to try new agents.

---

## 5. Key Wedge and Differentiation

Vibe Kanban's primary wedge is **workflow layer ownership at the moment of agent workflow formation**. Developer habits form early in a new paradigm shift. The team that defines how developers manage parallel AI agent workflows in 2024-2026 is positioned to own that workflow layer as the market matures.

Key differentiators:

1. **Agent-agnostic integration:** The decision to integrate with multiple coding agents rather than being proprietary to one is the correct strategic choice. Developers do not want to be locked into a single model provider, and the model landscape is evolving too rapidly for any workflow tool to bet on one agent.

2. **Local-first, open source architecture:** Local-first means no privacy concerns with proprietary code being sent to a cloud. Open source builds trust and community — especially in the developer tools market where transparency is valued. The Rust backend is a credibility signal for performance and correctness.

3. **End-to-end workflow (Plan to Prompt to Review):** Competitors that address only part of the workflow (task creation, or code review, but not the full loop) leave developers stitching together multiple tools. Vibe Kanban's end-to-end coverage is a retention driver.

4. **30,000 active users:** This is a real community signal. In developer tools, word-of-mouth within technical communities (Hacker News, Reddit, Discord servers) drives the fastest adoption cycles. 30,000 users represents a foundation for community-driven growth.

---

## 6. Customer Profile

**Primary user:** Individual professional developers who have adopted AI coding agents and are running 2+ parallel sessions. This persona is a power user of tools like Claude Code, Codex, or Cursor, works across complex multi-file codebases, and is experiencing the planning/review bottleneck personally.

**Team buyer:** Small engineering teams (2-10 developers) at startups or scale-ups who want to standardize their agentic development workflow. The team size range targeted by the Pro tier (2-49 users) reflects this.

**Enterprise buyer:** Larger engineering organizations (50+ developers) looking to scale AI-assisted development across teams. Enterprise features (SSO/SAML, SLA) indicate readiness to serve this segment.

**Community characteristics:** Developer tool users who are early adopters — technically sophisticated, opinionated about their workflow, active in developer communities. This segment influences broader developer adoption patterns and is a high-value reference customer.

---

## 7. Business Model and Pricing

Pricing tiers are publicly disclosed:

**Free:** For individual users. 1 user, core features, community support. Drives acquisition — the npx vibe-kanban install is frictionless.

**Pro:** For teams of 2-49 users. All core features plus 99.5% SLA and Discord support. Pricing not disclosed publicly but likely in the 5-0/user/month range based on comparable developer tools.

**Enterprise:** For 50+ user organizations. Adds SSO/SAML, 99.9% SLA, dedicated Slack channel. Custom pricing.

**Business model thesis:** Land with individual developers via free tier — convert teams when they want collaboration and reliability guarantees — expand to enterprise when organizations standardize on the tool. This is the canonical bottom-up developer tool motion.

**Revenue considerations:** With 30,000 active users and a freemium model, conversion rate to paid is the critical unknown. Developer tools historically see 2-8% free-to-paid conversion, suggesting 600-2,400 potential paying users from the current base. The open source nature (GitHub: bloopai) creates a contribution flywheel but limits the ability to gate features aggressively.

---

## 8. Competitive Landscape

Vibe Kanban competes in two intersecting spaces: AI coding agent orchestration and developer project management.

**Direct AI agent workflow tools:**
- **Windsurf (Codeium):** IDE with built-in agent features, not a separate orchestration layer.
- **Claude Code's built-in task features:** Anthropic could extend Claude Code with native parallel session management — a threat from the agent provider itself.
- **tmux + Claude Code as the default:** The free alternative that most developers currently use. Competing against "do nothing" is often the hardest competition.

**Adjacent competition:**
- **Linear:** Leading developer task management tool. Not AI-agent-native, but deeply embedded in engineering workflows. Could add agentic features.
- **GitHub Projects + Copilot Workspace:** Microsoft/GitHub has both the distribution (GitHub) and the agent capability (Copilot). GitHub Copilot Workspace is an early version of this vision — not yet a parallel orchestration tool, but the long-term competitive threat.
- **Replit Agent:** All-in-one environment where the orchestration is embedded — different from Vibe Kanban's bring-your-own-agent approach.

**Pivot context:** The blog post "Goodbye bloop" (April 10, 2026) notes that bloop — the prior company — is shutting down and the project is going open source. The former bloop product was an AI-powered code search and understanding tool. Vibe Kanban is the pivoted product. This pivot history is important: the team has demonstrated willingness to change direction when the original product was not working.

---

## 9. Expansion Path

**Near-term:** Drive conversion from free to Pro by building features that are team-native rather than individual — shared boards, comment threads, team activity views. The gap between the free (single user) and Pro (2-49 users) tiers should be meaningful enough to convert teams without being confusing.

**Medium-term:** Expand integrations beyond coding agents to the full developer workflow — native GitHub/GitLab integration for PR creation and tracking, CI/CD status visibility within the board, and deeper integration with the specific agents (Claude Code, Codex) beyond simple dispatch.

**Long-term:** The agentic development workflow will eventually extend beyond code — to testing, deployment, monitoring, and incident response. A workflow tool that captures the planning and review layer of code generation has a natural expansion path into the full lifecycle of software delivery.

**Community as distribution:** The open source model and the "Vibe Guide" (best practices content) are early signals of a community-first strategy. If Vibe Kanban can become the place where the developer community shares knowledge about working with coding agents, the community becomes a self-sustaining distribution channel.

**Potential acquisition:** GitHub (Microsoft), Linear, or an AI coding agent company could find Vibe Kanban attractive as an acquisition to accelerate their own workflow tooling. The 30,000 active user base is a meaningful distribution asset.

---

## 10. What Is Missing from Public Data

- **Bloop shutdown details:** The April 2026 blog post says "Goodbye bloop" — the original company is shutting down and the project is going open source. It is unclear whether Vibe Kanban is a separate commercial entity, whether it was spun out before the shutdown, or whether the shutdown post refers to the old product while Vibe Kanban continues as the going concern.
- **Revenue from the Vibe Kanban product:** No MRR or ARR figures are disclosed. With 30,000 active users and a freemium model, the revenue profile is unknown.
- **Free-to-paid conversion rate:** The most important commercial metric for a freemium developer tool.
- **Agent integration depth:** The tool integrates with Claude Code and Codex. The technical depth of these integrations — whether it is shallow (launching sessions) or deep (reading agent state, interrupting sessions, capturing structured output) — is not clear from public sources.
- **Churn:** Are the 30,000 active users sticky users who return daily/weekly, or are they people who tried the product once? The distinction matters enormously.
- **Competitive differentiation against the most natural alternative (tmux + Claude Code):** What is the measured productivity improvement that converts skeptical developers?

---

## 11. Founder Interview Questions

1. The "Goodbye bloop" blog post in April 2026 says the company is shutting down and the project goes open source. Is Vibe Kanban a separate legal entity from bloop, or is this the same company pivoting? What is the corporate structure, and what happened to bloop's investors and employees?

2. You have 30,000 active users and 100,000 PRs created — those are real numbers. What does "active" mean here (daily, weekly, monthly?), and what is your free-to-paid conversion rate? What is your current MRR?

3. Claude Code's team at Anthropic could build native parallel session management and a review interface into Claude Code itself. How do you think about that competitive risk, and what is your relationship with Anthropic?

4. Your product is agent-agnostic by design, integrating with Claude Code, Codex, Gemini CLI, and others. What does "integration" actually mean technically — are you launching subprocesses, reading structured output, calling APIs, or something else? How deeply embedded are you into each agent's execution model?

5. The Vibe Guide is a thoughtful piece of content about how to work with AI coding agents. Is this purely a marketing asset, or is there a strategy to build a community around best practices that becomes a distribution moat? How are you thinking about community as a business asset?

6. You are open source (GitHub: bloopai). What is the split between the open source codebase and the commercial product — what features are commercial-only, and is the gate meaningful enough to drive paid conversions without alienating the open source community?

7. The npx vibe-kanban install is frictionless. What happens after install — what is the average time-to-value for a new user, and at what point do developers experience a clear "this is better than my current workflow" moment?

8. You have a 10-person team. What is the functional breakdown — engineering versus product versus GTM — and given the April 2026 bloop shutdown context, is this the full bloop team or a subset?

9. Local-first architecture is a trust signal for enterprise developer tools. What does the collaboration model look like — how does a team share a Vibe Kanban board if all state is local-first? What is the cloud component, and what data does it handle?

10. Three years from now, what does the winning scenario look like — are you an independent company at 0M+ ARR, an acquisition by GitHub/Linear/Anthropic, or something else? What is the path to each of those outcomes, and which do you believe is most likely?
