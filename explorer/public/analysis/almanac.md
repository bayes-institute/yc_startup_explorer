# Almanac — VC Analyst Investment Memo

**YC Batch:** S26 | **Location:** San Francisco, CA | **Category:** Generative AI / AI Assistant / Productivity
**Team:** Unknown (not disclosed in company.yaml) | **Founded:** Unknown | **Website:** https://usealmanac.com
**Data Confidence:** Medium — Website crawled with good product description and pricing page; $1,000/month pricing confirmed; S26 batch means very early stage; no press coverage or funding disclosed.

---

## Industry Reality and Underlying Pain

The knowledge fragmentation problem in fast-moving companies is severe and worsening. As teams grow, as communication shifts across Slack, email, GitHub, Notion, and Google Docs, and as employees turn over, the institutional knowledge of a company — who decided what and why, what the current customers look like, what the product is actually doing versus what it was supposed to do — becomes distributed across dozens of systems with no unified view. A new employee needs days to weeks to get orientated. An existing employee answering a question from a customer or investor has to consult four different tools to piece together an answer. A meeting starts with half the attendees not knowing the current state of the project being discussed.

This is not a new problem, but it has become more acute for several reasons. First, the proliferation of SaaS tools means organizational knowledge is now stored in more places than ever before — Slack channels, Notion docs, GitHub PRs, meeting notes in Granola, calendar invites, email threads, Attio CRM records, and AI conversations all contain relevant context that no single tool can search across. Second, the accelerating pace of product development and customer conversations means the organizational state changes faster than any documentation process can keep up with. Third, the rise of AI tools (Claude, ChatGPT, Perplexity) has trained users to expect a single-query interface for finding information, which makes the fragmentation of organizational knowledge feel more painful by comparison.

The specific manifestation of this problem that Almanac targets is the experienced executive assistant or chief of staff function: someone who maintains a current understanding of everything happening across the company and can quickly answer questions, draft communications, and take action using that understanding. This function exists at large companies as a headcount cost, but most growth-stage companies cannot afford a full-time chief of staff and rely on founders and senior executives to do this work themselves.

## Why This Problem Deserves a Company Now

The enabling condition for Almanac is the convergence of two capabilities that have become production-ready: long-context understanding across diverse document types (allowing an AI to read through thousands of Slack messages and meeting notes and extract meaningful organizational context), and reliable agentic action across web interfaces and APIs (allowing an AI to take real actions on accounts rather than just generating text). Both capabilities existed in early form before 2024 but were not reliable enough to be trusted for organizational tasks where mistakes have consequences.

The S26 (Summer 2026) batch timing places Almanac at the frontier of the agentic AI wave — a period when the underlying models (Claude, GPT-4o) have demonstrated reliable enough agentic behavior that products building on top of them can deliver genuine value. The company description references a "full computer, browser and terminal" that Almanac operates on, which is consistent with Claude's computer use capability and similar agentic AI infrastructure becoming production-grade.

