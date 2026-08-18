# Investment Memo: Routine

**Batch:** W21 | **Status:** Active | **Team:** 8 | **Location:** Paris, France
**Founders:** Julien Quintard (Cambridge researcher; Techstars investor); Quentin Hocquet
**Website:** routine.co | **YC Partner:** Gustaf Alstromer

---

## 1. Industry Reality and Underlying Pain

The modern knowledge worker uses between nine and fifteen SaaS applications daily. A typical startup employee workflow spans Slack for communication, GitHub for code, Notion for documentation, Google Calendar for scheduling, Todoist or Linear for tasks, Salesforce or HubSpot for customer data, and Zoom for meetings. Each tool is individually excellent. Collectively, they create a fragmentation problem that manifests in three ways.

First, context loss: information about a project is distributed across a GitHub PR, a Slack thread, a Notion doc, a calendar invite, and an email chain. There is no single place to see the complete picture of a feature or a deal.

Second, switching cost: research consistently estimates that context switching costs 20-40 minutes per day per knowledge worker in cognitive overhead -- the mental re-loading required to return to a task after jumping to another application.

Third, coordination overhead: teams compensate for tool fragmentation with more meetings, more status updates, and more manual cross-referencing. The tools meant to eliminate overhead create the need for more of it.

---

## 2. Why This Problem Deserves a Company Now

Two forces converged at the W21 moment and have intensified since:

The first is remote and async work normalization. The 2020 shift to distributed work dramatically increased tool sprawl -- companies added collaboration tools without removing legacy systems, and the volume of cross-tool context that workers must manage increased substantially. The problem that always existed became acute.

The second is AI capability for cross-tool synthesis. Before large language models, a unified workspace meant a dashboard that aggregated data visually. With LLM-class reasoning, a unified workspace can actually understand relationships between a GitHub commit and a Salesforce opportunity and a calendar meeting, surface relevant context proactively, and take actions across systems. Routine 2024-2025 launch of AI agents, automations and voice commands is positioned precisely at this capability inflection.

The graph-based data architecture Routine built from the start is particularly well-suited to this moment: LLMs can traverse relationship graphs in ways that flat list architectures cannot support.

---

## 3. What Customers Did Before

The YC launch title -- "Routine iOS: Sunrise + Todoist + Notion" -- names the three applications Routine explicitly replaces. This is precise competitive positioning, not marketing hyperbole.

Sunrise (calendar, acquired by Microsoft and shut down in 2016) had a devoted following of knowledge workers who wanted beautiful, contextual calendar management. Its death created an unmet need. Todoist is the category leader in personal task management. Notion became the default knowledge base for startups but is not primarily a task or calendar tool. Using all three requires manual cross-referencing and generates exactly the context loss problem described above.

Before Routine, knowledge workers employed several coping strategies: a master project doc in Notion manually linked to GitHub issues; weekly sync meetings to re-share context; personal productivity systems like Obsidian or Roam using tags and backlinks; or simply accepting the cognitive load and switching between apps constantly. None of these solutions reduced the underlying fragmentation.

---

## 4. Product Mechanics

Routine core architecture is a graph-based unified workspace. Every object -- a task, a meeting note, a GitHub issue, a client record, a calendar event -- is a node. Relationships between nodes are first-class: a task can be linked to the meeting where it was created, the GitHub PR that resolves it, and the Salesforce opportunity it affects. This enables traversal queries like "show me everything related to this client" that flat list architectures cannot support.

Integrations with GitHub, Salesforce, HubSpot, Slack, and Dropbox pull external data into the workspace in real time, enabling cross-referencing without manual copy-pasting. The local-first architecture means the workspace is performant and functional without cloud connectivity, with data stored locally and synced when online.

The AI layer -- described as agents, automations, and voice commands -- operates across this graph context, enabling actions like "Schedule all tasks from today standup as calendar blocks" or "Summarize everything that happened on the Acme account this week." Voice commands reduce the friction of capture in mobile or meeting contexts.

The day-planning workflow, inherited from the Sunrise DNA, structures the start of each work day by aggregating tasks, meetings, and priorities into a daily plan -- a ritual that creates daily active engagement with the app.

---

## 5. Key Wedge and Differentiation

Three genuine differentiators separate Routine from the crowded productivity space:

**Graph architecture:** Most productivity tools use flat list or hierarchical document models. Routine graph model enables cross-referencing and relationship traversal that is architecturally impossible to replicate by adding features to a flat-list tool. This is a structural advantage, not a feature advantage. Notion block model is hierarchical, not graph-relational. Linear model is task-centric. Routine model is relationship-centric.

**Local-first performance:** In a category where competitors depend on cloud sync, local-first architecture delivers meaningfully better perceived performance and offline capability. This is increasingly important as enterprise buyers scrutinize data sovereignty and latency. It also creates a technical moat -- converting a cloud-native codebase to local-first is not an incremental upgrade.

**Integrated calendar + tasks + notes:** The specific combination Routine targets -- the trifecta of calendar, task management, and notes -- is not served by any single incumbent. Google Workspace owns calendar. Todoist leads tasks. Notion leads notes. Routine is positioned as the native combination, which is a genuine gap in the product landscape even if incumbents can theoretically build toward it.

Gustaf Alstromer as YC partner brings growth expertise (former VP of Growth at Airbnb) that is directly applicable to a PLG productivity product.

---

## 6. Customer Profile

Primary: Startup founders and early employees (5-50 person companies) who use multiple SaaS tools and need coordination without the overhead of enterprise software. This segment feels tool sprawl acutely -- they are too small for dedicated ops staff to manage information flow, too busy to maintain manual cross-referencing systems, and technical enough to adopt new productivity tools quickly.

