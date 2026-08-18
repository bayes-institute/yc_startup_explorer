# Investment Memo: ZeroPath

**Batch:** S24 | **Stage:** Early | **Sector:** Application Security / AI Developer Tools
**HQ:** San Francisco, CA | **Team Size:** 4 | **Founded:** 2024

---

## 1. Industry Reality and Underlying Pain

Application security is broken at the tooling level. Traditional Static Application Security Testing (SAST) tools -- Veracode, Checkmarx, Semgrep, SonarQube -- generate enormous volumes of findings that overwhelm engineering teams. Organizations report spending 40-60% of security team time triaging false positives rather than remediating real vulnerabilities. Developers experience SAST as noise: another CI gate that fires hundreds of warnings per PR, most of which are either low-severity, non-exploitable, or already known. The result is alert fatigue that causes real vulnerabilities to be dismissed alongside the false ones.

The more consequential problem is the class of vulnerabilities traditional SAST cannot find at all. Business logic flaws, authentication bypasses, and complex authorization failures require understanding how the application is supposed to behave -- not just pattern-matching against known vulnerability signatures. These high-value vulnerabilities are typically caught only by skilled human penetration testers or bug bounty researchers, at a cost of $50,000 to $500,000 per engagement, performed quarterly at best. The attack surface is continuously changing; the assessment cadence is not.

Meanwhile, developer velocity is increasing. Modern DevOps teams ship multiple times per day. Security cannot scale linearly with development throughput using human-centric review processes, and the tooling gap between what automated scanners find and what manual review finds has become commercially untenable for companies that care about security outcomes rather than compliance checkboxes.

## 2. Why This Problem Deserves a Company Now

The enabling technology shift is the arrival of frontier LLMs with code comprehension capabilities sufficient to reason about multi-file application logic -- not just pattern-match within a single function. Prior AI-assisted security tools applied ML to SAST in ways that modestly improved recall but did not change the fundamental false positive problem. Models capable of following an authentication flow across 10 files, understanding the intended security model, and identifying where implementation deviates from intent represent a qualitative step change.

The market timing is also favorable: the cybersecurity labor market is severely constrained, with hundreds of thousands of unfilled security positions globally. Companies that previously relied on building internal security teams are increasingly unable to staff them, making automated solutions more attractive even at higher price points. The compliance and regulatory environment (SOC 2, ISO 27001, PCI DSS, DORA in Europe) is also tightening, creating mandated demand for continuous security testing that quarterly pentests cannot satisfy.

## 3. What Customers Did Before

Before ZeroPath, security-conscious engineering teams had several inadequate options. Traditional SAST tools were deployed in CI/CD pipelines but produced enough noise that developers learned to ignore them, or built elaborate suppression lists that became maintenance burdens. Some teams hired dedicated application security engineers (AppSec) to triage SAST output and conduct manual code review -- expensive, not scalable, and constrained by the AppSec engineer's availability relative to the speed of the development organization.

For higher-confidence vulnerability assessment, teams retained penetration testing firms (Bishop Fox, NCC Group, PortSwigger consultancy, etc.) for periodic engagements -- episodic, expensive, and producing a snapshot of security posture at a single point in time. Bug bounty programs (HackerOne, Bugcrowd) provided continuous external testing but were unpredictable in timing and coverage, and disclosed vulnerabilities publicly if not remediated quickly enough.

The gap: no continuous, affordable mechanism existed to find business logic flaws and high-severity vulnerabilities before they reached production or were found by external parties.

## 4. Product Mechanics

ZeroPath operates as an agentic AppSec platform that continuously scans repositories from the top down. It ingests the full codebase, builds a semantic model of the application's security architecture -- authentication flows, authorization models, data handling patterns -- without requiring developers to write configuration or rules. The system then autonomously identifies vulnerabilities, with particular emphasis on the classes traditional SAST misses: business logic flaws, auth bypasses, and vulnerable dependencies in context.

