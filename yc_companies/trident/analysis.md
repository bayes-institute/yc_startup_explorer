# Trident -- VC Investment Memo

**Batch:** S26 | **Stage:** Active | **Team:** 4 | **Location:** San Francisco
**Tagline:** Agents that find real exploitable vulnerabilities in your company
**Website:** https://tridentsecurity.io

---

## 1. Industry Reality and Underlying Pain

Enterprise security teams face a fundamental asymmetry: attackers chain vulnerabilities together across systems to reach high-value targets, while defenders receive vulnerability reports as disconnected lists ordered by CVSS score rather than by real exploitability. The annual or quarterly penetration test--where a consulting firm spends two weeks probing a system and delivers a PDF report--has remained the industry standard for decades despite being obviously inadequate.

A pentest finding from six months ago is largely useless when the codebase has changed, new cloud resources have been provisioned, and new IAM roles have been added. The security industry has produced abundant detection tooling (CNAPPs like Wiz and Orca; SCA tools; SAST/DAST scanners) but the translation from "this misconfiguration exists" to "an attacker can use this to reach production data" remains a human expert problem. Meanwhile, the attack surface has exploded with multi-cloud architectures: a company running workloads across AWS, Azure, and GCP has IAM trust relationships that span cloud boundaries in ways no single-cloud tool can map.

The financial impact is direct. The average enterprise data breach cost exceeds $4M. Annual pentest fees for a mid-market company range from $15,000 to $100,000+ per engagement, and most companies can only afford one or two per year. The gap between "we know configurations are wrong" and "we know an attacker can actually reach our crown-jewel data through this path" remains a fundamentally human expert problem.

---

## 2. Why This Problem Deserves a Company Now

Agentic AI has crossed a threshold where it can credibly chain multi-step attack sequences--probing a web application, discovering a credential, using that credential to pivot to a cloud resource, enumerating IAM permissions, and identifying a path to a privileged data store. This is qualitatively different from rule-based scanners that check for known CVEs.

Simultaneously, the compliance landscape is creating mandatory buyers: SOC 2 Type II, PCI DSS 4.0, and HIPAA all require evidence of penetration testing, and the SEC cybersecurity disclosure rules are pressuring public companies to demonstrate continuous security monitoring. The proliferation of AI coding agents (Cursor, GitHub Copilot) is accelerating code change rates, making point-in-time pentests even less meaningful and creating demand for continuous testing that keeps pace with development velocity.

Trident's positioning as a callable tool for AI coding agents--where a coding agent can ask Trident to verify that a fix actually closed a vulnerability before merging a PR--is particularly forward-looking given the direction the development workflow is heading.

---

## 3. What Customers Did Before

Companies hired boutique penetration testing firms (Bishop Fox, Cobalt, HackerOne or Synack for managed bug bounty) at $15,000-$100,000+ per engagement, with turnaround times of 2-6 weeks. Most companies could afford this only once or twice a year. Large enterprises maintained internal red teams, but these are expensive (senior security engineers at $200-400K total compensation) and coverage is limited relative to the attack surface.

Automated scanners (Qualys, Tenable, Rapid7) ran continuously but produced noisy, context-free vulnerability lists that overwhelmed security teams without guiding prioritization. Cloud security posture management tools (Wiz, Orca, Lacework) mapped cloud misconfigurations but could not chain them into demonstrated attack paths or test web application vulnerabilities. The gap between detection and demonstrated exploitability remained a human expert problem that was too expensive to solve continuously.

---

## 4. Product Mechanics

Trident operates as a continuous agentic pentester that ingests read-only access to cloud accounts (AWS, Azure, GCP, Kubernetes), identity providers (Okta, Entra ID, AWS IAM), data stores (Snowflake, BigQuery, S3, PostgreSQL), and developer tooling (GitHub, Terraform, Vercel).

It maps the estate into an attack-path graph that correlates assets, identities, secrets, and data stores across cloud boundaries. The AI agent then executes simulated attacks: probing web applications and APIs for auth bypass, IDOR, and access control weaknesses; chaining cloud IAM misconfigurations with application vulnerabilities; and verifying exploitability at each step. Findings are reported as verified attack paths--not CVSS scores--ranked by what crown-jewel data they can reach. Remediation is returned as draft pull requests or Terraform changes. The product also functions as a callable tool for AI coding agents, enabling automated security validation in development workflows.

The integration surface covers AWS, Azure, GCP, Kubernetes for cloud; Okta and Entra ID for identity; Snowflake, BigQuery, S3, PostgreSQL for data; GitHub and Terraform for developer tooling; and Jira, Slack, PagerDuty, Splunk, and Datadog for security operations workflows.

---

## 5. Key Wedge and Differentiation

Three meaningful differentiators distinguish Trident from existing approaches.

Continuous versus point-in-time: real attackers do not wait for the annual pentest window. Converting an annual event into always-on monitoring changes the value proposition from a compliance checkbox to an operational security capability that keeps pace with code and infrastructure changes.

Verified attack paths rather than vulnerability lists: the product proves a finding is exploitable by executing it end-to-end, which dramatically changes how security teams prioritize remediation. A finding that cannot be reproduced is not reported. This eliminates the false positive noise that plagues traditional scanners and consumes security team capacity.

