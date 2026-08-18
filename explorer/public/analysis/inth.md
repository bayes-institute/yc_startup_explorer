# Investment Memo: Inth

**Batch:** Spring 2026 (P26)  
**Stage:** Pre-seed / YC  
**Location:** San Francisco, CA  
**Team Size:** 3  
**Website:** https://inth.com  
**Analyst:** Internal | Date: August 2026

---

## 1. Executive Summary

Inth builds enterprise privacy governance infrastructure for fast-moving software teams, making compliance programmable, observable, and continuous rather than a periodic audit exercise. The company enters the market with a strong distribution advantage: its open-source consent and privacy SDK, c15t, already has 3M+ npm downloads and is embedded in developer workflows at companies like Zed, Infisical, and Expo. Founder Christopher Burns brings a prior venture exit and a decade of trust/privacy engineering experience. The core insight -- that privacy risk now lives in code, not policy documents -- is correct and timely as AI-generated code accelerates data-handling complexity. Early stage with limited disclosed traction beyond the open-source footprint, but the OSS-led enterprise GTM is a well-worn and defensible playbook. Conviction: moderate-high pending traction validation.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2025 |
| Batch | YC Spring 2026 (P26) |
| Sector | Developer Tools, Compliance, Privacy |
| Revenue Stage | Pre-revenue (assumed) |
| Key Product | c15t open-source SDK + Inth enterprise privacy governance platform |
| YC Partner | Andrew Miklas |

Inth's stated mission is to make privacy governance programmable by default. The company's thesis is that modern privacy risk cannot be managed through traditional policy documents, dashboards, and periodic audits -- it lives in the code itself: consent flows, data deletion logic, vendor integrations, AI system logs, and agent-written changes. The product starts from c15t (an open-source consent and privacy SDK) and expands into a full enterprise governance suite covering consent management, data subject requests (DSRs), policy enforcement, vendor oversight, and audit-ready evidence generation.

---

## 3. Problem

Privacy compliance is broken for engineering-led organizations. The legacy approach -- legal teams writing policies, compliance officers running quarterly audits, and privacy dashboards showing lagging indicators -- does not map to how modern software is built or how privacy failures occur in practice.

**AI acceleration of data handling complexity.** AI-generated code and autonomous agents are writing and modifying data flows at a pace that outstrips human review. Every agent-written change that touches user data is a potential privacy regression. Existing tooling has no answer for this.

**Regulatory escalation.** GDPR fines have crossed the billion-dollar threshold. US state privacy laws (CCPA, VCDPA, CPRA, and approximately 20 others) are now in force. The enforcement environment is materially more hostile than five years ago, and regulators increasingly impose technical obligations that require engineering, not just legal, solutions.

**Developer velocity versus compliance friction.** Fast-moving teams treat privacy compliance as a blocker. The status quo forces them to choose between shipping fast and staying compliant. Inth's bet is that this is a false choice: compliance should be a property of the codebase, not a process layered on top.

The total cost of privacy non-compliance is measurable and high. Beyond regulatory fines, privacy failures create customer trust erosion, deal-blocking security questionnaire failures, and engineering re-work that compounds over time.

---

## 4. Solution

Inth's product strategy follows a classic OSS-to-enterprise funnel:

**Layer 1 -- Open-source SDK (c15t).** The c15t library is a consent and privacy SDK with 3M+ npm downloads. It handles cookie consent UI, consent state management, and basic privacy event logging. This gives Inth direct, embedded access to developer workflows at thousands of companies. The SDK is the distribution wedge -- a low-friction entry that creates a data feedback loop and an upgrade path to paid products.

**Layer 2 -- Enterprise governance platform (Inth).** The commercial product extends c15t into a full governance suite:
- **Consent management:** Code-native consent flows that are auditable, versioned, and enforceable
- **Data subject requests:** Automated DSR workflows (access, deletion, portability) integrated into the engineering stack
- **Policy enforcement:** Runtime checks that enforce data policies at the code level, not the dashboard level
- **Vendor oversight:** Tracking and governance of third-party data processors
- **Audit-ready evidence:** Continuous, automated generation of compliance documentation

The key differentiation is the code-native approach. Unlike legacy compliance tools (OneTrust, TrustArc) that bolt a SaaS dashboard on top of existing workflows, Inth embeds into the development process itself -- CI/CD pipelines, code review, and runtime monitoring.

---

## 5. Market Size

**TAM:** The global privacy management software market is estimated at $3-5B today, growing at approximately 25% CAGR. When adjacent spend on security compliance tooling, GRC platforms, and developer compliance tools is included, the addressable opportunity expands toward $15-20B.

**SAM:** Inth's initial beachhead is developer-first companies -- startups, growth-stage tech companies, and modern enterprise engineering teams. This population is conservatively 50,000-100,000 companies globally, with ACV potential ranging from $10K (SMB) to $200K+ (enterprise). SAM in the $500M-2B range is plausible.

**SOM:** Near-term, Inth can convert a fraction of the 3M+ npm download base into paid accounts. If 1% of companies using c15t convert at a $10-20K ACV, that represents $15-30M in ARR potential from the existing install base alone.

**Tailwinds:** Every new US state privacy law expands compliance burdens; EU AI Act creates new consent obligations; enterprise procurement increasingly requires SOC 2 plus privacy attestations from vendors.

---

## 6. Business Model

