# Investment Memo: Veria Labs

**Prepared by:** VC Analyst
**Date:** August 2026
**Batch:** YC F25
**Stage:** Pre-Seed / Seed
**Sector:** Cybersecurity, AI, Application Security

---

## 1. Executive Summary

Veria Labs is building an autonomous AI pentesting agent that continuously finds, proves, and helps fix security vulnerabilities -- operating faster and at lower cost than traditional human-led penetration testing firms. Founded by three members of the #1 competitive hacking team in the US, the company has published verified security research (breaking a16z Jolt zkVM, finding critical vulnerabilities at multiple companies) and has paying customers including Phantom, Infisical, Tempo, Pydantic, PostHog, and Cal.com. YC F25 with Tom Blomfield as group partner. This is the highest-conviction opportunity in this batch for a seed fund with a security thesis. Strong recommend to lead.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2025 |
| Batch | YC F25 |
| Location | San Francisco, CA |
| Team Size | 3 |
| Website | verialabs.com |
| Tagline | Continuous AI pentesting that finds and fixes vulnerabilities |
| YC Partner | Tom Blomfield |

Veria Labs is building Veria AI -- an autonomous pentesting agent that maps attack surfaces, generates verified working exploits, and drafts patches. The company was founded by elite competitive hackers with real-world offensive security experience, and has demonstrated technical capability through high-profile vulnerability disclosures against enterprise software and state-of-the-art cryptographic systems.

---

## 3. Problem and Market Opportunity

**The Problem**

Traditional application security is broken in three structural ways:

1. **Frequency**: Annual or quarterly penetration tests leave months of unreviewed code in production. Every deployment in between is a security blindspot.
2. **Cost**: Top-tier security audits run 50,000 to 500,000+ USD per engagement -- prohibitive for startups and mid-market companies.
3. **Quality**: Traditional SAST tools (GitHub Advanced Security, Semgrep, Snyk) generate excessive false positives (100% false positive rate cited in Veria Stoffel case study vs. 5% for Veria) and miss complex vulnerabilities that require understanding business logic, dependency chains, and multi-step exploit paths.

The result: the average breach costs 4.45M USD (IBM 2023), and the majority of critical vulnerabilities exploited in the wild were known but unfixed -- not because companies did not care, but because the security review process could not keep up with engineering velocity.

**Market Opportunity**

- Global application security market: 12B USD in 2024, projected 30B+ USD by 2030.
- Penetration testing services alone: 3.5B USD market.
- SAST/DAST tool market: 5B+ USD.
- Veria positioning replaces both: human pentesters (expensive, infrequent) and static analysis tools (cheap, inaccurate). This is an additive TAM, not a substitution play.
- Every software company is a potential customer. The ICP starts with well-funded startups in security-sensitive verticals: crypto/Web3, fintech, healthcare, developer tools.

**Why Now**

AI reasoning has crossed a threshold where agent-based systems can perform vulnerability analysis at the depth previously requiring expert human judgment -- chain multi-step exploits, trace dependency trees, and reason about business logic. The Jolt case study demonstrates this capability is real and operational today.

---

## 4. Product and Technology

**Veria AI -- Core Capabilities**

1. **Attack Surface Mapping**: Automated discovery of all repositories, endpoints, and dependencies within a customer codebase.
2. **Verified Exploits**: Every finding includes a working exploit run against the staging environment -- not a theoretical risk, but a proven vulnerability. This eliminates triage and dramatically reduces false positives.
3. **Automatic Fixes**: Veria drafts the patch, opens a PR with checks passing, and leaves only review and merge for the engineering team.
4. **PR Security Review**: Every pull request is scanned for new vulnerabilities before merge -- continuous review, not periodic audits.
5. **Workflow Integration**: Findings post to Slack, file to Linear, status kept in sync -- embedded in engineering workflows.

**Technical Differentiation**

- **Vulnerability Chaining**: The agent reasons across multiple findings simultaneously, recognizing when a low-severity bug combined with another creates a critical exploit path. Traditional scanners score each finding in isolation and miss these combinations.
- **Dependency Tracing**: The agent follows third-party imports into their source code, identifies whether specific CVEs or logic flaws are actually reachable given the application call patterns.
- **Exploit Verification**: Running working exploits against staging environments is architecturally unique. No SAST vendor does this. It is what eliminates false positives.

