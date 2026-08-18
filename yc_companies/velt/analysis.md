# Velt – Investment Memo

**Batch:** W22 (Winter 2022)
**Stage:** Seed / Early Series A
**Location:** San Francisco
**Team Size:** 15
**Website:** https://velt.dev
**YC URL:** https://www.ycombinator.com/companies/velt
**Primary Partner:** Jared Friedman
**Press:** TechCrunch (Dec 2023)
**GitHub:** https://github.com/velt-js

---

## 1. Industry Reality and Underlying Pain

As AI agents become production-grade infrastructure rather than experimental tools, every software team building an AI-native application faces a version of the same problem: output goes up, but verification capacity does not scale with it. An AI agent that can draft a financial model, generate a report, or produce a data pipeline in minutes creates an immediate bottleneck at the review step. Someone — a human, another agent, or both — has to check the work, decide whether it is correct, and record that decision. When the volume of AI-generated output is low, this review step is manageable. When agents are producing at 10x or 100x human throughput, the review layer becomes the critical path.

This is not a new problem at its root. Software has always needed review and approval workflows — code review in GitHub PRs, document approval in Google Docs, data validation in BI tools, task sign-off in project management systems. The existing review infrastructure was designed for human-to-human workflows: one person produces, another person comments, a third approves. What is new is the combination of AI output volume that exceeds human review capacity, the regulatory and liability pressure to document who approved what and when, and the structural absence of any standardized SDK for building this review layer into new applications.

Every team building an AI-native application from scratch reaches the same conclusion three months into development: they need to build comments, approvals, review agents, notifications, and audit trails. They build it themselves. It takes a quarter. It is not their core competency. And it is still not done correctly.

## 2. Why This Problem Deserves a Company Now

The timing argument for Velt is tightly linked to the pace of AI agent adoption. The review and governance layer was an important but deferrable problem when AI was used for narrow, low-stakes tasks. It becomes urgent when AI agents are generating financial outputs, legal documents, medical records, or regulatory filings — domains where the audit trail is not optional. The combination of AI regulatory scrutiny (EU AI Act, SEC guidance on AI in financial services, HIPAA requirements in healthcare) and the speed of AI agent deployment creates a window where the governance infrastructure is urgently needed and largely unbuilt.

The developer tool timing is also favorable: the React ecosystem has matured to the point where drop-in SDK components can genuinely deliver production-quality UX without significant customization, and the multi-framework support (React, Next.js, Vue, Angular) means Velt can serve the majority of the web application development market. Building this infrastructure is now feasible in a way it was not in the early days of single-page applications.

## 3. What Customers Did Before

Before Velt, product teams building collaboration and review features into their applications had two options: build from scratch or stitch together point solutions. Building from scratch meant writing a real-time comments layer (WebSockets, Pusher, Firebase), an approval routing engine, a notification system, and an audit log — each of which is a non-trivial engineering project. A team that did all four correctly would spend 6-12 weeks on infrastructure that delivered no new product value. Most teams underbuilt: they shipped commenting without approval flows, or approval flows without audit trails, or notifications without the underlying threading that makes them useful.

The alternative was stitching together point solutions: Intercom for notifications, a bespoke approval layer in the CRM, comments in a third-party document tool like Notion or Confluence that was not embedded in the product. This created fragmentation — the review layer lived outside the product, reducing the native experience and creating coordination overhead.

For AI-specific governance, the situation was even worse: there were essentially no purpose-built tools for managing the human-in-the-loop review of AI outputs, which means every team building an AI-native product was building the governance layer from first principles.

## 4. Product Mechanics

Velt provides a set of embeddable React components (with Vue and Angular adapters) that drop into an existing application and deliver the following capabilities: contextual comment threads that can be attached to any element, document, cell, or canvas; approval flows where reviewers can approve, reject, or request changes on any object; review agent integration, where an AI agent takes the first pass and flags issues before a human reviewer sees them; real-time collaborative cursors and co-editing; follow mode (where one user's view tracks another's); notifications and mentions across the collaboration layer; and an audit trail that records every comment, approval, rejection, and agent action with timestamps and actor identities.

