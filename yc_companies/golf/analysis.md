# Golf â€” VC Investment Memo

**Batch:** P25 (Spring 2025)
**Stage:** Early-stage
**Location:** San Francisco, CA
**Team Size:** 2 founders
**Website:** golf.dev
**GitHub:** github.com/golf-mcp
**YC URL:** https://www.ycombinator.com/companies/golf

---

## 1. Industry Reality and Underlying Pain

The enterprise AI adoption wave of 2024â€“2026 has created a security governance crisis that most organizations have not yet recognized as a crisis.

Engineers at large companies are connecting AI coding assistants â€” Cursor, Claude Code, GitHub Copilot, ChatGPT â€” to production systems through MCP (Model Context Protocol), the emerging standard for giving AI agents access to tools and data. An engineer connects Cursor to a PostgreSQL production database to help debug a query. Another engineer connects Claude Code to an internal API to assist with integration testing. A third connects Copilot to the code repository for refactoring assistance.

None of these connections flow through the company's SIEM (Security Information and Event Management). None trigger DLP (Data Loss Prevention) alerts. None are visible to the identity and access management layer. The security team's spreadsheet of approved AI tools is outdated by the time it is created.

This is not hypothetical. The Golf website cites exactly this scenario: "Claude Code is querying your production database. Copilot is pushing to your repos right now." The problem is structural: traditional security tooling â€” API gateways, network proxies, DLP â€” sits between the application and external services. Third-party AI tools like Cursor and Claude Code make their own direct connections and their own LLM calls. There is no interception point in the existing security stack.

The regulatory pressure arriving in 2026 makes this an immediate compliance problem, not just a risk management concern. FINRA's 2026 requirements mandate prompt logging, version tracking, and human-in-the-loop controls for all AI tools in financial services. The EU AI Act imposes penalties up to 7% of global annual revenue for non-compliance on high-risk AI systems. SOC 2 and HIPAA auditors are beginning to ask about AI governance in every review cycle.

---

## 2. Why This Problem Deserves a Company Now

**MCP became the de facto standard in 2024â€“2025.** Anthropic published the Model Context Protocol specification in late 2024 and it was rapidly adopted by Cursor, Claude Code, and a growing ecosystem of AI tools. This created the attack surface â€” and the governance gap â€” that Golf addresses. The problem did not exist at scale 18 months ago.

**Regulatory deadlines are crystallizing demand.** FINRA's 2026 deadline for financial services AI governance is not theoretical â€” compliance teams in banks and broker-dealers are actively looking for solutions. The EU AI Act is live. SOC 2 auditors are asking the questions. This converts a "nice to have" security capability into a "required before the audit" purchase.

**Third-party AI tool proliferation is accelerating, not slowing.** The number of MCP servers in production environments will grow as AI agent adoption expands. The window for a governance solution to get installed before the problem becomes a breach or compliance failure is narrowing.

**The AI gateway category has a structural blind spot.** AI gateways (Portkey, LiteLLM, Helicone, Kong AI Gateway) sit in the request path between an application and an LLM API. They work for AI features a company has built. They are useless for Cursor, Copilot, and Claude Code, which make their own LLM calls from the engineer's machine. Golf's MCP-layer architecture addresses the blind spot that every gateway product misses.

---

## 3. What Customers Did Before

Before Golf, enterprise security teams had no good options:

**The spreadsheet approach:** Maintain a manually-updated inventory of known AI tools in the environment. Accurate at the moment of creation, outdated within days. Provides no enforcement capability and no audit trail.

**The ban approach:** Prohibit use of AI coding tools entirely. Causes engineering team attrition and slows AI adoption, which puts the security team in conflict with the engineering leadership and the CTO. Creates shadow AI â€” engineers use the tools anyway on personal accounts or from home, with zero visibility.

**The approval-and-hope approach:** Create an AI tool approval process. Require engineers to submit requests, evaluate tools, and grant access. Provides a false sense of control â€” there is no technical enforcement, no audit trail, and no way to detect unapproved connections.

**The wait-for-the-vendor approach:** Assume that Cursor, GitHub, or Anthropic will add enterprise governance features. This assumes those vendors prioritize enterprise security buyers, which is not their core motion.

None of these approaches provides actual visibility, actual enforcement, or actual audit evidence.

---

## 4. Product Mechanics

Golf operates as a three-layer governance platform for AI agents and MCP:

**Discover:** Golf deploys across endpoints and automatically discovers every AI tool, MCP server, and agent connection in the environment â€” including connections the security team did not know existed. Auto-classification identifies which agents are connected, to which data sources, and via which teams.

**Enforce:** All MCP traffic flows through Golf's MCP Gateway (or is intercepted at the endpoint layer). Golf enforces granular policies: per tool (Cursor is allowed; an unknown MCP server is blocked), per team (engineers can query the dev database, not the production PII tables), per data type (PII is redacted in transit). Enforcement is sub-millisecond, invisible to developers.

**Audit:** Golf maintains a 90-day log of every prompt, action, and data access across all AI agents. Audit trails are pre-mapped to SOC 2, ISO 27001, NIST AI RMF, and FINRA. Compliance evidence can be exported in minutes rather than days.

**Deployment model:** On-premises, hybrid, or cloud. Data never leaves the customer environment â€” a critical requirement for regulated industries.

**Integration:** SSO via IDP (Okta, Azure AD), log streaming to SIEM (Splunk, Datadog), endpoint deployment for agent discovery.

**Developer experience emphasis:** The product's marketing explicitly benchmarks against "17 onboarding steps per developer" (likely a competitor) and claims 3 steps. This signals that the team understands security tools that create developer friction will be worked around.

---

## 5. Key Wedge and Differentiation

**The wedge is MCP governance for security teams at regulated enterprises.** The immediate pain is the audit finding â€” a SOC 2 auditor asking "can you show me an inventory of AI tools and what data they accessed?" â€” and Golf is the only product that can answer that question.

**The specific differentiation:**

1. MCP-layer, not LLM-gateway. AI gateways intercept traffic between apps and LLM APIs. Golf intercepts at the MCP protocol layer. This is the only approach that covers third-party AI tools (Cursor, Claude Code, Copilot) that make their own LLM calls.

2. Governance of tools you do not control. As the quoted customer testimonial states: "Golf gave us governance for AI tools we don't control. That's the actual problem nobody else was solving." This is a precise articulation of the differentiation â€” Golf governs the uncontrolled AI surface, not the AI the company built.

3. Pre-mapped compliance frameworks. FINRA, SOC 2, ISO 27001, NIST AI RMF pre-mapping means the compliance team can produce evidence without manual work. This is a procurement accelerator in regulated industries.

4. Open source presence. The golf-mcp GitHub repository signals a developer-community-first approach to distribution, similar to how HashiCorp (Terraform) or Airbyte built initial traction through open source before adding enterprise layers.

---

## 6. Customer Profile

**Primary buyer:** CISOs, Head of AI Security, and security engineering managers at enterprises with 500+ engineers where AI coding tools are deployed at scale.

**Secondary buyer:** Compliance and governance teams in regulated industries â€” financial services (FINRA deadline), healthcare (HIPAA), government contractors (CMMC/NIST).

**Characteristics of ideal early customer:** More than 50 engineers using Cursor, Claude Code, or Copilot; undergoing a SOC 2 or ISO 27001 audit cycle; in financial services, healthcare, or defense; security team has already received a finding or near-miss from an AI tool connecting to production data.

**The deal champion:** The security engineer or Head of AI who is responsible for AI governance. They are motivated by the regulatory deadline and by not wanting to be the person who "owns" the breach or audit finding caused by an ungoverned MCP connection.

---

## 7. Business Model and Pricing

No pricing data is publicly available. The natural model for an enterprise security product:

**Annual SaaS subscription:** Priced per number of agents/connections or per engineer seat. Enterprise security tools typically range from $50â€“$500/seat/year depending on feature depth and compliance requirements. A 1,000-engineer company paying $100/seat = $100K ARR per customer.

**Premium compliance tiers:** Additional cost for FINRA-specific reporting packages, HIPAA data handling certifications, or dedicated on-prem deployment support.

**Professional services:** For large regulated enterprises, onboarding, policy configuration, and compliance mapping are typically sold as paid professional services engagements.

**High ACV potential:** Enterprise security tools for regulated industries routinely close at $100Kâ€“$500K ARR for mid-sized organizations. A Fortune 500 bank or healthcare company deploying Golf across 5,000 engineers could represent $500K+ ARR.

---

## 8. Competitive Landscape

**AI governance / LLM security:**
- Aim Security: AI security, focused on LLM application security and shadow AI discovery
- Lasso Security: LLM security for enterprise, guardrails-focused
- Pangea: API security for AI applications
- Lakera: Prompt injection protection (different layer)

