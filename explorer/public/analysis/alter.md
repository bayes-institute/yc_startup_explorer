# Alter — VC Analyst Investment Memo

**YC Batch:** S25 | **Location:** New York City, NY | **Category:** AI Security / DevSecOps / Developer Tools
**Team:** 2 | **Founded:** 2025 | **Website:** https://alterauth.com/
**Data Confidence:** Medium-High — Documentation site, pricing page, and how-it-works page all crawled with substantive product detail; very early stage with limited external validation.

---

## Industry Reality and Underlying Pain

The explosion of AI agent deployments in enterprise software has created a security problem with no adequate solution: how do you give an AI agent the access it needs to do its job without giving it access to everything else? Traditional identity and access management (IAM) systems were designed for human users and service accounts — entities that authenticate once and then operate within predefined permissions. AI agents break this model in several ways. An agent may need to call dozens of different APIs and tools in a single workflow, each requiring different credentials. Agents are autonomous — they make decisions about which tools to call and in what sequence without human approval for each step. And agents are persistent — they run continuously or in complex orchestrations where long-lived credentials create significant blast radius if compromised.

The result is that most enterprise teams deploying AI agents today are doing one of two problematic things: giving agents overly broad permissions (a service account with administrator-level access, or API keys with no scope restrictions) because scoping permissions properly is too complex to do manually for every tool call, or creating cumbersome approval workflows that negate the productivity benefits of autonomous agents. Neither is acceptable in a production environment at a financial institution, a healthcare company, or any other regulated enterprise. The problem is acute: a rogue DROP TABLE query or a payment processed above policy limits executed by an agent with excessive permissions is a catastrophic outcome, not a recoverable one.

## Why This Problem Deserves a Company Now

The timing is driven by the AI agent deployment wave. In 2023-2025, AI agents moved from research to production in enterprise environments at a pace that left security tooling far behind. Traditional IAM vendors (Okta, CyberArk, Palo Alto Networks) built their products for human identity and static service accounts — their architectures require significant re-engineering to handle ephemeral, scope-specific credentials that need to be issued and rotated in seconds for individual agent tool calls. Meanwhile, the MCP (Model Context Protocol) ecosystem and frameworks like LangChain, CrewAI, and AutoGen have made it easy for developers to build multi-tool agent workflows without thinking carefully about the security model.

Both founders bring directly relevant experience. Srikar Dandamuraju spent time at Goldman Sachs scaling GSAM's post-trade infrastructure, a context where credential management and audit compliance are existential concerns. Kevan Dodhia co-founded Compute.ai (acquired by Terizza in 2025), which sold into highly regulated enterprises including LSEG — he has firsthand experience of the security requirements that regulated enterprises impose on compute infrastructure.

## What Customers Did Before

Before Alter, development teams building AI agents handled credential management through a combination of inadequate approaches. Long-lived API keys stored in environment variables or secrets managers like AWS Secrets Manager or HashiCorp Vault — functional for human-developed services but not designed for per-call credential scoping. Broad service account permissions because scoping per tool call requires custom engineering for every integration. Custom middleware that attempted to implement authorization logic inline in agent code — expensive to build, hard to maintain, and not auditable by security teams in a standardized way. No audit trail adequate for compliance purposes. The result was either agents that were security liabilities (overpermissioned) or agents that were operationally crippled (underpermissioned and constantly failing tool calls).

## Product Mechanics

Based on the documentation and pricing pages, Alter (branded "Alter Vault") operates as a credential management and authorization layer that sits between an AI agent and the tools/APIs it calls. The core flow, per the documentation, involves four primitives: credential issuance (generating ephemeral, scope-narrowed access tokens for specific tool calls), authorization (checking each request against granular policies before it is executed), audit (logging every request with full parameter-level detail in real time), and rotation/expiration (credentials are automatically revoked after use, in seconds). The system supports OIDC identity providers for connecting agent identities to existing enterprise identity infrastructure. The "parameter-level" authorization is particularly notable — it means the system can block a DROP TABLE SQL command even if the agent is generally authorized to query a database, or block a payment above a policy-specified limit even if the agent is authorized to initiate payments.

The pricing page reveals four tiers: Free (10K API calls/month, 30-day audit retention), Starter ($0.50/1K calls overage, unlimited audit retention), Growth (1M calls/month), and Enterprise (custom). This tiered model suggests the product is designed for self-serve developer adoption that scales into enterprise procurement.

## Key Wedge and Differentiation

Alter's key insight is that AI agent security requires a fundamentally different abstraction than traditional IAM: instead of identity-based access control (this service account has these permissions), you need call-by-call authorization with ephemeral credentials, because an agent that is "allowed" to call a database for SELECT queries should not be allowed to run that same SELECT query against a production table with customer PII if the task only requires aggregate statistics. The parameter-level authorization is the most technically distinctive feature — it is effectively policy enforcement at the level of the actual operation being performed, not just the tool being called.

