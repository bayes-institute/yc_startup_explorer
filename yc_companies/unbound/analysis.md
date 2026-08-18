# Unbound -- Investment Memo

**Batch:** YC S24 | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 7
**Funding:** $4M seed (Race Capital, May 2025)

---

## 1. Industry Reality and Underlying Pain

The proliferation of AI coding agents -- GitHub Copilot, Cursor, Windsurf, Claude Code, Devin -- has fundamentally changed what it means to grant a developer access to a codebase. Where previously a developer credential meant a human with cognitive constraints (they can only do so much per hour), today a developer credential wielded by an AI coding agent means an autonomous system executing thousands of operations per hour: running shell commands, querying databases, pushing to repositories, calling APIs, and accessing secrets -- all at machine speed with no fatigue and potentially limited contextual judgment about organizational boundaries.

Security teams built their entire control infrastructure for humans using SaaS applications -- DLP tools, SSO, endpoint agents, CASB solutions. None of these tools can see inside the terminal sessions and MCP connections through which AI coding agents operate. The result is a new class of security blind spot: every developer now has an autonomous agent with full developer credentials operating in a space completely invisible to the security organization.

Specific risks are not hypothetical. Unbound describes processing millions of agent actions weekly and observing real incidents: agents running destructive shell commands (rm -rf, git push --force), accessing unsanctioned MCP servers connecting to Slack and databases, and exposing secrets and PII to third-party model providers.

---

## 2. Why This Problem Deserves a Company Now

AI coding agent adoption is in its first major enterprise wave. Enterprise security teams are approximately 12-18 months behind in building governance frameworks for this new threat surface. This lag creates a window for a dedicated security product to establish itself before incumbents (Palo Alto Networks, CrowdStrike, Okta) extend their platforms to cover this gap.

The timing is further reinforced by regulatory pressure: SEC cybersecurity disclosure rules, SOC 2 Type II requirements, and emerging AI governance frameworks (EU AI Act, NIST AI RMF) create compliance incentives for enterprises to document and control their AI tool usage.

---

## 3. What Customers Did Before

Security teams had essentially no purpose-built solution for AI coding agent governance. Their options were: ignore it and accept the risk; blanket bans on AI coding tools (increasingly untenable as these tools become a competitive necessity for developer recruitment); manual periodic audits of what tools developers use; or repurposing existing SAST and endpoint tools not designed for this pattern.

The "zero visibility" framing from Unbound's product page captures the core problem accurately: security teams had no category-appropriate tool.

---

## 4. Product Mechanics

Unbound positions itself as the first Agent Access Security Broker (AASB) -- a new security category analogous to how CASB (Cloud Access Security Broker) emerged to govern SaaS application access a decade ago. The product addresses four distinct risk surfaces of AI coding agents:

- **Terminal Access:** AI coding agents run shell commands with full developer permissions. Unbound monitors and can audit, warn, or block specific command patterns.
- **MCP Connectivity:** Model Context Protocol servers extend agent reach into internal tools, databases, Slack, and cloud APIs. Unbound discovers and scores MCP server connections.
- **Data Exposure:** Secrets, PII, and source code can flow to third-party model providers and unsanctioned MCP servers. Unbound surfaces data exposure risks.
- **Inherited Permissions:** Agents inherit the developer's full credential set -- SSH keys, API tokens, IAM roles. Unbound inventories what permissions agents effectively have.

The workflow is: (1) scan the engineering organization to discover every AI coding agent, MCP server, and tool integration in use -- "complete agent inventory in minutes" with a free scan; (2) score each developer's agent setup against security benchmarks, surfacing misconfigurations and risky autonomy settings; (3) enforce granular policies -- audit, warn, block, or require human approval for sensitive operations.

Processing millions of agent actions weekly suggests the product is deployed at meaningful scale and that behavioral baselines are being built -- a data advantage that compounds over time.

---

## 5. Key Wedge and Differentiation

The AASB category framing is Unbound's most important strategic move. Just as Netskope, Zscaler, and McAfee built large businesses by defining CASB as a category in the early 2010s, being first to define AASB positions Unbound to become the reference product that analysts, buyers, and CISOs use to think about this problem.

The free scan entry point (5-minute free scan) is smart GTM for a security product. A free scan that reveals "you have 47 AI coding agents running with full developer credentials across your organization, and 12 are connected to unsanctioned MCP servers" creates an immediate, visible problem justifying a purchasing conversation.

The "millions of agent actions weekly" processing claim, if accurate, suggests the product has achieved meaningful deployment scale and is building proprietary behavioral data on what normal vs. anomalous agent behavior looks like -- a moat that later entrants will struggle to replicate quickly.

---

## 6. Customer Profile

Primary buyers are enterprise security teams (CISOs, security engineering, DevSecOps) at companies where AI coding tools are widely adopted and where there is organizational accountability for the engineering organization's security posture:

- **Companies in regulated industries** (financial services, healthcare, defense) where data exposure via AI tools creates regulatory liability.
- **Public companies** with SEC disclosure obligations who must describe AI tool governance practices.
- **Companies with SOC 2 / ISO 27001 certifications** who need to demonstrate continuous control over data access.
- **Engineering-heavy scale-ups** (Series B+) with 50+ engineers where AI coding tool adoption is widespread but governance has not kept pace.

---

## 7. Business Model and Pricing

No public pricing data is available. Enterprise security products in the CASB/DLP/endpoint category typically sell on a per-seat or per-developer basis with annual contracts. Given the "free scan to paid conversion" motion, the likely model is: free scan tier (discovery only, no enforcement); paid subscription per developer seat per month; and enterprise contracts with custom pricing for large organizations. The $4M seed round (Race Capital) suggests the company is pre-significant revenue but has validated enterprise interest sufficiently to raise institutional capital.

---

## 8. Competitive Landscape

- **Palo Alto Networks / Prisma Cloud:** Broad cloud security platform that could extend to AI agent governance, but currently lacks purpose-built AASB capability. PANW's size and existing enterprise relationships are a long-term threat if they prioritize this market.
- **CrowdStrike / Falcon:** Endpoint-focused with agent-based detection. Could extend to AI coding agent monitoring but would need significant product development to match Unbound's specificity.
- **Okta / BeyondIdentity:** Identity-centric. Can govern which users have access to AI tools but cannot govern what those tools do once authenticated.
- **Astrix Security / Grip Security:** Non-human identity and SaaS governance players who might extend to AI agent governance from the access management angle.
- **GitHub / Anthropic / Cursor themselves:** Model providers and IDE vendors could build governance features natively, though this creates a conflict of interest.

Unbound's first-mover advantage and AASB category definition are its primary defenses. The risk is that Palo Alto Networks decides this is a strategic market and acquires or builds aggressively.

---

## 9. Expansion Path

The natural expansion path follows the security platform playbook: start with visibility (agent discovery and inventory), expand to risk scoring and policy enforcement, then expand into adjacent risk surfaces.

Adjacent opportunities include: AI-generated code security (governing the security properties of code produced by AI agents); supply chain security for MCP servers (as MCP becomes a standard protocol); compliance reporting (automated reporting for SOC 2 auditors and board AI risk committees); and non-coding AI agent governance (as autonomous AI agents proliferate beyond coding into customer service, sales, operations).

Geographically, EU expansion is a strong next step given GDPR enforcement pressure and the EU AI Act creating specific requirements for AI governance documentation.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** Post-seed stage but no ARR or customer count is public.
- **Technical architecture:** How Unbound instruments agent activity is not described -- whether this requires endpoint agents, network monitoring, IDE plugins, or API integrations affects deployment complexity.
- **"Millions of actions weekly" source:** Whether this is aggregated across a few large customers or distributed across many smaller ones matters significantly for assessing product-market fit breadth.
- **False positive rate:** Security products that generate too many alerts get ignored. No data on how well the behavioral scoring distinguishes real risk from normal agent activity.
- **Integration depth:** Which specific AI coding tools (Cursor, Copilot, Claude Code, Devin) are currently supported, and what the coverage gaps are.

---

## 11. Founder Interview Questions

1. You are processing millions of agent actions weekly -- how many customers does that represent, and what is your ARR today? What does the customer concentration look like?

2. The AASB category framing is smart, but category creation requires significant marketing investment. How are you funding analyst relations, content, and community building to own the AASB term before larger competitors adopt it?

3. Technically, how does Unbound instrument agent activity? Do you require an endpoint agent, an IDE plugin, a network proxy, or something else -- and how does that affect your deployment friction with enterprise security teams?

4. Palo Alto Networks is the most obvious acquirer or competitive threat. Given your founders' background there, what is your read on their timeline to enter this market, and how does that inform your fundraising and growth strategy?

5. The "free 5-minute scan" is a strong entry point. What is the conversion rate from free scan to paid contract, and what is the average time from scan to signed contract?

6. AI coding tools are evolving rapidly -- Anthropic, OpenAI, and others are building new capabilities constantly. How does your product stay current with new agent architectures and MCP server types, and what is the maintenance burden of keeping detections up to date?

7. MCP is an emerging standard but not yet universal. What happens to your governance approach as AI coding agent protocols evolve -- are you protocol-dependent, or is your instrumentation layer protocol-agnostic?

8. You describe seeing real incidents -- agents running rm -rf, pushing to git with force, exposing secrets. Can you describe a specific incident where Unbound caught something existing security tools missed, and what the business impact would have been?

9. Your founders come from security (Palo Alto Networks) and engineering (Adobe, Shogun). How do you think about the GTM tension between selling to security teams (who want control and visibility) versus engineering leaders (who may resist tools that constrain developer productivity)?

10. What is the 18-month product roadmap beyond agent inventory and policy enforcement, and which adjacent opportunities -- AI-generated code security, MCP marketplace, compliance reporting -- do you plan to prioritize first?