**Traditional security vendors moving into AI:**
- Palo Alto Networks Prisma: Cloud security, beginning to add AI governance features
- CrowdStrike: Endpoint security, adding AI tool monitoring
- Wiz: Cloud security posture management, not AI-specific

**AI gateways (different use case but often conflated):**
- Portkey, LiteLLM, Helicone: Application-side LLM routing; do not cover third-party AI tools

**Key competitive dynamic:** Most competitors focus on securing AI applications the company has built (guardrails, prompt injection, output filtering). Golf's differentiation is governing AI tools the company has not built. These are distinct problems, distinct architectures, and distinct buyers.

**The risk:** Palo Alto, Wiz, or CrowdStrike could build or acquire MCP governance capability. Golf's advantage is speed, specialization, and the open-source community play.

---

## 9. Expansion Path

**Phase 1 (2025â€“2026):** Land in regulated enterprise security teams with the compliance urgency story (FINRA 2026, SOC 2 audit cycle). Build reference customers in financial services and healthcare. Grow open-source MCP governance community.

**Phase 2 (2026â€“2027):** Expand from MCP governance to full agentic AI governance platform. As AI agents become more autonomous (running workflows, not just answering code questions), the governance requirement expands. Golf becomes the control plane for all agentic AI in the enterprise.

**Phase 3 (2027+):** Platform extension into AI risk management â€” threat modeling, agent red-teaming, AI SBOM (software bill of materials for AI components). Could position as the "Veracode for AI" â€” the security layer that enterprise compliance requires before deploying AI agents.

**International expansion:** EU AI Act creates a parallel regulatory demand in Europe. Golf's compliance pre-mapping for EU AI Act is already a selling point; establishing EU presence is a natural expansion.

---

## 10. What Is Missing from Public Data

- Customers and revenue: No disclosed customers or ARR.
- Technical architecture detail: How does Golf intercept MCP traffic from third-party tools? Does it require an endpoint agent, a network proxy, or a different mechanism? This is the core technical credibility question.
- Open-source traction: The golf-mcp GitHub repository exists but public star/fork counts and community activity are unknown.
- Team size: Listed as 1 in the YC profile despite having 2 named founders â€” may indicate one founder is not yet full-time.
- Pricing: No pricing data.
- Enterprise security sales motion: Enterprise security deals require POC environments, security reviews, and 6â€“12 month sales cycles. Two founders need a head of sales or strong channel partnership early.
- Data residency and privacy: How does Golf handle the sensitivity of logging every AI prompt in a regulated enterprise environment?

---

## 11. Founder Interview Questions

1. The core technical claim is that Golf operates at the MCP layer and intercepts third-party AI tool traffic â€” can you explain specifically how you intercept a Cursor or Claude Code connection to a production database without routing traffic through a proxy that developers would need to configure?

2. You mention sub-millisecond enforcement latency â€” what is the actual measured latency overhead Golf adds to an MCP request, and at what scale have you validated this?

3. You have 2 founders and a team size of 1 listed on YC â€” what is your current team composition, and what is the first hire you plan to make with YC funding?

4. Your open-source GitHub repository (golf-mcp) is a distribution strategy â€” how many GitHub stars, forks, and production deployments does it have today, and what is the conversion path from open-source user to paid enterprise customer?

5. The FINRA 2026 deadline is a stated sales driver â€” have you spoken with compliance teams at banks or broker-dealers, and what is the specific language they are hearing from auditors about AI governance requirements?

6. Wojciech built a company to $200K revenue at age 14 â€” what was that business, and what specific lessons from that experience are you applying to Golf's go-to-market?

7. The biggest competitive risk is Palo Alto Networks or Wiz acquiring a small AI security company and adding MCP governance to their platform â€” how do you build enough of a lead that the acqui-hire scenario favors Golf rather than displacing it?

8. Your website positions Golf clearly against the "AI gateway" category â€” have you had direct competitive evaluations against Portkey or LiteLLM, and how do those conversations go when the prospect asks why they would not just use a gateway plus some tooling they build on top?

9. Data residency is a hard requirement for regulated industries â€” your marketing says "data never leaves" â€” but what is the actual deployment architecture, and have you completed any security certifications (SOC 2 Type I/II) or vendor security questionnaires from enterprise prospects?

10. You are two people with a narrow-but-real product and a genuine regulatory tailwind â€” what is your Series A thesis, and what does the business look like in 24 months to justify a $10Mâ€“$15M raise?
