# Investment Memo: Corgea
**YC Batch:** S23 | **Stage:** Seed | **Sector:** DevSecOps / AI Application Security | **Location:** San Francisco, CA

---

## 1. Executive Summary

Corgea is an autonomous application security (AppSec) platform that finds, validates, and fixes vulnerabilities across code, dependencies, infrastructure, and containers -- replacing fragmented scanner tooling with a single, AI-native control plane. The company's core differentiation is its ability to dramatically reduce false positives (~90% reduction versus prior tooling) while increasing true positive detection (~20% improvement), and to generate developer-ready code fixes rather than simply flagging issues. With production deployments at named customers including Zapier and Yageo, a $2.6M seed round closed in November 2024, and recognition as an IDC Innovator for DevSecOps Automated Remediation, Corgea is executing consistently against a well-defined product thesis. Founded by a third-time founder whose last company was acquired by Coupa, Corgea benefits from experienced commercial and product leadership. The company competes in a large, active market, but has identified a genuine wedge: security that actually scales with developer velocity rather than against it.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2023 |
| YC Batch | S23 (Summer 2023) |
| Team Size | 6 |
| HQ | San Francisco, CA |
| Website | corgea.com |
| Business Model | B2B SaaS; developer-led with enterprise expansion |
| Funding | $2.6M seed (Shorooq Partners, Nov 2024) |
| Status | Active |

Corgea consolidates the AppSec scanner landscape -- historically a collection of point tools (SAST, SCA, secrets scanning, container scanning, IaC scanning) -- into a single AI-native platform. The platform's agent-based architecture understands code semantics and business logic, enabling it to validate findings (not just flag them) and generate precise, review-ready fixes that slot into developer CI/CD workflows.

---

## 3. Problem and Market Opportunity

**The Problem:** Application security tooling is broken in three specific ways:
1. **False positive overload:** Traditional SAST tools generate 70-80% false positive rates, destroying developer trust and causing security findings to be ignored.
2. **Fragmented tooling:** Enterprises run 5-10 separate scanners (SAST, SCA, secrets, containers, IaC) with no unified view, creating compliance complexity and coverage gaps.
3. **Remediation gap:** Scanners identify problems but leave remediation entirely to developers who lack security expertise and time. This creates a growing backlog of known vulnerabilities that never get fixed.

**The Market:**
- The global application security market is projected at $25B+ by 2028 (CAGR ~25%)
- DevSecOps automated remediation is an emerging sub-segment; IDC has specifically recognized this category with Corgea's inclusion
- Every software-developing company is a potential customer; the agentic software development wave (AI coding tools) is dramatically increasing code velocity and therefore security surface area

**Why Now:** AI coding assistants (GitHub Copilot, Cursor, Claude Code) are shipping code faster than security teams can review. This creates an acute need for automated security validation and remediation that matches developer velocity. Corgea's timing -- building AI-native AppSec as AI-native code generation scales -- is well-calibrated.

---

## 4. Product and Technology

**Core Platform -- The AI-Native AppSec Suite:**

| Module | Function |
|---|---|
| AI SAST | Semantic static analysis that understands business logic context to validate findings before surfacing them |
| Dependency Scanning | SCA with exploitability prioritization and safe upgrade recommendations |
| Secrets Scanning | Detection of credentials, API keys, and tokens in code and history |
| Container Scanning | Image and runtime vulnerability assessment |
| IaC Scanning | Terraform, CloudFormation, and other infrastructure-as-code security review |
| Code Quality | Catches risky code patterns alongside security issues |

**PolicyIQ (Jan 2025):** Contextual security analysis that applies company-specific security policies to improve accuracy -- a policy-aware reasoning layer that reduces false positives by understanding what vulnerable means in the context of the customer's specific tech stack and business logic.

**Agentic Pentesting (Recent Launch):** Autonomous penetration testing -- Corgea agents probing applications for vulnerabilities the way a human pentester would, but at machine speed and scale. This is a significant capability extension that moves Corgea from reactive scanning to proactive attack simulation.

