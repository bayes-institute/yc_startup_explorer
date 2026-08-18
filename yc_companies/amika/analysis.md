# Amika -- VC Analyst Investment Memo

**YC Batch:** F25 (Fall 2025) | **Location:** New York City, NY | **Category:** Developer Tools, AI Infrastructure
**Team:** 2 founders (Dylan Mikus, Jakub Cichon) | **Founded:** 2023 | **Website:** amika.dev
**Data Confidence:** High -- website and documentation crawled with pricing detail; also GitHub available

---

## Industry Reality and Underlying Pain

The rise of AI coding agents -- Claude Code, Codex, Cursor, GitHub Copilot -- has created a new infrastructure problem that the industry is only beginning to grapple with: where do these agents actually run, and how do engineering teams manage them at scale? The naive answer is "on a developer laptop" or "in a CI/CD container," but both break down quickly when you want to run dozens or hundreds of agent sessions simultaneously, maintain context across sessions, share secrets and configurations across a team, and inspect or replay what an agent did. Enterprise companies like Ramp, Coinbase, and Stripe have each independently built internal infrastructure to solve this problem -- sandboxed environments where coding agents can run autonomously without access to production systems, with proper secret management, environment isolation, and observability. But this is bespoke infrastructure that most engineering teams cannot afford to build themselves.

The underlying pain is that without proper infrastructure, AI coding agents are either unsafe (running with full production credentials in uncontrolled environments) or crippled (unable to run long-horizon tasks that require persistent state). A developer who wants to kick off a coding agent task and come back to a completed PR needs: a sandboxed environment with the right dependencies, a properly configured dev environment that mirrors production, access to the relevant secrets without exposing all of them, a way to review what the agent did, and a live preview of any app changes. None of these requirements are met by running Claude Code locally with default settings.

## Why This Problem Deserves a Company Now

The timing is driven by adoption. AI coding agents have gone from novelty to daily driver for tens of thousands of engineering teams in 2025. Anthropic, OpenAI, and GitHub have all invested heavily in agent capabilities, and the agents themselves are now capable enough to close non-trivial pull requests autonomously. The infrastructure layer -- the "operating system" for agents -- is now the binding constraint on how much value engineering teams can extract from these agents. The founding team is 2x YC-backed (the company previously built Fixpoint, a related AI training and evaluation infrastructure company in W23), which means they bring accumulated technical learning from trying to solve adjacent problems.

The specific moment is interesting because the major agent providers (Anthropic with Claude Code, OpenAI with Codex) are focused on the agent intelligence layer, not the infrastructure layer. The infrastructure problem is being left to the ecosystem -- which is exactly the right opening for Amika.

## What Customers Did Before

Before Amika, engineering teams that wanted to run AI coding agents at scale had three options. First, DIY infrastructure: building their own sandboxing system using Docker containers, Kubernetes namespaces, or cloud VMs, with custom secret management and environment configuration. This is what Ramp, Coinbase, and Stripe did, and it requires significant engineering resources. Second, accept the limitations of running agents locally or in standard CI/CD pipelines, which means no parallelism, no persistent state, and security risks from exposing production credentials. Third, avoid agentic workflows entirely and use AI models only for inline autocomplete and single-file generation, which leaves significant productivity gains on the table.

## Product Mechanics

Based on the crawled website and documentation, Amika provides: a web UI, CLI, Slack integration, and API for kicking off coding agent tasks; sandboxed cloud environments (called sandboxes) that run any preferred coding agent (Claude Code, Codex, and others) with a per-sandbox development environment; Git repository cloning onto sandboxes with automatic codebase understanding; port exposure for live previews of apps changed by agents; programmatic control of agents for code-gen pipelines; session recording for replay and review; and a team management layer with shared secrets, custom container images, and team MCP server configurations.

Pricing is detailed and transparent on the website. The Free tier ($0/month) includes $5 in sandbox credits, one seat, two concurrent sandboxes, and 25 stored agent sessions. The Developer tier ($30/month/user) includes $15 sandbox credits monthly, 25 concurrent sandboxes per user, and 100 stored sessions. The Team tier ($100/month/user) adds unlimited concurrent sandboxes, 1,000 stored sessions, search and MCP access to past agent sessions, warmed sandboxes for instant startup, and team MCP server configuration. Enterprise tier is custom with dedicated support, SSO, audit logs, GPU support on sandboxes, and bring-your-own-cloud options.

Sandbox pricing is usage-based on top of the subscription: vCPU, memory, and storage costs are billed separately from plan credits. This creates a metered model where heavy users pay proportionally more while light users are covered by the monthly credits.

## Key Wedge and Differentiation

