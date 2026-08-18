# Investment Memo: Doublezero

**Batch:** S24 | **Stage:** Early | **Location:** Not disclosed | **Team:** 2
**Website:** https://doublezero.tech | **YC Profile:** https://www.ycombinator.com/companies/doublezero
**Founders:** Scott Moss, Travis Ueki | **YC Partner:** Garry Tan

---

## 1. Company Overview

Doublezero is a developer platform for building, operating, and monetizing autonomous AI agents. The platform provides the infrastructure layer that agent developers need but do not want to build themselves: reasoning frameworks, state management, analytics, monetization tooling, and a runner UI. Developers focus on creating agent tools; Doublezero handles the rest.

On the user side, Doublezero provides a control interface enabling humans to interact with agents in real-time with play, pause, rewind, and intervention capabilities, and an integrated marketplace for discovering and sharing agents and tools.

The company participated in YC S24 with Garry Tan as group partner. The founding team includes Scott Moss (prev Netflix, VC, co-founder of Tipe W18) and Travis Ueki (prev Tipe W18, Coinbase S12). The YC launches reference two prior product names, Ceejay and Superfilter, suggesting significant product evolution since the original S24 pitch.

---

## 2. Problem and Solution

**The Problem:** Building production-grade autonomous agents is substantially harder than writing a single LLM call. Developers who want to ship agents face a laundry list of undifferentiated infrastructure work:
- Reasoning framework design: how does the agent decide what to do next?
- State management: what does the agent remember across sessions and tasks?
- Long-running execution management: how does a multi-hour agent task not crash or lose context?
- Observability and debugging: why did the agent make that decision?
- Monetization: how does the developer charge users for agent runtime?
- Human oversight UI: how does a user pause, review, or intervene in an agent's work?

Each of these is solvable independently, but the combination requires months of engineering work before the first real agent feature ships.

**The Solution:** Doublezero abstracts all of this infrastructure so developers can build and ship agents by writing tools (functions the agent can call) rather than building the full orchestration stack. The marketplace creates a distribution channel for agent creators and a discovery mechanism for users.

**The human intervention angle** (play, pause, rewind) is a thoughtful differentiator. Most agent platforms treat human oversight as an afterthought. Doublezero treats it as a first-class design requirement, which is the right call for enterprises that need to trust and audit AI agent behavior.

---

## 3. Market Opportunity

The autonomous agent platform market is at a genuinely early stage. Relevant analogies:

- Heroku/Render for apps: infrastructure abstraction enabling developers to ship faster
- Stripe for payments: monetization infrastructure that agent developers should not have to build themselves
- Twilio for communications: a developer-first API layer that becomes the standard for a category

**Agent development market:** As of 2026, the number of developers actively building AI agents is growing rapidly. Every enterprise software company is evaluating or building agent capabilities. The infrastructure layer to support this is nascent but will be significant.

**Platform dynamics:** If Doublezero establishes itself as the standard infrastructure layer for agent development, it captures value at the platform level, similar to how AWS captures value from every application built on it, regardless of which applications win.

**Marketplace potential:** An integrated agent marketplace adds a monetization layer (take rate on marketplace transactions) and a distribution moat: the platform with the most agents is most attractive to users, which attracts more developers.

**TAM:** Developer tools and infrastructure is a $50B+ global market. If AI agents become a significant fraction of enterprise software over the next 5 years, the infrastructure layer is a $5B+ opportunity.

---

## 4. Business Model and Monetization

Doublezero's stated offering includes monetization infrastructure for agent developers, implying Doublezero earns revenue through some combination of:

1. Developer platform subscription: monthly or annual fee for access to the infrastructure
2. Usage-based pricing: compute or agent-runtime charges (minutes of agent execution, API calls, state storage)
3. Marketplace take rate: percentage of transactions between users and agents distributed through the marketplace
4. Enterprise licensing: for organizations deploying multiple agents internally

**Revenue model quality:** The platform plus marketplace model is structurally attractive, creating multiple revenue streams and network effects. However, developer infrastructure is notoriously competitive on pricing, and the monetization component requires a substantial user base to generate meaningful take-rate revenue.

**Current monetization status:** Unknown. The company has 2 people and no disclosed ARR. It is very early.

---

## 5. Competitive Landscape

