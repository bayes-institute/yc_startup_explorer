# Investment Memo: Naive
**Unified Agent Infrastructure**
*YC Spring 2025 | Founded 2025 | San Francisco | 8 employees*
*Raised: $28.5M (reported Aug 2026)*

---

## 1. Industry Reality and Underlying Pain

Autonomous AI agents are rapidly moving from demo to deployment, but they consistently stall at the infrastructure layer. A coding agent, a customer-service agent, or a business-automation agent ultimately needs to do things in the real world: hold money, send communications, authenticate end users, execute long-running tasks, call external APIs, and spin up compute. Today, assembling that stack means a developer must independently integrate Stripe or Plaid for payments, AWS or Fly.io for compute, Supabase or Auth0 for identity, Twilio for communications, and dozens of other services -- each with its own API, credentials management, billing relationship, and failure modes. For a human engineering team building a single product, that cost is painful but manageable. For an agent that must spin up its own sub-agents or provision new business entities on demand, it is a hard blocker. Every additional integration is a new surface for the agent to hallucinate credentials, exceed rate limits, or fail silently. The combinatorial explosion of agent-needs-X-capability quickly becomes unmanageable when X must be assembled from 15 different vendors.

There is a deeper structural issue: existing cloud primitives were designed for humans, not agents. IAM roles, billing dashboards, and compliance flows assume a person is filling out a form or reviewing an invoice. Agents need policy-governed access (not open API keys), spend caps enforced at authorization time (not alert-after-the-fact dashboards), and identity that includes KYC/KYB so the agent can legally transact. None of the incumbents -- AWS, GCP, Azure, Stripe, Twilio -- have fundamentally rethought their surface for an agentic world.

---

## 2. Why This Problem Deserves a Company Now

Three simultaneous shifts are converging in 2025. First, frontier models (GPT-4o, Claude 3.5, Gemini 1.5) are reliable enough that developers are shipping agents to production rather than keeping them in sandboxes. Second, coding agents like Cursor and Claude Code now write infrastructure setup code automatically -- meaning the bottleneck is no longer writing the code but having coherent, agent-readable primitives for that code to call. Third, the proliferation of agentic startups is creating massive demand for shared infrastructure rather than every team rebuilding the same payments-plus-identity-plus-compute stack from scratch.

This is the moment when the picks-and-shovels layer of the agent economy should be built. Whoever standardizes the config surface and becomes the default runtime for agents benefits from enormous switching costs once agents are deployed at scale. Naive is making an explicit bet that the winner of this layer will be determined in the next 12-18 months.

---

## 3. What Customers Did Before

Before Naive, teams building agents faced three options. Option one: manually stitch together 10-20 best-of-breed services, each requiring separate accounts, billing, and error handling -- a 2-4 week engineering effort just to get a basic agent to transact in the real world. Option two: rely on narrow agent frameworks (LangChain, CrewAI, AutoGen) that handle orchestration but explicitly do not handle payments, identity, or real-world actions. Option three: use no-code platforms (Zapier, Make) that abstract some integrations but cannot provision infrastructure programmatically or at the per-agent level. None of these options supported the concept of giving each agent its own isolated compute namespace, its own payment card with hard spend limits, its own verified business identity, and a governance layer that enforces policy before any action fires.

---

## 4. Product Mechanics

Naive's core interface is a single declarative config file -- naive.config.ts -- that a developer or coding agent writes to declare what capabilities an application, agent, or company needs. The platform then provisions 46 primitives across seven categories:

- **Hosting and Compute**: Fullstack apps, serverless functions, GPU workloads deployed in seconds on managed compute.
- **Payments and Billing**: Scoped virtual cards with hard spend limits enforced at card authorization. The agent cannot exceed the cap -- there is no alert-after-the-swipe model. Includes invoicing to bill end customers.
- **Identity**: KYC, KYB, US LLC/EIN registration, email address, and phone number -- a verified business identity per agent.
- **Agent Runtime**: Two runtime options -- Vetta for durable agent teams (one lead agent, typed roster, stateful board that survives crashes) and Hermes for lighter workloads.
- **Connections**: Stripe, Supabase, Vercel, QuickBooks, and 100+ third-party tools accessible through one surface.
- **Model Routing**: 300+ models through one router with smart routing per task, automatic fallbacks, and exact-cost metering on a single API and balance.
- **Governance**: Allow/deny lists per agent and per end-user, MCP tools scoped at the session level (zero standing access), sensitive primitives that block until a human approves, and full audit logs with replay capability. Cards and sessions can be revoked mid-flight.

The key architectural insight is that coding agents write one declarative file far more reliably than they chain twenty separate API calls. Naive is betting that the config file is the natural interface layer between agent and infrastructure.

---

## 5. Key Wedge and Differentiation

Naive's primary differentiation is governance-first design for agents specifically. Competitors selling infrastructure to humans can afford to make governance an afterthought -- most developers do not need hard spend caps enforced at the card level or per-session MCP scoping. But in an agentic world, the absence of hard guardrails means an agent can rack up thousands of dollars of charges before any human notices. Naive enforces policy at every primitive before money moves or a tool fires -- this is a fundamentally different trust model than legacy cloud services.

