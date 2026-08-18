# Pylon -- Investment Memo

**Batch:** W23 | **Stage:** Series B | **Team:** 120 | **Location:** San Francisco, CA
**Tagline:** The Agentic Support Platform purpose-built for B2B.
**Website:** usepylon.com
**Funding:** $17M Series A (August 2024), $31M Series B (August 2025)

---

## 1. Industry Reality and Underlying Pain

B2B customer support is structurally different from B2C support in ways that most software vendors have consistently failed to address. In B2C, customers are individual users with discrete, transactional issues -- the interaction begins and ends, the customer identity is simple, and the stakes per ticket are low. In B2B, customers are organizations: a single "customer" might include 50 users at different permission levels across multiple product lines, the relationship is governed by a contract with renewal dates and expansion opportunities, historical conversations span years and involve CSMs, account executives, and technical contacts, and a single unresolved issue can trigger escalation to the executive level and jeopardize a six- or seven-figure contract.

Despite these fundamental differences, B2B companies in 2022-2023 were largely running customer operations on tools architected for B2C or for general ticketing: Zendesk, Intercom, Freshdesk, and Salesforce Service Cloud. These platforms handle tickets well; they are poor at account-level intelligence (knowing what is happening across all contacts at a given company), cross-channel aggregation (conversations happening simultaneously in shared Slack channels, email, Zoom calls, in-app chat, and community forums), and proactive action (identifying that a customer who opened three support tickets in two weeks is at renewal risk before the CSM quarterly check-in).

The modern B2B customer also communicates in places that did not exist as support channels when legacy platforms were designed: Slack Connect, Microsoft Teams shared channels, and Discord are standard communication surfaces for B2B SaaS companies with a developer audience -- and none of the legacy platforms handle them natively.

---

## 2. Why This Problem Deserves a Company Now

Two developments converged in 2022-2023 to make Pylon moment clear. First, Slack launched Slack Connect at scale, enabling companies to create shared channels with customers as a primary support and success surface. This created a massive, un-tooled communication channel that enterprise customers preferred but support teams could not manage systematically -- tickets were invisible, SLAs could not be enforced, and context did not flow between channels and CRM.

Second, frontier AI models (GPT-4 in early 2023, Claude soon after) made it feasible to build agents that could genuinely understand account-level context -- not just summarize a ticket, but reason across a customer product usage data, support history, contract status, and recent communications to proactively identify risk and recommend action. This is qualitatively different from the rules-based routing and keyword classification that passed for "AI" in Zendesk and Intercom.

The result is a category wedge: build natively for the channels B2B customers actually use (Slack, Teams, Discord, Telegram), embed account intelligence that legacy platforms cannot replicate without years of data model redesign, and ship agentic automation as the default rather than as a premium add-on.

---

## 3. What Customers Did Before

B2B companies stitched together support operations from: (1) Zendesk or Intercom for ticket management -- functional but requiring all communication to pass through a portal that customers did not prefer and CSMs had to context-switch to use; (2) shared Slack channels with customers that were entirely unmanaged -- no ticketing, no SLA tracking, messages lost in the noise, no handoffs when team members changed; (3) CRMs like Salesforce or HubSpot for account data, with no live connection to support conversations -- the CSM had to manually update the CRM after support interactions; (4) spreadsheets or Notion docs for tracking account health, renewals, and escalations; and (5) ad hoc escalation processes over email or Slack DMs when a customer issue became urgent.

The result: fragmented, high-friction operations where customer experience was inconsistent, no one had a complete picture of any account health, and the team spent significant time on coordination overhead rather than customer work. Companies like Retool, Hightouch, and Deel -- Pylon cited customers -- were experiencing this exact pain as they scaled to hundreds of enterprise accounts.

---

## 4. Product Mechanics

Pylon is built on three interconnected layers:

**Channel Aggregation (the wedge):** Pylon ingests customer conversations from all relevant channels -- Slack Connect, Microsoft Teams, Discord, Telegram, email, in-app chat -- and converts them into a unified, ticketable view. Each conversation thread becomes a tracked item with SLA, assignee, and status. This single capability eliminates the core operational failure mode of B2B support: losing track of customer conversations happening in channels that legacy tools cannot see.