| Competitor | Positioning | Doublezero Differentiation |
|---|---|---|
| LangChain and LangGraph | Open-source agent orchestration | Doublezero offers hosted infrastructure plus monetization, not just a framework |
| LlamaIndex | Data-layer for RAG and agents | Different layer: Doublezero is more runtime infrastructure |
| E2B | Agent execution environments | Doublezero adds state, marketplace, and human oversight |
| Modal and Temporal | Compute and workflow infrastructure | Lower-level; Doublezero is agent-specific abstraction |
| CrewAI and AutoGen | Agent orchestration frameworks | Open-source; Doublezero adds hosted services and monetization |
| Relevance AI | No-code agent builder | Different ICP (non-technical); Doublezero targets developers |

**Key risk:** LangChain (LangGraph), the dominant open-source agent framework, is widely adopted and has growing enterprise support. Competing with an open-source ecosystem standard requires a compelling "why pay" story.

---

## 6. Traction and Social Proof

**Available evidence:**
- YC S24 with Garry Tan as group partner: a strong YC quality signal
- Scott Moss co-founded Tipe (YC W18, a content management API), showing a pattern of developer-focused infrastructure plays
- Travis Ueki was at Coinbase (YC S12) and co-founded Tipe: credible early-stage company builder
- Prior working relationship between founders reduces early co-founder risk

**Product evolution signals:** The launches reference two distinct prior products:
1. Ceejay: "Give Your Inbox and Calendar a Brain," an AI executive assistant product
2. Superfilter: "An executive assistant in your pocket," similar positioning

This suggests the company pivoted from user-facing AI assistant products to developer infrastructure for agent builders. The pivot is strategically sensible (infrastructure is often more defensible than user-facing apps) but means the current Doublezero positioning may be relatively recent.

**Limitations:** 2-person team, 0 job postings, no public ARR or customer data. For an S24 company (approximately 2 years post-batch), the absence of growth signals is a concern.

---

## 7. Team Assessment

**Scott Moss (Co-founder):**
- Co-founder at Tipe (YC W18), a GraphQL CMS serving developer teams, directly relevant infrastructure experience
- Engineering at Netflix: large-scale systems experience at one of the most technically demanding companies
- Former VC: provides investor perspective useful for fundraising and partnership strategy

**Travis Ueki (Co-founder):**
- Previously at Coinbase (YC S12): formative high-growth company experience at one of the most successful YC companies
- Co-founded Tipe (W18) with Scott: prior working relationship reduces early co-founder risk
- Product-obsessed per his bio; unconventional background suggesting resilience and drive

**Team assessment:** Both founders have relevant infrastructure and developer-product experience. The Tipe (W18) co-founding relationship means they have built together before, reducing early co-founder risk. Scott's VC background differentiates on fundraising and product strategy. Netflix and Coinbase experience implies exposure to large-scale systems problems.

**Concern:** At 2 people, 2 years post-batch, neither founder has public-facing evidence of a high-growth breakout product. Tipe (W18) does not appear to have been a notable success. The pivot from AI assistant apps to agent infrastructure is logically sound but adds uncertainty.

---

## 8. Technology and Moats

**Core technical components (per description):**
1. Reasoning frameworks: pre-built agent decision architectures that developers configure rather than build from scratch
2. State management: persistent memory across agent sessions, a non-trivial infrastructure problem at scale
3. Analytics: observability into agent behavior, decision paths, and performance
4. Monetization layer: usage metering, billing infrastructure, payment processing for agent transactions
5. Runner UI: human-in-the-loop interface with play, pause, and rewind, the most technically differentiated piece

**Play/pause/rewind for agents** is genuinely interesting. Most agent systems are fire-and-forget. A UI that lets users inspect agent state at any point in execution, rewind to a prior decision point, and intervene is architecturally complex and has real enterprise value for audit, compliance, and oversight. This is the most differentiated claim in the positioning.

**Moat assessment:** The infrastructure layer has natural stickiness once developers build agents on top of it: switching costs grow as the agent's state, analytics history, and marketplace presence accumulate. However, the moat is limited early and requires developer community adoption to become durable. Open-source alternatives are formidable.

---

## 9. Risks and Concerns

1. **LangChain/LangGraph ecosystem dominance:** The open-source agent orchestration community has standardized on LangChain patterns. Doublezero must convince developers to use a proprietary hosted platform instead of free open-source alternatives.

