# Winfunc â€” VC Investment Memo

**Batch:** S24 | **Stage:** Seed | **Location:** San Francisco, CA | **Team:** 2 | **Sector:** AI Security, AppSec, Developer Tools

---

## 1. Industry Reality and Underlying Pain

Application security is broken in a specific and well-understood way: there are too many alerts, too few qualified security engineers to triage them, and a chronic gap between when vulnerabilities are introduced and when they are discovered and fixed.

Traditional SAST toolsâ€”Checkmarx, Veracode, Semgrep, Snyk Codeâ€”generate enormous volumes of findings, the majority of which are false positives. Industry estimates put false positive rates for traditional SAST tools between 30% and 70%. Security teams, already understaffed relative to the volume of code they need to protect, spend more time triaging and dismissing false alerts than remediating real vulnerabilities. The signal-to-noise ratio is poor enough that many engineering teams effectively ignore their SAST output or run scans infrequently.

The consequences are severe and measurable. The average cost of a data breach reached $4.88M in 2024 (IBM Cost of a Data Breach Report). The average time to identify a breach was 194 days. The vulnerability discovery-to-exploit timeline has compressed dramatically as AI-powered offensive tools enter the hands of attackers.

The underlying structural problem is that code is growing faster than security teams can audit it. In a world where AI coding assistants (Cursor, GitHub Copilot, Windsurf) are dramatically accelerating code production, the security review surface area grows without a proportional increase in security headcount.

---

## 2. Why This Problem Deserves a Company Now

Two forces make 2024-2025 the right window for AI-native security engineering:

First, LLMs can now reason about code semantics at a depth that enables genuine business logic vulnerability detection. Previous AI/ML approaches to SAST could not understand application context, data flow, authorization logic, or API semantics. GPT-4-class models can build a semantic model of an application and identify vulnerabilities that emerge from the interaction of componentsâ€”vulnerabilities that traditional SAST scanners inherently miss because they operate on patterns rather than meaning.

Second, the proof-of-concept generation capability is new. The ability to automatically generate executable exploits for discovered vulnerabilitiesâ€”not just flag a code patternâ€”closes the loop on triage. A PoC transforms a finding from this might be a vulnerability to this is a confirmed, exploitable vulnerability. This eliminates the false positive problem at its root.

The combination of semantic understanding and automated exploit generation creates a fundamentally different category of security tool: one that can be trusted to provide findings that are real, and therefore can be acted on without human triage overhead.

---

## 3. What Customers Did Before

Engineering teams historically addressed application security through:

- **Traditional SAST tools** (Checkmarx, Veracode, Fortify) â€” comprehensive but expensive, high false positive rates, require significant tuning, generate findings without proving exploitability
- **Semgrep / Snyk Code** â€” developer-friendly static analysis, faster and cheaper than enterprise SAST but still pattern-based with significant false positive rates
- **Bug bounty programs** (HackerOne, Bugcrowd) â€” crowdsourced penetration testing that finds real vulnerabilities, but slow, expensive, and provides no continuous coverage
- **Penetration testing firms** â€” expensive ($20K-$150K per engagement), point-in-time, slow turnaround
- **Internal security teams** â€” most companies below $500M revenue lack dedicated application security engineers
- **GitHub Advanced Security / CodeQL** â€” powerful for code pattern analysis but lacks semantic reasoning and PoC generation

The consistent pattern: tools find more vulnerabilities than teams can triage, most findings are false positives, and the engineering team's trust in the security tool erodes over time. Winfunc's zero-false-positive guarantee directly addresses the trust problem that kills security tool adoption.

---

## 4. Product Mechanics

Winfunc operates as an autonomous security engineering platform with several integrated capabilities:

**Vulnerability Detection** â€” multi-phase static analysis with source-to-sink data flow tracking. Goes beyond pattern matching to build a semantic model of the application, enabling detection of business logic errors, authorization bypass, and IDOR vulnerabilities that pattern-based scanners miss.

**Automated Exploit Generation** â€” every finding is accompanied by an executable proof-of-concept: bash scripts, containerized environment setup, and step-by-step reproduction guides. This is the zero-false-positive guaranteeâ€”if Winfunc reports it, it is confirmed exploitable.

**Dependency Scanning (SCA)** â€” continuous software composition analysis across npm, pip, Maven, Go modules, and other ecosystems. CVE and OSV coverage with severity-based prioritization.

