# Omnara -- VC Investment Memo

**Batch:** S25 | **Status:** Active | **Location:** San Francisco, CA
**Founders:** Ishaan Sehgal, Kartik Sarangmath
**Team Size:** 4 | **Founded:** 2025

---

## 1. Industry Reality and Underlying Pain

The shift from single-turn LLM calls to long-running, autonomous AI agents has created an infrastructure gap that the current developer tooling ecosystem is not equipped to fill. Building and deploying production-grade agents requires solving a cluster of non-trivial problems simultaneously: how to persist agent state durably across restarts and disconnects, how to manage human-in-the-loop workflows when agents need approval before taking consequential actions, how to allocate and manage compute resources across heterogeneous machines, how to stream and reconnect to live agent sessions, and how to wire access control and audit logging into a multi-agent system.

Teams building agents today are reinventing this infrastructure from scratch for every deployment. A team building a Slack bot that runs Claude Code on a GitHub repository spends weeks on state management, reconnection logic, approval workflows, and deployment automation before writing a single line of domain-specific agent logic. The same problem is being solved simultaneously at hundreds of companies, generating enormous duplicated engineering effort.

## 2. Why This Problem Deserves a Company Now

Agent deployment is growing from experimental to production at a pace that is outrunning available infrastructure tooling. The moment agents are trusted with consequential actions -- writing code to a production repository, sending emails, modifying databases -- the requirements for durability, observability, and human oversight become non-negotiable.

The model-agnostic moment also matters: enterprises are no longer locked into a single LLM provider. They need infrastructure that can route to OpenAI, Anthropic, Mistral, or a self-hosted model without rearchitecting their agent system. The open-source, self-hostable angle is particularly timely as enterprise security teams grow skeptical of sending agent logs and tool call histories to third-party SaaS providers.

## 3. What Customers Did Before

Teams building production agents before Omnara relied on a patchwork: LangChain or LangGraph for orchestration (workflow primitives but no managed infrastructure for durability, compute, or human-in-the-loop); custom databases for state persistence, hand-rolled reconnection logic, and bespoke approval queues; cloud VMs provisioned manually per agent deployment; and Datadog or CloudWatch for logging (captures raw events but no agent-native observability). The result was fragile, difficult to maintain, and heavily customized per team. When an agent worker crashed mid-task, the agent lost its place and had to restart -- or was lost entirely.

## 4. Product Mechanics

Omnara is an open-source, model-agnostic control plane for managed agents, accessible through a unified REST API and a web console. The object model: an organization owns shared resources (model provider keys, secrets, machines, machine pools); a project scopes agents and grants access to those shared resources; an agent is a durable conversation with its own event log, config, and tool permissions.

The core architectural innovation is the event log as the agent's source of truth. Rather than storing agent state in a running process, Omnara persists every event (agent input, model output, tool result, context checkpoint) to a durable log. This means: no single machine owns the agent -- if a worker crashes, another picks up from the last saved event; streams are resumable by sequence number; and archived agents remain fully inspectable. The control plane runs the agent loop in small steps, pausing for human approval or custom tool results when required. Compute is decoupled from agent state: machines provide environments for tools like run_command, not homes for agent state. Users connect their own machines for free or use Omnara-provisioned cloud machines at $10/month. Model keys can be BYO (no markup) or topped up through Omnara at provider list rates. The flagship use case -- a Slack bot running Claude Code on a real repository from an Omnara-provisioned cloud machine -- demonstrates the product's ambition: agents doing meaningful engineering work asynchronously, with human oversight wired in.

## 5. Key Wedge and Differentiation

Omnara's wedge is the combination of open-source credibility and enterprise-grade durability in a single product. The open-source codebase lets security-conscious engineering teams audit exactly what they're running before adoption. The pricing model is aggressively developer-friendly: no per-seat fees, no token markup, no credit card required to start. Differentiation: LangChain/LangGraph provides orchestration primitives but no infrastructure; Temporal provides durable workflow execution but is not agent-native or model-aware; LangSmith provides observability but not execution or compute. Omnara is the only product integrating state, compute, human oversight, and multi-provider model routing into a single, open-source control plane. Ishaan Sehgal built Kaito (GPU deployment automation for Kubernetes at Microsoft), giving direct insight into enterprise AI infrastructure decision-making.

## 6. Customer Profile

Primary customers today are engineering teams building production agent systems who have hit the scaling limits of hand-rolled infrastructure: teams building coding agents (Claude Code-style workflows), customer support automation with escalation to humans, data pipeline agents, and research/analysis agents. The ideal early customer is a 10-50 person engineering team that has already validated an agent use case and is now productionizing it. Secondary targets are enterprises with stringent security requirements who need on-premise or VPC-deployed agent infrastructure with SSO, RBAC, and SIEM integration.

