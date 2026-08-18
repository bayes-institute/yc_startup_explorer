# Herdr — VC Investment Memo

**Company:** Herdr
**Batch:** YC Fall 2026 (F26)
**Stage:** Pre-seed / YC
**Sector:** AI Infrastructure / Developer Tools
**Location:** Ankara, Turkey
**Founder:** Can Celik (solo)
**Team Size:** 1

---

## 1. Industry Reality and Underlying Pain

The transition from human-assisted AI to multi-agent autonomous AI development has created an infrastructure gap that no existing tool was designed to fill. In 2024-2026, the dominant workflow for AI-assisted software development shifted from a developer asking an AI coding assistant one question at a time to a developer running multiple autonomous coding agents in parallel — agents that are assigned tasks, execute them over hours or days, make API calls, run tests, write files, and require periodic human review only when they encounter a decision they cannot resolve themselves.

This is a qualitatively new computing paradigm, and the infrastructure it requires is qualitatively different from what exists. The current developer toolchain was built for a world where a human sits at a terminal and interacts synchronously with a single process. When a developer runs four coding agents simultaneously — each with its own terminal session, each working on a different repository branch, some mid-task and some blocked — the existing infrastructure fails in predictable and costly ways:

**The disconnection problem:** If the developer closes their laptop, the terminal session dies and the agent work is lost or interrupted. SSH connections drop. Remote server sessions time out. The physical dependency between the developer active session and the agent work is a design flaw that the current toolchain has no remedy for.

**The attention allocation problem:** A developer running four agents across three projects has no unified view of which agents need attention right now, which are making good progress, and which are stuck. The state of each agent is visible only inside its own terminal window. There is no system of record for multi-agent work.

**The portability problem:** An agent running on a developer laptop cannot be observed or redirected from their phone or a different machine. The work is physically tied to a specific device and session.

These problems compound as agent count grows. A developer running one agent can manage these limitations manually. A developer running ten agents simultaneously — an increasingly common pattern among early adopters — cannot.

---

## 2. Why This Problem Deserves a Company Now

**Multi-agent development reached the adoption threshold in 2025-2026.** Claude Code, Cursor, Devin, and similar tools have crossed the quality threshold where developers routinely run autonomous coding agents for meaningful tasks. The pain of managing multiple agents simultaneously has become acute enough that developers are actively complaining about and hacking around it. Herdr 25K GitHub stars and 340K downloads in four months confirm that demand exists at scale.

**The problem is infrastructure, not application.** Infrastructure problems are better solved by dedicated infrastructure companies than by the agent providers themselves. Claude Code, Cursor, and Devin are competing on agent intelligence and workflow; none of them have an incentive to build a neutral multi-agent runtime that works across all providers. A neutral open-source runtime is the category-defining product.

**The open-source moment:** The 500+ community plugins in the first month indicate that Herdr hit a developer community inflection point. Developer communities exhibit strong network effects — documentation, integrations, and community knowledge compound rapidly. The Apache-2.0 license signals a commitment to open development that generates community trust and makes Herdr the natural coordination layer for the multi-agent ecosystem.

**Solo founder, terminal-native:** Can Celik background building AI-assisted ultrasound technology and leading AI teams in fintech means he has experienced the multi-agent management problem firsthand before building the solution.

---

## 3. What Customers Did Before

Before Herdr, developers managing multiple coding agents used a combination of:

**tmux / screen:** Terminal multiplexers that allow multiple terminal sessions to persist after disconnection. Powerful but require manual session management, provide no unified view across agents, and have no concept of agent state (working, blocked, done) as a structured abstraction.

**Remote servers:** Running agents on always-on cloud machines via SSH. Mitigates the laptop-close problem but requires the developer to manage their own server infrastructure, introduces SSH reliability dependencies, and still provides no unified attention queue.

**Manual terminal juggling:** Most developers running 2-4 agents simply keep multiple terminal windows open and context-switch manually. This works at low agent counts but does not scale.

**Agent-specific dashboards:** Some agent providers (Devin, Claude.ai) offer web interfaces for monitoring running agents. These are agent-specific — they only show agents running within their own system — and do not provide a cross-provider view or control plane.

None of these approaches provide the combination of: session persistence independent of device state, cross-provider multi-agent visibility, an attention queue based on agent state, and a client-agnostic access model (terminal, phone, SSH).

---

## 4. Product Mechanics

Herdr operates as a background server that owns agent terminal sessions independent of client device state:

**Agent Runtime:** A persistent background server runs on the developer machine (or a cloud instance) and maintains terminal sessions even after the client disconnects. The work lives in the server, not the client. When the developer laptop closes, the agents keep running. When the developer reconnects — from any device, via any client — the sessions are live and observable.

**Multi-Agent Attention Queue:** The runtime detects each agent running across all projects and constructs a unified state view: working, blocked, or done. The developer attention queue surfaces only the agents that need action. This is the core UX innovation — instead of context-switching across N terminal windows, the developer sees a ranked queue of what needs human input right now.

**Client-Agnostic Access:** The architecture treats every interface as a view into the runtime state. The bundled terminal UI, SSH from another machine, and mobile access all show the same live agent state. Closing one client and opening another does not interrupt work — it is merely a view change.

**Plugin Marketplace:** An ecosystem of community-contributed plugins (500+ in month one) extends the runtime for specific use cases. The CLI and socket API allow programmatic control, enabling developers to automate agent orchestration beyond what the default UI supports.

**Platform:** Available on macOS, Linux, and Windows (beta). Installation via curl script (curl -fsSL https://herdr.dev/install.sh | sh). Apache-2.0 licensed runtime.

---

## 5. Key Wedge and Differentiation

Herdr wedge is the combination of open-source distribution and infrastructure-layer positioning:

**Open-source community trust:** By licensing the runtime under Apache-2.0, Herdr is not asking developers to trust a closed vendor with their agent infrastructure. Open-source is the right license for infrastructure that developers will route their entire AI development workflow through.

**Provider agnosticism:** Herdr works across Claude Code, Cursor, Devin, and other coding agents. This is the neutral runtime position — Herdr is to coding agents what Docker is to containers or tmux is to terminal sessions, but designed specifically for the multi-agent AI workload.

**Network effects from the plugin marketplace:** 500 community plugins in month one indicates a flywheel is forming. Each new plugin makes Herdr more capable for the developer who needs that specific integration. As the plugin count grows, Herdr becomes increasingly difficult to replicate from scratch by a new entrant.

**25K GitHub stars in 4 months:** GitHub stars are an imperfect metric but a useful signal of developer community awareness. 25K stars in 4 months places Herdr among the fastest-growing developer tools of 2026.

---

## 6. Customer Profile

**Primary user:** Software engineers running 2+ coding agents simultaneously as a regular part of their development workflow. In 2026, this describes a significant and growing share of professional developers at technology companies.

**Secondary user:** Developer teams that run agents on shared infrastructure — CI/CD pipelines, shared remote machines, team-managed cloud instances. The team use case expands the value of the attention queue from my agents to our agents, with shared visibility into the team AI-assisted development work.

**Characteristics:** High technical sophistication (comfortable with CLI, tmux, SSH), high investment in AI-assisted development tooling, terminal-native workflow, willing to adopt open-source tools without enterprise procurement.

**Enterprise developer:** Large technology companies (50+ engineers using coding agents) represent an enterprise opportunity where shared runtime infrastructure, centralized logging, and security compliance become purchase drivers.

---

## 7. Business Model and Pricing

Herdr Apache-2.0 open-source core creates a classic open-core business model opportunity:

**Free open-source runtime:** The core runtime, CLI, and plugin API remain open-source and free. This drives adoption and community growth, maximizes the plugin ecosystem, and establishes Herdr as the standard multi-agent runtime.

**Commercial cloud tier (likely):** Cloud-hosted agent infrastructure — running agents on Herdr-managed servers rather than the developer own machine — is the natural commercial expansion. A developer who wants agents to run independently of any local machine would pay for always-on cloud compute managed by Herdr.

**Enterprise tier (likely):** Team-wide visibility, centralized logging, access controls, SSO integration, SLA guarantees, and security compliance features that enterprise engineering teams require. Enterprise developer tooling is priced at $15-50/seat/month for comparable tools (Cursor at $40/month, GitHub Copilot at $19/seat).

**Marketplace revenue (speculative):** As the plugin marketplace matures, a revenue share on premium commercial plugins is a potential model.

**Current state:** At team size 1 and YC funding stage, Herdr is likely pre-revenue or very early in a freemium ramp.

---

## 8. Competitive Landscape

**tmux / screen:** The de facto existing solution. Herdr is a purpose-built replacement with agent state awareness, but tmux has 30+ years of muscle memory in the developer community.

**Agent provider dashboards (Devin, Claude.ai, Cursor):** Each agent provider is building monitoring and management UI for their own agents. These are provider-locked and do not provide the cross-provider neutral runtime position.

**Tmuxinator / session managers:** Tools that manage tmux configurations and session restoration. More sophisticated than raw tmux but still not agent-aware.

**Warp, Wave (terminal replacements):** Modern terminal emulators with collaboration and AI features. They compete on the client experience but do not solve the server-side persistence and multi-agent management problem.

**Future competitive risk:** If Claude Code, Cursor, or a major IDE (VS Code, JetBrains) builds native multi-agent session persistence and cross-agent attention management, that directly competes with Herdr core value proposition. This is the existential competitive risk.

**Moat:** Open-source community adoption and plugin ecosystem lock-in are Herdr primary defenses.

---

## 9. Expansion Path

**Phase 1 (Current):** Establish Herdr as the open-source standard for multi-agent runtime management. Apache-2.0 license, single-line install, and community plugin marketplace are the mechanisms.

**Phase 2:** Introduce cloud-hosted runtime infrastructure. A Herdr Cloud where agents run on managed infrastructure eliminates the local machine dependency entirely and creates the first commercial revenue stream.

**Phase 3:** Enterprise runtime management. A team-facing product with centralized visibility, access controls, and compliance features. This is where the revenue becomes material.

**Phase 4:** Agent orchestration layer. As Herdr accumulates data about which agent tasks succeed, fail, take too long, or require human intervention, the runtime becomes a foundation for intelligent agent orchestration — routing tasks to the right agent type, predicting when an agent needs help, and coordinating multi-agent workflows automatically.

**Adjacent expansion:** Security and compliance logging (regulated industries need audit trails of what AI agents did), cost management (tracking and optimizing cloud compute costs across agents), and agent marketplace (connecting developers with specialized agents for specific tasks).

---

## 10. What Is Missing from Public Data

- **Revenue model confirmation:** Herdr is pre-revenue or very early stage. The commercial model — specifically how open-source converts to paying customers — is not established.
- **Solo founder risk:** Can Celik is a solo founder with a team size of 1. Technical execution risk is low (the product works and has 340K downloads), but organizational scale is a critical question.
- **Enterprise readiness:** The current product is CLI-first and developer-native. Whether and how quickly Herdr can build the enterprise features (access controls, SSO, audit logs) is unknown.
- **Monetization conversion rate:** What percentage of 340K download users will convert to a paid tier? Developer tools have notoriously low conversion rates (typically 1-5% of free users pay).
- **Retention and engagement:** Are users running Herdr daily, or is it installed and forgotten?
- **Agent provider relationships:** Do the major agent providers (Anthropic, Cursor, Cognition/Devin) view Herdr as a partner or a competitor?
- **Geographic considerations:** Operating from Ankara, Turkey affects US enterprise sales motion and fundraising dynamics.

---

## 11. Founder Interview Questions

1. You hit 25K GitHub stars and 340K downloads in four months with a solo team. Walk me through how this happened — was it a specific launch, word of mouth in the developer community, or something else, and how repeatable is that growth mechanism?

2. The 500-plugin milestone in month one is striking. Who is building these plugins — is it a handful of power users or a broad community, and what are the most popular plugin use cases?

3. Open-source infrastructure tools face a classic conversion challenge: the majority of users never pay. What is your commercial model and what conversion rate are you targeting from the free download base to a paid tier?

4. The existential competitive risk is that Anthropic, Cursor, or Microsoft builds native multi-agent session persistence into their agent or IDE. How do you think about that scenario, and what does Herdr moat look like if a major provider solves the persistence and attention problem within their own ecosystem?

5. You are a solo founder with a team size of 1. What does the first hire look like, what function do they fill, and what is the YC capital being deployed toward in the next 6 months?

6. The agent providers (Claude Code, Cursor, Devin) are your distribution partners — developers who are already using those tools are your users. Have you had direct conversations with those teams about the relationship between Herdr and their products, and how do they view you?

7. Your background is in AI-assisted ultrasound technology and fintech AI teams. What specifically in that experience led you to identify the multi-agent management problem, and did you build Herdr originally to solve your own problem or did you discover it through user research?

8. Herdr value proposition depends on developers running 2+ agents simultaneously. What percentage of developers today actually do this, and what is your projection for how quickly that behavior spreads through the developer community in 2026-2027?

9. The Apache-2.0 license signals a commitment to open-source. Where is the boundary between the open-source runtime and the commercial product — what specifically would be in a paid tier that would not be open-sourced?

10. You are based in Ankara, Turkey. Given that the largest developer communities, enterprise buyer relationships, and investor networks are concentrated in San Francisco and New York, what is your plan for building the relationships necessary to establish Herdr as the enterprise-standard multi-agent runtime?
