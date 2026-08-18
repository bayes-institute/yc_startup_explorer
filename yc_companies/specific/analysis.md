# Specific -- VC Investment Memo

**Company:** Specific
**Batch:** YC F25
**Location:** Stockholm, Sweden
**Team Size:** 2
**Website:** https://specific.dev
**Founders:** Fabian Lindfors (ex-Stripe Tech Lead), Iman Radjavi (ex-Fever, Braive)
**Investors:** Y Combinator, 20VC, BLAST, Inception Fund, Florent Venture Partners, Amino Capital, and angels from AMD, Norrsken, Cornershop, Grafbase, iZettle, Fever
**YC Partner:** Aaron Epstein
**Status:** Active

---

## 1. Industry Reality and Underlying Pain

The emergence of capable coding agents -- Claude Code, Cursor, Codex -- has fundamentally shifted who writes software but has exposed a new bottleneck: infrastructure. AI agents can generate application code fluently, but when it comes to deploying that code, they hit a wall of fragmentation. The current infrastructure tooling ecosystem was built for humans navigating CLIs, reading documentation, interpreting Terraform plans, and debugging Docker Compose mismatches. Agents lack the contextual understanding to navigate these fragmented workflows reliably.

The practical consequence is that an engineer directing an AI agent to build a web application with a Postgres database, background workers, and object storage must still manually handle the infrastructure plumbing -- choosing deployment targets, writing Terraform or Pulumi configurations, ensuring environment parity between local and production, debugging runtime failures by relaying information back to the agent. The last mile from generated code to running application remains a human-intensive, error-prone manual process.

This is not a tooling problem that incremental improvement of existing infrastructure platforms solves. Terraform was designed for humans to write declarative configuration; it has no native concept of local development environments. Docker Compose handles local dev but is disconnected from production tooling. Vercel handles frontend deployment simply but offers no solution for backend services, databases, or durable workflows. The result is a patchwork that requires sustained human expertise to maintain.

## 2. Why This Problem Deserves a Company Now

The catalyst is the inflection in coding agent capability that occurred roughly in 2024-2025. Prior to this inflection, AI coding tools were sophisticated autocomplete -- useful but requiring human judgment at every step. Post-inflection, agents like Claude Code can be given a multi-step feature request and execute it end-to-end, making architectural decisions, writing tests, and managing files across a codebase with minimal intervention.

This shift creates a new infrastructure demand: if an agent can write the code for a Redis-backed rate limiter, it should also be able to declare the Redis instance it needs, spin it up locally for testing, and deploy it alongside the code changes -- without a human relay race. The companies that build this infrastructure layer for the agent era will occupy the same structural position that AWS occupied for the cloud era: the invisible foundation on which everything else runs.

The timing is acute because the agents are shipping now. Developers directing agents at real projects are already experiencing this gap. A company that builds the right abstraction today -- simple enough for an agent to reason about, powerful enough to run production workloads -- captures habit formation during the most critical adoption window.

## 3. What Customers Did Before

Developers building with coding agents faced four primary approaches, each with significant deficiencies:

- Terraform plus Docker Compose manually maintained: Declarative but human-written; no unified local-to-production story, no agent-native CLI interface, constant drift between environments.
- Vercel / Netlify: Excellent for frontend deployments; entirely insufficient for backend services, databases, and stateful workloads.
- Supabase / Convex: Backend-as-a-service platforms with their own SDKs and proprietary runtimes -- developers must adopt the platform paradigms, which creates lock-in and limits flexibility.
- Raw cloud provider CLIs (AWS, GCP, Azure): Powerful but cognitively complex; the gap between what an agent can reliably reason about and what these CLIs expose is large.

The common thread: every existing option requires humans to bridge the gap between what the agent writes and what runs in production. Specific's insight is that this bridge can be automated if the infrastructure abstraction is designed from the ground up to be agent-legible.

## 4. Product Mechanics

Specific provides a unified infrastructure-as-code system with a single configuration file (specific.hcl) that drives both local development and production deployment. The core mechanics:

- specific.hcl config file: Defines the full stack -- services, Postgres databases, S3-compatible object storage, Redis caches, cron jobs, durable Temporal workflows, secrets, and volumes -- in a single HCL file that lives alongside application code. The same file drives every environment.
- specific dev: Runs the full stack locally, automatically spinning up all declared infrastructure components. No .env files required -- connection strings are injected automatically. Provides per-service log files the agent can read and grep.
- specific deploy: Builds application code, provisions managed infrastructure on Specific Cloud, and deploys services. Supports multiple deployed environments (production, staging, PR previews).
- specific check: Validates configuration changes before they are applied -- an agent guardrail that enables safe iteration.
- specific query: Gives the agent SQL access to production logs and metrics scoped to an environment, enabling the agent that wrote a change to debug its own failures without human relay.
- specific docs: LLM-optimized documentation the agent can reference inline, ensuring it has the schema it needs to write correct configurations.
- No SDKs, no lock-in: Applications interact with infrastructure through environment variables and standard protocols (Postgres is Postgres, storage is S3-compatible). Any language, any framework.

Pricing is consumption-based: compute from $0.009/hour (tiny) to $0.62/hour (2XL), Postgres at $0.15/CU/hour, object storage at $0.03/GB/month. Local development is free forever.

## 5. Key Wedge and Differentiation

Specific's wedge is being the first infrastructure platform designed specifically for coding agents to consume, not for humans to operate. This distinction matters architecturally:

- The single specific.hcl file gives agents a simple, validated, machine-readable abstraction over what would otherwise be thousands of lines of Terraform, Dockerfiles, and CI configuration.
- specific check provides the validation signal agents need to operate safely -- agents can iterate on configuration changes with immediate feedback rather than waiting for deployment failures.
- specific query closes the debugging loop -- the agent can observe production behavior directly, without a human intermediating the information.
- The LLM-optimized documentation (specific docs) is a deliberate design decision: the agent context window is the primary interface, not a human-readable web page.

Compared to Terraform, Specific covers local dev and deployment, not just declaration. Compared to Supabase, Specific works with any backend stack through standard protocols. Compared to Vercel, Specific covers full-stack infrastructure. Compared to raw cloud CLIs, Specific presents an agent-legible abstraction.

The founding team is highly credible: Fabian Lindfors led systems at Stripe processing tens of billions of dollars annually; Iman Radjavi built energy grid systems handling 1B+ data points daily. Both have the infrastructure engineering depth to build what they are describing.

## 6. Customer Profile

Primary customers in the near term:
- Individual developers and small teams using coding agents (Claude Code, Cursor, Codex) to build production applications and needing deployment infrastructure that the agent can manage end-to-end.
- Developer-tool-forward startups where the entire engineering team is 1-5 people augmented by AI agents; minimizing infrastructure overhead is directly tied to engineering velocity.
- Agencies and freelancers building software products for clients using AI-assisted development workflows.

Secondary customers:
- Larger engineering teams experimenting with agent-native development workflows for specific projects or greenfield initiatives.
- Companies with significant AI coding agent deployments seeking to standardize infrastructure management across agent-generated codebases.

The key buyer characteristic is not company size but engineering philosophy: teams that have already adopted coding agents as a primary development tool and are experiencing the infrastructure gap firsthand are the natural initial customers.

## 7. Business Model and Pricing

Specific's model is consumption-based cloud infrastructure pricing with free local development:

- Free tier: Local development via specific dev is free forever (and planned to be open-sourced). This creates a developer-led growth motion with zero friction to trial.
- Paid tiers (Pro, Scale, Enterprise): Consumption-based pricing across compute, database, storage, and workflows.
  - Compute: $0.009-$0.62/hour depending on tier
  - Postgres: $0.15/CU/hour
  - Object storage: $0.03/GB/month with free egress
  - Workflows (Temporal): $0.075/1,000 actions
- Enterprise: Presumably custom contracts for large teams with security, compliance, and SLA requirements.

This model is structurally aligned with customer value -- spend scales with production workloads. The free local dev tier creates strong organic adoption.

## 8. Competitive Landscape

