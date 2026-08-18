# Kestral — Investment Memo

**Batch:** P25 | **Location:** San Francisco, CA | **Team:** 3 | **Status:** Active | **Founded:** 2025
**Tagline:** We automate your entire product development lifecycle

---

## 1. Industry Reality and Underlying Pain

Product development inside software companies suffers from two structural information failures that have existed since the industry began and that have only worsened with scale.

The first is the Voice of Customer (VoC) gap. Customer intelligence accumulates in the systems that touch customers — sales call recordings, support tickets, feature request inboxes, Slack messages from customer success, NPS comments — but this information rarely reaches the people making roadmap decisions in any systematic or reliable way. Product managers and engineering leads rely on a distorted signal: the loudest customers, the last sales call they listened to, or the most recent escalation. Meanwhile, thousands of hours of recorded customer conversations contain precise, actionable product intelligence that no one has time to synthesize. The result is roadmaps built on intuition and political priority rather than measured customer need.

The second is the AI agent coordination gap. AI coding agents — Claude Code, GitHub Codex, Cursor — are now producing material portions of the code at forward-leaning engineering teams. But the tooling designed to coordinate software work (Jira, Linear, Asana, GitHub Issues) was architected entirely for human contributors. AI agents cannot update their own task status, cannot query the project's context to understand what is blocked, cannot close the loop with customers when their requested feature ships. The result is coordination overhead: humans are required to constantly translate between agent activity and the project management layer, defeating some of the efficiency gains that agents are supposed to deliver.

Kestral is attacking both failures simultaneously — using AI to close the VoC gap and to create a project coordination layer that treats AI agents as first-class team members.

---

## 2. Why This Problem Deserves a Company Now

The Voice of Customer analysis problem is not new. Companies like Dovetail, Productboard, and Gong have addressed parts of it. What is new is that LLMs can now process unstructured conversational data at the speed and scale required to make VoC analysis a real-time operational input rather than a quarterly research project. A team can now get a synthesized, prioritized view of what their last 200 customer conversations said about feature requests within minutes rather than weeks.

The AI agent coordination gap is brand new. In 2023, the idea that AI agents would be full-time contributors to software engineering teams was speculative. In 2025, it is a reality at a growing number of companies. The existing work management category has no architecture for this — every major player (Jira, Asana, Linear) was built assuming the worker is a human who reads and updates tasks manually. As AI agents perform more of the work, a new category of agent-native work coordination is needed.

Kestral is one of the first companies explicitly designed around this new reality. The founders' background at Asana — one of the leading work management platforms — gives them both the domain expertise to build this correctly and the pattern recognition to know what Asana cannot do without a fundamental rebuild.

---

## 3. What Customers Did Before

**For the VoC analysis problem:**
- **Manual synthesis:** Product managers listened to recorded calls (Gong, Chorus), tagged themes manually, and compiled findings into spreadsheets. At modest scale, this is a 5-10 hours-per-week function; at larger scale, it becomes a full-time role.
- **Productboard/Aha!:** Feature request tracking and roadmap tools. Require customers to submit structured requests and PMs to manually curate them. Do not process unstructured conversational data.
- **Dovetail:** Research repository and analysis tool. Excellent for qualitative research synthesis, but requires deliberate research projects rather than continuous operational input.
- **Gut-feel and political escalation:** The honest answer for most companies. Features that get built are the ones the most vocal customers demand and the most persuasive stakeholders champion.

**For AI agent coordination:**
- **Manual task updates:** Engineers or agents manually update Jira/Linear after completing work. In practice, this happens irregularly or not at all, leaving the project management layer stale.
- **No coordination:** Many teams using AI agents simply accept that traditional project management tools do not track agent activity.
- **Custom scripts:** Technically sophisticated teams build one-off integrations that push agent activity to project management tools. These are brittle and require ongoing maintenance.

---

## 4. Product Mechanics

Kestral operates as a two-sided coordination platform with three distinct layers:

**Customer intelligence layer (VoC pipeline):**
- Ingests unstructured customer data: sales call transcripts, feature request messages, support tickets, Slack messages from CS.
- An agent team analyzes this data for actionable takeaways, deal blockers (items preventing sales closure), and nice-to-haves (non-critical enhancement requests).
- Consolidates and deduplicates requests — the same feature requested by 40 customers in 40 different ways is surfaced as one consolidated ask with citations to the underlying conversations.
- Prioritizes by impact (deal size, customer tier, revenue at risk) and frequency (how many customers mentioned this).
- Connects prioritized items to the team's existing strategic roadmap.
- When work ships, automatically identifies which customers requested the feature and sends follow-up communications — closing the loop and turning completed work into customer relationship capital.

