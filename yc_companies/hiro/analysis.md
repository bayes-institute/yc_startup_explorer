# Hiro — VC Investment Memo

**Batch:** S23 | **Stage:** Early | **Location:** New York City, NY | **Team:** 2 founders | **Website:** hirosecure.com

---

## 1. Industry Reality and Underlying Pain

The enterprise software security stack has fragmented into a paradox: more tools, more alerts, more dashboards — and less actual remediation. The compliance-tool ecosystem (Vanta, Drata, Lacework, Wiz, Snyk, and dozens of CSPM and SAST vendors) was built to surface risk, not eliminate it. Every scanner produces a queue. Every audit produces a checklist. Every compliance platform produces a red monitor. What none of them do is close the ticket.

For early- and growth-stage startups, this creates a particularly acute problem. Engineering teams are small, security is not a core competency, yet enterprise buyers — the logos that drive ACV — are increasingly deploying sophisticated vendor security review processes. A SOC 2 report used to be the entry ticket; now buyers want continuous scanning evidence, per-diff code review logs, SLA-based vulnerability remediation, and quarterly access review packets. The gap between having a SOC 2 and running the program that justifies a SOC 2 requires work that either does not get done (creating real risk and lost deals) or requires a dedicated security hire at $200K+ loaded cost that most Series A–B companies cannot justify.

The pain compounds with the rise of agentic development. As Claude Code, Cursor, and Copilot write more code, the attack surface grows faster and the human review layer shrinks. Security posture can deteriorate in real time, invisibly, even as the engineering team ships at high velocity.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this moment the right one.

**AI agent maturity.** Large language models can now read infrastructure configs, write Terraform diffs, author GitHub PRs, and reason about the security implications of code changes at a quality level that enables real autonomous remediation — not just summarization or triage. The gap between an AI that tells you about a problem and an AI that fixes the problem has closed enough to build a product on.

**Agentic development as an attack surface multiplier.** The same AI coding tools that accelerate engineering output also accelerate the introduction of misconfigurations, insecure defaults, and credential exposure. Security must match the pace of development, which means it must also be automated. Hiro positions itself as the security layer built for the Claude Code stack, directly addressing this new risk vector.

**Enterprise procurement maturity.** The buyer-side security review process has tightened considerably since 2021. Procurement teams now ask for vendor security packets with live posture evidence, not static PDFs. This creates an acute unlock event — a large customer deal — that drives urgency and willingness to pay, ideal conditions for a product-led sales motion.

The category Hiro is creating, autonomous security remediation, did not exist in meaningful form two years ago. The timing reflects a genuine technology discontinuity, not incremental product improvement.

---

## 3. What Customers Did Before

Before Hiro, the typical startup security workflow looked like this.

**Ignore until forced.** Security work depended on an upcoming audit, a prospect's security questionnaire, or a breach. Nothing got done proactively.

**Hire a fractional CISO or consultant.** Expensive at $15–30K per month, slow, and typically advisory rather than hands-on. The consultant would produce a list of issues; the engineering team would be expected to fix them.

**Assign it to an engineer.** One engineer would own security alongside normal sprint work, slowly draining the alert queue when time allowed. Alert backlogs of hundreds of items were common.

**Use compliance platforms.** Vanta and Drata automate evidence collection and produce dashboards but explicitly do not fix anything. They turn compliance into a self-serve workflow while leaving remediation entirely to the customer.

**Copy-paste questionnaire answers.** Many startups would copy answers from a wiki or template, hoping buyers would not dig deeper into posture evidence.

None of these approaches scaled. The compliance-platform approach still required a human to act on every finding. The fractional CISO approach was too expensive for consistent engagement. The assign-to-an-engineer approach competed directly with product work and almost always lost.

---

## 4. Product Mechanics

Hiro is an orchestration layer that runs on top of existing security and compliance tooling. The workflow has five stages.

**Ingest.** Hiro connects to the customer's existing stack — compliance platforms (Vanta, Drata), cloud infrastructure (AWS, Vercel), identity and HRIS systems (Okta), developer tools (GitHub), security scanners (EDR, CSPM), and observability tooling. All findings land in a unified queue.