**AI-Generated Patches** â€” autonomous patch generation delivered as pull requests. The fix arrives alongside the finding, reducing MTTR from weeks to hours.

**PR Security Scanning** â€” triggered by mention in a PR comment. Incremental diff-based analysis on changed files only, results posted as PR comments, integrated with GitHub's review workflow.

**Winfunc MCP** â€” model context protocol integration with Cursor, Claude Desktop, Windsurf, and Cline. Security scanning embedded directly in the AI-assisted development workflow, without context-switching.

**CI/CD Integration** â€” native integration with GitHub Actions, GitLab CI, Jenkins, and others. Blocking gates, SARIF output, and inline PR comments.

**Additional modules:** Secrets detection, API security (REST, GraphQL, gRPC), IaC scanning (Terraform, CloudFormation, Kubernetes), infrastructure/cloud misconfiguration detection.

---

## 5. Key Wedge and Differentiation

Winfunc's primary wedge is the **zero-false-positive guarantee backed by executable proof-of-concept**. This is a category-defining claim. No traditional SAST tool makes this guarantee because no traditional SAST tool can prove exploitabilityâ€”they can only flag suspicious code patterns.

This single feature changes the economics of security triage: teams can act on every finding without a secondary validation step.

Additional differentiators:

- **Business logic vulnerability detection** â€” traditional SAST operates on syntax and AST patterns. Winfunc claims semantic understanding that can identify authorization bypass, privilege escalation, and financial logic errors that pattern-matching scanners structurally cannot detect.
- **MCP integration** â€” embedding security in the AI coding workflow (Cursor, Windsurf) rather than as a separate tool meets developers where they already are.
- **Track record** â€” publicly documented findings in Google, Supabase, Sentry, Gumroad, Bun, Node.js, React, NGINX, Mattermost, and Anthropic's MCP SDK.
- **Founder as hacker** â€” Mufeed VH is a known open-source security researcher (creator of Devika AI). The founder persona of the hacker who automated themselves is authentic and resonates with security buyers.

---

## 6. Customer Profile

**Primary buyer:** Engineering leadership (CTO, VP Engineering) and security leadership (CISO, VP Security, AppSec lead) at companies that ship code regularly and have compliance or security posture requirements.

**Champion user:** Application security engineers and senior developers who own vulnerability management. Also: developers working in AI-assisted IDEs (Cursor, Windsurf) who want security feedback in their existing workflow via MCP.

**Ideal customer profile:**
- Series B to Series D companies with 20-200 engineers
- Active GitHub/GitLab repositories with regular PR activity
- Either a dedicated security engineer or a CTO who owns security personally
- Technology exposure to security-sensitive domains: fintech, healthcare, developer tools, SaaS platforms

**Enterprise profile:** Companies with compliance mandates (SOC 2, ISO 27001, PCI-DSS) that require periodic security audits. Winfunc replaces or supplements expensive point-in-time penetration tests with continuous automated coverage.

---

## 7. Business Model and Pricing

Winfunc's pricing has four tiers:

- **One-time** â€” single surface-level or deep scan, findings delivered to dashboard. Entry point for companies evaluating the product or conducting periodic audits.
- **Pay-as-you-go (credits)** â€” purchase credits as needed for full workflow access without subscription commitment. Suitable for teams with variable scanning needs.
- **Recurring subscription** â€” monthly or annual credit allowance for teams with continuous scanning requirements. This is the target state for most customers and the highest-retention motion.
- **Enterprise** â€” custom identity, deployment (cloud/on-premise), model-provider selection, policy controls, pricing, and support. Addresses enterprise procurement requirements and data residency concerns.

The credit-based model across tiers aligns cost to usage (scan volume, codebase size), which is the natural value driver. The demo-first sales motion suggests the product requires education before purchaseâ€”standard for enterprise security tooling.

---

## 8. Competitive Landscape

Application security tooling is a large, established market with significant incumbents:

- **Semgrep** â€” developer-friendly SAST with a freemium model and strong open-source community. Direct competitor but pattern-based without PoC generation.
- **Snyk** â€” SCA-first with code analysis and IaC scanning. Well-funded, developer-friendly, widely deployed. Primary competitor in the SCA and SAST integrated space.
- **Checkmarx / Veracode** â€” enterprise SAST incumbents. High false positive rates, slow, expensive, but deeply embedded in enterprise compliance workflows.
- **GitHub Advanced Security / CodeQL** â€” Microsoft-integrated, powerful, and increasingly bundled into GitHub Enterprise.
- **Aikido Security** â€” all-in-one security platform targeting developers, recent well-funded competitor in the SAST/SCA/DAST integrated space.
- **Automated penetration testing vendors** (Pentera, NodeZero, Horizon3) â€” automated pentesting via network/runtime attack simulation, competing for the same budget to replace point-in-time pen tests.

Winfunc's differentiation against all of these is the executable PoC guarantee. No other tool in this list makes that claim at scale for SAST-type code analysis.

---

## 9. Expansion Path

**Near-term:** Deepen enterprise feature set (SSO, custom model routing, on-premise deployment option) to address enterprise procurement requirements. Expand language and framework support.

**Medium-term:** Runtime security and dynamic analysis (DAST) to complement static analysis. The full application security lifecycleâ€”code, CI/CD, staging, productionâ€”is the natural expansion.

**Long-term:** Winfunc as the AI security co-founder for engineering teams. The vision of AI that thinks like a hacker applied not just to code scanning but to architecture review, threat modeling, and security design. Potentially an intelligence layer sitting across all an organization's security data providing coordinated security posture management.

**MCP ecosystem play** â€” as AI-assisted development becomes universal, the MCP integration positions Winfunc as the security layer embedded in every engineer's IDE. This is a distribution channel, not just a feature.

---

## 10. What Is Missing from Public Data

- **Revenue or ARR** â€” no public commercial traction data; team of 2 and zero job postings suggests very early commercial stage
- **False positive rate validation** â€” the zero-false-positive guarantee is the core claim; independent validation or customer testimonials supporting this would dramatically increase credibility
- **Supported language list** â€” universal language support including niche languages is claimed but no specific list is provided
- **On-premise/air-gap capability** â€” enterprises in regulated industries (defense, finance, healthcare) often require air-gap deployment; current capability is unclear
- **Company formerly known as Asterisk** â€” the YC launch was under the name Asterisk: AI-automated Security team before rebranding to Winfunc; understanding what changed would be informative
- **Model provider details** â€” which models are used for which tasks, and how does model choice affect accuracy?
- **Scaling proof** â€” scanning a startup's 10K-line codebase versus an enterprise's 10M-line codebase at production speed is a very different technical challenge

---

## 11. Founder Interview Questions

1. What is your current ARR or MRR, number of paying customers, and average contract value? Are customers primarily paying for one-time scans or recurring subscriptions?

2. The zero-false-positive guarantee is the centerpiece of your differentiation. How is this technically guaranteedâ€”specifically, what happens if an automatically generated PoC fails to execute in the customer's environment? How do you handle edge cases where exploitability depends on specific runtime configurations?

3. You are a team of 2. How do you currently handle the sales, support, and security research workload simultaneously? What does a typical week look like, and what is the single most important hire you need to make?

4. The product was originally launched as Asterisk and rebranded to Winfunc. What drove the rebrand, and what changed about the product positioning or go-to-market between those two names?

5. Business logic vulnerability detection is a strong differentiator claim. Can you walk me through a specific example of a business logic vulnerability that Winfunc found that Semgrep or Snyk would have missed, and explain why the technical architecture enables that detection?

6. Your research blog references finding vulnerabilities in Google, Anthropic's MCP SDK, Node.js, and other high-profile targets. Were these disclosed responsibly, and how have these public findings translated into enterprise sales conversations?

7. Enterprise security deals often require SOC 2 Type II certification, on-premise deployment options, and legal review of data handling agreements. What is your current compliance posture, and how long is your average enterprise sales cycle?

8. The MCP integration (Cursor, Windsurf, Claude Desktop) is a forward-looking bet on AI-assisted development workflows. What percentage of your current users are actively using Winfunc via MCP versus the web dashboard? What does the MCP use case look like in practice for a developer?

9. Snyk and GitHub Advanced Security are effectively free or bundled for many teams already using GitHub Enterprise. How do you overcome the why pay for Winfunc when we already have Snyk/GHAS objection in a sales conversation?

10. If you had an additional $2M today with no restrictions, what would you invest it in firstâ€”deepening the technical capabilities, expanding the language/framework coverage, or accelerating go-to-market?