The founder team (three from IIT Delhi/IIT Kharagpur/BITS Pilani, with Harvard master's degrees and experience at Arcesium/Vector Institute/MIT ML research) is a technically strong team with relevant background for building the ML systems required.

## What Customers Did Before

The "before" for Almanac is a combination of inadequate tools and human labor. For organizational knowledge management, companies used Notion or Confluence wikis that were notoriously difficult to keep up to date — a wiki page written during a planning cycle is outdated within weeks as decisions evolve and context changes. Employees with institutional knowledge became informal "human wikis" who were constantly interrupted with questions rather than doing their primary work. New employees received a Notion onboarding doc that was months out of date.

For agentic task completion, the status quo is simply doing the tasks manually: searching across multiple tools to answer a question, tabbing between browser windows to coordinate actions, manually updating documents and CRM records after meetings. AI tools like ChatGPT could assist with drafting and research but could not actually take actions across the organizational systems (email, calendar, CRM) where the work happened.

The key prior art is the executive assistant role — a human who maintains organizational context and takes action across accounts. This is expensive (senior executive assistants in SF earn $80-150K) and scales linearly with organizational complexity. Almanac represents a bet that AI can provide much of this function at dramatically lower cost.

## Product Mechanics

Based on the crawled website, Almanac works as follows: a team connects their tools (Gmail, Calendar, Slack, GitHub, Attio, Granola, Docs, and AI conversations), and Almanac builds a "wiki that writes itself" from the activity flowing through these tools. The wiki covers people, customers, projects, and decisions, and updates automatically as work happens — when a meeting note is created in Granola, Almanac updates the relevant project and customer pages. When a GitHub PR is merged, the relevant technical decision is captured.

A user can then message Almanac through Slack or iMessage (the two explicitly mentioned interfaces) and ask it questions ("What did we decide about the pricing change last month?") or give it tasks ("Draft a customer brief for tomorrow's Acme call"). For tasks that require action, Almanac operates its own browser and computer — if it needs to look up information on a website, submit a form, or interact with a tool that does not have an API, it browses to the tool and uses it as a user would.

For tasks that require a human decision — login credentials, payment approval, or a judgment call Almanac should not make autonomously — the product "pings you or hands you the live browser," keeping the human in the loop for consequential actions. This is the same design philosophy as Allowance (human approval for agent payments) applied to the broader organizational task context.

The pricing structure ($1,000/month, confirmed on the pricing page) covers "one living organization Wiki, personal and shared work, connected accounts, and channels" for a 7-day free trial and then $1,000/month. An Enterprise tier for custom usage, rollout support, SSO, and context scoping is available at custom pricing.

## Key Wedge and Differentiation

Almanac's primary wedge is the combination of memory (organizational wiki), action (full browser and computer access), and communication interface (Slack and iMessage, which is where executives already work). The combination is the differentiation — the organizational wiki alone is Notion, the browser agent alone is Operator/Devin, the Slack interface alone is a generic AI chatbot. Owning all three in an integrated product that maintains organizational context and acts across accounts is the distinct positioning.

The automatic wiki update is technically the most important component: an AI assistant that "knows your company" requires a continuously updated representation of organizational state, not just access to static documents. Almanac's bet is that by integrating into the real-time information flows (email, calendar, Slack, GitHub), it can maintain a current model of the organization that makes its answers and actions more accurate than any tool that relies on manually maintained documentation.

The $1,000/month price point is aggressive for a very new product — this is not a free tool with a paid tier, it is a professional service positioning. This suggests confidence in delivering value at a level that justifies immediate significant spend.

## Customer Profile

The primary buyer is the founder or senior executive at a growth-stage startup (Series A to C, 20-200 people) who is personally overwhelmed by the volume of organizational context they need to maintain and the coordination tasks they need to execute. This is the profile of someone whose time is worth enough that $1,000/month is a reasonable cost for meaningful time savings.

The secondary buyer is the head of operations or chief of staff at a somewhat larger company who is trying to systematize organizational knowledge capture and reduce the burden on founders and executives as knowledge sources. The Enterprise tier (custom usage, SSO, context scoping) suggests Almanac is also targeting larger organizations with more sophisticated administrative requirements.

The S26 (Summer 2026) batch timing means Almanac is targeting early adopter customers — companies and executives who are comfortable with cutting-edge AI tools and willing to trust a new product with access to their organizational data.

## Business Model and Pricing

Almanac's pricing is confirmed at $1,000/month for the standard tier, making it a relatively high price point for an AI tool. This is positioned as "the complete Almanac, one simple plan" — all features included, priced by organization rather than by user seat. The rationale for organization-level pricing is that organizational wiki and cross-account access are inherently organizational rather than individual features.

At $1,000/month ARPU, Almanac needs relatively few customers to build meaningful revenue — 100 customers generates $1.2M ARR, 1,000 customers generates $12M ARR. The sales and support cost per customer needs to be managed carefully at this price point to maintain healthy unit economics.

The Enterprise tier (custom pricing) allows scaling with larger organizations that have more users, more data sources, and more complex organizational structures.

## Competitive Landscape

The "AI for organizational knowledge" space has several competitors from different angles. Notion AI adds AI features to Notion's wiki product, which helps with content generation within existing Notion workspaces but does not provide real-time automatic updating or agentic action capabilities. Guru (AI knowledge management) and Tettra (team knowledge base) are similar wiki products with AI search but similar limitations. Sana AI positions as an AI assistant for workplace knowledge but does not emphasize the full agentic action capability.

In the agentic AI assistant space, Devin (Cognition) focuses specifically on software engineering tasks. Operator-style products from OpenAI and Anthropic's computer use from Claude are general-purpose agentic systems that users can apply to organizational tasks but without the organizational wiki and context layer. Lindy and Relay are agentic workflow automation tools with some organizational context features.

The specific combination Almanac offers — persistent organizational memory plus agentic action plus communication through existing channels (Slack/iMessage) — is a distinctive positioning that no single competitor currently replicates exactly.

## Expansion Path

From its current position as an organizational AI assistant for startups, Almanac's most natural expansions are: building out the team or department-level features (shared work, role-specific views of the organizational wiki) that make the product valuable for multiple users rather than just the founder; adding more data source integrations (Salesforce, HubSpot, Linear, Jira) to broaden the organizational memory; developing domain-specific capabilities (customer success automation, investor relations management, board reporting) that leverage the organizational context in high-value workflows; and eventually expanding from startup users to mid-market company operations.

The data flywheel is potentially significant: an Almanac with 12 months of a company's organizational history is dramatically more valuable than one with one month, creating natural retention and increasing switching costs over time.

## What Is Missing from Public Data

Team size is not disclosed. Funding is not disclosed (YC is confirmed). Customer count and ARR are not available. The specific accuracy of the automatic wiki update feature — how well does it capture organizational decisions and context from the connected data sources? — is a critical quality question that cannot be assessed from public data. The integration depth for specific tools (does the GitHub integration capture PR discussion context, or just merges? Does the Slack integration read all channels or only designated ones?) is important for evaluating whether the organizational memory will be genuinely useful or just superficial.

## Founder Interview Questions

1. Your wiki "writes itself" — what is the precision and recall of organizational context capture? How much important context does Almanac miss, and how much noise does it capture that clutters the wiki?

2. At $1,000/month from day one (7-day trial, then paid), what is your current customer count and monthly churn rate?

3. The agentic action capability (browser and computer access) is central to your positioning — what are the top three tasks customers are successfully using this capability for today, and what tasks fail more than users would like?

4. The organizational wiki covers "people, customers, and projects" — what specific integrations are live today versus on the roadmap, and which data sources contribute the most useful organizational context in practice?

5. For privacy-sensitive companies, connecting Gmail, Slack, and CRM to an AI system is a significant trust decision — what is your data access and privacy model, and where is customer data stored and processed?

6. Competitor Notion AI has enormous install base advantage (millions of Notion users) — why does a company who is already using Notion for their wiki switch to Almanac rather than just adopting Notion AI features?

7. The iMessage integration is unusual for a B2B product — is this primarily for founder personas who communicate through personal channels, and does this create data privacy complexity?

8. "Pings you or hands you the live browser" when it hits a login or decision — how does this actually work technically (does it send a push notification with a link to take over a live browser session?), and how often does it trigger?

9. You are an S26 batch company — how many weeks of runway do you have, and what ARR are you targeting before raising a Series A?

10. The organizational wiki is valuable after months of context accumulation — how do you handle the "cold start" problem for a new customer who has not yet built organizational history in Almanac?
