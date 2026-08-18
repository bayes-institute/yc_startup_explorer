# Traceforce — VC Investment Memo

**Batch:** S26 | **Stage:** Pre-seed/Seed | **Location:** San Francisco, CA | **Founded:** 2025
**Tagline:** Securing AI native apps directly on devices

---

## 1. Industry Reality and Underlying Pain

Enterprise security was designed for a world where the browser was the primary surface through which employees accessed external services. Network security gateways, DLP tools, and cloud access security brokers (CASBs) are all built around HTTP traffic inspection—they see what goes in and out of the corporate network. This model is rapidly becoming irrelevant.

AI-native applications—ChatGPT desktop, Claude desktop, Cursor, GitHub Copilot, Perplexity, and increasingly AI CLI agents and Model Context Protocol servers—do not operate solely through a browser. They run as native desktop processes, terminal sessions, and local daemons. They have direct access to the file system, environment variables, secrets stored in dotfiles, SSH keys, API tokens, and local databases. They make outbound network calls that look identical to legitimate developer traffic. Traditional security gateways that inspect web proxy logs have no visibility into what a local AI process actually did with the files it accessed or what it exfiltrated through an API call it initiated.

The attack surface is real: a compromised MCP server, a malicious npm package executed by an AI coding agent, or an employee inadvertently pasting credential material into a commercial AI model's chat window represents genuine data loss risk. Security teams at companies with AI-forward developer cultures are flying blind on all of these vectors.

---

## 2. Why This Problem Deserves a Company Now

The timing argument is compelled by acceleration. Two years ago, AI app usage in enterprises was opt-in and marginal. Today it is ubiquitous, mandatory in many developer organizations, and expanding rapidly into non-technical functions. The attack surface is expanding faster than security teams' ability to understand it.

Simultaneously, the regulatory environment is tightening. CISO accountability for AI-related data breaches is increasing. SOC 2, GDPR, and emerging AI-specific compliance frameworks (EU AI Act) create audit requirements around AI tool usage that security teams currently cannot satisfy because they have no instrumentation.

The MCP ecosystem specifically is moving fast: hundreds of MCP connectors are being published, giving AI agents access to databases, internal APIs, and file systems. A single compromised MCP server could expose production data across many connected systems simultaneously. The threat surface is novel, growing, and unmonitored—an ideal condition for a new security category.

---

## 3. What Customers Did Before

Security teams have had no purpose-built tooling for this problem. Their workarounds have been blunt and incomplete:

- **AI usage policies with no enforcement:** Acceptable-use policies that prohibit pasting customer data into ChatGPT, with no technical controls to enforce or audit compliance.
- **Network-level blocking:** Blocking commercial AI endpoints at the proxy or DNS level—which stops consumer models but does nothing for locally-running models and breaks developer productivity enough that employees route around it via mobile hotspots.
- **DLP tools applied to browser traffic:** Tools like Netskope and ZScaler catch some clipboard and file-upload patterns in browser sessions but are blind to desktop native apps and local AI processes.
- **MDM enrollment with no AI-specific visibility:** Mobile device management (Jamf, Intune) provides device posture but no runtime insight into what AI apps are doing with local files and system access.
- **Manual audits:** Periodic spot-checks of installed software with no continuous monitoring.

---

## 4. Product Mechanics

Traceforce is a device-layer AI security agent deployed to employee devices that provides four capabilities:

**Observe:** Real-time visibility into which AI applications, MCP servers, and CLI agents are running on each device, what data they are accessing, and what outbound connections they are making. The agent operates beneath the application layer, capturing system calls and process telemetry that network-level tools cannot see.

**Detect:** Pattern-matching and behavioral analysis to identify risky AI actions—prompts containing credential material, file accesses outside expected scope, outbound exfiltration patterns consistent with agent misbehavior, and known malicious MCP server signatures.

**Prevent/Block:** Real-time intervention to stop risky actions before they complete. This is the critical differentiator from monitoring-only approaches.

**Remediate:** Automated remediation workflows triggered by detections—isolating a compromised process, alerting the security team, or prompting human review.

Deployment is designed for minimal friction: 15-minute setup, automated configuration, no significant IT involvement. The library of vetted MCP connectors (1K+ claimed) suggests Traceforce is building a known-good allowlist against which unknown or anomalous MCP activity can be flagged.

---

## 5. Key Wedge and Differentiation

The core wedge is operating at the process level on the device, not at the network perimeter. This is the only vantage point from which AI app behavior—specifically local model inference, file system access by AI agents, and MCP server activity—is observable.

Key differentiation factors:

- **Coverage of novel vectors:** CLI AI agents (Cursor in agent mode, Claude Code, open-source agent frameworks running locally) are entirely invisible to network security tools. Traceforce is the only category that covers them.
- **MCP-specific intelligence:** The curated library of vetted MCP connectors implies Traceforce is building a taxonomy of AI tooling that competitors without this focus will not replicate quickly.
- **Speed of deployment:** 15-minute setup against the weeks/months of CASB or endpoint DLP deployment cycles is a meaningful competitive advantage in a market where security teams are resource-constrained.
- **Founder depth:** Xia Hua (PhD Applied Math MIT, Director of Engineering at Clumio managing flagship products) and Varun Wadhwa (LinkedIn high-performance database systems for RAG, Clumio distributed infrastructure, Microsoft payments) bring both the systems depth to build reliable endpoint agents and the enterprise software experience to build something deployable at scale.

---

## 6. Customer Profile

