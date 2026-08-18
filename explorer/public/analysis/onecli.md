# Investment Memo: OneCLI

**Batch:** S26 | **Stage:** Early | **Category:** AI Security Infrastructure / Open Source  
**Location:** San Francisco, CA | **Website:** https://onecli.sh  
**YC Partner:** Brad Flora

---

## 1. Industry Reality and Underlying Pain

The explosion of autonomous AI agents has created a credential security crisis the industry has not yet priced in. Every software team deploying coding agents, agentic workflows, or LLM-powered pipelines today is handing raw API keys, OAuth tokens, and database credentials directly to those agents. When agents misbehave, get prompt-injected, exfiltrate data, or make unintended calls, those secrets are exposed or misused.

The headline risk is not theoretical. Meta’s head of AI Safety had her personal email archive permanently deleted by an agent she gave unrestricted access. The broader problem is structural: existing secret managers (HashiCorp Vault, AWS Secrets Manager, Doppler) were designed for human developers and server processes, not for agents that execute arbitrary code, call arbitrary CLI commands, and spawn subprocesses unpredictably. MCP gateways only intercept MCP-formatted tool calls and are blind to raw curl, CLI commands, and code the agent writes and runs itself. There is no network-layer enforcement layer built specifically for AI agents.

As enterprise teams move from pilot to production with agents, CISOs and platform security teams will require a governance and isolation layer before they allow agents near production credentials. The pain is acute, immediate, and growing with every agentic deployment.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged in 2025-2026 to create the right moment:

- **Agent proliferation reached production.** Teams are wiring Claude Code, Codex, and Cursor into CI/CD pipelines with access to real systems. The blast radius of a rogue agent is now measured in production outages and data breaches, not test failures.
- **MCP emerged as a standard but created false confidence.** The rapid adoption of MCP gateways led many engineering teams to believe they had solved agent security. OneCLI correctly identifies MCP-only approaches as insufficient, since agents can bypass MCP by writing and executing code directly.
- **Open source as distribution is proven at this layer.** The API security and observability category has been won by open-source projects (Kong, OpenTelemetry, Vault). A developer-first open-source gateway that becomes the standard for credential isolation is a repeatable playbook.

The 300K+ downloads and 2.5K GitHub stars within the S26 batch window suggest the market is arriving without requiring significant demand generation.

---

## 3. What Customers Did Before

Before OneCLI, teams chose between four inadequate approaches:

1. **Hardcoded secrets in agent environments.** Most teams simply set environment variables with real credentials and accepted the risk. Incident response meant revoking and rotating keys post-breach.
2. **Narrow MCP firewalls.** Teams that deployed MCP gateways believed they were protected, not realizing agents can circumvent them via code execution or direct CLI calls.
3. **Manual agent babysitting.** Developers watched agent runs in real time, ready to interrupt before a destructive action completed. OneCLI marketing directly calls this out as the unscalable status quo.
4. **No agents in production.** Many organizations blocked agent deployments in security-sensitive environments, forgoing productivity gains to avoid exposure.

---

## 4. Product Mechanics

OneCLI is a network-layer proxy and policy enforcement gateway for AI agents:

- **Token substitution at injection time.** Agents receive synthetic placeholder tokens in place of real credentials. When an agent makes an outbound request, OneCLI intercepts it at the network layer, strips the placeholder, and injects the real secret before forwarding. The agent process never holds a key that can be exfiltrated.
- **Policy enforcement before forwarding.** Rules define what each agent is permitted to do: blocked endpoints, blocked SQL operations (e.g., DELETE), rate limits per agent, require-approval flows for sensitive actions. Enforcement happens at the network layer regardless of how the agent tried to issue the request.
- **Per-agent access scoping.** Each agent instance gets its own access profile, enabling least-privilege by default.
- **Audit logs.** Every request, rejection, and approval is logged with agent identity and policy context.
- **50+ pre-built integrations.** One-click OAuth flows for Gmail, GitHub, Jira, Slack, and other common agent targets.
- **Open source, single Docker container.** Runs in one container. Engineers can read the code, audit the proxy logic, and contribute, exactly the trust model required for a security product.

---

## 5. Key Wedge and Differentiation

The primary wedge is **network-layer enforcement rather than application-layer hooks**. This is a genuine technical moat for three reasons:

1. **Coverage completeness.** MCP gateways, SDK wrappers, and agent framework integrations only cover paths they know about. A network proxy covers everything: code the agent writes and runs, CLI commands, raw curl calls, SQL executed via psql. No escape hatch exists.
2. **Agent-framework agnosticism.** OneCLI works with any agent: Claude Code, Codex, Cursor, custom agents, multi-agent systems. No SDK lock-in required.
3. **Open source trust moat.** Security products must be auditable. 2.5K stars with 300K downloads in a nascent batch signals organic trust building at a scale that closed-source competitors cannot match.

Being the default credential layer for NanoClaw is a meaningful early signal: product-led adoption through ecosystem integration, not direct sales.

---

## 6. Customer Profile

**Immediate ICP:** Engineering teams (2-50 engineers) actively deploying AI coding agents in development or production who feel the credential security gap acutely. Security-conscious developers at startups and growth-stage companies who have already tried to solve this themselves.

**Near-term expansion ICP:** Platform and DevSecOps teams at mid-market and enterprise companies standardizing their internal AI agent platforms. These buyers have compliance requirements (SOC 2, SOC 3) and cannot allow agents in production without documented credential governance.

**Secondary ICP:** AI agent builders who embed OneCLI as the credential management layer in their own products, as NanoClaw has done. Every agent product that ships with OneCLI pre-integrated brings its users into the funnel.