The zero-trust framing is directionally correct for the market: enterprise security buyers are already familiar with zero-trust network access (ZTNA) from Zscaler and Cloudflare, and zero-trust for AI agents is a natural extension of that mental model. The CISO-ready dashboard and compliance reporting for SOC 2, HIPAA, GDPR are table stakes for enterprise sales in regulated industries — that Alter is building these from the start suggests the founders understand the enterprise buying process.

## Customer Profile

The primary buyer is the CISO or head of security at companies deploying AI agents in production. The user is the developer or DevSecOps engineer implementing the agent workflow. The wedge customer is likely an enterprise in a regulated industry — financial services, healthcare, legal — where a compliance audit that uncovers an overpermissioned AI agent is an existential risk. The founders' backgrounds (Goldman Sachs, LSEG-adjacent enterprise sales) suggest initial traction in financial services. The free tier is designed to pull in individual developers who then advocate for enterprise adoption at their companies — a classic bottom-up enterprise motion.

## Business Model and Pricing

The pricing page reveals a freemium SaaS model. Free tier: unlimited connections, 10K API calls/month, 30-day audit log retention, community support. Starter tier: 100K calls/month with $0.50/1K overage, unlimited audit retention, dedicated Slack channel. Growth tier: 1M calls/month, priority support. Enterprise tier: custom pricing with custom deployments, custom networking, custom integrations. The overage pricing of $0.50/1K calls aligns the business model with AI agent usage growth — as customers deploy more agents making more tool calls, Alter's revenue scales with that usage. This is a strong model if AI agent deployments grow as anticipated.

## Competitive Landscape

The AI agent security space is nascent but crowding rapidly. Key players include: Portkey (AI gateway with security features, though more focused on LLM routing), LangFuse (observability for LLM applications, with some security features), Galileo (AI quality and safety monitoring), Guardrails AI (output validation for LLMs), and various API gateway vendors adding AI-specific features. Traditional IAM vendors like Okta, CyberArk, and SailPoint are building AI agent identity features, though their architecture requires significant re-engineering for the ephemeral credential use case. The most direct competitor space — purpose-built zero-trust access control specifically for AI agents — appears to be relatively uncrowded as of the S25 batch, which validates the timing thesis. The risk is that this space will attract significant competition from well-funded incumbents within 18-24 months.

## Expansion Path

From the initial position as an AI agent credential and authorization platform, natural expansion paths include: first, expanding the policy engine to cover more complex compliance use cases (SOX, PCI-DSS, HIPAA-specific controls for healthcare); second, expanding the observability layer to include anomaly detection (flagging when an agent's tool call pattern deviates from expected behavior, a security signal); third, expanding into the MCP ecosystem directly as AI agent tool protocols standardize; fourth, expanding from AI agent security to a broader agentic workflow governance platform that covers not just credentials but also approval workflows, rate limiting, and cost controls. The longer-term vision could be an enterprise control plane for all AI agent activity, which would position Alter as foundational infrastructure rather than a point solution.

## What Is Missing from Public Data

The company was founded in 2025 and is a two-person team as of the S25 batch. Revenue, customer count, and production deployments are not disclosed. The technical depth of the "parameter-level authorization" feature is described in marketing language but not detailed technically — the implementation complexity of parsing arbitrary SQL, REST API calls, and LLM tool call payloads to enforce parameter-level policies is substantial. It is unknown whether Alter has established any enterprise design partner relationships or LOIs. The competitive threat from Okta, CyberArk, and other incumbents who have significantly larger go-to-market resources is not addressed in public materials. The speed of enterprise security procurement — which is notoriously slow — versus the company's runway as a two-person team is a key risk.

## Founder Interview Questions

1. You describe parameter-level authorization — blocking a DROP TABLE or a payment above policy limits at the individual call level. Can you walk through technically how this works for a specific example like a SQL database tool call?
2. You have Goldman Sachs and LSEG-adjacent enterprise backgrounds. Have you sold to any financial services or healthcare companies yet, and what does that sales cycle look like?
3. The free tier with 10K API calls/month suggests a self-serve motion. How many free-tier users have you converted to paid, and what is the conversion trigger?
4. Okta, CyberArk, and Palo Alto Networks all have large enterprise security sales teams and are adding AI agent security features. How do you differentiate from their roadmaps, and what is your plan if they match your core features?
5. What is your current monthly burn rate and runway? As a two-person team, what is the sequencing of hires you need to make to reach your next milestone?
6. How do you handle the latency cost of inserting Alter into every tool call? What is the P99 latency overhead, and is that acceptable for production agent workflows?
7. Your pricing is $0.50 per 1K API calls in overage. For a large enterprise running millions of agent tool calls per day, this could become very expensive. How do you think about pricing for high-volume customers?
8. What is your current design partner pipeline — how many companies are running Alter in production versus in testing?
9. The MCP (Model Context Protocol) ecosystem is standardizing how AI agents interact with tools. Are you building natively on top of MCP, and how does that affect your architecture?
10. You mention SOC 2, HIPAA, and GDPR compliance as supported standards. Have you gone through a formal compliance certification for Alter itself, and what does your enterprise security questionnaire process look like?