**Primary buyer:** CISO or security engineering lead at technology companies with 50–2,000 employees where AI tool adoption is already high—particularly developer-heavy organizations using Cursor, GitHub Copilot, and local AI agents in production workflows.

**Ideal early customer:** Series B–D startups in fintech, healthtech, or enterprise SaaS where AI tools are mandated for productivity but a data breach would be existential and where SOC 2 or HIPAA compliance creates an explicit audit requirement for AI data handling.

**Secondary buyer:** Fortune 500 security teams looking to govern AI tool sprawl across large developer populations, where the problem is less existential risk and more compliance audit readiness.

**Signal of urgency:** Security teams that have already had an incident (accidental credential paste, an AI agent accessing a file it should not have) or that are under audit pressure from customers asking about AI data governance practices.

---

## 7. Business Model and Pricing

Public pricing information is minimal—the pricing page indicates a free 10-device/30-day trial, followed by Pro and custom Enterprise tiers:

- **Free trial:** Low-friction entry for security evaluation, particularly effective at developer-heavy companies where the security team can deploy it on engineering laptops first.
- **Pro:** Likely per-device or per-seat monthly pricing, targeting SMB and mid-market.
- **Enterprise:** Custom pricing for large device fleets, with additional features around centralized management, SIEM integration, and compliance reporting.

The device-based pricing model aligns cost to the scope of the fleet rather than to data volume or event counts, which is more predictable for buyers than consumption-based alternatives.

Endpoint security contracts tend to be annual and sticky—once deployed, removal requires explicit IT action and creates a security gap, creating strong retention dynamics.

---

## 8. Competitive Landscape

| Competitor | Gap vs. Traceforce |
|---|---|
| Netskope/ZScaler (CASB/SSE) | Browser-only; no visibility into native AI apps or local processes |
| CrowdStrike Falcon (EDR) | Broad endpoint telemetry but no AI-specific behavioral models or MCP awareness |
| Tanium/Carbon Black | General endpoint management, no AI-specific detection logic |
| Nightfall AI | Cloud DLP focused on SaaS data stores, not device-level AI agent activity |
| PromptArmor | Narrows to prompt injection; no device-layer coverage |
| Internal security engineering | Ad-hoc scripting; no centralized visibility across device fleet |

The category is nascent—Traceforce is among the first movers defining "AI endpoint security" as a distinct product category. First-mover advantage in category definition creates lasting brand association and shapes how buyers think about the problem.

---

## 9. Expansion Path

Near-term: deepen MCP connector coverage and build out the vetted-vs-unknown connector registry into a marketable asset. Integrate with major SIEM platforms (Splunk, Sentinel) so security teams can query Traceforce telemetry within existing workflows.

Medium-term: expand from detection/prevention into AI governance reporting—automated evidence generation for SOC 2 AI usage controls, EU AI Act compliance artifacts, and board-level AI risk dashboards. This moves Traceforce up the value chain from operational security tool to GRC-adjacent platform.

Long-term: as AI agents become more autonomous and capable, the device layer becomes an increasingly critical control plane. Traceforce could evolve into the policy enforcement layer for agentic systems across the enterprise—not just monitoring what AI apps do, but authorizing what they are allowed to do based on context, user role, and data classification.

Geographic expansion: the problem is acutely felt by European enterprises under GDPR where AI data handling must be auditable; an EU regulatory-focused version could command premium pricing.

---

## 10. What Is Missing from Public Data

- No disclosed customer count, ARR, or design partner names; unclear how much paid traction exists at S26 stage.
- Team size of 2 creates significant execution risk across sales, engineering, and customer success simultaneously.
- The technical architecture of the device agent (kernel-level vs. user-space; macOS vs. Windows vs. Linux coverage) is not disclosed; kernel-level agents on macOS face Apple notarization and security extension approval delays.
- Detection accuracy (false positive rate) for AI-specific behavioral anomalies is unknown—high false positive rates will cause security teams to disable alerts, undermining the value proposition.
- It is unclear how Traceforce handles the privacy concerns employees may have about a process-level monitoring agent reading their AI interactions—this is a sensitive UX problem with potential employment law implications in some jurisdictions.

---

## 11. Founder Interview Questions

1. You are targeting a problem where the attack surface (MCP servers, local AI agents) is moving faster than the security industry's understanding—how are you building product intelligence on novel threats when there are few public incident reports to learn from?
2. Device-layer endpoint agents face significant distribution challenges (MDM enrollment, IT approval, kernel extension signing)—what is your current deployment model and where do you see the friction in enterprise rollout?
3. With a team of two, how are you managing the simultaneous demands of product development, design partner onboarding, and the sales cycle with enterprise security buyers?
4. The 15-minute setup claim is compelling—walk me through the technical architecture that makes this possible, and what compromises in detection depth (if any) that speed requires.
5. CrowdStrike already has an endpoint agent on most enterprise devices—why won't they simply add AI-behavioral models to Falcon and own this category?
6. False positive rates in behavioral security tools kill adoption—what is your current FPR on risky AI action detections in your design partner deployments, and how are you tuning it?
7. How are you handling the employee privacy and HR/legal implications of monitoring what employees type into AI tools, particularly in Europe or in jurisdictions with strong employee monitoring protections?
8. Your MCP connector library is a key asset—how are you building and maintaining it, and what is your process for vetting a connector as safe versus flagging it as risky?
9. What does your design partner cohort look like today—how many active deployments, in what verticals, and what feedback is driving your near-term roadmap?
10. If you could only solve one use case in year one—rogue MCP servers, credential exfiltration via chat, or local model data leakage—which one has the most active incident frequency in your customer conversations, and why?