**Project Brain (agent coordination layer):**
- MCP (Model Context Protocol) server that gives AI coding agents (Claude Code, Codex, Cursor) access to the current project state: what tasks exist, what is blocked, what has been completed, what the priorities are.
- Agents query the Project Brain to plan their work sessions, update task status as they complete phases, and report progress.
- Human teammates receive targeted briefs surfacing what changed, what is blocked, and what needs their attention — eliminating the need to manually track agent activity.
- Integrates with GitHub (branch and PR linking), Slack (notifications), and Claude Code (plugin marketplace).

**kstack (open-source companion):**
- A set of markdown skill files for AI coding agents that define structured workflows: planning (grill-me), implementation (implement-plan), review (manual-review), code quality (deslop), and knowledge accumulation (context-evolve).
- Works standalone with any agent host; integrates with Kestral's MCP server to sync progress automatically.
- MIT-licensed, available on GitHub.
- This is both a technical product and a community/distribution strategy.

The kstack methodology reflects sophisticated thinking about agent-native development: grill-me forces design decisions before coding begins; implement-plan executes work phase-by-phase with human approval gates; deslop removes AI-generated technical debt; context-evolve builds project knowledge organically from real work rather than upfront documentation.

---

## 5. Key Wedge and Differentiation

Kestral's primary wedge is being the first purpose-built work management platform for human/AI agent teams. This is not a marginal differentiation — it requires a fundamentally different architecture than existing work management tools, which assume all task updates are human-initiated and synchronous.

The MCP integration is the specific technical wedge. By publishing an MCP server, Kestral gives AI agents a native interface to the project management layer. Agents can query context, post updates, and close task loops without human intermediation. This is something Linear, Jira, and Asana cannot offer without significant architectural investment — and their product roadmaps are not oriented in this direction.

The kstack open-source library is a distribution wedge. By creating a library of structured agent workflows and releasing it MIT-licensed, Kestral acquires developers organically, establishes credibility as a team that uses agents seriously, and creates a natural upgrade path from kstack (free, standalone) to Kestral Project Brain (paid, with full task tracking and customer intelligence).

The founders' Asana pedigree is a credibility wedge with product and engineering buyers. Brian Kim led AI Workflow initiatives at Asana and understands the work management category from the inside. Bernard Xie was a founding engineer at Asana-adjacent companies and brings the engineering depth to build infrastructure-grade work management tooling.

The VoC closure loop is an underappreciated differentiation: automatically following up with customers when their requested feature ships is a simple capability with outsized relationship impact. Most companies never close this loop because it requires manual effort; Kestral makes it automatic.

---

## 6. Customer Profile

**Primary buyers:** Heads of Product, Engineering Managers, CTOs, and Founders at B2B SaaS companies actively deploying AI coding agents in their engineering workflow.

**Ideal company profile:** Series A to Series C software companies with 5-50 person engineering teams where AI agents (Claude Code, Codex, Cursor) are already in use and creating coordination overhead. These companies care deeply about shipping velocity and customer feedback loops, and are sophisticated enough to understand the value of agent-native infrastructure.

**Secondary buyers:** Heads of Sales and Customer Success where customer feedback is actively influencing roadmap decisions. The VoC closure loop (automatically following up with customers) creates a direct sales benefit — won deals where the purchased feature shipped can be attributed to Kestral's closed-loop automation.

**Market validation:** "This message is resonating with heads of sales, heads of product, CEOs, as well as individuals" — suggesting the pain is felt across organizational roles, not just product-specific buyers.

**Buying trigger:** A team realizes their AI coding agents are doing work that is never reflected in their project management tool, or a head of product is frustrated that customer feedback is not systematically informing roadmap decisions despite an abundance of recorded calls.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The most natural model for this product:

**Platform subscription:** Monthly or annual SaaS, likely tiered by team size or seat count. Targeting teams rather than individuals suggests pricing in the $50-200/seat/month range or $500-3,000/month for a team license.

**Usage component:** The VoC pipeline ingests and processes customer data that varies in volume. A usage-based component (per transcript processed, per customer message analyzed) could layer onto the platform fee.

**Enterprise tier:** For larger engineering organizations requiring SSO, data residency, and dedicated support.

The open-source kstack library creates a freemium funnel: developers use kstack for free, experience the value of structured agent workflows, and upgrade to Kestral Project Brain to get the full task tracking and VoC integration.

---

## 8. Competitive Landscape

**Work management (indirect):** Linear, Jira, Asana. These are the tools Kestral competes with for budget and workflow real estate. None have native AI agent coordination. Linear is the most developer-friendly and most likely to add AI-native features, but their architecture is human-centric and a fundamental redesign would be required.

**VoC and customer intelligence:** Dovetail (research repository), Productboard (feature prioritization), Aha! (roadmapping), Gong/Chorus (call recording with some analysis). Dovetail is the closest to Kestral's VoC synthesis capability but is a research tool rather than an operational one. None close the loop automatically.