The secondary differentiation is the single-config, single-balance, single-API surface. An agent managing its own infrastructure via Naive does not need to manage 20 different API keys and billing accounts. This dramatically reduces the surface area for agent hallucination and credential leakage. The launch headline -- a coding agent writes naive.config.ts and provisions all infrastructure -- is positioned squarely at the coding agent workflow, which is the highest-velocity entry point into the market.

---

## 6. Customer Profile

Primary ICP: AI-native startups and solo developers building agent-powered products who want to avoid assembling custom infrastructure stacks. Secondary ICP: enterprises deploying internal automation agents who need audit logs, governance controls, and identity that satisfies compliance requirements. The $28.5M raise and 6 open job postings suggest they are expanding beyond early adopters into a more structured go-to-market. YC partner Andrew Miklas (formerly PagerDuty co-founder) as primary group partner signals credibility with infrastructure-focused founders and enterprise buyers.

---

## 7. Business Model and Pricing

Naive operates on a usage-based infrastructure model -- one API, one balance. Revenue comes from consumption of the 46 primitives (compute, model calls, payment processing fees, identity verification costs). The virtual card product implies interchange revenue as well as potential markup on payment processing. The model gateway with 300+ models likely carries a margin on API calls routed through the platform. This is a high-volume, low-margin per-transaction business that requires significant scale to generate meaningful revenue, but benefits from high stickiness once agents are deployed and the config file is committed to a production codebase.

---

## 8. Competitive Landscape

- **AWS/GCP/Azure**: Dominant in cloud primitives but not agent-native. No per-agent identity, no governance-first payment cards, no coding-agent-friendly config surface. They are potential acquirers or existential threats if they ship agent-native primitives.
- **Stripe**: Owns payments but not the full stack. Could theoretically expand, but Stripe's motion is developer-picks-up-Stripe, not agent-provisions-itself.
- **Modal / Fly.io / Render**: Compete on the compute and hosting layer but lack payments, identity, and governance.
- **LangChain / LlamaIndex**: Framework competitors, not infrastructure competitors. They handle orchestration, not real-world actions.
- **E2B**: Provides sandboxed code execution environments for agents but is narrow in scope versus Naive's full-stack approach.
- **Autoblocks / Braintrust**: Focus on observability and evaluation, adjacent but not directly competing.

The most credible competitive threat is a large cloud provider deciding to build agent-native primitives natively, or Stripe partnering with a cloud to build a unified agent stack. The window for Naive to establish network effects and switching costs is probably 18-24 months.

---

## 9. Expansion Path

The natural expansion is vertical: start as infrastructure for individual agent apps, expand to become the operating system for entire agent-run businesses. The hire-autonomous-employees framing in the YC launch suggests they see the long-term vision as replacing not just DevOps tooling but entire business operating stacks. Adjacent expansion includes: (1) a marketplace of pre-built agent templates, (2) managed compliance services for regulated industries, (3) financial services (lending against agent-held revenue, treasury management for agent businesses), and (4) an agent-to-agent transaction network where Naive becomes the clearing house for value exchange between autonomous agents.

---

## 10. What Is Missing from Public Data

- Revenue figures and current ARR are not disclosed.
- Number of active deployed agents on the platform is unknown.
- The $28.5M raise details (investors, valuation, pre- vs. post-money) need verification beyond the TechCrunch headline.
- Actual take rate on payment processing and model routing is not published.
- Enterprise vs. SMB/developer mix is unclear -- critical for evaluating whether they can sustain the high-touch sales motion required for enterprise governance use cases.
- Technical details of the Vetta durable agent runtime vs. Hermes and how they handle failure recovery are not public.
- Whether the US LLC/EIN incorporation is actually provisioned automatically (with what legal entity structure) or is a white-label service needs clarification.

---

## 11. Founder Interview Questions

1. What is the current ARR and month-over-month growth rate, and how does revenue break down between compute, payments, model routing, and identity primitives?
2. How many production agents are actively running on the platform today, and what does the retention curve look like at 30, 60, and 90 days post-deployment?
3. The governance layer is core to the pitch -- how do you enforce hard spend caps at card authorization without adding latency that breaks agent workflows, and what failure modes have you observed in production?
4. What is the actual margin structure on the model gateway, and how do you prevent customers from bypassing Naive's routing by calling model providers directly once they understand the routing logic?
5. The $28.5M raise is significant for a team of 8 founded in 2025 -- what did YC and the lead investor see as the primary investment thesis, and what milestone is attached to this capital?
6. AWS, GCP, and Stripe all have agent-native products on their roadmaps -- what is your defensible moat in the 18-month window before they ship, and what lock-in mechanism keeps agents on Naive once they could migrate?
7. The US LLC/EIN incorporation feature is legally complex -- who is the registered agent, what is the liability structure if an autonomous agent incorporated by Naive commits fraud, and have you obtained legal opinions on this?
8. How do you handle a scenario where an agent provisioned on Naive is used for money laundering or regulatory violations -- what AML/KYC controls exist at the agent entity layer?
9. Your ICP appears to be AI-native startups, but the governance features suggest enterprise appeal -- where are you actually seeing the most traction, and does your sales motion today match that customer profile?
10. What does one config file look like for a complex multi-agent system with hundreds of sub-agents, each needing different spend limits and tool permissions -- is the config model composable at scale or does it break down?
