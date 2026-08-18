# Investment Memo: Gecko Security

**Batch:** F24 | **Stage:** Pre-Seed / Seed | **Location:** London, UK | **Team:** 2

---

## 1. Industry Reality and Underlying Pain

Application security is in structural failure. AI-assisted development tools (GitHub Copilot, Cursor, Claude Code) have dramatically increased code output, but security review has not scaled proportionally. The result is a widening gap between the rate of code production and the rate of security assurance.

Traditional application security tooling operates on static analysis (SAST) and software composition analysis (SCA) principles designed for an earlier era. These tools scan code for known-bad patterns against a ruleset -- SQL injection signatures, hardcoded secrets, dangerous function calls. They produce enormous volumes of findings, the vast majority of which are false positives or low-severity issues that developers learn to ignore. The signal-to-noise ratio is so poor that many engineering teams have effectively disabled their SAST scanner output.

The deeper problem is business logic vulnerabilities: flaws not in the syntax of the code but in the reasoning of the system -- broken access controls, privilege escalation paths, authentication bypass sequences spanning multiple services, and race conditions that only manifest when two components interact in a specific way. These are the vulnerabilities human penetration testers find, because finding them requires understanding what the application is supposed to do and then reasoning about where that logic fails. They are also the vulnerabilities being exploited in production breaches.

Human penetration tests -- the gold standard for business logic vulnerability discovery -- are expensive (0,000 to 50,000+ per engagement), infrequent (typically annual or biannual), and produce a point-in-time snapshot. In a CI/CD environment where code is deployed multiple times daily, an annual pentest is structurally irrelevant.

---

## 2. Why This Problem Deserves a Company Now

Two developments in 2023-2025 create the precise timing for Gecko's approach. First, large language models have become capable of genuine code comprehension -- not pattern matching, but reading code and inferring what it is intended to do, what trust assumptions it makes, and where those assumptions can be violated. This is the capability that separates Gecko from traditional SAST: the AI can reason about business logic because it can model application intent, not just flag syntax patterns.

Second, the threat environment has shifted. Large-scale automated attack campaigns now use AI to identify and exploit vulnerabilities faster than human security teams can patch them. Companies operating on annual pentest cadences are structurally unable to keep pace. The demand for continuous, automated security analysis approximating human-quality reasoning is acute and growing.

---

## 3. What Customers Did Before

Before Gecko: (1) Traditional SAST tools (Semgrep, Checkmarx, Veracode, SonarQube) -- fast and scalable but structurally limited to pattern-matching, high false positive rates, and inability to reason about multi-step business logic flaws. (2) SCA tools (Snyk, Dependabot) -- focused on known vulnerabilities in third-party dependencies; a different problem class. (3) Human penetration testing (Synack Red Team, HackerOne, boutique pentest firms) -- expensive, infrequent, not integrated into the development lifecycle. Findings delivered as PDF reports; remediation depends on developer follow-through without automated verification. (4) Bug bounty programs -- crowd-sourced security research, typically for larger organizations; not continuous, not comprehensive, and creates reputational risk if critical vulnerabilities are disclosed publicly before remediation. (5) Internal AppSec teams -- only accessible to organizations with budget to hire dedicated application security engineers, a scarce and expensive talent pool.

The outcome: most engineering teams feel simultaneously over-tooled (too many SAST alerts) and under-protected (no confidence that critical vulnerabilities have been found).

---

## 4. Product Mechanics

Gecko operates as an AI security engineer embedded in the development workflow. **Codebase Comprehension:** Builds a compiler-accurate graph of the customer's codebase -- not naive text representation but a structured model of components, trust boundaries, data flows, and external integrations. This graph is the foundation for reasoning about vulnerabilities spanning multiple components.

**Threat Modeling at Scale:** Generates threat models for every service and release cycle, automatically identifying what an attacker would target given the architecture. This replaces a process typically performed manually by senior security engineers on an infrequent basis.