Critically, ZeroPath verifies exploitability before surfacing findings. This is the mechanism by which it reduces false positives by 75% (per their claimed metric) -- a finding is not reported unless the system can demonstrate that it is actually reachable and exploitable in the application's actual execution context. When a verified vulnerability is confirmed, ZeroPath generates a working patch and submits it as a PR -- closing the loop from detection to remediation without requiring a human to understand the vulnerability in depth.

The platform integrates with cloud, hybrid, and on-premises deployments and monitors code changes continuously, not just on a scheduled cadence. This means every commit is analyzed and every new vulnerability introduced is flagged, not just vulnerabilities present at the time of the last scan.

## 5. Key Wedge and Differentiation

The technical wedge is agentic reasoning over the full application semantic model. Traditional SAST operates file-by-file or function-by-function with pattern signatures. ZeroPath scans from the top down, understanding security models and filtering/auth without instruction -- implying a graph-based understanding of the application that enables multi-hop reasoning: tracing user input from entry point through business logic to database query, identifying where sanitization is missing or authorization is bypassed along the way.

The exploitability verification step is the commercial wedge. Customers at ZeroPath's target (teams that cannot afford to be wrong) care deeply about signal-to-noise. A tool that sends 100 alerts of which 75 are real is more useful than a tool that sends 1,000 alerts of which 750 are real, even though the recall numbers are identical -- because the first tool is actually used. Customer testimonials ("I was amazed by the quality and insight," "It looked like something a person spent real time discovering") suggest ZeroPath has cracked the quality bar at which developers trust automated findings enough to act on them.

The automated fix generation closes the value loop in a way no traditional SAST tool does, compressing the time-to-remediation from weeks (write ticket, queue for developer, developer context-switches, developer fixes) to hours.

## 6. Customer Profile

**Primary buyer:** Security-conscious engineering leaders -- VP Engineering, Head of Platform, CISO -- at B2B SaaS companies, fintech firms, healthcare technology companies, and enterprise software vendors. These are organizations where a security breach would be materially damaging (customer data, regulatory exposure, reputation), but that cannot justify hiring a dedicated AppSec team for every product group.

**Decision characteristics:** Buyers have typically experienced one of three triggers -- a bug bounty finding that revealed a critical vulnerability, a pentest that returned embarrassing results, or a compliance audit requiring evidence of continuous application security testing. They are sensitive to false positive rates because prior SAST deployments failed due to developer adoption failure, not capability failure.

**Community dimension:** Several named customers in public testimonials appear to be open-source project maintainers, including a reference to Daniel Stenberg (creator of curl), suggesting ZeroPath has penetrated the security-aware developer community -- a strong signal for bottom-up enterprise sales.

## 7. Business Model and Pricing

ZeroPath most likely prices on a SaaS subscription basis, likely indexed to number of repositories, lines of code scanned, or developer seats -- consistent with how competing tools like Snyk, Veracode, and Semgrep price. Given the emphasis on enterprise capabilities, there is likely a tiered model with a self-serve or small-team entry point and enterprise contracts that include SLA, dedicated support, and on-premises deployment options.

The automated patch generation feature could be a premium-tier differentiator, as it directly reduces engineering time and creates quantifiable ROI that justifies higher contract values. Unlike pure scanning products, ZeroPath can quantify time-to-remediation improvement, which shifts the conversation from security cost center to engineering productivity investment.

## 8. Competitive Landscape

**Traditional SAST:** Veracode, Checkmarx, Fortify (OpenText), and SonarQube hold the majority of enterprise AppSec budgets. They are well-entrenched but widely disliked for false positive rates and developer-unfriendly workflows. They are vulnerable to displacement by more accurate tools, particularly in organizations without years of suppression list investment.

**Next-gen SAST / AI-assisted:** Semgrep has strong developer mindshare and an open-source community. GitHub Advanced Security (CodeQL) is bundled free for public repos and included in GitHub Enterprise. Snyk focuses heavily on dependencies and IaC. None have demonstrated business-logic vulnerability detection at ZeroPath's claimed accuracy level.

**Pentest automation:** Astra Security, Synack, and Cobalt operate in the adjacent managed pentest and PTaaS space. They are human-augmented, not automated, which makes them slower and more expensive but potentially more trusted for compliance purposes.

