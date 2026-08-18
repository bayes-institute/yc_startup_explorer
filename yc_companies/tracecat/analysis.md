# Tracecat — VC Investment Memo

**Batch:** W24 | **Stage:** Early | **Location:** New York City, NY | **Founded:** 2024
**Tagline:** The open source AI-native security automation platform

---

## 1. Industry Reality and Underlying Pain

Enterprise security operations centers are chronically understaffed relative to the volume and sophistication of threats they face. The average mid-to-large security team manages hundreds of alerts per analyst per day, the vast majority of which are false positives or low-priority noise, while genuine threats sit buried in queues for hours or days. The traditional answer to this—Security Orchestration, Automation, and Response (SOAR) platforms such as Splunk SOAR, Palo Alto XSOAR, and IBM SOAR—was architected in an era of static, rule-based playbooks. These platforms require heavy professional services engagements to implement, are written in fragile drag-and-drop workflow editors, and break constantly as the underlying security stack changes. Licensing is expensive and often tied to event volume, creating perverse incentives to ignore telemetry. The result: most enterprise SOAR deployments automate fewer than 20% of the workflows they were sold on and generate more maintenance overhead than they eliminate.

The arrival of LLM-capable AI agents changes the cost curve of automation fundamentally. A security analyst can now describe an investigation workflow in natural language and have it execute across dozens of tools without writing a single line of glue code. But the enterprise tooling to enable this does not yet exist at the layer security teams actually need: a durable, auditable, compliance-ready orchestration layer that marries deterministic workflow reliability with AI agent flexibility.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged in 2024 that make this the right moment:

First, the open-source LLM ecosystem has matured enough that capable models can be run cost-effectively inside security-sensitive environments where data cannot leave the perimeter. Defense and federal customers will never route triage data through a commercial API.

Second, the Model Context Protocol (MCP) standard is rapidly becoming the lingua franca for connecting AI agents to tool APIs. Whoever builds the dominant security-specific MCP layer—the connectors, the guardrails, the skill library—owns the nervous system of the AI-native SOC.

Third, the SOAR incumbents are acutely vulnerable. Their architectures predate agents entirely, and bolting on LLM wrappers produces an incoherent product. A greenfield, agent-first architecture has a structural advantage over retrofitted legacy platforms, and enterprise procurement cycles for security tooling are long enough that a well-positioned open-source entrant can accumulate developers and community gravity before incumbents respond.

---

## 3. What Customers Did Before

Before Tracecat, security teams operated across several inadequate approaches:

- **Legacy SOAR platforms** (Splunk SOAR, XSOAR): expensive, rigid playbook editors requiring professional services to configure and months to deploy; playbooks break when integrations change; no agent capability.
- **Homegrown Python/Ansible scripts**: brittle, undocumented, and exit-dependent on whoever wrote them; no audit trail, no human-in-the-loop controls.
- **Manual analyst workflows**: copy-pasting IOCs between tools, running searches across SIEM, EDR, and ticketing systems sequentially, documenting in Confluence or Word; simply does not scale.
- **Expensive MSSPs**: outsourcing the entire detection-and-response function; loses institutional knowledge, reduces control, and costs significantly more than building an internal capability.

---

## 4. Product Mechanics

Tracecat is an open-source orchestration platform with four interlocking layers:

**Workflow Engine:** Supports arbitrary control flow—loops, conditionals, parallel branches, subflows—and executes scripts in Python, Bash, or Ansible. Workflows can be defined via UI or via prompt through the MCP interface.

**Agent Runtime:** Security agents run inside workflows with explicit tool approvals enforced at the platform layer, not left to the model. Guardrails (Enterprise) and human-in-the-loop gates ensure agents operate within sanctioned boundaries, which is a critical requirement for regulated and federal environments.

**Integration Layer:** 500+ prebuilt integrations across SIEM (Splunk, Microsoft Sentinel), EDR (CrowdStrike Falcon, SentinelOne), MDM, Identity Providers, and cloud security platforms. MCP inventory (Enterprise) lets teams expose Tracecat's orchestration surface to any coding assistant or AI IDE.

**Case Management:** Agents collect evidence, summarize findings, and recommend next steps inside a case management interface that replaces standalone ticketing for security investigations. This closes the loop from detection to remediation inside one platform.

The self-hosted open-source tier is free and unlimited on workflows and cases—a deliberate land-and-expand motion. Enterprise adds cloud hosting (US/EU), advanced agent capabilities, a skills registry, RBAC/SCIM, a git-native version control layer, Kubernetes Helm chart, and a forward-deployed security engineer.

---

## 5. Key Wedge and Differentiation

Tracecat's primary wedge is open source in security-sensitive verticals. Defense, finance, and federal customers will not use a SaaS-only SOAR—they require on-premises or VPC-isolated deployment with full code auditability. By open-sourcing the core, Tracecat earns trust that proprietary vendors cannot credibly claim. GitHub community traction serves as a distribution channel that bypasses traditional enterprise sales cycles.

Differentiation layers:

- **Agent-first architecture**: workflows are designed around agents calling tools with guardrails, not static rules calling APIs. This is the right mental model for how security automation will operate with LLMs.
- **MCP as distribution**: by building Tracecat MCP, the platform becomes the endpoint that every AI coding assistant can drive. Any developer using Cursor or Claude Code can turn natural language into a production security workflow.
- **Forward-deployed security engineer**: embedding a Tracecat engineer into the customer's rollout is a high-touch, high-retention GTM motion that SOAR incumbents with large PS organizations cannot profitably match at early deal sizes.