The key architectural decision is that comments and approvals are attached to arbitrary application elements — not to documents in an abstract sense, but to a specific cell in a spreadsheet, a specific node in a workflow diagram, or a specific chart in an analytics dashboard. This contextuality is what separates Velt from a generic commenting tool: the comment lives on the data object, not beside it, which means the discussion is always in context with the thing being discussed.

The agent governance layer is the newer addition: review agents and human reviewers work on the same object in the same thread, under the same approval rules, and the output (approved or rejected) triggers a webhook that applies the change to the host application. The "pull request for your product" framing is intentional — it imports the Git PR mental model into the world of AI-generated application outputs.

## 5. Key Wedge and Differentiation

Velt's wedge is developer experience and time-to-value. The founding promise — "first integration in under a week, free tier, no credit card" — is targeted at developer-led adoption: the individual engineer or startup CTO who needs to add collaboration features and does not want to build them. This PLG motion (product-led growth through developers) is a proven approach in the developer tools market (Stripe, Twilio, Segment all used it) and creates a flywheel where Velt's components appear in production applications, developers on those applications discover Velt, and adoption spreads organically.

The differentiation from the incumbent alternative (building it yourself) is time: six weeks of custom work versus one week of Velt integration. The differentiation from other collaboration SDKs (Liveblocks, which is the most direct comparable) is the approval and audit layer, which Liveblocks does not natively provide. The differentiation from AI governance platforms (which are mostly focused on model monitoring and safety, not application-layer review) is the developer-friendly SDK interface and the integration with the application's own data objects.

## 6. Customer Profile

Velt's primary customers are product engineering teams at B2B SaaS companies that are building collaborative or AI-native products. The most natural verticals are: (a) analytics and BI tools (where teams discuss data collaboratively and need to approve dashboard configurations); (b) financial modeling tools (where multiple users co-edit models and a controller must approve before publication); (c) document and content tools (where the workflow is inherently review-and-approve); (d) AI-native applications where agents generate outputs that require human review before deployment. The use-case pages (analytics, form builder, sheets, task manager) confirm this vertical targeting.

The TechCrunch coverage and the YC W22 batch suggest Velt has been operating for several years and likely has a meaningful customer base. The progression from "Superflow" (early product, focused on website review) through the Velt brand (broader collaboration SDK) to the current agent governance positioning reflects a company that has iterated toward a larger market opportunity as the AI wave created it.

## 7. Business Model and Pricing

Velt offers a free tier (free API key, no credit card required) as the developer acquisition motion, with paid tiers based on usage (likely monthly active users on the collaboration features or number of collaboration events). This is consistent with the developer tool playbook: free entry to get the SDK into production, monetization as the application scales and the collaboration usage grows. The publicly stated first integration in under a week implies a low friction trial-to-production path that supports the self-serve model.

The enterprise expansion from developer-led adoption is a known pattern: an individual developer at a mid-size company integrates Velt, the application scales, the collaboration features become critical infrastructure, and the engineering team's management enters into an enterprise contract with SLAs, SSO, audit log exports, and dedicated support. This is how Twilio, Segment, and Liveblocks have expanded from developer adoption to enterprise contracts.

## 8. Competitive Landscape

The collaboration SDK landscape includes: Liveblocks (the most direct competitor — real-time collaboration infrastructure with a similar developer-first approach, raised $20M Series A), Cord (developer-first commenting SDK, raised $8M, appears to have wound down), Pusher (real-time messaging infrastructure, broader but lower-level), and Firebase/Supabase (real-time database with some collaboration primitives). For the AI governance layer specifically, the direct competitors are sparse: workflow orchestration tools like Temporal and Prefect handle process governance but not application-level review; AI safety platforms operate at the model level, not the application level.

The most significant competitive risk is Liveblocks, which has more funding and is also pursuing the developer-first collaboration infrastructure market. The differentiation from Liveblocks centers on the approval and audit layer: Liveblocks is primarily focused on multiplayer editing presence (cursors, co-editing), while Velt's pitch is the full review governance stack (comments + approvals + review agents + audit trail). As both products expand, the overlap will grow.