Cross-cloud, cross-boundary graph: most tools are native to one cloud provider. Trident's graph spans AWS, Azure, GCP, Kubernetes, and identity providers simultaneously, mapping trust relationships that cross cloud boundaries--which is precisely where many real attack paths run. The patch-as-PR feature reduces time from finding to fix by integrating remediation directly into developer workflows.

---

## 6. Customer Profile

Three distinct ICPs: startups at the Series B-D stage that need security documentation to close enterprise deals but cannot afford a full-time security team or repeated pentest engagements; mid-market enterprises with 500-5,000 employees, multi-cloud infrastructure, a lean security team of 2-5 people, and compliance obligations (SOC 2, HIPAA, PCI); and MSSPs providing managed security services across multiple client environments who want a platform to run testing at scale.

The startup segment converts fastest given the urgency around enterprise sales cycles--a single failed security review can delay or kill a deal. The enterprise segment provides higher ACV and longer contract terms. The MSSP channel provides efficient distribution to reach hundreds of smaller customers through single relationships.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Likely a subscription model based on cloud asset count, number of applications and APIs under test, or a flat platform fee for the continuous testing capability.

The startup segment may convert on lower-cost annual plans in the range of $10,000-$30,000 per year, while enterprise engagements likely run $50,000-$200,000 per year based on asset scope and multi-cloud coverage requirements. MSSPs likely pay on a per-tenant basis with volume pricing. The remediation-as-PR feature could justify a premium tier. Given the S26 batch status and 4-person team, the company is at a very early commercial stage.

---

## 8. Competitive Landscape

Automated pentesting: Pentera (raised $150M+, focused on on-premise and internal network pentesting), Horizon3.ai (NodeZero, cloud pentesting), Chariot by Praetorian. Cloud attack paths: Wiz (CNAPP, not an active pentester), Orca Security, Lacework. Continuous pen testing platforms: Cobalt (managed marketplace), Synack. AI-native: Hadrian, Intruder.

The most dangerous competitor is Wiz--already deployed in many enterprises for cloud security posture management, it has the cloud graph and could add active testing capabilities. Trident's differentiation needs to be the agentic exploitation capability and the cross-cloud, cross-boundary attack path intelligence.

Horizon3.ai NodeZero is the most direct architectural competitor--it also performs automated attack chaining--but focuses more on on-premise environments and internal network pivoting. The web application and API testing capability combined with the multi-cloud graph is where Trident can potentially differentiate in the cloud-native customer segment.

---

## 9. Expansion Path

Near-term expansion: adding more cloud providers (Oracle Cloud, IBM Cloud), more application testing capabilities (mobile apps, GraphQL APIs, gRPC), and more compliance frameworks (ISO 27001, FedRAMP, DORA).

Medium-term: red team simulation capabilities for more sophisticated attack scenarios including supply chain attack paths (compromised dependencies reaching production systems) and lateral movement simulation within cloud environments.

Long-term: a continuous threat intelligence layer that correlates emerging CVEs with the specific attack paths in each customer environment, automatically reprioritizing the fix queue when a new exploit is published. The AI coding agent integration (Trident as a callable tool in coding workflows) is a unique positioning bet: if AI agents become the primary way developers write and review code, Trident embedded in those workflows could become a default security check in the software development lifecycle.

---

## 10. What Is Missing from Public Data

The team is only 4 people in S26, meaning this is an extremely early company with almost no public information about actual customers, revenue, or product maturity. The founders have limited public background information--"agentic security" as a complete bio description provides minimal signal about actual expertise and track record.

The core technical question--how does the agentic pentester actually execute multi-step exploits safely in a production cloud environment without causing damage?--is unanswered in public materials. The distinction between Trident and existing products like NodeZero in terms of actual attack chain depth and accuracy needs validation. The legal and contractual framework for automated exploitation of production systems is not addressed publicly.

---

## 11. Founder Interview Questions

1. Walk me through a specific real attack path that Trident discovered and verified in a customer environment--what was the chain of vulnerabilities, and how did the AI agent execute it safely without causing harm to production systems?

2. How do you execute live exploitation against a customer production cloud environment safely--do you operate in a read-only discovery mode and then simulate exploits, or are you actually probing live systems, and what scope controls prevent out-of-bounds testing?

3. Your two founders have limited public background information--what is each founder specific security expertise, and have either of you done professional penetration testing or red team work prior to founding Trident?

4. Horizon3.ai NodeZero and Pentera are well-funded incumbents in automated pentesting--why would a customer choose Trident over them, and can you point to a competitive displacement you have already achieved?

5. What is the false positive rate on your verified findings, and what is the typical time from initial connection to a customer environment to first meaningful finding delivered?

6. How do you handle the legal and contractual complexity of automated exploitation--what authorization frameworks and scope controls exist to prevent the product from accidentally testing assets outside the agreed scope?

7. What is your current customer count and ARR at S26 stage, and what does the pipeline look like for the next 6 months?

8. The patch-as-PR feature is compelling--how are engineers actually responding to automated security patches in their codebase, and what is the merge rate on Trident-generated PRs versus human-written security fixes?

9. MSSPs are listed as a target segment--have you signed any MSSP partnerships yet, and what would an MSSP agreement look like in terms of revenue share or per-tenant pricing?

10. How do you stay technically ahead as large incumbents like Wiz and Microsoft Defender add more active testing capabilities to their existing cloud security platforms that already have deep customer relationships and cloud integrations?