**Proven Research -- a16z Jolt zkVM**

The Veria agent found a full proof forgery in a16z Jolt zkVM through a two-step vulnerability chain. First, a Fiat-Shamir ordering observation appeared exploitable on its own but was actually intentional design. Rather than discarding the finding, the agent traced the security assumption into the Dory polynomial commitment dependency. In Dory, the ZK verifier accepted proofs whose internal commitment was self-consistent without tying it to the actual opening point. Combined, the two flaws allowed forging a proof that a comparison function returns an incorrect result. This was found after a16z own model-driven review, formal verification in Lean, in-house cryptographers, and external auditors had all reviewed the same codebase.

**Stoffel Case Study**

Veria found 34 bugs vs. 6 by GitHub Advanced Security; 5% false positive rate vs. 100%. Matched all critical and high severity findings from a leading human audit firm plus surfaced an additional medium the firm missed. Time: 2-3 hours vs. 2-3 weeks for a human audit. Cost: significantly less than the 6-figure fee paid to the top audit firm.

---

## 5. Business Model and Pricing

Veria replaces six-figure annual security audits. This creates a clear ROI anchor: even at 5,000-25,000 USD/year, Veria saves customers 80-95% of audit cost while providing continuous coverage.

Likely pricing model: annual SaaS subscription per repository or per organization, tiered by number of repositories, scan frequency, and level of service. Target ACV: 12,000-60,000 USD/year for startups; 100,000-500,000 USD/year for enterprise and Web3 protocols.

The Web3/crypto vertical is especially attractive: protocols handle hundreds of millions to billions in assets; smart contract audits run 50K-500K USD per engagement; the cost of a missed vulnerability can be catastrophic; and Veria has already demonstrated capability in this space (Jolt, Aleo, crypto exchanges).

---

## 6. Traction and Social Proof

**Named Customers**

Phantom, Infisical, Tempo, Pydantic, Stoffel, PostHog, Cal.com -- well-known, credible startups in developer tools and Web3. PostHog and Cal.com are transparent, engineering-first companies whose presence as customers is a strong signal of product quality.

**Published Research**

- Jolt zkVM proof forgery (July 2026) -- disclosed publicly with full technical writeup.
- Aleo zero-knowledge protocol vulnerabilities disclosed.
- Multiple critical disclosures across Web3, fintech, and systems software.

**YC Backing**

Tom Blomfield as group partner -- founder of Monzo (UK largest neobank), with deep fintech and security experience.

---

## 7. Team

**Cayden Liao -- Co-Founder**

Web3 security focus: built fuzzers for crypto and zero-knowledge protocols. Member of the #1 US CTF (Capture the Flag) competitive hacking team.

**Jayden Sarveshkumar -- Co-Founder**

Web hacking specialist. Member of the #1 US CTF team.

**Stephen Xu -- Co-Founder**

Offensive Security at TikTok (one of the world largest consumer platforms). Member of the #1 US CTF team. Prior computational physics research background.

**Assessment**

This is an exceptionally strong founding team for this specific problem. Three points stand out: (1) Being on the #1 US competitive hacking team is not a marketing claim -- CTF results are public and verifiable. (2) Stephen Xu offensive security role at TikTok provides exposure to enterprise-scale security programs. (3) Complementary specializations -- Web3/ZK (Cayden), web application (Jayden), enterprise offensive (Stephen) -- covers the three highest-value security domains.

---

## 8. Competitive Landscape

| Competitor | Type | Weakness vs. Veria |
|---|---|---|
| Trail of Bits, NCC Group, Cure53 | Human auditors | 50K-500K USD, weeks turnaround, no continuous coverage |
| GitHub Advanced Security | SAST | 100% false positive rate (per case study), no business logic understanding |
| Semgrep, Snyk | SAST/SCA | Pattern matching only, no exploit verification, high noise |
| Legit Security, Orca | Cloud security posture | Infrastructure focus, not application logic |
| Aikido, Socket | Dependency scanning | Limited scope, no full application pentesting |

