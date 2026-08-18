# Ellipsis -- VC Investment Memo

**Batch:** W24 | **Founded:** 2023 | **Location:** New York City, NY | **Team:** 2 | **Raised:** $2M Seed (April 2024) | **Stage:** Active

---

## 1. Industry Reality and Underlying Pain

Software engineering teams are accelerating their use of AI coding assistants, but running AI coding agents at scale inside an organization is a fundamentally different problem from using an AI assistant on a developer's local machine. When a developer opens Claude Code or Cursor, they are running a single-session, single-user agent with access to their own credentials, their own laptop's compute, and their own judgment about when to stop. That works fine for individual workflows.

The problem that emerges at the team and organization level is structural. Agents need isolated execution environments so that ten agents working on the same repository do not clobber each other's state. They need scoped credentials so that a rogue or misbehaving agent cannot push to production or exfiltrate sensitive data. They need hard spend caps so that a poorly scoped task does not generate an unexpected thousand-dollar LLM bill. They need audit trails so that engineering leadership can understand what the agent did, what tools it called, and why it made the decisions it made. And they need durable session state so that an agent reviewing a long-running pull request can pick up where it left off rather than re-reading the entire context window on every push.

None of this infrastructure exists on a developer's laptop or in a general-purpose cloud provider. Spinning it up requires dedicated engineering effort that most teams cannot justify.

---

## 2. Why This Problem Deserves a Company Now

The inflection point is the maturation of coding agents from toys to work tools. Through 2023, AI coding tools were primarily autocomplete and chat assistants. Through 2024, agentic coding -- agents that take actions, run tests, open pull requests, and iterate on code -- crossed the threshold of being commercially useful for real engineering tasks. The adoption curve among engineering teams is steep.

The infrastructure gap is the unlocking event. As teams attempt to run more than one or two coding agents simultaneously, they hit the organizational controls problem: how do you give an agent credentials without giving it your credentials? How do you cap what it can spend? How do you know what it did? These questions have no off-the-shelf answer, which creates the opening for a purpose-built platform.

The timing also aligns with organizational security and compliance requirements intensifying around AI. SOC 2 Type 2 certification, audit trails, and scoped permissions are not nice-to-haves for companies in regulated industries or with enterprise security reviews -- they are table stakes. Ellipsis built these controls in from the start, which positions it well for enterprise procurement.

---

## 3. What Customers Did Before

Engineering teams had three options for running coding agents before Ellipsis:

- **Local machine execution:** Developers ran Claude Code, Devin, or similar tools on their own laptops with their own credentials. This works for individual developers but does not scale to parallel workloads, has no organizational spend controls, and leaves no audit trail.
- **GitHub Actions with LLM API calls:** Teams built DIY agent runners inside GitHub Actions pipelines. This provides parallelism but requires significant engineering to manage sandboxes, credentials, and observability, and produces brittle infrastructure that breaks when LLM APIs change.
- **Devin or similar agent services:** Third-party agent services provide managed agent execution but lock teams into the provider's model choice, prompt structure, and integration surface -- no customization, no bring-your-own-model.

The common failure mode of all prior approaches was the combination of inadequate isolation, no spend controls, and no meaningful observability into what the agent actually did.

---

## 4. Product Mechanics

Ellipsis is a cloud platform where coding agents are defined as YAML configuration files committed to a repository and run in isolated cloud sandboxes.

**Agent definition:** An agent is a YAML file that specifies the prompt, the model (fully configurable -- teams choose their own model and can change it by editing the YAML), the repositories the agent has access to, the spend caps at session and account level, and the triggers (PR event, GitHub issue label, Slack thread, schedule, or REST API call). Defining or modifying an agent is a pull request, which means the change-control process for automation is the same as the change-control process for code.

**Sandboxes:** Each agent session spins up an isolated environment with the team's toolchain pre-installed from a warm image. Ten agents can work on the same repository simultaneously without interfering with each other. The sandbox is torn down after the session, and all code that existed within it is deleted -- no source code retention.

**Credentials and security:** Each session receives a GitHub token scoped to exactly the permissions and repositories the agent is allowed to access, minted at session start and revoked at teardown. This means an agent cannot exceed its permissions even if the LLM generates instructions that attempt to do so -- the token enforcement happens at the GitHub layer, not at the prompt layer. SOC 2 Type 1 certified; Type 2 in progress.

**Observability:** Every agent action is logged -- thinking steps, tool calls, terminal commands, test results. Logs are downloadable so companies own their data. Sessions are viewable live. Developers can open an editor into the live sandbox to inspect the agent's working tree.

**Use cases supported:** Code review (agent reviews each push, comments on exact lines, runs test suite in sandbox before commenting), feature development (agent picks up a labeled GitHub issue, reads surrounding code, runs tests, opens a pull request), and workflow automation (arbitrary agent-triggered automation via REST API, CLI, or integrated event sources).

---

## 5. Key Wedge and Differentiation

The core differentiation is infrastructure-as-code for coding agents combined with organizational controls. The YAML-file agent definition model is a deliberate architectural choice: it makes agents reviewable, versionable, and auditable through the same Git workflow that engineering teams already use for all other code decisions. There is no shadow AI problem -- every agent behavior is described in a file that lives in the repository.

The model-agnostic positioning is a strategic choice against the trend of agent providers locking customers into proprietary models. Ellipsis frames itself as the infrastructure layer that persists regardless of which LLM wins -- sandboxes, credentials, budgets, and logs remain constant while the model and harness are configuration fields. This is a credible moat in an environment where model capabilities are shifting rapidly and teams do not want to rebuild their agent infrastructure every time a better model is released.

The security posture -- SOC 2, scoped tokens, zero source code retention, hard spend caps -- is built as a first-class feature rather than an afterthought. This directly addresses the primary enterprise objection to running autonomous agents on production codebases.