**Simulation and Exploitation:** Rather than just flagging potential vulnerabilities, Gecko simulates attacks against vulnerability candidates and attempts to verify exploitability. A "verified exploit" output is not a potential issue -- it is a confirmed vulnerability with a demonstrated attack path. This drives the claimed 8x improvement in true positives and 90% reduction in false positives.

**Automated Remediation:** For confirmed vulnerabilities, Gecko proposes and applies code fixes. The fix goes through review before merge -- the developer reviews rather than writes the security fix. Average time to remediation: 1 hour.

**CI/CD Integration:** Integrates as a PR/MR bot, scanning changes as they are committed and surfacing security findings in the pull request workflow.

**Natural Language Rules:** Security policies expressed in plain language are enforced across the codebase and its dependencies.

**Cross-Repository Scanning:** Performs contextual analysis across multiple repos and microservices -- finding vulnerabilities that only exist at the intersection of two services, which isolated per-repo scanners will always miss.

---

## 5. Key Wedge and Differentiation

The primary differentiation is the verified-exploit model. Traditional security tooling tells you something might be vulnerable. Gecko tells you something is vulnerable because it confirmed the exploit path. This changes triage economics dramatically: a security team receiving 500 SAST findings must manually investigate each one; a team receiving 20 Gecko findings, each with a demonstrated exploit, can prioritize with confidence.

The co-founders bring genuine credentials. Jeevan Jutla (CEO) built automated security tools for UK Intelligence and is ranked in the top 500 globally in competitive hacking. Artemiy Malyshau (CTO) has an MSc from Imperial College London and developed threat intelligence software for Interpol and national governments. This is not a pair of software engineers who read about security -- they are practitioners who have operated at the frontier of offensive security research. Published blog output (30 0-day vulnerabilities discovered, CVEs for n8n, broken access control disclosure in Cal.com) demonstrates active research capability.

---

## 6. Customer Profile

Gecko's target is engineering-led companies that: ship code frequently (CI/CD with daily or multiple-daily deploys); have a security or compliance requirement (SOC 2, ISO 27001, PCI DSS, HIPAA) but lack a dedicated internal AppSec team; and have experienced false-positive fatigue from traditional SAST tools.

Initial sweet spot: Series A to Series C B2B SaaS companies, 20-200 engineers, where the CTO or VP Engineering is the buyer and the primary champion is a senior developer or security engineer. Enterprise buyers (financial services, healthcare, large e-commerce) represent longer sales cycles but significantly higher ACVs.

The Black Hat USA 2026 presence (Booth 5713, a talk by CEO Jeevan Jutla, enterprise networking events) signals deliberate movement upmarket toward enterprise buyers with AppSec budget.

---

## 7. Business Model and Pricing

Freemium SaaS model with three tiers. **Free:** 10 scans total, CI/CD integration with PR/MR bot, AI SAST, one-click autofix, intelligent prioritization. **Pro:** 100 scans per month, team management (up to 5), Gecko APIs, Jira/Linear/Slack integrations, custom rules. **Enterprise:** Unlimited scanning, on-prem/self-hosted/private cloud, SSO/SAML with SCIM, dedicated account management, audit logs, priority support.

The scan-based limitation for lower tiers creates natural upgrade pressure: in a CI/CD environment with frequent deploys, hitting 100 scans per month is trivial for a mid-size team. Enterprise pricing likely includes per-seat or per-repo components. Unit economics should be favorable: no physical hardware, primary input cost is GPU inference, and the value delivered (replacing 0K+ annual pentests, reducing security engineer time, preventing breaches) creates significant willingness to pay at enterprise ACVs.

---

## 8. Competitive Landscape

Semgrep (dominant open-source SAST, fast and extensible, cannot reason about business logic). Snyk (market leader in SCA/dependency scanning, has added some SAST capability but primarily a known-vulnerability surface). Checkmarx, Veracode, Fortify (enterprise SAST platforms with high false positive rates, strong in regulated industries due to certifications). SonarQube (widely deployed code quality and security tool, focused on code hygiene rather than sophisticated vulnerability discovery). GitHub Advanced Security/CodeQL (deeply integrated into GitHub, formidable distribution advantage for GitHub-native customers). CodeAntAI, Bearer, Aikido (emerging AI-assisted SAST tools, earlier-stage competitors).