## 9. Expansion Path

Velt's expansion paths are significant. First, the AI governance use case is the most important near-term opportunity: as every B2B SaaS company adds AI agents to their product, the need for a human-in-the-loop review layer becomes a first-order requirement, and Velt's infrastructure is purpose-built for it. This expands the addressable market from "companies building collaborative products" to "every company deploying AI agents." Second, vertical-specific offerings: financial services (where audit trails and approval workflows are regulatory requirements), healthcare (where the human review of AI diagnostic outputs is a clinical workflow requirement), and legal (where document review and approval are fundamental to the product) all have acute versions of the review governance problem and would support premium pricing. Third, the audit trail product could be marketed independently as a compliance feature — a standalone product for application developers who need to prove to their customers that AI outputs were reviewed and approved.

The GitHub presence (velt-js) is a meaningful expansion asset: open-source adoption drives developer discovery at a cost basis that paid acquisition cannot match.

## 10. What Is Missing from Public Data

Key missing information includes: (a) the current ARR and growth rate — the company has been operating since W22 (2022) and has 15 people, which implies meaningful revenue, but no numbers are publicly available; (b) the customer count and distribution — the use cases suggest multiple verticals but no specific customer references are named; (c) the current focus between the "collaboration SDK for developers" positioning and the "agent governance layer" positioning — these are related but distinct markets with different buyers and go-to-market motions; (d) the competitive dynamics with Liveblocks specifically — both companies are operating in the same space and the win/loss analysis would be informative; (e) the developer funnel metrics — what percentage of developers who add the free API key have production integrations, and how long does it take to go from integration to paid; (f) Rakesh Goyal's specific role relative to the technical founding — his background is product management (Google AR in Maps and Search), and the technical founding story is not fully disclosed.

The pivot history (Superflow to Velt, from website review to general collaboration SDK to agent governance) is a significant strategic narrative that deserves exploration: each pivot reflects a theory of the market, and understanding what drove each transition reveals the quality of the team's market judgment.

## 11. Founder Interview Questions

1. Your product has gone through at least two significant repositionings — from Superflow (website review) to Velt (general collaboration SDK) to the current agent governance layer positioning — what drove each of those transitions, and at what point did you recognize that the AI governance angle was the bigger opportunity?

2. Liveblocks is your most direct comparable and has raised a Series A — how do you characterize the competitive differentiation in head-to-head evaluations, and are there deals you have lost to them? What does a deal lost to Liveblocks look like?

3. The "pull request for your product" framing is a powerful mental model — which customer segment resonates most strongly with that framing, and in which segment does it fall flat because the PR mental model does not map to their workflow?

4. Rakesh, you spent 9 years as a PM at Google on AR and Maps products — how does that background specifically inform the product decisions at Velt, and what did you learn at Google about building developer platform products at scale that you are applying here?

5. The review agent that takes the first pass before a human reviewer is a compelling feature — can you describe a production customer who is using this feature, what the agent is reviewing, what the acceptance rate is on agent-approved outputs, and how human reviewers interact with agent-flagged issues?

6. Your GitHub repository (velt-js) and open-source presence — how does open-source adoption translate to paid conversion in your current funnel, and what is the ratio of open-source users to paying customers?

7. Financial services and healthcare both have audit trail requirements that could make Velt's audit log a compliance product rather than just a collaboration feature — have you pursued either of those verticals with specific compliance messaging, and what regulatory frameworks are your customers operating under?

8. The free tier is your developer acquisition motion — what is your activation rate (developers who add the API key and ship to production), and what is the average time from first API key to first paid contract?

9. You have 15 people in W22, which is a longer runway than typical YC companies at this stage — what does the team composition look like (engineering vs. GTM vs. design), and what has the revenue growth curve looked like over the past 24 months?

10. The audit trail feature records who allowed what and when for every human and agent decision — what are the data retention requirements your enterprise customers impose on this log, and how does your data architecture handle long-retention, high-volume audit log storage in a cost-effective way?