- **Free tier:** Open-source c15t SDK with self-hosted deployment
- **Paid tiers:** Cloud-hosted governance platform with usage-based and seat-based pricing
- **Enterprise:** Custom contracts with dedicated support, SLA, SSO, and audit exports

Revenue drivers: consent events processed, DSRs handled, vendors tracked, and seat count. Natural expansion as customer user bases grow. Low CAC from organic developer adoption; high retention once embedded in production workflows.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. Inth |
|---|---|---|
| OneTrust | Enterprise compliance SaaS, legal-team facing | Legacy architecture, not developer-native |
| TrustArc | Mid-market focus | Same structural weaknesses |
| Osano | SMB consent management | Limited developer integration depth |
| Cookiebot / CookieYes | Cookie banner tools | Single-feature, no governance layer |
| Transcend | Developer-friendly privacy automation | Direct competitor; no OSS moat |
| DataGrail | DSR automation | Narrower scope |

Transcend is the most direct threat. Inth's differentiation is the open-source entry point and the code-native philosophy that positions privacy enforcement at the runtime level rather than as an API overlay. The 3M+ npm downloads create embedded switching costs and community goodwill that are genuinely difficult to replicate.

---

## 8. Team Assessment

**Christopher Burns -- Founder**

Burns is a strong single-founder profile for this specific problem:
- Created c15t and CookieBench independently, demonstrating the ability to build developer tools with meaningful organic adoption (3M+ npm downloads)
- Prior venture: Everfund (enterprise donation infrastructure for nonprofits) demonstrates prior company-building experience
- Decade of engineering lead experience building privacy systems and developer tools
- Speaker at Vercel Next.js Conf, AI Engineer World's Fair -- genuine standing in the developer community

The primary risk is the single technical founder profile at a company that must evolve from OSS maintainer to enterprise sales organization. Adding a co-founder with GTM experience would meaningfully de-risk this.

---

## 9. Traction & Go-to-Market

**Disclosed traction:**
- c15t: 3M+ npm downloads
- Production customers: Zed, Infisical, Expo (high-credibility developer-tool companies)
- YC Launch: Dev-first cookie banners that do not slow your site

**GTM:** Classic OSS-to-enterprise funnel -- developers discover c15t via npm/GitHub, SDK adoption in production creates enterprise dependency, compliance requirements trigger upgrade conversations, inbound sales motion with low CAC.

The positioning needs to evolve from cookie banners to enterprise privacy governance for AI-era teams -- the more defensible and monetizable framing.

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Single founder -- GTM scaling | High | Recruit GTM co-founder or early enterprise sales hire |
| Transcend direct competition with more capital | Medium | OSS moat and code-native differentiation |
| Enterprise sales cycle length vs. runway | High | Land SMB customers first; target YC alumni network |
| Open-source vs. commercial tension | Medium | Follow Grafana/HashiCorp-style dual licensing |
| AI-generated code creates unpredictable privacy surface | Medium | Tailwind -- increases urgency of the product |
| Regulatory uncertainty (AI Act scope, US federal law) | Low-Medium | Inth benefits from any regulatory expansion |

---

## 11. Investment Thesis & Recommendation

**Thesis:** Inth is building at the intersection of three durable secular trends: increasing regulatory pressure on data privacy, AI-driven code changes that create new privacy risk surfaces, and the shift toward developer-led enterprise software purchasing. The open-source foundation (c15t, 3M+ npm downloads) provides a distribution advantage that is genuinely difficult to replicate.

The insight that privacy risk lives in code -- not policy documents -- is correct, timely, and commercially actionable. Incumbent vendors (OneTrust, TrustArc) are architecturally misaligned with how modern engineering teams work.

**Recommendation:** Conditional positive at YC standard terms. Key diligence: (1) enterprise conversion rate from c15t install base; (2) plan for GTM co-founder or early sales hire; (3) roadmap for AI-specific governance features (agent-written code monitoring) -- the highest-differentiation opportunity.

---

## Founder Questions

1. The c15t SDK has 3M+ npm downloads -- how many represent companies vs. individual developers, and how many have you spoken with about enterprise governance needs? What is the conversion rate from SDK user to sales conversation?

2. OneTrust and TrustArc dominate enterprise procurement through legal-team relationships. How does your sales motion reach the economic buyer -- is it engineering-led (bottom-up) or compliance-led (top-down)?

3. Transcend has raised significant capital and also positions as developer-friendly. Where specifically does Inth win a competitive evaluation against them, and have you had any direct competitive deals?

4. Privacy governance requires trust from enterprise security and legal teams, not just engineering. How are you building credibility with the compliance buyer persona, given your brand is primarily developer-facing today?

5. The AI Act and emerging AI governance regulations create new consent and transparency obligations around AI systems. What is your specific product roadmap for AI governance -- agent monitoring, AI data subject rights, synthetic data tracking -- and what is your 12-month priority?

6. What is your pricing model, and have you validated it with paying customers? What does a typical ACV look like, and what are the expansion drivers within an account?

7. You are a single founder with a technical background. What is your plan for building out GTM capacity, and have you identified a potential co-founder or early sales hire with enterprise compliance sales experience?

8. How do you think about the balance between maintaining a thriving OSS community and converting that community to commercial revenue? Where is the license boundary?

9. Privacy failures are often discovered retrospectively. How does Inth create urgency with customers who are not currently experiencing a compliance crisis?

10. What does your runway look like post-YC, and what ARR milestone would you target before raising a Seed round?
