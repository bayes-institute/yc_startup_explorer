# Unify -- VC Investment Memo

**Batch:** W23 | **Stage:** Open Beta | **Team:** 6 | **Location:** London, UK
**Tagline:** AI teammates for everyone else

---

## 1. Industry Reality and Underlying Pain

The AI productivity promise has largely been captured by technical workers. Engineers prompt Claude to write code, analysts use ChatGPT to process data, and marketing teams use AI writing tools. The 80% of the workforce that is not technical -- the operations manager, the sales coordinator, the accounts payable clerk, the executive assistant -- has been handed the same tools with none of the scaffolding. They are expected to become prompt engineers on top of their day jobs.

The result is a predictable two-tier outcome: AI makes the already-productive more productive, while the workers who most need automation relief are the least equipped to configure and use AI tools. No-code workflow builders (Zapier, Make) require logical thinking about triggers and actions. AI agent platforms (Relevance AI, Lindy) require understanding what a prompt is and how to structure it. The people who are drowning in email reconciliation, invoice matching, and meeting recap creation are precisely the people who will not build their own Zapier flow.

Unify is targeting this gap directly. Their positioning -- AI teammates for everyone else -- is an explicit claim that existing AI products have been built for tech-savvy users and that the larger addressable market has been left behind.

---

## 2. Why This Problem Deserves a Company Now

Two dynamics create the current opportunity.

First, the capability floor of AI agents has risen to the point where non-technical workflows can be reliably automated without constant human correction. In 2023, AI agents were brittle on multi-step tasks. In 2025-2026, capable models with tool access can handle inbox management, CRM updates, invoice reconciliation, and competitive monitoring with acceptable reliability. The technology is now good enough to serve non-technical users at a quality bar they will accept.

Second, the expected behavior of a new colleague has become the right design metaphor for non-technical AI onboarding. Instead of configuring a workflow, users hop on a call and describe their job. This onboarding mechanic sidesteps the activation energy problem that kills no-code AI tools for non-technical users: the requirement to decompose their own workflow into discrete, automatable steps.

The timing risk is that the window for this positioning may be shorter than it appears. If frontier model providers (Google, OpenAI, Microsoft) ship consumer-grade AI assistant products that are genuinely usable by non-technical workers at enterprise scale, the addressable market Unify is targeting could be commoditized before Unify builds sufficient switching costs.

---

## 3. What Customers Did Before

Non-technical workers have dealt with repetitive administrative tasks in three ways:

**Doing it manually.** The default. An operations manager manually compiles a weekly status report from five different tools. A sales coordinator manually matches inbound emails to CRM records. This is the status quo that Unify displaces.

**Delegating to a junior employee or VA.** Many of the workflows Unify automates (inbox cleanup, lead sourcing, meeting recaps, invoice reconciliation) are currently handled by human assistants -- offshore VA firms, contract workers, or junior employees hired specifically to handle administrative load. Unify competes primarily with human labor at $15-$40/hour for offshore VAs and $50K-$80K/year for onshore junior employees.

**Using disconnected SaaS point solutions.** There are standalone tools for meeting transcription (Otter.ai, Fireflies), email management (Superhuman, SaneBox), and lead enrichment (Apollo, Clay). These require manual setup, do not talk to each other, and still require the user to act on outputs rather than having the work done for them.

Unify's value proposition is consolidation: one teammate that handles admin, sales support, accounting support, and operations tasks, configured through conversation rather than software setup.

---

## 4. Product Mechanics

Unify's onboarding mechanism is the key product differentiator: instead of a setup wizard, users hop on a call and onboard like a new employee. The AI teammate listens, understands the user's role and workflows, and begins executing tasks without requiring the user to configure triggers, prompts, or integrations.

The product ships pre-built workflow templates organized by function:
- Daily briefing (calendar, unread email flagging, slipping items)
- Inbox cleanup (archiving noise, flagging replies needed, filing to Notion)
- Meeting recaps (transcript to action items, Slack summary, ticket creation)
- Lead sourcing (ICP-matched list building, enrichment, CRM push)
- Sales qualification (first-touch replies, intent scoring, CRM logging)
- Competitor watch (pricing and feature change monitoring, written summaries)
- Invoice reconciliation (PDF reading, line-item matching, anomaly queuing)
- Board pack (monthly revenue/burn/pipeline/KPI report in house style)

Each workflow adapts to how the user actually works, with the stated intention that the teammate moulds around user needs and gets better over time. This suggests a learning loop where the teammate adjusts to user feedback and corrections, building a personalized model of each user's preferences and standards.

---

## 5. Key Wedge and Differentiation

**The onboarding mechanic is the wedge.** Call-based onboarding versus form-based or wizard-based onboarding is the entire go-to-market bet. If it works -- if a non-technical user can describe their job on a call and have an AI teammate start handling their inbox within a day -- the activation rate will be dramatically higher than any competing product that requires setup.

**Template library as distribution.** The library of pre-built workflows is both a product advantage and a content distribution mechanism. Each workflow template is a landing page, a use case, and a sales hook. Teams searching for AI invoice reconciliation or AI meeting recap can find Unify through the specific use case rather than the generic AI assistant category.

**The pivot history is a signal worth examining.** Unify has pivoted from LLM routing infrastructure to AI observability to its current positioning as AI teammates for non-technical workers. Three distinct product identities in one YC company suggests either a learning team that is responsive to market feedback, or a team that has not found durable product-market fit. The current positioning is by far the most differentiated and addresses the largest market -- but it is also the furthest from the founder's core ML infrastructure background.

---

## 6. Customer Profile

The target customer is a non-technical professional at a small-to-medium business who:
- Spends 20-40% of their working week on tasks they find repetitive and low-value
- Has heard of AI but does not know how to configure automation workflows
- Would naturally describe their job to a new hire rather than document it in a system