---

## 6. Customer Profile

Ellipsis targets engineering teams at growth-stage and enterprise companies where:

- The team is large enough to benefit from parallel agent execution (typically 10+ engineers).
- The team has active agent adoption (using Claude Code, Cursor, or similar) and is hitting the organizational controls problem.
- The company has security or compliance requirements that make unscoped agent access to production repositories unacceptable.

Named customers visible from the website include Napier AI (fintech/regtech), Onfleet (logistics SaaS), and LifeCoded -- a mix of B2B SaaS companies suggesting the platform is not yet domain-specific.

The YC "Startups" tier offering signals a deliberate land-in-startup strategy, with an enterprise tier for larger accounts with more demanding security requirements.

---

## 7. Business Model and Pricing

Ellipsis raised a $2M seed round in April 2024 and offers a $100 credit to get started, suggesting a usage-based pricing model anchored to compute or LLM spend. The hard budget cap architecture implies that spend is tracked per session at a granular level, enabling chargeback by team or by agent.

The likely pricing structure is usage-based billing for compute (sandbox runtime) plus a pass-through or markup on LLM API costs, with a platform fee or per-seat license at higher tiers. The enterprise tier likely includes private deployment (VPC self-hosting), dedicated SLAs, and enhanced compliance features.

One open job posting at time of scrape suggests the team is lean; hiring is likely focused on either engineering or go-to-market given the 2-person founding team.

---

## 8. Competitive Landscape

- **Claude Code / Cursor on local machine:** The incumbent behavior Ellipsis is replacing. Not a direct competitor but the baseline from which teams start. Ellipsis is not competing with Claude -- it is the infrastructure that lets teams run Claude at organizational scale.
- **GitHub Copilot Workspace:** GitHub's native agentic feature. Deeply integrated with GitHub but locked to Copilot's model, limited customization, and no support for non-GitHub workflows.
- **Devin (Cognition):** An end-to-end AI software engineer that executes tasks autonomously. Different positioning -- Devin is a product, Ellipsis is infrastructure. Devin locks teams into its own model and execution environment.
- **GitHub Actions:** The DIY alternative. Requires engineering effort to build and maintain; no native observability for agent-specific workflows.
- **Daytona / E2B / Modal:** Cloud sandbox and compute providers that could be used as building blocks. Not complete platforms -- they provide execution environments but not the agent lifecycle management, credential scoping, or observability layer.

The clearest competitive moat is the combination of organizational controls (spend caps, scoped credentials, audit trails) with model agnosticism and infrastructure-as-code agent definition. No current competitor combines all four.

---

## 9. Expansion Path

1. **Depth within engineering teams:** Land with code review agents (lowest organizational risk, highest visibility), expand to feature development agents, then to arbitrary automation (CI/CD, incident response, documentation generation).
2. **Platform expansion:** As the YAML agent definition model matures, Ellipsis becomes the standard interface for any coding agent. Community-contributed templates and agent libraries extend the platform's reach.
3. **Enterprise upmarket:** The private VPC deployment capability and SOC 2 certification are the entry conditions for regulated industries (financial services, healthcare, defense contractors). Enterprise ACV is likely 10-50x the startup tier.
4. **Agent-to-agent orchestration:** The REST API enables agents to spawn agents. As multi-agent workflows become standard in software engineering, Ellipsis becomes the runtime for orchestrated agent systems, not just individual agents.
5. **Analytics and engineering metrics:** The observability layer generates data on agent vs. human contribution, agent efficiency, and code quality outcomes. This data becomes valuable for engineering leadership and creates a second product surface on top of the agent infrastructure.

---

## 10. What Is Missing from Public Data

- Revenue and customer count are not disclosed.
- The second co-founder (Nicholas Bradford, referenced as @nsbradford in the blog) is not listed in the YC profile; the co-founding team composition is unclear.
- Pricing structure is not publicly available.
- Sandbox compute cost and how it is passed through to customers versus absorbed as COGS is unknown.
- The competitive win rate against GitHub Copilot Workspace and Devin in enterprise evaluations is not known.
- There is no data on average session length, cost per agent task, or agent task success rate from public materials.
- The extent of private VPC deployment capability and its current enterprise customer pipeline is unclear.

---

## 11. Founder Interview Questions

1. You are a 2-person team that has shipped sandboxes, credential scoping, SOC 2 certification, and a broad integration ecosystem -- walk me through how you prioritized these features and what you deferred to get here.
2. What is your current ARR, number of active engineering teams, and average monthly spend per customer?
3. The YAML-file agent definition model is elegant but adds friction relative to just running an agent directly. What percentage of your customers actually define custom agents versus using templates, and what does the adoption funnel look like?
4. Model agnosticism is a core positioning choice -- but if Anthropic ships a native cloud-hosted agent infrastructure product, does your differentiation hold? What is the moat that survives that scenario?
5. Describe your best customer: how many engineers, how many agents running concurrently, how many sandboxes per week, and what is their monthly spend?
6. SOC 2 Type 2 is in progress -- what has the enterprise sales motion looked like before that certification lands, and are there deals blocked on it?
7. GitHub is deeply embedded in the development workflow and has significant distribution advantages. Why won't GitHub ship this as a native feature within 18 months?
8. The $100 credit entry point implies a self-serve motion. What does your conversion rate from free credit to paid look like, and what is the primary activation moment that predicts conversion?
9. You describe private VPC deployment as an option. How many customers are on self-hosted deployments today, and what is the operational overhead of supporting on-premise deployments with a 2-person team?
10. What does the agent success rate look like on real engineering tasks -- code review accuracy, feature development pull request acceptance rate -- and how do you measure and improve it over time?