---

## 6. Customer Profile

**Primary buyer:** Security engineering leads, CISO-1, or head of SecOps at organizations with 200–5,000 employees that have graduated beyond basic alerting and need automated investigation pipelines.

**Verticals with highest pull:** Defense contractors, federal agencies (CMMC/FedRAMP environments), fintech (SOC 2, PCI), crypto/Web3 (where speed of response is existential), AI-native companies building on LLM stacks.

**Profile signals:** Teams that have already adopted CrowdStrike, Wiz, or a modern SIEM and are now drowning in the alert volume those tools generate. Teams that have tried to build Python automation in-house and burned out on maintenance.

---

## 7. Business Model and Pricing

Tracecat operates a classic open-core model:

- **Open Source (Free):** Self-hosted; unlimited workflows and cases; SSO and audit trails included; community support via Discord and GitHub. This tier is the top-of-funnel.
- **Enterprise:** Cloud-hosted or self-hosted; pricing is "all-in-one" (single fee for the full platform, not per-seat or per-event); includes advanced agents, skills registry, SCIM, SLAs, and a forward-deployed security engineer.

The single-fee enterprise structure is a deliberate counter to Splunk's hated consumption-based pricing, which punishes teams for ingesting more data. This resonates strongly with cost-conscious security leaders. The forward-deployed engineer component creates a recurring professional services relationship that increases switching cost and accelerates time-to-value.

Revenue model is likely ARR-based enterprise contracts, with initial deployment handled via the forward-deployed engineer motion. Deal sizes at early stages are probably $50K–$300K ARR for mid-market, scaling to $1M+ for federal.

---

## 8. Competitive Landscape

| Competitor | Weakness vs. Tracecat |
|---|---|
| Splunk SOAR | Consumption pricing, no agent-first architecture, closed source, legacy UI |
| Palo Alto XSOAR | Acquired, integration overhead, expensive, not open source |
| IBM SOAR | Legacy, large PS requirement, declining mindshare |
| Torq | SaaS-only, no open source, limited agent depth |
| Tines | Strong no-code UX but limited agent capability, no open source |
| n8n (workflow automation) | Not security-specific, no case management or security integrations depth |

The open-source security automation category is early—no dominant open-source SOAR has emerged yet. Tracecat is making the first serious attempt to capture that position.

---

## 9. Expansion Path

Near-term: deepen the skills registry (prebuilt agent playbooks mapped to NIST CSF 2.0 controls), add AI-powered dashboards (mentioned as coming soon), and grow the community of security engineers who contribute integrations.

Medium-term: become the operating system for the AI-native SOC—not just orchestration but the telemetry layer (where Tracecat MCP inventory becomes a discovery and governance database of every AI tool connected to the security stack).

Long-term: expand from reactive automation (incident response) to proactive security (continuous compliance validation, threat hunting agents running 24/7 without human trigger). The case management layer, once entrenched, is a natural home for AI-generated audit reports and compliance artifacts, opening a GRC-adjacent revenue stream.

Federal/GovCloud expansion is a natural second act: the architecture already supports air-gapped deployment, and the defense/federal customer logos suggest early validation.

---

## 10. What Is Missing from Public Data

- ARR and paying customer count are not disclosed; it is unclear what fraction of GitHub stars have converted to paid enterprise deals.
- Team size is listed as null—the company is likely very small (4–8 people), which makes the forward-deployed engineer promise and enterprise SLA commitments operationally risky at scale.
- The competitive durability of the open-source moat is uncertain: Tines, Torq, and others could open-source their cores if they perceive community traction as threatening.
- The degree to which the "agent guardrails" capability is technically differentiated versus a thin wrapper around standard LLM safety practices is unclear from public materials.
- Churn and expansion metrics at enterprise accounts are unknown.

---

## 11. Founder Interview Questions

1. You list defense, finance, and federal as mission-critical use cases—what does your current enterprise ACV look like in those verticals, and how many paying logos are in each?
2. The open-source GitHub community is your top-of-funnel—what is your current star count, and what percentage of stars have converted to either community contributors or enterprise pipeline?
3. The forward-deployed security engineer is a strong land-and-expand motion but operationally intensive—how do you plan to scale that without it becoming a professional services business that caps your margins?
4. You describe 500+ integrations: how many of those are community-contributed versus built by your team, and what is the maintenance burden as integrations break with upstream API changes?
5. Tines and Torq have raised large rounds and are moving toward agentic capabilities—what is your specific technical moat that prevents them from replicating Tracecat's agent-first architecture?
6. The MCP interface is a compelling distribution vector—are you seeing actual workflow creation through MCP in production customer environments, or is it primarily a demo feature today?
7. Daryl's background is in observability and data infrastructure—how does that shape the platform's architecture choices around durability, at-least-once execution, and audit trail correctness?
8. Federal and defense procurement is notoriously slow—what is your current FedRAMP posture, and how are you financing the sales cycle before deals close?
9. What is your current net revenue retention on enterprise accounts, and what are the primary drivers of expansion within accounts?
10. If Splunk or Palo Alto open-sourced their SOAR cores tomorrow, what specifically about Tracecat's architecture, community, or GTM would still make you the winning platform in 18 months?
