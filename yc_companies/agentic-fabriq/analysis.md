# Agentic Fabriq — VC Analyst Investment Memo

**YC Batch:** W26 | **Location:** San Francisco, CA | **Category:** AI Security / Identity / B2B
**Team:** 2 founders (MIT dropouts, siblings) | **Founded:** 2025 | **Website:** https://www.agenticfabriq.com/
**Data Confidence:** Medium — Website crawled with reasonable product detail; no pricing or customer data visible

---

## Industry Reality and Underlying Pain

The enterprise security stack was built for humans. Every identity and access management system in existence — Okta, Microsoft Entra, CyberArk, BeyondTrust — was architected with the assumption that the entity requesting access is a person who can be authenticated with a password, MFA device, or biometric. AI agents break this assumption at every level.

When an enterprise deploys an AI agent to automate a workflow, that agent needs to access internal systems: CRM data, ERP records, HR databases, external SaaS APIs, financial systems. Today, the only mechanisms available for granting that access are human-designed constructs: service accounts with shared API keys, OAuth tokens stored in environment variables, or simply granting the agent the credentials of a human employee. Each of these is a security disaster in slow motion. Shared API keys cannot be scoped to a specific agent performing a specific task — if the key is compromised, the blast radius covers everything that key had access to. Service accounts, created for human employees or application services, have no concept of which AI agent is using them, when, or for what purpose. Audit logging, when it exists, shows API calls from a service account with no context about which agent made the call, which user it was acting on behalf of, or what the downstream action was.

The problem compounds when agents need to act on behalf of specific users. An AI agent processing customer support requests needs to access customer records, but those records should be scoped to what the customer herself would have access to — not to a service account with broad database permissions. Current solutions require engineers to build custom impersonation logic for every integration, reinventing authentication from scratch for each deployment. Security teams are left blind: they cannot audit what agents accessed, cannot enforce policy consistently, and cannot revoke access surgically when something goes wrong.

The website is explicit about this: "Engineers build custom auth logic for each agent. Every agent implementation reinvents the wheel. Teams waste months building proprietary authentication systems instead of shipping agent capabilities." The site claims 500+ agents regulated and secured through Fabriq, suggesting early enterprise traction.

## Why This Problem Deserves a Company Now

The problem has existed in embryonic form since service accounts were invented, but it reaches critical mass precisely when AI agents become capable enough to take consequential autonomous actions at enterprise scale. An agent that can read and write Salesforce records, approve purchase orders, or send emails on behalf of employees is a principal that needs to be governed like any other employee — with scoped permissions, audit trails, and the ability to be suspended or revoked.

2025-2026 is the year enterprises are moving from experimental AI agent deployments to production deployments. At that scale, the ad-hoc approach of shared API keys and custom impersonation logic becomes an unacceptable security liability. SOC 2, ISO 27001, and increasingly specific AI governance frameworks (the EU AI Act, NIST AI RMF) create explicit requirements for organizations to demonstrate that they know what their AI systems can access and what they have done. Agentic Fabriq is building the compliance infrastructure that makes enterprise AI agent deployment auditable.

## What Customers Did Before

Enterprise teams currently handle agent identity through one of several inadequate approaches. The most common is creating service accounts with API keys stored as environment variables, granting these accounts broad permissions because scoping is difficult, and hoping that the agents using them stay within their intended scope. When something goes wrong — an agent accessing data it should not, or an API key being exposed in logs — the incident response is manual and expensive.

Some teams build custom OAuth flows for each integration, maintaining a patchwork of per-agent token management code that is fragile, undocumented, and impossible to audit centrally. Others simply use the credentials of a senior technical employee, which means the agent's access cannot be revoked without revoking the employee's access, and every action the agent takes is logged under the employee's identity rather than the agent's.

Security teams largely do not yet know they have this problem. The agents are treated as application infrastructure by the engineering team, and the security team is not in the loop until a compliance audit or an incident forces the question. Agentic Fabriq is betting on security teams becoming aware of agent identity as a distinct risk surface — an awareness that is accelerating.

## Product Mechanics

Based on the crawled website, Agentic Fabriq provides a control plane layer between AI agent applications and the enterprise tools they access. The product has five core capabilities as described on the homepage.

Agent and User Identity Management establishes distinct identities for each AI agent, separate from human users and from service accounts. Each agent gets its own identity that can be used to authenticate to enterprise systems, enabling precise attribution of actions to specific agents.

Fine-Grained Authorization and Policies allows teams to define what each agent is permitted to access and do, with granularity below the API key level — specific data scopes, actions, and conditions under which the agent may operate.

Credential and Token Management centralizes the storage, rotation, and revocation of API keys, OAuth tokens, and other secrets that agents use to authenticate to external services. This eliminates secrets scattered across environment files, vaults, and code repositories.

Full Audit Logging and Monitoring creates a record of every action every agent takes, on whose behalf, at what time, with what outcome. This is the compliance evidence layer that security teams and auditors require.

Simple Integration, listed as "Secure your first agent in minutes," suggests the product is designed to be lightweight on the adoption side — agents register with Fabriq and route their tool calls through the Fabriq control plane rather than directly to external services.

Pricing is not publicly disclosed. The positioning as "Okta for Agents" in both YC launch descriptions suggests premium enterprise SaaS pricing, likely annual contracts with per-agent or per-seat components.

## Key Wedge and Differentiation