Buyer persona: Senior engineer or DevSecOps lead. They find OneCLI through GitHub, Hacker News, or peer recommendation. Self-serve activation, then expansion to team or enterprise tier.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed as of the S26 batch. The open-source model suggests a standard OSS-led SaaS playbook:

- **Free tier / self-hosted:** The open-source Docker image drives the 300K+ download flywheel and ecosystem trust.
- **Cloud-managed SaaS:** Likely charged per agent, per request volume, or per seat. Removes the operational burden of self-hosting.
- **Enterprise tier:** Per-organization pricing with SSO, advanced audit logging, compliance exports, dedicated support, and SLA guarantees. This is where CISO-driven procurement lives.

The open-source foundation creates a powerful inversion of the typical security sales cycle: engineers adopt first and build institutional dependency, then security and procurement catch up and purchase the managed tier.

---

## 8. Competitive Landscape

- **HashiCorp Vault / AWS Secrets Manager / Doppler:** Traditional secret managers designed for human developers and known server processes. No concept of per-agent policy or network-layer interception for AI agents.
- **MCP Gateways (various):** Cover only MCP-formatted tool calls. Agents can circumvent by writing and executing code directly. Narrow scope is the core weakness.
- **Pangea, Permit.io:** Application-layer authorization and security APIs. Require SDK integration; no network-layer enforcement.
- **Teleport, StrongDM:** Privileged access management for humans and servers. Not designed for high-frequency, short-lived AI agent sessions.
- **Build-it-yourself:** Many teams build minimal credential injection logic themselves. This is technical debt that does not handle policy enforcement, auditing, or revocation.

OneCLI’s addressable gap is genuinely unclaimed: no well-capitalized incumbent owns the network-layer credential proxy for AI agents category yet.

---

## 9. Expansion Path

**Phase 1 (Current):** Developer adoption through open source. Bottom-up, word of mouth, GitHub visibility. Focus on coding agent use cases.

**Phase 2:** Cloud SaaS launch with usage-based pricing. Convert self-hosters who outgrow DIY operations.

**Phase 3:** Enterprise motion. CISOs need credential governance before allowing agents near sensitive systems. OneCLI becomes part of the AI-agent procurement checklist alongside the agent platform itself.

**Phase 4 (Platform):** The audit log and policy engine become the foundation for a broader AI agent governance platform: behavior analytics, anomaly detection on agent actions, automated compliance reporting for SOC 2. The data flywheel of aggregated agent behavior patterns creates compounding moats.

The open-source ecosystem moat builds progressively: the more agent frameworks, CI/CD platforms, and agent products pre-integrate OneCLI, the harder it becomes for a competitor to displace it as the default.

---

## 10. What Is Missing from Public Data

- **Revenue and monetization timeline.** No pricing page, no indication of paid tiers. It is unclear whether OneCLI has any paying customers or is still in pure OSS distribution mode.
- **Founder commercial background.** Guy Ben Aharon has strong security engineering credentials (Argon Security acquired by Aqua, Unit 8200); Jonathan Fishner’s operating and go-to-market background is not clear from public data. Selling to enterprises requires a distinct skill set from building security infrastructure.
- **Retention and usage depth.** 300K downloads is impressive; daily active agents behind the proxy is the metric that matters. Without it, product stickiness versus evaluation-and-abandon patterns cannot be assessed.
- **Competitive moat durability.** Cloudflare, AWS, and Palo Alto Networks could each plausibly build a competing network-layer agent proxy. Understanding what OneCLI is doing to entrench before a large player makes this move is critical.
- **Enterprise sales readiness.** The product is built by engineers for engineers; whether the founders can navigate CISO procurement, legal review, and enterprise contract cycles is unknown.

---

## 11. Founder Interview Questions

1. You describe MCP gateways as insufficient. Walk me through a specific real-world agent incident where your network-layer approach would have caught something an MCP-only gateway would have missed. How often are you seeing that gap actually exploited in the wild?

2. You have 300K downloads and 2.5K GitHub stars. What is the ratio of organizations actively running agents through OneCLI in production versus teams that downloaded, evaluated, and moved on? What is your week-two retention for new installs?

3. NanoClaw ships with OneCLI as its default credential layer. How did that partnership come about, and are there other agent platforms actively integrating with OneCLI? What is your strategy for becoming the embedded default for the next generation of agent frameworks?

4. Cloudflare has a Workers AI platform and an established network proxy infrastructure. AWS has IAM and Secrets Manager with an obvious path to extend for agents. What is your defense if one of these players ships a competing product in the next 12 months?

5. Walk me through your monetization plan. What is the trigger that converts a self-hosted open-source user to a paying cloud or enterprise customer, and what does your current conversion funnel look like for the users you have today?

6. Guy, you were the first engineer at Argon Security through the Aqua acquisition. What did that experience teach you about building security infrastructure that enterprise security teams will actually adopt versus products that look good in a demo but die in procurement?

7. Your policy engine blocks DELETE queries and specific endpoints. How do you handle the cat-and-mouse problem where agents are adversarially prompted to split a destructive action across multiple individually-allowed steps? Is behavioral chaining detection in your roadmap?

8. OneCLI today focuses on credential isolation. The audit log you generate is rich with agent behavior data. Do you see this evolving into a broader AI governance platform covering behavior anomaly detection, compliance reporting, and agent identity management, or do you want to stay narrow and deep on credential security?

9. What does the enterprise sales motion look like? Is the CISO the buyer, the platform engineering lead, or the AI team lead? Have you closed any contracts with a security review cycle of 60 days or more?

10. The open-source license is central to your trust story. If a large security vendor forks your codebase under a permissive license and ships a competing managed service, what prevents them from commoditizing your product? Are you considering a Business Source License or Commons Clause, or do you believe community and ecosystem lock-in is sufficient protection?
