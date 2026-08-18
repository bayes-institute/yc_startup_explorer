# Investment Memo: Manaflow (cmux)

**Batch:** S24 | **Stage:** Early | **Team:** 2 founders, 3 total | **Location:** San Francisco
**Website:** https://www.cmux.com | **Category:** Developer Tools / AI Infrastructure

---

## 1. Industry Reality and Underlying Pain

Software development has undergone a structural shift. AI coding agents -- Claude Code, Codex, Gemini CLI, Aider, OpenCode -- are no longer experimental toys; professional engineers routinely run multiple agents simultaneously against different tasks, branches, and codebases. The terminal, unchanged in its core architecture for decades, was designed for a single human issuing sequential commands. It was not designed to manage a fleet of AI processes that operate asynchronously, produce verbose output, spawn subagents, run servers, and require human intervention at unpredictable moments.

The practical consequence is chaos. A developer running three Claude Code sessions plus a development server and a test runner across four terminal windows has no native way to know which process needs attention. Notifications do not exist at the terminal layer. Context is lost whenever windows are switched. Subagents spawned by a primary agent become invisible background processes. The cognitive overhead of tracking concurrent AI work sessions is high enough that engineers frequently either serialize what could be parallelized or miss agent prompts for minutes at a time.

This is not a marginal inconvenience. As AI-assisted development becomes the default mode of production engineering, the terminal inability to represent concurrent agentic workloads is a first-order productivity bottleneck.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged in 2024 to make this the right moment.

First, AI coding agents crossed a capability threshold. The 2024 generation of agents autonomously writes code, runs tests, reads files, and makes multi-step decisions over minutes-long work sessions. This changed the nature of the terminal from a sequential command interface to an asynchronous process manager.

Second, Mitchell Hashimoto released libghostty as an open library, providing a GPU-accelerated, native macOS rendering engine that new terminal projects could build on without rewriting the hard parts. This dramatically lowered the cost of building a high-quality terminal application.

Third, the population of power users running multiple concurrent AI agents reached a critical mass. The testimonials in cmux's community section -- from the creator of Ghostty, the creator of Dagster (GraphQL co-creator Nick Schrock), a director of research at Google DeepMind -- are evidence that the early adopter curve has been crossed within a highly influential engineering community.

The window for a terminal built specifically for agentic workflows is open now because the agents arrived before the tooling.

---

## 3. What Customers Did Before

Before cmux, engineers working with multiple AI coding agents relied on inadequate prior approaches.

**iTerm2 or Ghostty with manual window management.** Engineers opened multiple terminal windows or tabs and switched between them to check status. There was no notification system, no sidebar visibility into what each session was doing, and no way to know which process had produced output without switching to it.

**tmux inside a terminal.** Power users could multiplex terminal sessions, but tmux requires prefix keys, a text-based UI, and significant configuration investment. It has no GUI layer, no native notification system, and no in-app browser.

**Warp.** A well-funded terminal startup that added collaboration and AI features but did not redesign the architecture around concurrent agentic sessions. The model remains fundamentally single-session with AI layered on top.

None of these prior solutions treated the terminal as a process manager for AI agents.

---

## 4. Product Mechanics

cmux is a native macOS terminal application built in Swift and AppKit on top of libghostty for rendering. Its architecture differs from conventional terminals in two fundamental ways: it treats each workspace as a named context organized by git branch and working directory, and it has a first-class notification system that surfaces when any process requires human attention.

Core features: vertical tab sidebar displaying git branch, working directory, running ports, and notification status for each workspace; notification rings tied to OSC 9/99/777 escape sequences that coding agents like Claude Code emit natively; split panes within each workspace; an in-app browser pane with a scriptable API enabling agents to navigate, snapshot DOM, click, type, evaluate JavaScript, and read network activity; a CLI and Unix socket API for full programmability; session restore across restarts including agent sessions; iOS companion app in TestFlight beta; native Claude Code teams and multi-model orchestration support where subagents appear as native panes; SSH and remote tmux attachment; and a skills system for reusable agentic workflows.

The product is GPL-licensed and free. A Founders Edition provides early access to cmux AI, the iOS app, and Cloud VMs.

---

## 5. Key Wedge and Differentiation

The wedge is the notification and visibility layer for concurrent agent sessions. No other terminal application natively represents what multiple AI processes are doing, which ones need attention, and which ones have completed -- without requiring the developer to manually check each window.

Differentiation compounds through three elements. The libghostty foundation means cmux inherits GPU acceleration and respects existing Ghostty configuration, reducing switching friction. The in-app browser with agent API is unique in the terminal space -- agents can programmatically control the browser and verify web output, a workflow that requires context-switching between multiple applications in every competing setup. The community flywheel from endorsements by Mitchell Hashimoto, Nick Schrock, and Edward Grefenstette generates organic reach in a demographic where tool recommendations carry disproportionate weight.

---

## 6. Customer Profile

**Primary:** Professional software engineers at startups and technology companies who have adopted AI coding agents as a primary development workflow tool and are running multiple agent sessions concurrently. These users have committed to terminal-based AI coding rather than IDE-embedded tools.