The specific roles most likely to convert are: executive assistants, operations coordinators, sales development representatives, accounts payable/receivable staff, and small business owners who wear multiple hats. The common thread is administrative task density combined with limited technical sophistication.

---

## 7. Business Model and Pricing

Unify has not published pricing as of the open beta phase. The likely model:

**Per-seat subscription:** Monthly fee per AI teammate deployed, priced comparably to a VA contract or a high-end SaaS productivity tool. Likely $50-$200/month per user to position below the cost of a fractional VA while remaining premium relative to task-automation tools.

**Usage-based component:** Compute costs for long-running background agents (inbox monitoring, lead sourcing) could be metered separately, particularly for high-volume workflows.

**Team tier:** A team or company plan that centralizes billing, adds admin controls, and enables shared workflow templates across users.

The business economics depend heavily on how much the AI teammate learns from each user and whether that learning creates durable switching costs. If the product is effectively stateless -- if a user could switch to a competitor without losing their personalized configuration -- then retention will be driven primarily by UX quality and pricing rather than accumulated value.

---

## 8. Competitive Landscape

**Microsoft Copilot and Google Workspace AI:** The primary long-term threat. Both are shipping AI assistants embedded in the tools that non-technical workers already use (Outlook, Gmail, Teams, Calendar). Their distribution advantage is enormous -- they do not require a new app install. Unify's bet is that these tools will be too generic and too corporate to actually automate the specific workflows that non-technical workers care about.

**Lindy, Relevance AI, Zapier Agents:** More capable automation tools that still require technical configuration. These serve the technically-capable user segment that Unify explicitly de-prioritizes. They are not head-to-head competitors if Unify executes on its non-technical positioning.

**Magic (YC S23), Taskade, Ema:** AI assistant tools targeting similar non-technical workflows. The space is crowded with early-stage companies making similar claims. The differentiation will come from execution quality of the onboarding mechanic and the reliability of background agents.

**Human VAs and offshore staffing:** The real incumbent. Unify competes for budget that currently goes to human labor for administrative tasks. This is a large pool of spend ($30B+ global VA market) and the comparison is favorable on cost -- but human VAs are more flexible and forgiving of ambiguous instructions.

---

## 9. Expansion Path

**Near-term (0-18 months):** Validate open beta conversion rates. Identify the one or two workflow templates that drive the highest activation and retention. Build depth on the highest-retention use cases before expanding breadth. Instrument the learning loop to determine whether the gets-better-over-time claim is a real product feature or an aspiration.

**Medium-term (18-36 months):** Move from individual user to team-level product. Once one person in an organization is using Unify, the natural expansion is to their team -- especially for shared workflows like lead sourcing (shared by SDR teams) or board packs (shared by finance and operations). A team-level product dramatically increases ACV and creates organizational switching costs.

**Long-term:** Become the default administrative layer for non-technical workers at SMBs and mid-market companies. The natural ceiling is enterprise, but enterprise requires SOC 2, SAML, data residency, and procurement cycles that are difficult to navigate at the current team size. The more likely path is depth in the SMB and mid-market segment, potentially via channel partnerships with HR software, CRM providers, or accounting platforms.

---

## 10. What Is Missing from Public Data

- Beta conversion and activation rates: The product is in open beta, but there is no public data on how many users have activated, what the activation rate is, or what the most popular workflow templates are.
- Retention data: Whether users who activate a teammate continue using it after 30 and 90 days is the most important unanswered question.
- Revenue: No ARR or paying customer count is public.
- The learning mechanic: The claim that teammates get better over time and mould around user needs is central to the value proposition. The technical mechanism behind this is not described.
- Founder-market fit: Daniel Lenton has a PhD in ML for robotics from Imperial College London. His background is deep ML infrastructure, not operations management or administrative workflow. The pivot to non-technical users is a significant departure from his core domain.
- Team composition: Six people, but roles are not publicly described. Whether the team has a sales or GTM function dedicated to the non-technical user segment is unknown.

---

## 11. Founder Interview Questions

1. You have pivoted three times: LLM routing, AI observability, and now AI teammates for non-technical workers. What specific evidence from the previous two products convinced you this is the right direction, and what did you learn from those pivots about what you should not build?

2. The call-based onboarding is the central differentiation claim. What is the current activation rate -- what percentage of users who hop on the onboarding call have an active AI teammate running within 48 hours? What is the most common failure mode?

3. The teammate is described as getting better over time and moulding around user needs. What is the actual technical mechanism behind this -- is it fine-tuning, RAG over user history, explicit feedback loops, or something else?

4. You are competing for budget that currently goes to human VAs and offshore administrative staff. What does your sales conversation look like when a prospect says their current VA costs $500/month and does tasks you cannot fully automate yet?

5. Microsoft and Google are shipping embedded AI assistants directly into the tools your target users already use. What is your specific answer to a prospect who says they will wait for Copilot to handle this?

6. Your workflow templates are pre-built starting points. When a user says their job is different from the template -- that they reconcile invoices against a custom procurement system, not a standard contract -- what happens? How does the teammate handle the long tail of real-world workflow complexity?

7. What is your 90-day retention rate for activated users, and what is the most common reason users churn after activation?

8. You are a 6-person team in London building for a primarily English-language market. What is the geographic distribution of your open beta users, and what does that tell you about where to focus initial growth?

9. The board pack workflow requires assembling revenue, burn, pipeline, and KPI data from multiple systems. How does the teammate authenticate to and query those systems -- and what is your current security and data model for handling sensitive financial data?

10. What is the unit economics of a single AI teammate -- what does it cost you in compute to run one active user for a month, and what do you expect to charge for it?