**AI coding agent infrastructure:** GitHub Copilot Workspace, Cursor, Replit Ghostwriter. These are the environments Kestral integrates with rather than competing against. If any of these platforms builds native task tracking, it could reduce the integration surface Kestral relies on.

**Adjacent positioning:** Kestral could be compared to a combination of Productboard (customer intelligence) plus Linear (task management) plus an MCP server for AI agents. No single product covers this combination, and the integration between these three layers is where Kestral creates unique value.

---

## 9. Expansion Path

**Phase 1 (current):** AI-native project coordination for software engineering teams using Claude Code, Codex, and Cursor. MCP server providing agents with project context. VoC analysis pipeline for product teams. kstack open-source library as distribution engine.

**Phase 2:** Expand the agent integration surface. As more coding agents and AI development environments emerge, Kestral's MCP server becomes more valuable as the universal coordination layer. Every new agent platform that integrates with Kestral extends the platform's reach without requiring Kestral to build new products.

**Phase 3:** Enterprise product management. As teams grow and the product proves value at the team level, Kestral can expand to department-level deployment — giving heads of product an aggregate view of customer intelligence across multiple product teams.

**Phase 4:** Work management category displacement. If Kestral succeeds in being the authoritative project coordination layer for human/agent teams, it becomes the natural replacement for Linear or Jira as engineering organizations mature their AI agent workflows. This is the $50B work management market the founders reference.

**Phase 5:** Vertical expansion. The VoC pipeline and agent coordination model generalize beyond software. Design teams, content teams, and operations teams all have coordination problems that deepen with AI adoption.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No ARR or customer numbers are disclosed. At three people and P25 cohort, the company is very early, but directional traction would inform the investment thesis significantly.
- **kstack adoption metrics:** The open-source kstack repo is the primary distribution engine. GitHub stars, downloads, and active repositories are a proxy for top-of-funnel health.
- **MCP integration depth and reliability:** The product relies on MCP, a protocol that is still maturing. What happens to Kestral's value proposition if agent hosts change their MCP implementation?
- **VoC pipeline accuracy:** What is the false positive and false negative rate on the agent's synthesis of customer feedback? How much human correction is required to trust the prioritized output?
- **Competition from agent hosts:** Anthropic (Claude Code) and OpenAI (Codex) could theoretically build native task tracking into their agent environments. How does Kestral think about the risk of the underlying platform building inward?
- **Retention and usage depth:** Are teams using Kestral daily, or is it a tool that gets set up and then neglected?
- **Quantified customer outcomes:** What specific metrics have customers improved after deploying Kestral? Shipping velocity increase, VoC synthesis time reduction, customer follow-up rate improvement?

---

## 11. Founder Interview Questions

1. You both worked at Asana — one of the most successful work management companies — and left to build a competitor in a new category. What did Asana do that convinced you a new company was needed rather than pushing for these features from inside?

2. The kstack open-source library is a genuinely differentiated distribution strategy. How many GitHub stars and active users does it have today, and what conversion rate are you seeing from kstack users to Kestral Project Brain paid customers?

3. Your product requires AI coding agents (Claude Code, Codex, Cursor) to actively use your MCP server during their work sessions. What is the adoption curve — how hard is it to get a team's agents actually calling Kestral's MCP, and what percentage of agent work sessions update the project state without manual intervention?

4. Anthropic builds Claude Code, which is your primary integration surface. What is your relationship with Anthropic, and how do you think about the risk that Anthropic builds native task tracking into Claude Code, removing the need for an external coordination layer?

5. The VoC synthesis pipeline is genuinely valuable but also the easier-to-replicate part of your product. What prevents a well-funded competitor (Linear, Productboard, or a new entrant) from building the same capability into their existing platform?

6. Walk me through a specific customer who is using both the VoC pipeline and the agent coordination layer together. What does their week look like before and after Kestral, and what quantitative outcome can they point to?

7. You referenced months wasted on strategic investments as a pain point observed at Asana. Can you tell a specific story where a feature was built at high cost that customer intelligence would have flagged as low-priority — and how that shaped Kestral's product design?

8. You are three people building what is essentially a platform play. Platform companies typically need strong network effects or switching costs to succeed. What are Kestral's switching costs once a team is live, and what would it take for a team to migrate away?

9. The P25 batch is a pre-seed cohort. What is your current monthly burn, what is your runway, and what milestones do you need to hit to raise a seed round on terms that preserve meaningful founder equity?

10. If Kestral's MCP integration is the core wedge, and MCP is an open standard that any company can implement, what prevents the market from fragmenting into dozens of small MCP server providers, each solving a piece of the coordination problem, with no single winner?