**Secondary:** Engineering teams adopting Claude Code teams or multi-agent orchestration frameworks where visibility into subagent activity is operationally important.

Currently macOS-only, concentrating the user base in US and Western Europe technology markets. Community testimonials in Korean, Japanese, Chinese, Turkish, German, Russian, Spanish, and Portuguese indicate meaningful international organic adoption.

The ideal early customer is a staff or principal engineer at a Series A-C startup, a heavy Claude Code or Codex CLI user, previously on Ghostty or iTerm2, running three or more concurrent terminal sessions daily.

---

## 7. Business Model and Pricing

The current model is free and open-source under GPL. Revenue generation is nascent through Founders Edition, which provides early access to cmux AI, the iOS app, and Cloud VMs. Pricing is not publicly listed.

The implied commercial roadmap is cloud services built on top of the free terminal. cmux AI is likely an in-terminal AI coordination layer across visible sessions. Cloud VMs offer managed remote compute where agents run persistently. The iOS app could become a paid tier for mobile terminal management.

This mirrors the open-source commercialization pattern of HashiCorp, Grafana, and GitLab: free developer adoption followed by infrastructure and managed services monetization. The GPL license creates a copyleft moat against commercial forks. Unit economics are not disclosed.

---

## 8. Competitive Landscape

**Ghostty:** Spiritual predecessor using the same rendering engine. Creator publicly endorses cmux, practically eliminating direct competition. cmux adds GUI workflow management that Ghostty deliberately excludes.

**iTerm2:** Dominant macOS terminal for years. Feature-rich but not designed for agentic workflows. Free and open-source, unlikely to invest significantly in this direction.

**Warp:** Best-funded terminal startup at approximately $73M raised. Has AI features but did not redesign around concurrent agent sessions. The most credible future competitor if it pivots toward agentic orchestration.

**Cursor and VS Code terminal:** IDE-embedded, lack session management and browser integration. Serve a different primary workflow preference.

**tmux combinations:** High setup cost, no GUI notifications, no browser integration.

**Tabby, Hyper, Zellij:** Other terminal projects without agentic design focus or comparable community momentum.

---

## 9. Expansion Path

**Near-term:** macOS to Linux and Windows. A current waitlist for non-macOS builds indicates pent-up demand. Platform expansion significantly widens the addressable market.

**Medium-term:** Cloud VMs as the primary revenue driver. Long-horizon agentic tasks benefit from remote compute that stays alive independently of the developer laptop. cmux remote tmux attachment architecture positions it naturally for managed cloud workspaces.

**cmux AI:** Likely involves AI-native orchestration across all sessions visible in cmux -- routing tasks, summarizing agent output, or coordinating multi-agent pipelines at the terminal layer.

**Enterprise and team features:** Team-level visibility into agent sessions, shared workspaces, and audit logs become valuable as AI coding agents are adopted organization-wide.

**Skills ecosystem:** The open skills collection is an early platform play. A growing library creates a network effect where contributions increase platform value for all users, potentially evolving into a managed marketplace.

---

## 10. What Is Missing from Public Data

Revenue and monetization metrics are entirely absent; Founders Edition pricing is unlisted and conversion rate from free to paid is unknown. Daily and monthly active user counts are not disclosed. Retention and activation data are unavailable. cmux AI product details are referenced but not described mechanically. Cloud VM offering specifics including pricing and usage are not disclosed. The division of responsibilities between Austin Wang and Lawrence Chen is unclear. Any enterprise pipeline or team-level adoption data is absent.

---

## 11. Founder Interview Questions

1. What is the current size of the active cmux user base, what does weekly retention look like, and at what point in the funnel do users who try cmux most commonly drop off?

2. Founders Edition is described as providing early access to cmux AI and Cloud VMs -- what specifically is cmux AI, how does it work mechanically, and is there revenue or usage data from the cohort that has purchased Founders Edition?

3. The GPL license creates a copyleft moat but restricts certain commercial distribution models -- was GPL chosen deliberately over AGPL or a dual-license model, and how does the licensing strategy interact with your monetization roadmap?

4. Warp has raised over $70M -- if Warp ships a product specifically designed for agentic workflows with notification management and in-app browser support in the next 12 months, what is cmux's durable competitive advantage?

5. The current product is macOS-only -- what is the timeline and technical approach to Linux and Windows support, and what share of your potential users are currently blocked by platform availability?

6. Cloud VMs for persistent agent compute is the most obvious enterprise monetization path -- have you had enterprise conversations, and what would make an engineering team pay for managed compute through cmux rather than spinning up their own cloud instances?

7. Austin's background spans Physics at Yale, NASA JPL, and Chess.com -- how does that map to what you are building now, and what technical or business skills are you actively missing on the founding team?

8. The skills system is an early platform play -- how many skills exist today, what is usage like, and do you see this as a community flywheel or a foundation for a managed marketplace with commercial potential?

9. What is the YC funding being used for specifically, and what milestone or metric would represent a clear indication that cmux has crossed from enthusiast adoption to durable mainstream developer-tool usage?

10. The iOS companion app is in beta -- what is the actual use case driving engineers to manage terminal sessions from a phone, and is that a genuine product bet or a feature that exists because it was technically interesting to build?