The "Okta for Agents" positioning is both the clearest articulation of the wedge and a strategic risk. The clarity is valuable: Okta solved human identity management and became critical enterprise infrastructure, and the argument is that agent identity management needs the same treatment. The risk is that Okta itself can expand into this market — and has the customer relationships, sales force, and existing system access that would make such an expansion natural.

What Agentic Fabriq can do that Okta cannot easily replicate is build agent-specific abstractions from the ground up: the concept of an agent acting on behalf of a user (delegation and impersonation), the concept of scoped access that changes based on workflow context, and the concept of an agent identity that is distinct from but linked to both the deploying application and the end user. These are concepts that do not map cleanly onto Okta's existing data model, creating at least a window of differentiation.

The deeper technical moat, if it can be built, is a policy engine that understands agent workflow semantics — knowing that an agent performing a customer refund should only have access to the specific customer's records for the duration of that workflow, then having access revoked automatically. This is more sophisticated than static RBAC and requires building context-aware access policies that today's IAM systems do not support.

## Customer Profile

The buyer is the CISO or VP of Security at an enterprise deploying AI agents in production. The evaluator includes both the security team (focused on audit logging, compliance, and risk) and the engineering team (focused on integration simplicity and not having to build custom auth logic). Both must be satisfied: security teams that mandate a solution engineers hate will face resistance and workarounds, while solutions that engineers love but lack compliance features will not get security approval.

The initial use case is enterprises in regulated industries — financial services, healthcare, legal — where the compliance requirements for AI governance are most acute and where the cost of a security incident from an unmanaged agent is highest. Gemini (the crypto exchange) is mentioned as a customer in the company description, which is a strong validation signal given the regulatory scrutiny of crypto firms.

## Business Model and Pricing

Pricing is not publicly disclosed. The model is inferred to be annual enterprise SaaS contracts, likely with components based on the number of agents managed, the number of integrations, or the volume of authenticated requests. The "Okta for Agents" framing suggests the aspiration is per-agent seat pricing analogous to per-user pricing in human IAM, which would make revenue scale linearly with enterprise AI agent adoption — a very favorable position if agent counts grow as predicted.

## Competitive Landscape

The direct competitive landscape includes emerging purpose-built players and incumbent IAM vendors expanding their scope. On the purpose-built side, Brainwave AI (agent authorization), Clutch Security, and various "AI security" startups are addressing overlapping problems with different framings. The incumbent risk is significant: Okta, Microsoft (via Entra ID and Azure Managed Identities), HashiCorp (Vault for secrets management), and CyberArk all have adjacent capabilities and large enterprise sales forces. Each could ship an "AI agent" feature in their existing products with meaningful market impact.

What differentiates Agentic Fabriq from the incumbents is the agent-native design: building from scratch for the specific primitives that agent identity requires, rather than retrofitting human IAM concepts. Whether this design advantage is sustainable against incumbents with existing customer trust and sales relationships is the central strategic question.

## Expansion Path

The logical expansion from agent identity management is into agent workflow governance more broadly. Once Fabriq owns the authentication and authorization layer, it has visibility into what agents are doing and when, creating opportunities to add: real-time policy enforcement (blocking agent actions that exceed defined boundaries), compliance reporting (demonstrating to auditors that agents are operating within policy), and eventually, agent behavior analytics (detecting anomalous agent behavior that might indicate compromise or misuse).

The geographic expansion into Europe is particularly natural given EU AI Act compliance requirements, which create mandatory governance obligations for enterprises deploying AI agents in high-risk use cases. Agentic Fabriq, positioned as compliance infrastructure, is well-suited to help European enterprises demonstrate compliance.

## What Is Missing from Public Data

Pricing is entirely absent from public data. The number of enterprise customers beyond the "500+ agents regulated" claim is not disclosed. There is no information about the technical integration mechanism — whether Agentic Fabriq operates as a proxy layer, an SDK, or a sidecar, which significantly affects deployment friction and adoption risk. The specific compliance certifications the platform holds (SOC 2, ISO 27001) are not mentioned. Competitor analysis with named players is not available from public sources.

## Founder Interview Questions

1. You claim 500+ agents regulated and secured through Fabriq — how many distinct enterprise customers does that represent, and what is your MRR or ARR?
2. Okta has $2B+ in revenue and existing relationships with every enterprise security team — what is your specific sales strategy to get into accounts before Okta extends into agent identity?
3. How does the technical integration work mechanically — is Fabriq a proxy layer, an SDK, a sidecar, or something else, and what is the deployment effort for the first integration?
4. What is the agent-specific primitive in your authorization model that Okta's existing RBAC and policy engine cannot replicate with modest engineering effort?
5. Gemini is mentioned as a customer — what did the sales cycle look like, who was the buyer, and what compliance requirement drove the purchase decision?
6. The EU AI Act creates explicit AI governance requirements — are you building compliance reporting features, and is that accelerating enterprise interest in Europe?
7. What is your pricing model, and how does it scale with the number of agents versus the number of integrations versus the number of authenticated requests?
8. When you say "secure your first agent in minutes," what does that integration actually look like on the engineering side, and what does a full enterprise deployment typically take?
9. How do you handle the case where an agent needs to act on behalf of a specific user with that user's exact permissions — what is the delegation model at a technical level?
10. What is the biggest security incident you have prevented or the most significant compliance evidence you have generated for a customer, and can you quantify the value?
