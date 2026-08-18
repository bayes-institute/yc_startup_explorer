# Tolmo â€” VC Investment Memo

**Batch:** P26 (Spring 2026) | **Stage:** Early | **Sector:** DevSecOps / Cloud Security / AI
**Location:** San Francisco, CA | **Team Size:** 12 | **Website:** https://www.tolmo.com
**Founders:** Pierre Betouin (Co-founder & CEO, ex-Datadog/Sqreen/Apple Security), Vladimir de Turckheim (Founder, ex-Datadog, Node.js core contributor)

---

## 1. Industry Reality and Underlying Pain

Enterprise security has historically lagged software development by design. That model breaks completely in the agentic AI era. When Claude Code, Copilot, Cursor, and similar tools produce thousands of lines of production-ready code per engineer per day, the volume of new surface area introduced into cloud environments outstrips any human review team. Codebase growth that once took months now happens in hours.

The result is a structural gap: every cloud organization accumulates security debt faster than it can process alerts. CSPM and SAST tools generate enormous volumes of findings, but triaging them â€” determining real blast radius, deduplicating, understanding cross-service attack chains, and actually remediating â€” requires human security engineers who are expensive, scarce, and overloaded. A typical mid-size engineering organization running cloud-native infrastructure will have hundreds to thousands of open security findings at any point, most of which are never resolved because the effort to verify and prioritize them exceeds available headcount.

Modern cloud stacks span containers, serverless functions, third-party APIs, SaaS connectors, CI/CD pipelines, databases, and observability layers. No human can maintain a live mental model of how a vulnerability in one layer propagates through the rest. The knowledge graph of relationships between assets must be constructed computationally, and remediation must be context-aware â€” knowing whether a high-severity finding in a test environment is actually lower priority than a medium-severity finding directly upstream of customer PII.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged simultaneously. First, AI coding tools have fundamentally changed the throughput of code written without human security oversight. A single engineer with Claude Code or Copilot produces code 5-10x faster than before â€” but security review capacity has not scaled commensurately. This creates an expanding attack surface with no proportional increase in defenders.

Second, AI agent infrastructure has matured enough to build autonomous verification and remediation workflows. Two years ago, running an agent that could read a cloud configuration, trace an attack path through a knowledge graph, verify exploitability with real tool calls, and open a PR with a fix was not practically achievable. It now is.

Third, the regulatory environment is hardening. PCI DSS 4.0, SOC 2 Type II, and emerging AI security standards are increasing the formal requirement for demonstrable, auditable security processes â€” putting pressure on organizations that previously tolerated informal, backlog-driven approaches. Tolmo sits at the intersection of all three: specifically designed to close the gap that AI coding tools have opened, using AI agents as the remediation layer.


---

## 3. What Customers Did Before

Prior to Tolmo, security teams operated across disconnected tools and manual processes. CSPM tools (Wiz, Orca, Prisma Cloud) generate findings but require human triage â€” alerts pile up in queues that are never fully cleared. SAST/DAST scanners run in CI but produce noisy output with high false-positive rates; engineers treat them as friction, not signal. Manual security reviews occur on a schedule disconnected from the actual rate of code change. Security engineers spend the majority of their time triaging rather than remediating â€” many organizations have ratios of 50:1 or worse, meaning 50 alerts per remediated issue. Outsourced pen testing and red teams provide point-in-time snapshots outdated before the report is finalized. Escalation chains are slow: an alert goes from scanner to security team to engineering team to review to a PR to merge â€” often weeks or months, if ever. The status quo is fundamentally reactive and manual-labor-intensive with no closed-loop, autonomous system.

---

## 4. Product Mechanics

Tolmo deploys fleets of AI security agents anchored to a live production knowledge graph. The knowledge graph continuously ingests data from cloud provider APIs (AWS, GCP, Azure), container registries and orchestration layers (Kubernetes, ECS), databases, CI/CD pipelines, and third-party integrations covering observability, SIEM, and existing security tooling.

The graph maintains real-time relationships between all assets â€” which code deploys to which container, which container has access to which database, which IAM role can access which S3 bucket, which API endpoint is exposed to the internet. This is the context layer that human security engineers previously reconstructed manually every time they triaged an alert.