**Developer-First Workflow Integration:** Fixes are generated as pull-request-ready code changes in the developer's existing workflow (VS Code, GitHub, GitLab, etc.). This is the critical last-mile that most security tools miss -- the difference between flagging a problem and delivering the fix.

**Moat:** Corgea's semantic understanding of code plus business logic context (PolicyIQ) creates a virtuous cycle: the more code it scans, the better its models understand each customer's architecture and risk posture, making findings increasingly accurate over time.

---

## 5. Business Model

- **Distribution:** Developer-led (Start for Free, first findings in minutes); freemium on-ramp with enterprise expansion
- **Pricing:** Freemium (no credit card required for first use); enterprise contracts for team/organization-wide deployments
- **Sales Motion:** Bottom-up developer adoption to security team engagement to enterprise contract to multi-module expansion
- **Expansion Revenue:** Land with SAST, expand to SCA, containers, IaC, agentic pentesting
- **Customer Reference Quality:** Zapier (notable scale; high developer velocity environment) and Yageo (electronics manufacturing; different risk profile) suggest multi-vertical applicability

---

## 6. Traction and Metrics

- **Named Customers:** Zapier, Yageo -- enterprise-grade reference customers
- **Quantified Impact:** ~20% more true positives; ~90% fewer false positives versus prior tooling (production customer data)
- **Funding:** $2.6M seed round, led by Shorooq Partners (November 2024)
- **Industry Recognition:** IDC Innovator for DevSecOps Automated Remediation (September 2024) -- a meaningful third-party validation in a crowded market
- **Product Velocity:** Three YC launches (enterprise data security, AI fix generation, agentic pentesting) indicate rapid product scope expansion
- **Hiring Signal:** 7 open job postings -- the highest of any company in this cohort -- indicates active scaling
- **Freemium Signal:** Thousands of devs and tens of thousands of scans every month cited on website -- indicating meaningful developer-level adoption

**Gaps:** No ARR, paid seat count, or revenue growth rate publicly disclosed. The gap between freemium developer adoption and paid enterprise contract conversion is the key unknown.

---

## 7. Team

| Name | Role | Background |
|---|---|---|
| Ahmad Sadeddin | Founder and CEO | Third-time founder; prior startup acquired by Coupa; led payments product security at Coupa for 3 years |

**Strengths:** Ahmad is unusually well-credentialed for an AppSec startup CEO:
- Third-time founder with a successful exit (acquisition by Coupa, a $1.5B+ enterprise spend management platform)
- Direct security domain experience: led payments product security at Coupa, giving him first-hand knowledge of the security-developer tension in enterprise software companies
- GitHub presence (Corgea org) suggests technical engagement from the CEO

**Concerns:** Only one named founder in public data; unclear who else is on the 6-person team and whether there is a strong technical co-founder. Ahmad's background is strong on the product and commercial side but deep security research credentials are not fully documented.

---

## 8. Competitive Landscape

| Competitor | Positioning vs. Corgea |
|---|---|
| Snyk | Market-leading SCA/SAST; developer-first but no AI auto-remediation; no consolidated platform |
| Veracode | Enterprise SAST; legacy, high false positive rate; no AI fixes |
| Checkmarx | Enterprise SAST; similar false positive problem; building AI features |
| GitHub Advanced Security | SAST + secrets; platform-native but no cross-platform consolidation or AI fixes |
| Socket.dev | SCA specialist; strong but narrower scope |
| Semgrep | OSS SAST; code intelligence but no consolidated platform or AI remediation |
| Endor Labs | SCA with reachability analysis; venture-backed, competing on similar less-noise thesis |

**Key Insight:** Corgea's defensible position is: (a) the consolidated platform removes integration overhead that point tools impose, and (b) AI-generated, developer-ready fixes close the remediation gap that even sophisticated incumbents like Snyk have not fully solved. PolicyIQ's contextual policy analysis requires time and customer data to replicate.

---

## 9. Risk Factors