**Account Intelligence:** Pylon builds an account-level knowledge graph combining support conversation history, CRM data (contract value, renewal date, health score, stakeholder map), product usage signals, and communication metadata. This account graph is accessible via MCP (Model Context Protocol) -- meaning AI agents can query it, human reps can surface it in any conversation, and the intelligence is available at the moment of interaction rather than requiring a manual lookup. Before an agent or CSM opens a ticket, Pylon has already pre-investigated the issue, correlated it with account history, and proposed a resolution path.

**Agentic Automation:** Agents handle the low-judgment, high-volume customer work: triaging inbound, surfacing answers from documentation, routing to the right human, following up on open items, and escalating based on account health signals. Pylon positions this as human-agent collaboration -- the agent prepares the work and the human directs, overrides, and handles judgment-intensive interactions. This is the right framing for enterprise buyers who need accountability and control.

**Customer Success Layer:** Beyond support, Pylon covers the CS lifecycle: onboarding tracking, health scoring, renewal alerts, QBR preparation, and expansion signal identification. This positions Pylon not just as a support tool but as the operating system for the entire post-sales customer relationship.

**Integrations:** Slack, Microsoft Teams, Discord, Telegram (native channels), plus CRM integrations (Salesforce, HubSpot), product analytics, logging systems, and code repositories. Breadth of integration coverage reflects the complexity of B2B customer context.

---

## 5. Key Wedge and Differentiation

Pylon initial wedge -- native Slack and Teams integration for B2B support -- was a genuine category creation moment in 2022-2023. No incumbent had solved this, and the pain was acute for developer-facing SaaS companies. The wedge created a landing motion: sign up because you need Slack tracking, expand because account intelligence and the CS layer add compounding value.

The Series B ($31M, August 2025) at a 120-person company validates that expansion beyond the initial wedge is working. Pylon has used three years to build account-level intelligence that would take legacy platforms years to retrofit -- their data models are architected for organizations and accounts, not individual users and tickets.

The MCP-based intelligence layer is a forward-looking architectural bet: if AI agents become the primary interface for customer work, having all account context queryable via MCP means Pylon becomes the context substrate that agents run on -- not just a tool the agent uses, but the platform the agent is built within.

The customer roster (Retool, Hightouch, Deel) is a trust signal. These are demanding, technical buyers who have evaluated the alternatives carefully; their choice of Pylon is a reference that resonates with similar companies.

---

## 6. Customer Profile

**Primary ICP:** High-growth B2B SaaS companies with $10M-$200M ARR, a developer or technical buyer audience, 50-500 enterprise accounts to manage, and Slack as their primary customer communication surface. The sweet spot is companies that have outgrown ad hoc Slack management but find Zendesk/Intercom insufficient for account-level work.

**Expanding ICP:** Non-developer B2B SaaS companies adopting Teams as their customer communication channel; mid-market and enterprise companies (500+ accounts) where account health intelligence and CS automation have the highest ROI; companies with complex post-sales motions (onboarding, implementation, renewal management) that touch support, CS, and account management simultaneously.

**1,500+ B2B companies** currently use Pylon per the website -- a significant installed base creating reference customers across industries and sizes.

---

## 7. Business Model and Pricing

Pricing is not publicly detailed, but the likely structure at Series B stage includes:
- **Per-seat SaaS:** Annual contracts priced per support agent or CSM seat, with volume tiers based on number of accounts managed.
- **Channel-based pricing:** Tiers tied to number of connected Slack channels, Teams instances, or other integrations -- aligns cost with scale of operations.
- **Platform fee plus usage:** Base platform fee for core features (ticketing, integrations, basic analytics) plus usage-based pricing for agentic automation (agent actions, AI-generated summaries, automated responses).
- **Enterprise agreements:** Multi-year contracts with custom pricing for companies with large account bases and complex requirements.

At $31M Series B with 120 people, the company is likely in the $10M-$30M ARR range, growing rapidly, with a clear path to $50M+ ARR as the CS and agentic layers expand ACV per customer.

---

## 8. Competitive Landscape