AI agents operate on top of this graph to perform three functions: (1) Triage and impact verification â€” when a finding surfaces from any source, an agent traces the actual attack path through the knowledge graph to determine real exploitability and blast radius; a critical CVE in a library used only in an internal build tool gets deprioritized, while the same CVE in a library used by a publicly-facing API gets escalated. (2) Autonomous remediation â€” for findings within defined confidence thresholds, agents generate and apply fixes: opening PRs, modifying IaC, rotating credentials, or adjusting IAM policies. (3) Escalation to humans â€” issues exceeding confidence thresholds are escalated with full context: the attack path, affected assets, proposed remediation, and reason for escalation.

---

## 5. Key Wedge and Differentiation

The core technical wedge is the live production knowledge graph. Most security tools operate on static snapshots or disconnected data sources. The graph enables accurate blast radius calculation â€” without it, every finding looks equally urgent, which is why triage is so expensive today.

The second differentiator is agent-driven, closed-loop remediation. Existing CSPM tools like Wiz are excellent at finding and displaying problems; they are not built to fix them. Tolmo's value proposition is not "see your risks" but "have your risks resolved" â€” a fundamentally different product category even where the underlying data overlaps.

The third differentiator is timing â€” Tolmo frames itself explicitly around the AI coding era ("secure your software shipped at Claude Code pace"), giving them a clear narrative that legacy security vendors cannot claim. The founding team's background at Datadog post-Sqreen-acquisition gives credibility with both cloud infrastructure teams and security engineering leaders.


---

## 6. Customer Profile

Primary buyer: Head of Security (CISO or Director of Security) or VP Engineering at growth-stage to enterprise technology companies running cloud-native infrastructure.

Ideal first customer: Engineering organizations with 50-500 engineers, cloud-native infrastructure, active CI/CD pipelines, and an existing but overwhelmed security function. Companies that have recently adopted AI coding tools and noticed their security backlog growing are particularly warm prospects.

Economic buyer vs. user: The economic buyer is typically the CISO or Head of Security. The daily user is the security engineering team. In many smaller organizations, the Head of Engineering or CTO plays the CISO role. Signals that a prospect is ready: an existing CSPM subscription with a large unresolved finding backlog; recent adoption of AI coding tools; SOC 2 or compliance deadlines creating pressure to close open findings; security headcount not scaled with engineering headcount. Industries with early pull: fintech, health tech, SaaS platforms, and any company handling regulated data where the cost of a breach or compliance failure is severe.

---

## 7. Business Model and Pricing

Specific pricing was not publicly available from crawled data. Based on the product category and comparable vendors, Tolmo likely operates on a SaaS subscription model with pricing based on some combination of: (a) number of cloud assets or resources monitored, (b) number of remediation actions executed per month, or (c) number of engineering seats with access to the platform. Enterprise security tooling in this space typically commands $50,000 to $500,000+ ACV depending on organization size and scope.

The key economic proposition is cost displacement: one Tolmo deployment should replace 1-2 FTE security engineers in triage and remediation work, at a fraction of the cost. At $200K+ fully-loaded cost per security engineer, even a $100K/year contract represents a compelling ROI if it credibly automates the triage-and-remediate loop.

---

## 8. Competitive Landscape

CSPM / Cloud Security Posture: Wiz, Orca Security, Prisma Cloud (Palo Alto Networks) â€” dominant in finding and displaying cloud security risk. Strong moat in data breadth and enterprise relationships. Not built for autonomous remediation; risk is that remediation becomes a new feature rather than a competitive product rebuild.

Application Security: Snyk, Veracode, Checkmarx â€” code-scanning focused. Strong in developer workflows but less focused on the cross-layer, production cloud knowledge graph.

AI Security / Autonomous Remediation: Emerging competitors include ArmorCode, Seemplicity (risk aggregation and remediation orchestration), Socket (supply chain security). None yet have a fully autonomous, agent-driven remediation model at production scale.

Legacy SIEM/SOAR: Splunk, Microsoft Sentinel, Palo Alto XSOAR â€” primarily detection and incident response, not proactive vulnerability remediation in the development/deployment pipeline.