2. **Platform timing risk:** Model providers (Anthropic, OpenAI, Google) are building agent orchestration natively. If Claude or GPT-5 includes robust state management and tool use as API primitives, the independent infrastructure layer becomes less necessary.

3. **Small team for infrastructure play:** Infrastructure businesses require engineering depth for reliability, security, and scalability. 2 people cannot build production-grade multi-tenant agent infrastructure AND a marketplace AND human oversight UI simultaneously without serious tradeoffs.

4. **Product pivot history:** Two prior product launches (Ceejay, Superfilter) suggest difficulty finding product-market fit. The current Doublezero platform positioning may be the third attempt.

5. **Marketplace chicken-and-egg:** A marketplace requires both developers (supply) and users (demand). Building both sides simultaneously is expensive and slow, especially without distribution advantages.

6. **No location disclosed:** Unlike nearly all other YC companies, Doublezero lists no location: a minor but notable signal.

7. **Revenue model complexity:** Helping developers monetize agents requires attracting enough paying users to generate meaningful take rates, which depends on Doublezero first winning the infrastructure market.

---

## 10. Investment Thesis

**Bull case:** Doublezero is building the Stripe plus Heroku for the agentic era: a developer infrastructure platform that abstracts the hardest parts of agent deployment and makes monetization trivial. If the platform captures developer mindshare early, the marketplace creates a compounding distribution moat. The human oversight UI (play/pause/rewind) is a genuine technical differentiator for enterprise adoption. Scott Moss and Travis Ueki have built developer infrastructure before at Tipe and bring relevant experience. If this becomes the standard developer platform for agent builders, it is a significant business.

**Bear case:** LangChain and model-provider-native agent capabilities outcompete the independent infrastructure layer. The team has not demonstrated a breakout product in prior YC batches. The platform-plus-marketplace model is capital-intensive to bootstrap. 2 people cannot build everything described without significant delay or quality compromise.

**Key question:** Has Doublezero shipped a version of this platform that real developers are using to build real agents in production? The answer determines whether the thesis is credible or speculative.

---

## 11. Verdict and Recommendation

**Recommendation: Watch List, Revisit in 6 Months**

Doublezero addresses a real and growing market need. The founding team has relevant experience, a prior working relationship, and the right technical instincts. The human oversight UI concept is a genuine differentiator. However, the combination of a 2-person team, two prior product pivots, no disclosed traction, and an intensely competitive infrastructure landscape makes this a thesis-driven investment rather than a traction-driven one.

The YC S24 batch (Garry Tan sponsorship) is a strong quality signal, but 2 years post-batch without visible momentum warrants monitoring rather than immediate conviction.

**Revisit triggers:** Developer community traction (GitHub stars, blog coverage, conference presence); disclosed ARR above $500K; or a Series A announcement with a credible infrastructure-specialist lead investor.

**Conviction level:** Low-medium. Strong on market and team quality; weak on demonstrated execution and differentiation from open-source alternatives.

---

## 10 Founder Questions

1. How many developers are actively building agents on Doublezero today, and how many agents have been deployed through the platform? What is your month-over-month growth in developer signups?

2. Your prior launches (Ceejay, Superfilter) were user-facing AI assistant products. What specifically did not work, and what convinced you that developer infrastructure was the right pivot?

3. The play/pause/rewind agent interface is a compelling differentiator. Can you describe the technical implementation? How do you checkpoint agent state in a way that allows true rewind to a prior decision point?

4. LangGraph and CrewAI are free, open-source, and have large communities. Why would a developer choose Doublezero's hosted platform and pay for it instead?

5. What is the best agent built on Doublezero by an external developer? What does it do, and what does that tell you about your platform's strengths and limitations?

6. The marketplace model requires both agent supply and agent-buying demand. Which side are you solving first, and what is your strategy for bootstrapping the network effect?

7. What does Doublezero's monetization infrastructure actually do: do you handle billing, metering, and payments? What does a developer earn from an agent they publish, and what is your take rate?

8. Anthropic, OpenAI, and Google are building agent orchestration natively into their platforms. How does your value proposition hold if model providers include state management and tool execution as API primitives?

9. What is your current ARR and burn rate? How much runway do you have, and what is the plan for the next fundraise?

10. If you could only ship one thing in the next 90 days, what would it be, and why does that specific thing unlock the growth flywheel for Doublezero?