**Triage and plan.** Each finding is analyzed. A fix is proposed along with a rollout plan. The finding is risk-graded by a risk engine that determines whether the fix is auto-applied, drafted for human review, or escalated for explicit approval. Higher-risk changes require more human involvement; low-risk hardening changes can ship autonomously.

**Sandbox testing.** Before any change touches production, it is tested in a sandbox. Changes that fail tests do not proceed.

**Deploy and monitor.** Fixes are shipped alongside the metrics that would regress if the change broke something. Hiro monitors those signals post-deploy and executes automatic rollback if regression is detected.

**Prove.** The fix itself — the PR, the diff, the timestamp, the test results — becomes the audit evidence. Instead of separately collecting screenshots and writing policy documents, Hiro makes the work itself the evidence.

Beyond one-time remediation, Hiro runs ongoing programs: continuous infrastructure scanning and hardening, per-diff code review integrated into Claude Code and Cursor and Copilot, quarterly access reviews producing signed exportable packets, and SOC 2 control maintenance. The enterprise tier adds bespoke framework support, data residency, and procurement paperwork including MSA and DPA.

---

## 5. Key Wedge and Differentiation

The wedge is SOC 2 remediation — a concrete, time-bounded, high-urgency deliverable. Every growth-stage startup pursuing enterprise revenue eventually needs it; most find the process painful. Hiro can reduce a multi-month effort to a days-long sprint, creating a clear, low-friction entry point.

Once in, Hiro expands to the ongoing security program: continuous hardening, code review, access governance, and enterprise readiness. The product becomes the security team itself, not a tool that supplements one.

**Execution, not alerting.** Every other tool in the category generates work. Hiro closes work. This is a genuinely different design philosophy with measurable output: PRs merged, monitors green, findings closed.

**Evidence-as-artifact.** The audit trail is the code itself — commits, diffs, deploy logs — rather than separately collected screenshots. This survives scrutiny in a way that traditional evidence collection does not.

**AI IDE integration.** Code review running directly inside Claude Code, Cursor, and Copilot allows Hiro to catch security issues at creation time, not after a scanner finds them in production.

**Risk-tiered autonomy.** The graduated approval model from auto-apply to draft to escalate is critical for enterprise trust. Full autonomy is unacceptable to most security teams; full manual review defeats the purpose. The tiered model balances both.

---

## 6. Customer Profile

**Primary buyer:** Engineering leaders (VP Engineering, CTO) and founders at Series A–C startups with 20–300 employees pursuing enterprise contracts. These companies have small or zero dedicated security staff, real enterprise buyer pressure, and engineering teams that cannot afford to divert cycles to security work.

**Secondary buyer:** Startups in regulated industries including fintech, healthtech, and edtech where compliance requirements are mandatory and ongoing rather than deal-specific.

**Ideal customer characteristics:** One or more enterprise prospects actively requesting security evidence; already using Vanta or Drata; cloud-native stack on AWS, GitHub, Okta, and Vercel matching Hiro's integration coverage; no dedicated security hire or fractional CISO.

**Who does not fit:** Companies with in-house security teams who would perceive Hiro as competing with headcount; heavily regulated enterprises with rigid change control processes; companies not yet in enterprise sales motion.

---

## 7. Business Model and Pricing

Hiro operates a SaaS model with a 14-day free trial and at least two tiers (a startup tier and an Enterprise plan). Specific pricing is not publicly disclosed.

**Inferred pricing structure.** A growth or startup tier covering SOC 2 automation, continuous scanning, and vulnerability remediation for a single environment as a monthly or annual subscription. An enterprise tier covering bespoke compliance frameworks such as ISO 27001, HIPAA, and SOC 2 Type II, along with data residency requirements and procurement document support at higher ACV with multi-environment scope.

**Revenue dynamics.** High-urgency purchases driven by deal-gating create immediate ROI justification. High switching cost once integrated with the customer's security stack and audit evidence chain. Expansion through additional frameworks and environments. Possible usage-based component tied to findings remediated or PRs deployed.

The product competes against a $200K+ annual security hire, supporting meaningful pricing power at the growth stage.

---

## 8. Competitive Landscape