1. **Competitive Intensity:** Snyk, GitHub, and Checkmarx have massive distribution advantages. GitHub embedding security tools natively is a significant platform risk.
2. **False Positive Accuracy Claims:** If the 90% false positive reduction figure degrades at scale or in different codebases, customer trust could erode quickly.
3. **AI Fix Quality:** Auto-generated security fixes that introduce new bugs or fail to actually close the vulnerability would be damaging. The quality bar for review-ready fixes is very high.
4. **Freemium-to-Paid Conversion:** Developer-led motion requires large funnel volume to generate enterprise contracts; conversion rates need validation.
5. **Team Completeness:** Six people building a multi-scanner consolidated platform with AI capabilities is extremely lean.
6. **Founder Concentration Risk:** With one publicly named founder, key-person risk is a concern.

---

## 10. Investment Thesis

**Bull Case:** The AppSec market is undergoing a structural shift: as AI generates more code faster, security must scale with developer velocity or become irrelevant. Corgea's AI-native approach -- understanding code semantics and business logic context, consolidating scanners, and generating actual fixes -- is aligned with where the market needs to go. Ahmad's prior exit and direct security domain experience reduce execution risk significantly. Named enterprise customers, IDC recognition, and production performance metrics provide genuine evidence of value. If Corgea can demonstrate strong enterprise contract conversion from its freemium base and maintain technical leadership on the AI fixes capability, this could be a $500M+ outcome in the DevSecOps consolidation wave.

**Bear Case:** GitHub Advanced Security and Snyk have distribution moats that are very hard to overcome without a sustained price or capability advantage. If the AI fix quality is inconsistent across diverse codebases, the differentiation collapses to another noisy scanner. The small team and lean funding ($2.6M seed) may limit the pace at which Corgea can build enterprise-grade reliability and compliance features.

**Overall:** Strong seed-stage candidate with validated enterprise customers, clear market thesis, and experienced founder. The primary diligence question is enterprise conversion rate from the freemium base and the technical moat on AI-generated fix quality.

---

## 11. Recommendation and Next Steps

**Recommendation:** Strong interest for participation in next funding round (Series A). Request data room access for ARR, conversion funnel metrics, and AI fix accuracy benchmarks across customer environments.

**Diligence Priorities:**
- ARR and paid customer count; freemium-to-paid conversion rate
- Detailed breakdown of false positive reduction and true positive improvement metrics across different customer codebases and tech stacks
- AI fix acceptance rate: what percentage of generated fixes are accepted without modification by developers?
- Competitive displacement log: which incumbents are customers replacing, and what was the sales cycle length?
- Technical architecture review: how does PolicyIQ's contextual reasoning work, and what does the training data look like?

---

## Founder Questions

1. **Metrics precision:** The ~20% more true positives and ~90% fewer false positives claims are compelling. Can you walk through exactly how you measure this, which customers produced these numbers, and whether the results are consistent across different tech stacks?

2. **AI fix acceptance rate:** What percentage of Corgea-generated code fixes do developers accept and apply without modification? What are the most common failure modes where the fix is wrong or incomplete?

3. **ARR and conversion:** What is your current ARR, and what is your freemium-to-paid conversion rate? What triggers a freemium user to convert to a paid enterprise contract?

4. **PolicyIQ differentiation:** How does PolicyIQ work in practice? Can you give a concrete example of a finding that traditional SAST would flag as a vulnerability but PolicyIQ correctly classifies as a false positive -- and why?

5. **Agentic pentesting:** The agentic pentesting launch is a significant capability jump. Is this in production with any customers? What is the customer profile for this feature, and how does it price?

6. **GitHub risk:** GitHub Advanced Security is native to the platform where most code lives. How do you win against a tool already embedded in the developer's workflow, and what have you learned from deals where GitHub GHAS was the incumbent?

7. **Team composition:** Who are the other 5 members of the team, and what are their backgrounds? Is there a strong technical co-founder or security research lead?

8. **Coupa acquisition learnings:** What did you learn from your acquisition by Coupa that you are directly applying to Corgea's go-to-market, product, or culture?

9. **Enterprise readiness:** Enterprise security buyers have stringent requirements around SOC 2, data residency, and model governance. What compliance certifications does Corgea hold today, and what is your roadmap?

10. **Series A framing:** If you were to raise a Series A today, what would you pitch as the evidence of product-market fit and the specific use of proceeds? What metrics do you need to hit before that conversation becomes compelling?