Gecko's primary competitive advantage is the verified-exploit capability and cross-repository business logic analysis -- two things no SAST tool currently does at production quality. The risk is that well-funded incumbents (GitHub, Snyk, Semgrep) move into this space as foundation model capability improves.

---

## 9. Expansion Path

Near-term expansion vectors: (1) Enterprise upmarket -- the Black Hat 2026 presence signals this. Enterprise buyers (financial services, healthcare tech, e-commerce) have AppSec budget, compliance drivers making AppSec non-discretionary, and complexity that makes Gecko's cross-repo analysis valuable. (2) Government and defense -- both founders have intelligence-community backgrounds. FedRAMP-compliant deployment, on-prem hosting, and cleared personnel could open UK and US government contract opportunities. (3) Vulnerability research as a service -- the 30 0-day discoveries demonstrate Gecko's system can be run proactively against targets. A managed security research service could be a high-margin service layer on top of the product. (4) AI agent security -- as AI coding agents write more software, security review of AI-generated code becomes a distinct and large problem. (5) Integration platform -- if Gecko becomes embedded in GitHub, GitLab, Bitbucket, and major CI/CD platforms as a native integration, distribution becomes the moat.

---

## 10. What Is Missing from Public Data

No public revenue data. Two founders at F24 stage -- likely pre-revenue or very early revenue. GPU inference cost per scan (critical for enterprise unlimited-scan margin analysis) is undisclosed. The 90% false positive reduction claim lacks a stated baseline. The generalizability of business logic detection to arbitrary customer codebases at production scale is not yet publicly demonstrated. Remediation quality and acceptance rate of auto-generated fixes are not disclosed. UK versus US go-to-market structure and any plans to establish a US entity are not clear.

---

## 11. Founder Interview Questions

1. What is the current customer count, ARR, and average contract value -- and what is the revenue split between free, Pro, and Enterprise tiers?

2. The verified-exploit claim is the core differentiator -- what is the precision and recall of your exploit simulation across different vulnerability classes, and how do you measure and report false negatives (critical vulnerabilities that Gecko does not find)?

3. Your blog documents 30 0-day discoveries in open-source projects. When you run Gecko on a new enterprise customer's proprietary codebase, what is the typical number of confirmed exploitable vulnerabilities found in the first scan, and how does that compare to what their existing SAST tooling was reporting?

4. The GPU inference cost per scan is the primary variable cost driver -- what is your current cost per scan at each tier, and what does your gross margin look like at the current usage volume?

5. GitHub Advanced Security and Snyk both have significant distribution advantages through existing developer workflow integrations -- what is your specific plan for achieving distribution, and what would a partnership with GitHub, GitLab, or a cloud provider look like for Gecko?

6. Both founders have intelligence and government security backgrounds -- is there a plan to pursue government contracting (NCSC, GCHQ in the UK; CISA, DoD in the US), and if so, what certifications and operational security requirements does that require?

7. The business logic vulnerability discovery capability requires the AI to understand application intent -- how does Gecko's system develop that understanding for a new customer's bespoke application, and what is the onboarding time before the first high-confidence scan?

8. AI-generated code is growing as a fraction of all code being written -- does code written by AI coding agents have different security characteristics than human-written code, and is that a distinct product opportunity Gecko is pursuing?

9. You are a two-person team attending Black Hat 2026 to sell to enterprise buyers -- what is your hiring plan for the next 12 months, specifically for sales, customer success, and security research?

10. What is the moat scenario in which Gecko has a defensible market position in three years -- specifically, if Semgrep, Snyk, or GitHub Advanced Security acquires or builds a verified-exploit capability, what is the sustainable differentiation that keeps Gecko competitive?