**Moat:** The agentic, top-down application understanding is qualitatively different from signature-based SAST. The fix generation capability and customer testimonials around finding quality create a compounding proof-point advantage that is hard to replicate without equivalent model quality.

## 9. Expansion Path

**Near-term:** Expand repository integrations (GitHub, GitLab, Bitbucket, Azure DevOps), deepen language coverage (Python, JavaScript/TypeScript, Go, Java, Ruby, PHP), and build the case study library needed to sell into enterprise procurement processes.

**Medium-term:** The natural expansion is from static analysis to runtime security correlation -- taking runtime signals (API logs, WAF alerts, anomaly detection) and correlating them with the codebase knowledge to prioritize which static findings are being actively probed or exploited. This creates a unified AppSec platform that competes at the CNAPP layer where Wiz, Orca, and Palo Alto Prisma Cloud compete.

**Longer-term:** If ZeroPath's automated fix generation matures to production quality, it becomes the first fully autonomous AppSec operation -- detect, verify, fix, deploy -- which repositions the product from security tooling to automated security engineering. This has significantly larger TAM implications.

**Compliance angle:** SOC 2, PCI DSS, and emerging AI security regulations create mandatory demand that can be packaged as compliance evidence reports, adding a second revenue line alongside the core scanning product.

## 10. What Is Missing from Public Data

- Specific language coverage and whether the agentic analysis works equally well across all languages or has performance gaps in less-represented training languages.
- False positive and false negative rates validated by third-party benchmarks rather than self-reported customer testimonials.
- Revenue, customer count, and ARR are not disclosed. Given S24 vintage and team of 4, the company is likely at early revenue stage.
- The mechanism of automated patch generation is not detailed -- whether patches are human-reviewed before submission or fully autonomous matters significantly for enterprise adoption.
- Whether the product requires a GitHub App installation, CI/CD integration, or agent-based deployment affects friction in enterprise sales cycles.
- Competitive win rates against Semgrep, GitHub Advanced Security, and Snyk are not publicly available.

## 11. Founder Interview Questions

1. You claim 2x more vulnerabilities and 75% fewer false positives compared to traditional SAST -- what is the benchmark methodology, and have any independent security researchers or evaluation bodies validated these numbers against a common dataset like NIST SARD or Juliet Test Suite?

2. Business logic vulnerabilities are the crown jewel of your positioning -- can you walk me through a specific example of a business logic flaw ZeroPath found that a traditional SAST tool would have missed, including how the agentic reasoning traversed the codebase to find it?

3. Raphael Karger comes from Google Security and BishopFox -- how much of the core detection methodology comes from translating manual security research tradecraft into automated agents, and how defensible is that methodology as open-source models become more capable at code reasoning?

4. Automated patch generation is a bold claim -- what is the rate at which generated patches (a) compile, (b) pass existing tests, and (c) are actually merged by developers without modification, and how does this vary by vulnerability class?

5. The testimonials include what appears to be Daniel Stenberg (creator of curl) -- how did you penetrate the open-source security community, and is this a commercial channel or primarily a credibility-building exercise?

6. Snyk and GitHub Advanced Security (CodeQL) are bundled into existing developer workflows with strong switching costs -- in a competitive evaluation against these products, what is the typical evaluation criterion that most reliably predicts a win for ZeroPath?

7. With a team of 4 founders, what is the current division of responsibilities between security research, product engineering, and go-to-market, and where are you most resource-constrained?

8. Enterprise AppSec buyers often require SOC 2 Type II compliance, on-premises deployment options, and integration with existing ticketing systems (Jira, ServiceNow) -- which of these have you built, and what is on the roadmap for the next 12 months?

9. The cybersecurity market has a long history of point solutions being acquired into platform plays -- is your strategy to build toward an acquisition by an incumbent, or to become a standalone platform, and how does that shape your roadmap?

10. What is the single most common reason a prospect does not convert after a technical evaluation -- is it price, integration friction, concern about patch quality, or something else -- and what are you doing to address it?