- **Zendesk:** Market leader in support ticketing. Strong distribution, massive installed base. Not B2B-native, weak on Slack/Teams, bolt-on AI rather than agent-first architecture. Pylon most common displacement target.
- **Intercom:** Strong in-product messaging and chat for SaaS. Better AI than Zendesk, but still B2C-origin architecture and weak on account-level intelligence.
- **Salesforce Service Cloud:** Enterprise CRM with support features. Deep account integration (CRM is native), but expensive, complex, and not developer-friendly.
- **Front:** Shared inbox tool with some B2B support features. Popular with smaller teams. Less capable on Slack and account intelligence.
- **Plain:** Newer B2B support tool with similar Slack-native positioning. Direct early-stage competitor. Less developed, smaller team.
- **Vitally / Gainsight:** Customer success platforms. Gainsight is the incumbent CS platform; Vitally is the challenger. Pylon competes with both on the CS layer. Pylon edge is the integration of support and CS in one platform -- Gainsight requires a separate support tool.

The most important competitive dynamic: Pylon sits at the intersection of support (Zendesk/Intercom) and CS (Gainsight/Vitally) -- historically separate budgets, separate tools, and separate teams. Pylon platform bet is that the B2B buyer wants one system for the entire post-sales relationship, and that the AI agent layer makes that integration technically achievable in a way it was not before.

---

## 9. Expansion Path

Near-term: (1) deepen the CS platform -- health scoring, renewal automation, QBR preparation tools -- to expand ACV per customer and compete more directly with Gainsight at enterprise; (2) expand the agent layer to handle more autonomous customer work (automated onboarding sequences, proactive health check-ins, escalation routing without human initiation); (3) add more channel integrations as enterprise customers communicate across additional surfaces.

Medium-term: (1) move upmarket to enterprise (Fortune 1000 B2B companies with thousands of enterprise accounts) where ACV is dramatically higher; (2) build a marketplace of integrations and agent templates -- pre-built agents for common B2B customer work (renewal risk scoring, onboarding milestone tracking, escalation patterns) that reduce time-to-value; (3) international expansion -- Pylon current customer base is primarily US, but B2B SaaS is global.

Long-term: (1) become the system of record for all post-sales customer relationships -- not just support and CS, but expansion tracking, executive relationship management, and contract data; (2) the MCP-based intelligence layer could become a platform that third-party AI agents plug into, making Pylon the data and context substrate for the B2B AI ecosystem.

---

## 10. What Is Missing from Public Data

- ARR, NRR, and growth rate are not public
- Pricing structure is not disclosed
- Customer concentration risk (how much revenue comes from top 10 customers) is unknown
- Churn rates and reasons for churn are not available
- Competitive win rate against Zendesk and Gainsight in head-to-head deals is not documented
- Total capital raised including YC and bridge rounds before Series A is not clear
- Founder background detail for Advith Chelikani and Robert Eng is sparse in public materials
- The Series B valuation is not disclosed
- The extent to which the 1,500+ customer count translates to paid ARR vs. freemium usage is ambiguous

---

## 11. Founder Interview Questions

1. You raised a $17M Series A and a $31M Series B in consecutive years -- what metric drove investor conviction at each round, and where are you on the journey from pure support tool to full post-sales operating system?

2. Gainsight has 15 years of enterprise CS relationships, a $500M+ business, and every major enterprise CS team already deployed on it. What is your specific motion for displacing Gainsight at a 500-person CS team, and what is your head-to-head win rate?

3. Your Slack-native wedge was a real category creation moment in 2022 -- but Zendesk, Intercom, and Freshdesk have all since launched Slack integrations. How differentiated is your Slack capability today versus what incumbents now offer, and is the technical moat durable?

4. With 120 people and presumably $30M+ in the bank from the Series B, what is your current burn, and what ARR milestone are you targeting before Series C or profitability?

5. You describe Pylon as the platform that gives AI agents account-level context via MCP -- can you walk me through a specific example of a customer who has deployed agents using that MCP layer, what the agent does, and what the before/after looks like in terms of support team productivity?

6. Retool, Hightouch, and Deel are your named reference customers -- what did each specifically say about what made them choose Pylon over alternatives, and what would make them leave?

7. How do you think about the organizational politics of selling a platform that touches both support and CS -- are you typically selling to one buyer who owns both, or navigating two separate budget owners with different priorities, and how does that affect your sales cycle length?

8. What is your current NRR, and what are the primary drivers of expansion -- more seats, more channels, upgrading to the CS module, or something else?

9. Marty, you and your co-founders all have relatively thin public bios -- can you walk me through what each of the three founders brings to the table and how the co-founder dynamic has worked as you have scaled from 3 to 120 people?

10. If you had to identify the one thing most likely to prevent Pylon from becoming a $1 billion ARR business, what would it be, and what are you doing about it today?
