# Executor — The gateway to connect your agent to everything

**URL:** https://executor.sh
**Description:** One place every agent plugs into every tool you already use. Wire it up once, bring the whole team.

---

## Connect any agent to everything.

Executor is an MCP gateway. Anything that speaks MCP, like Claude Code, Cursor, or Codex, points at one endpoint and reaches every tool you connect.

Claude Code
Cursor
Codex
Sentry
OpenAPI
GitHub
GraphQL
Linear
MCP

For humans
For agents
Set up with your agent
Read docs

### Thousands of tools, no bloat.

Connect everything you use and Executor still shows the model a single tool. It searches your catalog and loads a tool's schema only when the code actually calls it, so the prompt never balloons.

### The model reasons. Executor handles the rest.

#### One tool shape

MCP, OpenAPI, GraphQL, or a custom integration. Under the hood they all become a tool name, an input schema, and an output schema.

#### Call it any way

Today it is a code-mode MCP. It could just as well be the Executor CLI, a one-off script, a gen-UI dashboard, or a reusable workflow. Same tools, every surface.

#### Trace every call

One place to see every run and tool call. Audit any decision after the fact.

run_7421
1.42s
sentry.getIssue
184ms
github.searchCode
391ms
linear.createIssue
612ms

#### Set up once, whole team has it

Per-user credentials and shared ones. No onboarding ritual, no toggling MCPs on and off mid-task.

#### Destructive actions pull you back in

Executor keeps the semantics it imported: GET vs DELETE for OpenAPI, destructiveHint for MCP, mutations for GraphQL. Agents auto-run the safe stuff and ask before the rest.

#### Sandboxed execution

Tool calls run in an isolated JavaScript sandbox. Secrets are injected host-side at call time and never enter the sandbox heap, so the agent and model never see a raw token.

### Pick your path.

#### Cloud

Hosted Executor. Auth, sync, policies, and your whole team online in five minutes. Free tier to start.

Looking for self-hosted? →

#### Desktop

Mac · Windows · Linux

A native app that runs entirely on your machine. Your integrations, credentials, and sessions never leave the device. MIT licensed.

Download for Windows
Other platforms ▾

#### CLI

Run Executor as a background service and drive it from your terminal. Best for headless and server environments. MIT licensed.

### FAQ

### Start free, pay as you run.

#### Free

For small teams getting started

Up to 3 members
10,000 included executions per month
$0.20 per 1,000 additional executions
Unlimited integrations

#### Team

For growing organizations

14-day free trial, then $150 / month
Unlimited members
250,000 included executions per month
5 minute execution timeout
Join by team domain
$0.20 per 1,000 additional executions

#### Enterprise

For orgs with custom needs

Everything in Team, plus

Self-hosted or dedicated cloud deployment support
SSO / SAML & SCIM provisioning
Audit logs for every tool call
Dedicated support & onboarding
Security reviews, DPA & SOC 2 on request

### Connect your agent to everything.

Run it locally →
Star on GitHub →

or try Executor Cloud →

---
## Images

![Backed by Y Combinator](images/01_yc-backed-by_DtfrSIEa.svg)