## 7. Business Model and Pricing

Omnara has a freemium, usage-based model: (1) Platform -- open source and free (or use hosted version free); (2) Machines -- flat $10/machine/month for Omnara-provisioned cloud machines, unlimited BYO machines free; (3) Model credits -- topped up at provider list rates with no markup, credits never expire. This pricing is deliberately developer-first. The enterprise tier (Custom) adds on-prem/VPC deployment, SSO/OIDC, RBAC, SIEM wiring, queryable Postgres ownership, versioned releases, security review support, custom branding, and direct founder access with committed response times. The business model depends on converting free developer users to paying cloud machine customers and, most lucratively, landing enterprise contracts -- analogous to the GitLab, HashiCorp, or Elastic open-core model.

## 8. Competitive Landscape

No single product occupies the exact same space. The closest are: Temporal (durable workflow execution, but not agent-native or model-aware), LangSmith/LangGraph Platform (agent observability and orchestration but single-provider-friendly and not self-hostable in the same way), AgentOps (monitoring, not execution), and Helicone/Braintrust (LLM observability, not agent infrastructure). OpenAI Assistants API and Anthropic's Agent SDK offer managed agent infrastructure for their own models, with tight provider lock-in. The market is moving toward multi-provider architectures, and Omnara's model-agnostic stance is a structural advantage as long as the LLM provider landscape remains fragmented.

## 9. Expansion Path

Near-term: grow the open-source community, land 5-10 design-partner enterprise customers on the custom tier, and expand the managed compute pool. Medium-term: build out agent observability features (performance analytics, cost attribution per agent, replay and debugging), a marketplace of pre-built agent skills/profiles, and integrations with GitHub, Jira, and Slack as first-class citizens. Long-term: Omnara becomes the AWS of agent infrastructure -- the opinionated, production-grade runtime that teams build on, with the open-source core driving adoption and the managed cloud and enterprise tiers capturing revenue.

## 10. What Is Missing from Public Data

- Current paying customer count and monthly revenue -- is there meaningful ARR, or is the product still in the free developer adoption phase?
- Compute economics at scale -- what is the margin on Omnara-provisioned machines at $10/month?
- Whether the open-source community is growing at a pace consistent with meaningful commercial funnel development (GitHub stars, contributor count)
- Details on enterprise pilot customers and what their use cases revealed about product gaps
- How a team of 4 plans to prioritize between deepening core infrastructure and building the ecosystem
- The specific technical architecture -- what database, streaming system, worker orchestration -- and whether it is mature enough for enterprise-grade SLAs
- Competitive intelligence on whether larger players (Temporal, LangChain, Databricks) are moving into this exact space

## 11. Founder Interview Questions

1. The event-log-as-agent architecture is elegant -- what are its practical limits? At what agent conversation length or tool call volume does the log approach create latency or storage problems, and how have you addressed that?
2. You describe the flagship use case as Claude Code running from a Slack bot on a cloud machine. How many teams are actually using this in production today, and what have they taught you about what needs to be more robust?
3. Open-source projects succeed commercially when community adoption creates a funnel for the paid product. What is your current GitHub trajectory (stars, contributors, forks), and what is the conversion rate from free hosted user to paying machine customer?
4. The enterprise custom tier requires on-prem deployment, SSO wiring, and SIEM integration -- substantial professional services work for a team of 4. What does onboarding look like operationally, and how do you avoid PS work consuming all of your engineering bandwidth?
5. Model agnosticism is a core feature, but each model provider has subtly different API behaviors, rate limits, and failure modes. How do you abstract those differences cleanly, and what has broken in practice when a provider has an outage or changes their API?
6. Human-in-the-loop is listed as a key feature -- what does the approval UX actually look like for a developer whose agent is paused waiting for approval at 2am on a long-running task? How do you handle time-sensitive agent decisions?
7. Temporal is the dominant durable workflow platform for enterprises. Many enterprise engineering teams already have it deployed. How do you compete when they ask why not just use Temporal for agent workflows?
8. The machine pricing is $10/month flat -- how do you think about GPU machine pricing, and is there a path to offering GPU compute through Omnara as inference costs for open models continue to fall?
9. What is the biggest technical failure you have had in production with an agent running through Omnara, and what did it reveal about gaps in the control plane?
10. Where do you see Omnara in three years -- a developer tool with a strong OSS community and modest ARR, or a genuine infrastructure platform with large enterprise contracts? What metrics will determine whether this is a Series A story?
