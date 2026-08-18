# Investment Memo: Superset

**Batch:** P26 | **Stage:** Pre-Seed | **Location:** San Francisco | **Team:** 3
**Website:** https://www.superset.sh | **GitHub:** https://github.com/superset-sh/
**YC Partner:** Nicolas Dessaigne

---

## 1. Industry Reality and Underlying Pain

The transition from single-session AI coding assistants to parallel multi-agent development workflows is happening faster than the tooling infrastructure that supports it. Claude Code, Codex, Cursor, and similar CLI-based coding agents have crossed a threshold where engineers trust them to complete substantial tasks autonomously -- not just autocomplete but full feature implementation, refactoring, and bug fixing. The consequence is a new bottleneck: the sequential constraint.

The default workflow for an engineer using an AI coding agent is: start a task, wait for the agent to complete (often 5-30 minutes for meaningful tasks), review the output, start the next task. This is wasteful. The engineer's attention is the scarce resource, not the agent's compute. An engineer who could supervise 5-10 parallel agents simultaneously would multiply their throughput by 5-10x -- but the tooling to do this does not exist natively in any coding agent today.

The specific friction points are: (1) agents running in the same local environment step on each other's file changes, creating merge conflicts; (2) switching context between multiple running agent sessions requires navigating multiple terminal windows or IDE instances; (3) reviewing and merging agent output requires additional steps in the development workflow. These are solvable infrastructure problems, and Superset is solving them.

## 2. Why This Problem Deserves a Company Now

The problem is new enough that it did not exist in meaningful form 18 months ago. AI coding agents capable of running autonomous multi-minute tasks at acceptable quality became widely available in 2024-2025. The tooling problem is a direct consequence of adoption reaching critical mass.

The timing argument:
- Engineer behavior is changing faster than IDE tooling is adapting. Terminal-first AI agents (Claude Code, OpenCode) are growing rapidly because they offer more autonomy than IDE copilots. Superset is positioned as the native orchestration layer for this emerging category.
- The "software factory" framing -- where a single engineer oversees an assembly line of AI agents rather than writing code directly -- is becoming aspirational practice for early adopters.
- Open-source or source-available distribution at the IDE layer has a proven track record: VS Code, Cursor, and Zed all won developer mindshare through open distribution before monetizing.

User testimonials ("I have done all my work in Superset since Dec 26," "if you're not using Superset, you're getting left behind in 2026") are qualitative signals of genuine behavioral change, not just trial usage.

## 3. What Customers Did Before

Before Superset, engineers who wanted to run parallel AI coding tasks had no good options:

- **Multiple terminal windows:** The naive approach -- open four terminals, run four Claude Code sessions. This fails because all agents share the same working directory, creating file conflicts when agents modify overlapping files.
- **Multiple IDE instances:** Running Cursor or VS Code in multiple windows for separate tasks. Heavyweight, does not isolate file changes, and creates the same conflict problem.
- **Manual worktree management:** Advanced git users can manually create and manage git worktrees to isolate branches, then run separate agents in each worktree. This works but requires significant git expertise and a non-trivial setup burden per task.
- **Sequential usage:** Most engineers simply used AI coding agents sequentially -- start a task, wait, review, start the next. This wastes significant time.
- **Warp terminal with AI features:** User testimonials reference switching from Warp to Superset, suggesting Superset competes at the level of developer terminal/workflow infrastructure.

## 4. Product Mechanics

Superset's core product is an orchestration layer for parallel AI coding agents:

**Task initiation:** The engineer describes a task. Superset spins up a new Git worktree -- an isolated copy of the repository on a clean branch -- for that task. Each task runs in total isolation without shared file state.

**Agent execution:** Superset launches a CLI-based coding agent (Claude Code, OpenCode, Cursor, or any CLI tool) inside the isolated worktree. Multiple tasks run simultaneously, each with its own agent, its own branch, and its own file system state.

**Monitoring and attention routing:** Engineers can see the status of all running agents in a unified view and jump to any task that needs human input. The design treats the engineer as a supervisor rather than an active coder.

**Review and merge workflow:** When an agent completes a task, the engineer reviews the changes in the Superset interface, can open the worktree in their preferred IDE (VS Code, Cursor, Xcode, JetBrains, or terminal) with one click, and can commit, push, and open PRs without leaving the app.

**Agent agnosticism:** Superset explicitly does not require a specific agent. It works with any CLI-based coding tool and allows switching between agents.

## 5. Key Wedge and Differentiation

The wedge is **eliminating the sequential constraint for AI coding agents through git worktree isolation.** This is technically clean (git worktrees are a standard git feature, not a proprietary hack), immediately understandable to engineers, and solves a problem that becomes more painful the more the engineer adopts AI coding agents.

Differentiation:
- **Agent agnosticism:** By supporting Claude Code, OpenCode, Cursor, and any CLI agent, Superset avoids being perceived as a platform play by any single AI coding company.
- **Source-available code:** The GitHub repository and source-available license allow technical buyers to audit the code and avoid vendor lock-in anxiety.
- **Multi-founder YC pedigree:** Three founders who have each co-founded YC-backed companies (Onlook W25, Untether Labs YC W23, Adam W25, BioGlyph) bring pattern recognition about developer tooling adoption.
- **Tens of thousands of engineers:** The company describes its desktop app as "loved by tens of thousands of engineers" -- early evidence of organic distribution and genuine pull demand.

