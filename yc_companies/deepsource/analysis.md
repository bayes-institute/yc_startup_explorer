# Investment Memo: DeepSource

**Prepared:** August 2026
**Batch:** YC W20
**Stage:** Growth (Post-Seed, Scaling)
**Location:** San Francisco, CA
**Website:** https://deepsource.com

---

## 1. Executive Summary

DeepSource is a unified DevSecOps platform combining hybrid static analysis (5,000+ deterministic rules) with AI review agents to automate code review, catch security vulnerabilities, and auto-fix issues on every pull request. Founded in 2018, the company entered YC in Winter 2020, raised a $2.6M seed round, and has since grown to serve 7,000+ teams including Fortune 500 companies. The platform covers SAST, SCA, IaC security, code coverage, license compliance, secrets detection, compliance reporting, and MCP server integration, with an Autofix AI feature that generates and applies verified code patches automatically.

DeepSource competes in a contested space against SonarQube, Semgrep, Checkmarx, Veracode, Snyk, Code Climate, and Codacy. Its differentiated claim is the highest F1 score on the OpenSSF CVE Benchmark — a meaningful, objective technical metric. With 6+ years of operation, 7,000+ customers, and an active open-source presence (Globstar), DeepSource is one of the more mature companies in this review cohort.

**Preliminary View:** Moderate Conviction. DeepSource has genuine product differentiation, strong customer count, and a well-positioned open-source flywheel. The competitive landscape is intense, and the 12-person team size after 6 years raises questions about growth trajectory. Deeper diligence on revenue metrics is required before committing.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2018 |
| Batch | YC W20 |
| Team Size | 12 |
| Funding | $2.6M Seed (Jun 2020) + undisclosed follow-on |
| YC Partner | Jared Friedman |
| Customers | 7,000+ teams; Fortune 500 + startups |
| Open Source | Globstar (custom code analysis framework) |

DeepSource was founded in India in 2018 by Sanket Saurav (CEO) and Jai Pradeesh (President), relocated to San Francisco, and entered YC Winter 2020. The open-source Globstar project (released April 2025, timed to Semgrep licensing controversy) is a strategic move to capture developer mindshare and establish DeepSource as a credible open-source-first alternative in static analysis.

---

## 3. Problem and Market Opportunity

**The Problem:** Software development velocity has accelerated dramatically — especially with AI-generated code. More code at higher speed creates compounding security and quality debt. Traditional code review is a bottleneck: manual reviewer time is expensive, inconsistent, and does not scale. Existing automated tools produce too many false positives (developer alert fatigue) or require complex configuration. AI-generated code introduces novel vulnerability patterns that traditional static analysis tools were not trained to catch.

**The Market:**
- Application Security Testing (AST) market: estimated $12-18B globally, growing at 15-18% CAGR
- Static Application Security Testing (SAST) alone: $2-4B
- The shift-left security trend creates greenfield opportunity as security moves earlier in the SDLC
- 7,000+ existing DeepSource customers validates demand at scale

**Why Now:** The AI-generated code wave has reset the code quality market. Every legacy tool was built for human-authored code at human speed. The market is open to AI-native platforms that understand AI-generated patterns, can review at AI speed, and can auto-remediate rather than just flag.

---

## 4. Product and Technology

**Core Analysis Engine:**
- 5,000+ deterministic rules across multiple languages (Python, JavaScript, TypeScript, Go, Java, Ruby, and more)
- AI review agents layered for pattern recognition beyond rule-based detection
- Hybrid approach: deterministic rules for precision, AI for recall on novel vulnerability patterns
- Highest F1 score on OpenSSF CVE Benchmark — the most credible independent measurement of code security review quality in the market

**Key Product Capabilities:** SAST, SCA (open-source dependency scanning), IaC Security (Terraform, Kubernetes), Code Coverage, Autofix AI (verified pre-generated patches), Secrets Detection, License Compliance, Compliance Reporting (OWASP, CWE, SOC 2), MCP Server integration, PR Report Card (structured AI agent feedback), and Pull Request Gates (configurable merge blocking criteria).

**Globstar (Open Source):** A custom code analysis framework released in April 2025 as a direct open-source alternative to Semgrep following Semgrep's licensing change. Strategically important: builds developer community, generates inbound enterprise leads, and establishes technical credibility.

---

## 5. Business Model and Monetization

DeepSource operates a freemium/tiered SaaS model:
- **Open Source:** Free for public repositories (community building, brand awareness)
- **Team:** Paid tier with 14-day free trial, unlimited pull requests included
- **Enterprise:** Custom pricing for large organizations with Fortune 500 compliance features

Additional revenue component:
- **AI Review Credits:** Consumption-based pricing for AI review features ($50 in bundled credits on trial), suggesting a usage-based overlay on the base subscription

The comparison positioning against SonarQube, Checkmarx, Veracode, Snyk, Semgrep, Code Climate, and Codacy signals enterprise-readiness and intent to displace established tools in existing procurement budgets.

---

## 6. Traction and Validation

**Green Flags:**
- 7,000+ customer teams ranging from startups to Fortune 500s — genuine scale after 6 years
- Highest F1 score on OpenSSF CVE Benchmark: objective, third-party technical validation
- Fortune India and TechCrunch coverage indicating media legitimacy
- Globstar release timed to Semgrep licensing controversy: excellent strategic opportunism, capturing developers looking for an open alternative at exactly the right moment
- Multiple product surfaces (SAST, SCA, IaC, secrets, coverage, compliance): breadth indicates enterprise readiness
- MCP Server integration: forward-leaning integration with AI agent workflows