The clearest competitive moat if executed well: the knowledge graph combined with closed-loop autonomous remediation creates a new subcategory. The risk is that Wiz or another well-capitalized CSPM incumbent adds remediation features and forecloses the space before Tolmo can establish enterprise contracts and switching costs.

---

## 9. Expansion Path

Phase 1 (current): Land in security teams at mid-market cloud-native companies; prove autonomous triage-and-remediate metrics; build reference customers. Phase 2: Expand to enterprise accounts with multi-cloud, multi-region complexity â€” where the knowledge graph advantage is largest. Move up-market through CISO-level relationships. Phase 3: Expand the agent surface area beyond security. The knowledge graph of production infrastructure is extremely valuable for cost optimization, compliance auditing, and operational reliability â€” once the graph is established and trusted, adjacent use cases are natural extensions.

Geographic expansion: US first given the density of cloud-native companies and security budgets; European expansion follows, particularly the UK, Germany, and France where GDPR enforcement creates similar demand.

Platform play: Position the knowledge graph as a security data platform that third-party tools can query, enabling a marketplace of security agents built by partners. This mirrors how Datadog's integration ecosystem amplified its moat â€” highly relevant given both founders' Datadog backgrounds.

---

## 10. What Is Missing from Public Data

No published customer names, ARR, or growth metrics â€” typical for a very early-stage P26 company. The company website was inaccessible during crawl, limiting any self-description of current product functionality or proof points. Pricing model is entirely unconfirmed. No information on the knowledge graph data connectors â€” which cloud providers, security tools, and third-party integrations are currently supported and to what depth. No information on the autonomous remediation track record â€” what percentage of issues the agent remediates vs. escalates, and the false-positive rate on autonomous fixes. Unclear how the product handles complex multi-account, multi-cloud enterprise deployments. Team composition beyond founders is unknown.


---

## 11. Founder Interview Questions

1. The Sqreen acquisition by Datadog gave you deep exposure to how a security company integrates into a broader infrastructure platform. What did you learn from that experience about what enterprise security buyers actually buy vs. what they say they buy â€” and how does that inform Tolmo's go-to-market approach?

2. The knowledge graph is central to your differentiation. How are you building and keeping it current in practice â€” specifically, what happens when a customer's infrastructure changes rapidly (new services, new cloud accounts, new third-party integrations) and how do you prevent graph staleness from degrading agent accuracy?

3. Autonomous remediation is a hard sell in enterprise security because organizations are terrified of a security tool making a bad automated change to production. What does your trust-building playbook look like â€” how do you get a CISO comfortable enough to allow autonomous PRs or configuration changes without requiring a human approval on each one?

4. What is the actual remediation rate today â€” what percentage of findings does the agent close autonomously vs. escalate, and what does a false-positive automated remediation look like in practice when it goes wrong?

5. Wiz has enormous market penetration, deep enterprise relationships, and significant R&D resources. They have announced remediation features on their roadmap. How do you win and retain customers in a world where Wiz ships a good-enough remediation product and bundles it into existing contracts?

6. Your launch framing ("secure your software shipped at Claude Code pace") positions you around AI coding tools as the threat vector. But most of your prospective buyers' security backlogs predate AI coding tools. How does that narrative land in early sales conversations â€” are buyers responding to the AI angle, or is it actually a more traditional security posture sell?

7. The production knowledge graph requires broad access to customer infrastructure â€” IAM policies, cloud configs, container registries, database schemas. How do you handle the procurement and security review process that customers run on you before granting that level of access â€” and what is the median time from first conversation to live integration?

8. Your team has a strong security engineering background but the go-to-market for enterprise security typically requires a different skill set â€” enterprise AEs, CISO relationships, channel partnerships. What is your distribution strategy for the first 10 enterprise logos, and who on the team owns that motion?

9. How do you think about the boundary between what Tolmo automates and what it escalates â€” is that policy configurable by the customer, or does Tolmo set a fixed confidence threshold? What happens when a customer wants to auto-remediate something that you would have escalated?

10. What is the most dangerous thing a Tolmo agent could do if it made an incorrect decision, and what technical safeguards exist today to prevent that scenario from occurring?
