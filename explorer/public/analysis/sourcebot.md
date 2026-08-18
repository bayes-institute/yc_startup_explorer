# Sourcebot -- VC Investment Memo

**Batch:** F25 | **Founded:** 2024 | **Team:** 3 | **Location:** San Francisco, CA
**Stage:** Early (YC F25) | **Category:** Developer Tools / AI / Open Source

---

## 1. Industry Reality and Underlying Pain

Large engineering organizations face an acute code comprehension crisis. As codebases grow to millions of lines spread across hundreds of repositories -- monorepos, polyglot stacks, open-source dependencies, microservices -- engineers spend an outsized portion of their time not writing code but understanding it. New hires take three to six months to become productive. Senior engineers become de facto human search indexes.

The problem has a second, newer dimension: AI coding agents. Tools like GitHub Copilot, Cursor, Devin, and Claude Code operate with visibility limited to the files open on a developer machine. They hallucinate APIs that do not exist in the codebase, duplicate logic that already lives in another module, and propose changes that conflict with established patterns. The context gap between what an AI agent knows and what the full codebase contains is a structural deficiency that grows worse as codebases grow larger.

---

## 2. Why This Problem Deserves a Company Now

**AI agent adoption is accelerating enterprise engineering workflows.** As companies invest in agentic development, the quality of AI output is directly proportional to the quality of codebase context those agents receive. The context layer for agents is becoming infrastructure, not a feature.

**Sourcegraph pricing and complexity have created a market opening.** The incumbent has dramatically increased prices and enterprise overhead. Sourcebot explicitly positions as less than half the price with equivalent core functionality -- a gap that exists because Sourcegraph has moved upmarket.

**On-premise deployment has become a hard enterprise requirement.** With security scrutiny around source code, enterprises will not send their entire codebase to a SaaS vendor without approval. Sourcebot self-hosted open-source architecture eliminates this friction entirely.

---

## 3. What Customers Did Before

**Sourcegraph:** The dominant incumbent. Feature-rich but expensive, slow to deploy, and SaaS-heavy. Enterprise approval cycles are long; costs are significant at scale.

**GitHub Code Search:** Free and improving but lacks AI-powered Q&A and cross-repo semantic understanding. Inadequate for organizations with hundreds of repositories.

**grep / ripgrep:** Used by developers locally but requires cloning repos individually and lacks any AI layer. Zero organizational sharing of search context.

**Human subject-matter experts:** PMs, support teams, and new hires ping senior engineers with questions that could be answered by a well-indexed codebase. Engineering time is consumed by knowledge transfer rather than building.

**No agent context at all:** AI coding assistants are deployed with no cross-repo awareness -- engineers accept hallucinations as a cost of using the tools.

---

## 4. Product Mechanics

Sourcebot is deployed entirely on-premise via a single npx command (npx setup-sourcebot), making it one of the fastest enterprise developer tools to reach a working state.

**Regex and symbol-level code search:** Instantly searches millions of lines of code across every repository and branch. Symbol navigation allows jumping to definitions, finding references, and tracing call chains.

**AI-powered Q&A across repositories:** Developers, PMs, and support teams ask natural language questions and receive answers drawn from across thousands of repositories using flagship reasoning models. Integrations with Jira and Confluence extend the knowledge layer beyond code.

**Agentic context layer:** The most differentiated capability. AI coding agents (Copilot, Cursor, Claude Code) operating through Sourcebot receive relevant snippets, symbol definitions, and cross-repo context -- substantially reducing hallucinations and improving coherence with the wider codebase.

**Deployment:** Fully on-prem. No sensitive code leaves the enterprise infrastructure -- enabling rapid deployment past enterprise security reviews.

---

## 5. Key Wedge and Differentiation

**Open source enables bottom-up enterprise adoption.** An individual engineer installs Sourcebot without procurement approval. Their team adopts it. The organization standardizes. By the time the vendor conversation begins, Sourcebot is already production-deployed. This is the same motion that drove Elasticsearch, HashiCorp, and Grafana to enterprise scale.

**On-prem architecture passes security reviews that competitors fail.** Enterprises increasingly cannot approve SaaS tools that receive source code. Sourcebot architecture eliminates this blocker entirely -- deployment happens in minutes before competing tools get approval.

**Price undercuts Sourcegraph by more than half.** Organizations already paying Sourcegraph are pre-qualified buyers. The switching cost is low; the price incentive is large.

**Agentic context layer is a forward-looking wedge.** As enterprises move toward AI-assisted development, the tool that provides codebase context becomes foundational infrastructure. Sourcegraph did not prioritize this early.

---

## 6. Customer Profile