## 6. Customer Profile

Primary customer today: individual software engineers and small engineering teams (1-10 engineers) who are already heavy AI coding agent users and want to maximize throughput. These are technically sophisticated early adopters who are quick to adopt new workflow tools.

Secondary target: engineering teams at startups and scaleups (10-100 engineers) who want to institutionalize AI-assisted development workflows.

Long-term enterprise customer: platform engineering teams at larger companies building internal AI-assisted development infrastructure.

## 7. Business Model and Pricing

No pricing is publicly disclosed. Developer tools with this profile typically follow a freemium model:

- **Free tier:** Individual use, limited concurrent agents or worktrees, core features.
- **Pro/Team tier:** Higher concurrency, team collaboration features, shared task history, enterprise authentication.
- **Enterprise tier:** SSO, audit logs, compliance features, custom integrations, admin controls.

Comparable products: Cursor charges approximately $20/month for individual, $40/month for team, enterprise custom. Superset's pricing will likely be anchored near Cursor's given that engineers already pay for coding agents separately.

## 8. Competitive Landscape

- **Cursor, Windsurf, VS Code + GitHub Copilot:** IDEs with embedded AI copilots, not agent orchestration platforms. They compete for the engineer's "home base" but do not address parallel agent execution. Superset opens worktrees in Cursor or VS Code, making them partially complementary.
- **Warp terminal:** A feature-rich developer terminal with AI capabilities. User testimonials reference switching from Warp to Superset.
- **GitHub (Copilot Workspace, coding agent features):** GitHub has announced agent-based features that could include parallel task execution. As the owner of the repository layer, GitHub has a structural advantage but has historically been slow to ship developer workflow innovations.
- **Devin, SWE-agent, OpenHands:** Fully autonomous coding agents that do not require human supervision for each task. Complementary in the near term (Superset could orchestrate them) but a potential future substitute if autonomous agents become reliable enough.

## 9. Expansion Path

**Near-term:** Grow the individual engineer base through the source-available product and community. Convert the tens of thousands of users to paid subscriptions and gather product intelligence about the most-used workflows.

**Medium-term:** Build team and organization-level features (shared task queues, agent performance analytics, team-level worktree management) and introduce a paid team tier. The transition from individual tool to team infrastructure is the key monetization unlock.

**Long-term:** The "software factory" vision points toward a cloud-hosted or mobile-accessible orchestration layer where agents run independently of the developer's machine. This would expand Superset from desktop-only to a persistent background service.

The parallel agent model eventually extends beyond code to any complex multi-task workflow: design generation, documentation, test writing, deployment verification.

## 10. What Is Missing from Public Data

- Exact user count and growth rate: "tens of thousands" is a wide range. The difference between 10,000 and 100,000 active users is significant.
- Paid subscriber count and conversion rate from free to paid: if the product is source-available with no current pricing, monetization has not yet been demonstrated.
- Retention data: how many users who download the desktop app are still using it 30/60/90 days later?
- Technical scalability: running 100+ concurrent agents is a significant compute and orchestration challenge. How does Superset manage resource allocation across parallel agents on a single developer machine?
- Competitive intelligence on GitHub's roadmap for Copilot Workspace, which is the most direct and well-resourced potential competitor.

## 11. Founder Interview Questions

1. You describe the desktop app as "loved by tens of thousands of engineers." Can you give actual numbers -- monthly active users, weekly active users, and month-over-month growth since launch? What percentage of those users have the app as their primary development environment versus an occasional supplementary tool?

2. The three founders each co-founded different YC companies before this one (Onlook, Untether Labs/Adam, BioGlyph). How did you come together to start Superset, and how did you decide on equity split and role ownership?

3. Git worktree isolation is the core technical mechanism. How does Superset handle tasks that genuinely need to share code -- for example, two agents implementing features that depend on each other's outputs? Is there a built-in mechanism for managing cross-task dependencies?

4. "Source available" is not the same as open-source. What license are you using, what restrictions exist on commercial use or modification, and why did you choose source-available over fully open-source?

5. GitHub Copilot Workspace and GitHub's coding agent features are moving toward a task-based, agent-orchestrated development workflow. GitHub owns the repository layer you depend on. How do you think about the risk that GitHub ships a native parallel agent execution feature that is free for GitHub users?

6. The current product is a desktop app. Your description mentions "scaling out to a collaborative, cross-platform tool to allow users to code anywhere." What does "code anywhere" mean -- are you building toward mobile, a web IDE, or a cloud execution layer where agents run independently of the developer's machine?

7. You say the product "works with any CLI agent." How does Superset handle agent authentication and API key management when running multiple agents in parallel? If an engineer has a Claude Code session limit or per-minute token rate limit, do 10 parallel Superset sessions each consume from that same quota?

8. What are your top three most-used features based on usage data, and which features do users activate once and then never use again?

9. Superset's name overlaps with Apache Superset, an open-source data visualization tool with significant brand recognition in the data engineering community. Have you encountered any confusion or friction from this naming collision, and is there any trademark concern?

10. The software development tool landscape is crowded with well-funded competitors (Cursor raised $900M, Windsurf was acquired by OpenAI). What is your fundraising strategy -- are you targeting a seed round on the strength of user traction, and what milestone do you need to hit to raise that round at a strong valuation?