The verified working exploit capability is a genuine technical moat. Generating a confirmed, running exploit requires the agent to understand the application deeply enough to craft an attack -- not just flag a pattern. This is a fundamentally different class of tool.

## 9. Investment Thesis

**Bull Case**

1. The founding team is verifiably elite -- ranked #1 US competitive hackers with real-world offensive security experience at TikTok and Web3 protocols.
2. Verified working exploits are a structural differentiator that no SAST vendor has shipped. This eliminates false positives and makes the ROI case self-proving.
3. The Jolt disclosure proves the agent can exceed human expert performance on state-of-the-art cryptographic systems.
4. Named enterprise customers at founding-stage company signals immediate product-market fit.
5. Web3/crypto is a 10B+ USD annual audit market where Veria speed advantage (hours vs. weeks) and cost advantage (95% cheaper) are decisive.
6. Tom Blomfield backing adds fintech and regulatory credibility.

**Why This Could Be a Venture-Scale Outcome**

The application security market is 12B USD and growing to 30B USD. If Veria captures 5% of the penetration testing services market, that represents 175M USD ARR and a 1-2B USD valuation at current multiples. A dominant platform position -- replacing both human auditors and SAST tools -- could be a 5-10B USD outcome. Comparables: Snyk (8.5B USD peak), Veracode (950M USD acquisition).

---

## 10. Key Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| False positive rate creep as scope expands | High | Exploit verification is structural; architectural fix not just tuning |
| Enterprise procurement cycles | Medium | Start with startup customers; expand upmarket after proof |
| AI model capability commoditization | Medium | Agent architecture, vulnerability chaining logic, and training data are the moat |
| Legal risk from publishing exploit research | Medium | Responsible disclosure framework; limited disclosure of non-customer findings |
| Three-person team scaling to enterprise sales | Medium | YC network then developer-led growth then enterprise AE hire |
| Large SAST vendors launching AI capabilities | Medium | Verified exploit generation requires offensive security expertise, not just model investment |

---

## 11. Deal Terms and Recommended Action

**Recommended Action:** Lead the seed round. This is a top-decile technical team in a large and growing market with demonstrated product-market fit, published research, and paying customers. Move quickly -- this round will be competitive.

**Key Diligence Items:**
1. Customer count, ARR, and MoM growth.
2. Churn -- are customers renewing, and what drives cancellation?
3. CTF team credentials -- verify ranking independently.
4. Exploit verification architecture -- understand the safety controls preventing agent from being weaponized.
5. Legal review of responsible disclosure policies and any existing IP agreements from prior employers.

**Valuation Context:** YC F25 seed, strong team, paying customers. Expect 15-20M USD post-money SAFE. Given the team quality and research credibility, push for allocation over valuation negotiation.

---

## 10 Founder Questions

1. **Revenue**: What is your current ARR and how many paying customers? What is the ACV range, and what does the highest-paying customer pay?

2. **Exploit safety**: How does Veria AI ensure that generated working exploits cannot be exfiltrated, replicated, or turned into attack tools? Walk me through the security architecture of your own product.

3. **False positive discipline**: As you expand to new customer codebases outside your core Web3/developer tools ICP, how does false positive rate change? What is the worst false positive rate you have seen?

4. **Sales motion**: How are customers currently finding you? Is it inbound from research publications, YC network, or outbound? What does the sales cycle look like?

5. **Scope of coverage**: What programming languages, frameworks, and infrastructure types does Veria currently support? What is the coverage expansion roadmap?

6. **Jolt disclosure**: What was a16z response to the Jolt vulnerability disclosure? Were there any consequences for the affected protocol?

7. **Enterprise readiness**: An enterprise CISO asks for SOC 2 Type II and a signed BAA before allowing Veria to scan their codebase. What is your current compliance posture?

8. **Agent autonomy limits**: When Veria agent identifies a vulnerability, how does it decide whether to attempt exploitation? Are there guardrails that prevent the agent from taking actions in production environments?

9. **Web3 vs. traditional software split**: What percentage of current customers are in the Web3/crypto space vs. traditional software companies? Where is growth faster?

10. **Long-term vision**: Five years from now, is Veria a tool that humans use, or is it a fully autonomous security function that operates without human oversight for most decisions? How do you think about the human-in-the-loop model at scale?