- Vercel: Dominant in frontend deployment; Specific targets the full-stack infrastructure gap Vercel leaves open. Not a direct competitor for backend-heavy workloads.
- Railway: Full-stack deployment platform with similar simplicity positioning; does not have agent-native design philosophy or LLM-optimized tooling.
- Render: Similar positioning to Railway; strong for simple deployments, less differentiated for complex infrastructure.
- Supabase: Backend-as-a-service focused on Postgres plus auth plus storage; SDK-locked and opinionated. Specific deliberately avoids proprietary runtimes.
- Fly.io: Developer-focused cloud with global edge; appeals to a similar audience but lacks the agent-first design principles.
- Terraform / Pulumi / OpenTofu: IaC tools that Specific replaces for the agent-driven use case; remain the enterprise standard for human-operated infrastructure.
- Encore.dev: Similar agent-native infrastructure vision; more opinionated about framework and language choices.

The competitive risk is that larger platforms (AWS, Vercel, Supabase) recognize the agent-native infrastructure opportunity and build comparable abstractions with their existing distribution advantages.

## 9. Expansion Path

1. Developer adoption at scale: The free local development tier drives organic growth as coding agent adoption expands; Specific brand becomes associated with agent-native infrastructure.
2. Open-source strategy: The announced open-source release of the local development tools creates community and ecosystem -- making specific.hcl a de facto standard for agent-built applications.
3. Agent platform integrations: Deep native integrations with Claude Code, Cursor, Codex, and emerging agent frameworks make Specific the default infrastructure choice for agent-generated code.
4. Enterprise expansion: As agent-native development reaches larger organizations, Specific can offer enterprise-grade security (SOC 2), compliance controls, multi-cloud deployment, and volume pricing.
5. Marketplace and ecosystem: Specific templates, reusable infrastructure components, and marketplace listings reduce time-to-production for common application archetypes.
6. Data plane expansion: As Specific manages more production workloads, observability, cost optimization, and security compliance services become natural adjacent products.

## 10. What Is Missing from Public Data

- Revenue and active deployed projects -- too early (F25 batch) for disclosed metrics, but trajectory and pilot customer feedback would be critical.
- Agent integration depth -- whether Claude Code, Cursor, and Codex officially recommend or natively support Specific, or whether the integration is user-configured.
- Open-source release timeline and community reception -- the announced open-source of local development tools has significant implications for growth motion.
- Infrastructure reliability and SLAs -- what uptime guarantees Specific Cloud offers and how it compares to AWS/GCP/Azure for production workloads.
- Pricing competitiveness vs. raw cloud -- whether Specific managed infrastructure pricing is competitive with equivalent AWS configurations or commands a premium for simplicity.
- Team scaling plan -- a 2-person team building both the product and the managed cloud infrastructure is extremely lean; hiring trajectory is critical.
- Geographic data center footprint -- currently implies us-east4; whether multi-region is available or planned.

## 11. Founder Interview Questions

1. It is F25 and you are a 2-person team. How many production applications are deployed on Specific Cloud today, and what is the monthly infrastructure spend flowing through the platform?
2. The free local development tier is your acquisition motion -- how many developers have installed the CLI, and what is the conversion rate from first specific dev to first specific deploy?
3. You have LLM-optimized documentation and native support for Claude Code, Cursor, and Codex. Have you had any formal conversations with Anthropic, OpenAI, or Cursor about official integrations or recommendations, and where do those stand?
4. Railway and Render occupy a similar simple full-stack deployment position. When a developer evaluates Specific against those alternatives, what is the most common reason they choose you?
5. The open-source release of local development tools is announced as coming soon. What is the timeline, and what is your theory for how open-source drives commercial cloud revenue conversion?
6. You have infrastructure experience from elite companies -- Stripe and high-stakes energy grid systems. How does that engineering pedigree translate into Specific Cloud reliability guarantees, and what SLA can you credibly offer production customers today?
7. Coding agent behavior is still evolving rapidly. What happens to your product when agents become capable of safely operating Terraform or raw cloud CLIs directly -- does your abstraction layer remain valuable, or does it become a limiting constraint?
8. The Specific Cloud pricing structure implies you are operating managed Postgres, managed Redis, managed Temporal, and managed object storage. Are you running these on top of cloud providers, building from scratch, or using managed services (Neon, Upstash, etc.) under the hood?
9. Destructive actions and scaling controls are intentionally kept with human operators in the dashboard. As agent autonomy increases, do you expect to relax those guardrails, and what is your framework for deciding what agents should and should not be allowed to do?
10. Stockholm is an unusual base for a developer infrastructure company targeting US-first customers. What is your go-to-market motion -- developer community, YC network, direct outbound -- and how does geography affect it?