Secondary: Individual knowledge workers -- primarily product managers, engineers, and operators -- who want a single personal workspace instead of juggling three to five applications. The personal productivity use case is lower ACV but higher volume and drives word-of-mouth through organic recommendation.

Geographic note: Founded in Paris. The European market may represent an early concentration with potential for GDPR-native positioning that resonates with EU enterprise buyers who have data residency requirements that US tools handle awkwardly.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed, but the product category and architecture suggest a bottom-up PLG model with team expansion:

A free individual tier drives initial adoption. A paid personal tier (likely $8-15/month) unlocks AI features, integration depth, and storage limits. A team tier (likely $12-20/user/month) adds collaboration features, shared workspaces, and admin controls. An enterprise tier adds SSO, compliance features, and dedicated support.

The local-first architecture has an important implication for the business model: it limits the ability to offer a fully freemium cloud-hosted experience (since compute is local, marginal cost per user is lower) but also complicates team collaboration features that require server-side synchronization. The integration depth (GitHub, Salesforce, HubSpot, Slack) suggests the team tier is where the real business value concentrates, since individual free users rarely need CRM integration.

---

## 8. Competitive Landscape

**Notion** (valued at $10B) is the most direct competitor for the notes and knowledge base layer. Notion is entrenched in startup culture and has massive network effects from shared workspaces and templates. Its weakness is exactly what Routine targets: it is not primarily a task manager or calendar, and its flat document model lacks the relational structure for cross-tool context.

**Linear** dominates engineering task management with exceptional design and engineering culture appeal. It does not address calendar or notes.

**Todoist** leads personal task management but does not address calendar or integrations.

**Cron / Notion Calendar** (acquired by Notion) is the strongest calendar competitor in the startup segment. Its integration with Notion creates a partial two-product combination.

**Microsoft Loop + Microsoft 365** addresses the enterprise segment with deep integration into the Microsoft stack. For startup teams not in the Microsoft ecosystem, it is largely irrelevant.

The risk is not direct feature parity from any single competitor but rather that Notion acquires or builds the missing pieces (task management + AI agents) before Routine achieves sufficient scale to defend its position.

---

## 9. Expansion Path

**Team collaboration deepening:** Routine current positioning appears primarily personal-productivity-focused based on public marketing. The graph model greatest value is in multi-person teams where relationships between people work are the highest-value information. Building richer team collaboration features expands the use case toward a true team operating system.

**Enterprise with data sovereignty:** A local-first, Paris-based product is naturally positioned for European enterprise buyers who need data residency compliance (GDPR) and are skeptical of US SaaS providers data handling. This is an underexploited positioning that few productivity tools can credibly claim.

**Vertical specialization:** Routine for engineering teams -- integrating deeply with GitHub, Linear, and Jira -- or Routine for sales teams -- integrating with Salesforce and HubSpot -- would create vertical depth that generalist competitors cannot match. The integration infrastructure is already built.

**Agent marketplace:** As AI agents mature, Routine cross-tool graph becomes a uniquely valuable context layer for agents that need to take actions across multiple systems. Building an ecosystem of automations and agents around the workspace could create a platform layer analogous to Zapier but with richer context.

---

## 10. What Is Missing from Public Data

- Revenue, ARR, and paying user count -- critical for evaluating whether the product has achieved meaningful commercial traction
- Retention and churn metrics -- productivity tools live or die by daily active use; knowing whether users actually replace previous tools or supplement them is essential
- The depth of AI agent functionality -- are automations rule-based triggers or genuinely agentic behavior capable of multi-step reasoning across tool integrations
- Specific pricing structure and team plan economics
- Whether the graph data model is built on a proprietary database or a known graph database (Neo4j, TigerGraph)
- Competitive win/loss data against Notion specifically -- the most important competitive battle
- Fundraising history beyond the W21 batch -- team of 8 suggests continued investment but specifics are unknown

---

## 11. Founder Interview Questions

1. The graph-based data model is your stated architectural differentiator -- can you describe a specific use case where the graph model enables something that is architecturally impossible in Notion or Linear, not just more convenient?

2. Local-first is a genuine technical moat, but it creates engineering complexity for team collaboration features. How have you architected real-time multi-person collaboration on top of a local-first foundation, and what are the tradeoffs?

3. You named your YC launch "Routine iOS: Sunrise + Todoist + Notion" -- three specific competitors. What does your actual win/loss data look like against Notion specifically? When prospects choose Notion over Routine, what is their stated reason?

4. The team has been 8 people since at least the last public data point. For a product with this scope -- integrations with GitHub, Salesforce, HubSpot, Slack, Dropbox, plus AI agents -- how do you manage product breadth with a team this size, and where are you choosing not to invest?

5. Being Paris-based in a category dominated by US companies: is this an advantage you are actively exploiting (European data residency, GDPR-native positioning) or a friction point in going after US startup customers?

6. The AI agents, automations and voice commands feature -- how agentic is this in practice? Can the system take multi-step actions across tool integrations autonomously, or is it primarily LLM-enhanced search and summarization over the graph?

7. What does daily active engagement look like on the platform? Productivity tools famously struggle with users who install, experiment, and abandon. What rituals or hooks have you built to ensure daily return, and what are your DAU/MAU ratios?

8. Julien, you have a background as a Cambridge researcher and a Techstars-level investor. How has that combination shaped your approach to building Routine -- specifically, how has the investor perspective influenced your product decisions?

9. The all-in-one workspace positioning is a category that has attracted enormous investment and consistently failed to unseat incumbents -- Notion itself is now an incumbent. Why will Routine succeed where previous all-in-one challengers have not?

10. What does a successful outcome look like for Routine in seven years -- and is it more likely to be an independent company at scale, an acquisition by a larger productivity platform, or something else?