Compliance automation platforms (Vanta, Drata, Tugboat Logic) generate evidence queues but do not remediate. CSPM and cloud security tools (Wiz, Lacework, Orca) surface vulnerabilities but leave fixing to the customer. SAST and code security tools (Snyk, Semgrep, GitHub Advanced Security) find code issues but remediation is manual. AI security platforms such as Arnica, Gem Security, and Nudge Security focus on detection and visibility rather than autonomous fixes. Fractional CISO services are human-delivered, expensive, and advisory-only. Enterprise security copilots from Microsoft and Google focus on investigation assistance rather than autonomous remediation at the startup tier.

No direct competitor occupies the autonomous remediation position for startups. The closest analogues are tools that automate narrow PR-level fixes such as Snyk auto-fix and Dependabot, but these address only dependency updates and do not touch infrastructure posture, compliance evidence, or access governance.

The primary competitive risk is that Vanta or Wiz launches a remediation product. Vanta has the customer relationship and integration depth to add this capability. However, compliance platform companies have historically been reluctant to take on execution risk given the increased liability exposure of autonomous infrastructure changes.

---

## 9. Expansion Path

**Near-term (0–18 months).** Deepen the SOC 2 and enterprise-readiness wedge. Add compliance frameworks including ISO 27001, HIPAA, and PCI. Expand integration coverage. Build code review into additional AI coding environments.

**Medium-term (18–36 months).** Expand to mid-market companies with emerging compliance requirements. Launch a managed service tier providing human-in-the-loop oversight alongside autonomous execution, capturing the fractional CISO market directly. Add penetration testing orchestration and incident response workflows.

**Long-term.** Become the security operating system for companies building with AI coding tools — the continuous security layer running alongside every agentic development environment. Potential to white-label or OEM into AI IDE platforms. Hiro's core asset is an agent fleet with deep contextual understanding of a customer's security posture, compliance status, and engineering history — a dataset that compounds in value and stickiness over time.

Geographic expansion into Europe (GDPR, NIS2) and financial services (SOX, PCI DSS) represents significant TAM extension.

---

## 10. What Is Missing from Public Data

Customer count and retention are not disclosed. At two founders in S23, traction is likely pre-scale. Remediation accuracy data is absent — the product's core value depends on autonomous fixes being correct and not introducing new issues, but no public evidence exists on false-positive rate or incident history. Pricing is not public; ACV and expansion revenue model are unclear. The deployment model is ambiguous — whether Hiro requires agent installation in customer infrastructure or operates via OAuth and API integrations only is relevant to buyer security concerns. The liability framework for autonomous fix failures is unstated contractually. Hiro's own SOC 2 certification status is not confirmed publicly, and a security vendor without its own audit creates credibility risk with enterprise buyers. Founder security domain expertise is unverified from public profiles. Integration maintenance burden on a two-person team at scale is an open question.

---

## 11. Founder Interview Questions

1. What does the trust ramp look like for a new customer — how long before they move from fully human-approved changes to auto-apply on lower-risk issues, and what percentage of findings eventually run fully autonomously in practice?

2. Have you had any incidents where autonomous remediation introduced a regression or broke a production system? Walk me through what happened, how it was detected, and what changed in the product afterward.

3. Vanta and Drata have existing customer relationships and integration depth to build a remediation layer. How do you think about that competitive threat, and what does your moat look like in 24 months if they ship it?

4. What is your actual cost to deploy an integration with a new scanner or ticketing vendor — time, engineering hours, and ongoing maintenance burden?

5. Enterprise buyers run their own security reviews before onboarding new vendors. How do you handle the objection that a customer cannot give a security tool access to their infrastructure until they have audited the tool itself?

6. Where does your liability end when an automated fix causes an outage or data loss, and what does your contract say about that scenario?

7. What percentage of current customers came through inbound trial sign-ups versus outbound or founder-led sales, and how is that mix evolving?

8. The site describes the product as built for the Claude Code stack. Is that a deliberate go-to-market angle to reach a specific developer audience, or a technical dependency — and what is the plan for companies on different AI coding environments?

9. What is the typical payback period from onboarding to the point where a customer considers the SOC 2 milestone complete, and what keeps them on the platform beyond that point?

10. At two founders, you are deploying changes to production infrastructure autonomously across multiple customers simultaneously. What does your on-call and incident response process look like today, and how does it scale as customer count grows?