**Primary -- Large enterprise engineering teams:** Organizations with complex, multi-repository codebases. Current disclosed users include NVIDIA, Red Hat, Wikimedia, and Arista Networks -- organizations with 1,000+ engineers, mature DevSecOps requirements, and existing Sourcegraph deployments.

**Secondary -- Non-engineering knowledge workers:** PMs, support engineers, QA teams, and new hires who need answers about what code does. Sourcebot AI Q&A reduces engineering interruptions.

**Tertiary (emerging) -- AI agent operators:** Teams running autonomous coding workflows (Devin, SWE-agent) that need a context provider for cross-repo awareness.

---

## 7. Business Model and Pricing

**Freemium open-source base:** The core product is free and self-hosted, seeding the install base with no friction.

**Pro plan:** Pricing not publicly disclosed. Likely per-seat or per-instance with additional features (advanced AI models, more integrations, analytics).

**Enterprise plan:** For organizations requiring SLAs, dedicated support, SSO, and compliance features.

Revenue model depends on converting the large organic install base to paid plans. The open-source strategy trades immediate revenue for distribution scale, then monetizes through feature differentiation and support. The primary risk is the free rider problem -- large enterprises running Sourcebot without upgrading.

---

## 8. Competitive Landscape

| Competitor | Strength | Weakness vs. Sourcebot |
|---|---|---|
| Sourcegraph | Enterprise feature depth, brand | 2x+ price, complex deployment, SaaS data concerns |
| GitHub Code Search | Free, GitHub-integrated | No AI Q&A, no cross-org context, no on-prem |
| Greptile | AI code Q&A, good UX | SaaS-only, no on-prem, no regex search |
| Cursor / Copilot | Writing assistance, wide adoption | No cross-repo context layer; not a search product |
| OpenGrok | Open source code search | No AI layer, legacy UX, limited active development |

The most credible competitive risk is Sourcegraph improving its price/value ratio or launching an open-source offering. The second risk is GitHub building more powerful on-prem code intelligence given Microsoft access to the full GitHub graph.

---

## 9. Expansion Path

**Near-term (0-18 months):** Convert the organic install base at NVIDIA, Red Hat, and similar enterprise accounts to Pro/Enterprise plans. Deepen integrations with AI coding agents -- specifically MCP (Model Context Protocol) compatibility with Claude Code, Cursor, and Copilot to become the de facto context provider.

**Mid-term (18-36 months):** Expand the knowledge layer beyond code to include documentation, tickets, and communications -- becoming an enterprise knowledge graph. Compete directly with Confluence and Notion for engineering knowledge.

**Long-term:** Position as the intelligence layer across enterprise engineering -- powering code review assistance, dependency analysis, security scanning, and architecture decision support.

---

## 10. What Is Missing from Public Data

- ARR or revenue metrics of any kind
- Conversion rate from open-source installs to paid Pro/Enterprise plans
- Total number of active self-hosted installations beyond named enterprise accounts
- Specific Pro and Enterprise pricing tiers
- Retention data or churn rates
- Whether external funding has been raised beyond YC
- Technical architecture of the retrieval system underlying AI Q&A at scale
- Roadmap for MCP and agent integration specifics

---

## 11. Founder Interview Questions

1. What is the current conversion rate from self-hosted open-source installs to paid Pro or Enterprise plans, and what is the primary trigger for that upgrade decision -- is it features, support, compliance, or something else?

2. How does the AI Q&A system work at scale across thousands of repositories -- what is the retrieval architecture, and how do you handle stale indexes as codebases change rapidly?

3. NVIDIA, Red Hat, and Arista are on vastly different technology stacks and security postures. What has surprised you most about deploying across such different enterprise environments?

4. You are explicitly targeting Sourcegraph displacement. What percentage of your active enterprise customers are former Sourcegraph users, and what was their primary stated reason for switching?

5. Is Sourcebot currently MCP-compatible? Do you have live integrations with Cursor, Copilot, or Claude Code, and what does agent-driven usage look like in practice?

6. What percentage of your largest enterprise deployments are on the free tier versus paid, and what has been most effective at pushing free users toward upgrade?

7. With a team of three, how are you managing enterprise support relationships with companies like NVIDIA alongside product development? Where is the primary capacity constraint?

8. As AI models improve in in-context reasoning abilities, does the case for a dedicated code search layer weaken? How do you think about defensibility if models get dramatically better at understanding large codebases without an external retrieval layer?

9. What is the 18-month product roadmap, and what would be the single most impactful thing you would build with 10x your current engineering capacity?

10. Nicolas Dessaigne (Algolia) is your YC group partner. How have his search and enterprise SaaS perspectives shaped your thinking about Sourcebot architecture and go-to-market?