**Concerns:**
- Team size (12) after 8 years: a 12-person company serving 7,000+ teams either means extremely capital-efficient SaaS or slower-than-expected growth
- No disclosed ARR or growth rate: the absence of revenue metrics makes conviction difficult
- $2.6M seed announced in 2020 with no disclosed follow-on round is unusual for a company of this age
- Intense competitive pressure from well-capitalized incumbents

---

## 7. Competitive Landscape

| Competitor | Strength | DeepSource Advantage |
|---|---|---|
| SonarQube | Market leader in code quality; large enterprise install base | Lower false positive rate; better AI integration; easier setup |
| Semgrep | Strong developer community; flexible rule engine | Globstar as direct open alternative; DeepSource wins on F1 score |
| Snyk | Dominant in SCA; strong brand | DeepSource combines SAST + SCA + IaC in one platform |
| Checkmarx | Deep enterprise presence; compliance focus | Faster onboarding, better developer UX, lower false positives |
| Veracode | Legacy enterprise; deep compliance history | AI-native, modern developer experience |
| Code Climate | Code quality focus | Broader security coverage plus AI |

**DeepSource Durable Advantage:** The F1 benchmark leadership is the most defensible claim because it is independently verifiable. Developer experience (low false positives, Autofix AI removing fix friction) is increasingly important as AI code volume grows. Globstar creates an open-source community moat.

**Risk:** GitHub Advanced Security and GitLab Security Center are building native code security features that could commoditize point-solution SAST/SCA tools.

---

## 8. Team Assessment

**Sanket Saurav (Co-founder and CEO):** Describes himself as "part designer, part developer" — product intuition alongside engineering depth. 6+ years leading DeepSource through various market conditions. Active on Twitter/X indicates developer community engagement.

**Jai Pradeesh (Co-founder, President):** Takes the President role, suggesting operational and commercial ownership alongside technical contributions.

**Assessment:** The founding duo has demonstrated 8 years of company-building persistence. Building a 7,000-customer SaaS with a reported $2.6M seed is either a story of exceptional capital efficiency or slow growth. The 12-person team size is the key data point requiring explanation — understanding whether this is intentional capital efficiency or constrained growth is critical to assessing the investment opportunity.

---

## 9. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Platform commoditization by GitHub/GitLab native features | High | Deep analysis quality, multi-language breadth, and workflow integrations hard to replicate in a platform |
| Well-capitalized competitors (Snyk, SonarQube) | High | Benchmark performance and lower false positive rate; Globstar community |
| Revenue and growth rate opacity | High | Diligence request for ARR, growth, NRR, and churn data is prerequisite |
| Small team limits enterprise sales motion | Medium | Self-serve model reduces need for large sales team; MCP/API enable ecosystem integrations |
| AI code generation changes vulnerability patterns faster than rules can be updated | Medium | AI review agent layer specifically addresses novel AI-generated code patterns |
| Semgrep-style licensing controversy risk if Globstar becomes critical | Low | Open source by design; community goodwill as strategic asset |

---

## 10. Investment Thesis

**Bull Case:** DeepSource's F1 benchmark leadership and Autofix AI differentiation become the standard as AI-generated code volume drives every engineering organization to need automated review at PR velocity. The Globstar open-source community creates an inbound enterprise pipeline. The platform expands to cover full DevSecOps compliance, making it the compliance backbone for mid-market SaaS companies. Outcome: $150M-$500M acquisition by GitHub (Microsoft), GitLab, Atlassian, or Palo Alto Networks, or standalone growth to $50M+ ARR.

**Bear Case:** GitHub Advanced Security and GitLab Security Center continue improving, commoditizing point-solution SAST/SCA within the platforms developers already use. DeepSource's customer base proves to be primarily small teams at low ASPs, and enterprise conversion is slow. Growth stalls in the $3M-$8M ARR range.

---

## 11. Recommendation

**Rating:** CONDITIONAL INTEREST — Diligence Required on Revenue Metrics

DeepSource has built something real over 8 years: genuine benchmark leadership, 7,000+ customers, a well-architected multi-capability platform, and a strategic open-source move in Globstar. The technical quality is high. The commercial trajectory, however, is opaque — and for a company operating since 2018, the absence of disclosed ARR metrics is a significant data gap.

**Recommended Action:** Request a data room focused on ARR (current and trailing 12-month growth), NRR, ACV distribution across segments, customer count by tier, and the full capitalization table and funding history. If ARR is growing at 50%+ and NRR exceeds 110%, this is a strong investment opportunity. If growth has plateaued, understand the catalyst for re-acceleration before committing.

---

## Founder Questions

1. What is your current ARR, trailing 12-month growth rate, and net revenue retention — and how has the Globstar release in April 2025 affected top-of-funnel growth?

2. How has the AI-generated code wave changed your product roadmap and competitive positioning — are customers coming specifically for AI code review needs, or primarily for traditional security/quality concerns?

3. The team is 12 people after 8 years — is this a deliberate capital efficiency strategy, or has growth constrained hiring? What does the team look like across functions?

4. What is your enterprise ACV range, and what percentage of your 7,000+ teams are paying at enterprise pricing vs. team tier vs. free?

5. Who do you actually win against most in competitive deals, and what is the primary reason customers choose you over SonarQube, Snyk, or Semgrep?

6. GitHub Advanced Security and GitLab Security are building native code scanning — how do you think about the platform risk, and what keeps enterprise customers from consolidating on their existing SCM platform?

7. What was the strategic reasoning behind releasing Globstar at the exact time of the Semgrep licensing controversy — and how many developers or enterprise leads has it generated since April 2025?

8. How does the MCP server integration change your value proposition in a world where developers use AI agents to write and review code — are you positioning DeepSource for human developers, AI agents, or both?

9. What is your path to $10M ARR and what two or three things need to be true for that to happen in the next 18 months?

10. If you were starting DeepSource today with the same team and the current AI code generation environment, what would you build differently?