The specific claim -- "the same infrastructure Ramp, Coinbase, and Stripe built in-house" -- is the central positioning. This is not commodity DevOps; it is purpose-built infrastructure for AI agent workflows that major engineering teams have already validated by building it themselves. The differentiation from generic cloud infrastructure (AWS Lambda, GitHub Actions) is the agent-specific layer: session recording for agent chat history, warmed sandboxes for instant startup, MCP server integration, and the agent-aware environment configuration.

The MCP (Model Context Protocol) integration is particularly relevant: as MCP becomes the standard for connecting AI agents to tools and data sources, having native MCP server configuration in the infrastructure layer is a meaningful capability that generic CI/CD providers do not offer.

## Customer Profile

The buyer is the engineering lead or VP Engineering at a software company that is actively using AI coding agents and wants to scale their usage safely and efficiently. The user is the individual developer who kicks off agent tasks. The product has both self-serve (Free, Developer tiers) and enterprise (Team, Enterprise tiers) components. The self-serve entry allows individual developers and small teams to trial the product without sales friction, while the enterprise tier targets larger engineering organizations with SSO, audit, and compliance requirements.

## Business Model and Pricing

Amika operates a per-seat SaaS model with usage-based sandbox compute on top (confirmed from crawled pricing page). Free: $0/month; Developer: $30/month/user; Team: $100/month/user; Enterprise: custom. Sandbox compute is billed separately based on vCPU, memory, and storage usage. This is a well-structured model: the subscription provides a base of sandbox credits that covers typical usage, while heavy users pay for excess compute. The bring-your-own-LLM-keys positioning ("pay only for the platform and sandbox compute you use, bring your own LLM keys") removes one major cost line and positions Amika as infrastructure, not an AI provider.

## Competitive Landscape

The most direct competitors are: GitHub Codespaces (cloud development environments, not agent-specific), Gitpod (similar cloud dev environment), Daytona (open-source dev environment manager), and the emerging category of "agentic development environments" including E2B (sandboxes for AI agents), Modal (compute platform for AI), and Morph (cloud computer for AI agents). The key differentiation from E2B and similar products is the full-stack nature of Amika: it is not just a sandbox but a complete agent management system including session management, team secrets, MCP integration, and agent orchestration via API.

## Expansion Path

The logical expansion is from individual agent sandboxes to full software development lifecycle automation. Once Amika controls the environment where agents run, it can offer: automated PR creation and review pipelines, agent-orchestrated testing workflows, multi-agent coordination where multiple agents work on different parts of a codebase simultaneously, and integration with issue trackers and project management tools. The API-first design ("plug it into your own code-gen pipeline via API") explicitly anticipates this expansion path.

## What Is Missing from Public Data

ARR and customer count are not disclosed. The GitHub repository is available but the star count and community engagement level would indicate adoption. The prior Fixpoint product and its pivot to Amika is interesting context -- understanding what was learned from Fixpoint (an AI training and evaluation tool) that informed Amika would clarify the product vision. The specific performance benchmarks for sandbox startup time (the "warmed sandboxes for instant startup" claim) are not quantified in public documentation.

## Founder Interview Questions

1. You were previously building Fixpoint (Uber for AI trainers and human-in-the-loop supervisors) -- what specifically did you learn from that product that led you to pivot to Amika, and how does the technical work on Fixpoint inform the current product?

2. You claim the same infrastructure as Ramp, Coinbase, and Stripe -- have any of these companies actually adopted Amika, or is this positioning based on building equivalent functionality independently?

3. E2B and Modal both offer sandboxed compute for AI agents -- what is the specific differentiation that causes a team to choose Amika over E2B for running Claude Code at scale?

4. The MCP integration is highlighted prominently -- how many of your current customers are using team MCP server configuration, and which MCP servers are most commonly integrated?

5. The free tier is generous ($5 in sandbox credits) -- what is the conversion rate from free to Developer or Team tiers, and what triggers the upgrade decision?

6. What is your current ARR and net revenue retention rate? Engineering teams that adopt agent infrastructure tend to expand usage as they become more comfortable -- are you seeing this expansion pattern?

7. The agent intelligence layer is moving fast -- how do you maintain compatibility as Claude Code, Codex, and other agents release major version updates that change their behavior?

8. GitHub is the dominant source code platform and has strong incentives to build native agent infrastructure through GitHub Copilot Workspace -- how do you think about the risk of GitHub commoditizing your core value proposition?

9. Your pricing separates the platform fee from sandbox compute -- what is the average ratio of platform fee to compute cost for your Team-tier customers, and does compute revenue dwarf the subscription revenue?

10. The "bring your own LLM keys" positioning removes Anthropic and OpenAI margin from your cost structure -- does this create any dependency on Anthropic maintaining the Claude Code API in a form that Amika can sandbox effectively?