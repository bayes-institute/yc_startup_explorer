# Helloverify - VC Investment Memo

**Batch:** W18 | **Location:** Noida, India | **Team:** 600 | **Status:** Active
**Tagline:** Helloverify is a background screening platform (Checkr for India)
**Website:** https://www.helloverify.ae (UAE-facing domain)

---

## 1. Industry Reality and Underlying Pain

Background verification in India is broken. The country employment screening market operates in an environment defined by fragmented data sources, manual verification processes, rampant credential fraud, and no centralized infrastructure equivalent to the US credit bureau or PACER court record systems. Employers across IT, BPO, financial services, gig economy platforms, and healthcare face acute exposure when they skip or inadequately perform background checks, yet the available solutions are simultaneously slow (weeks for manual verification), expensive (high per-check costs at volume), and incomplete (partial coverage of court records, educational institutions, and employment histories).

The fraud problem is empirically severe. India has documented cases of large-scale degree certificate forgery, fabricated employment histories, and court record omissions that manual processes catch only sporadically. For a company hiring hundreds of employees per quarter, the operational cost of bad hires is substantial.

Adjacent markets compound the opportunity. India gig economy requires background verification at volumes that manual processes cannot support. The residential real estate sector, domestic staffing sector, and financial services sector all have analogous needs.

---

## 2. Why This Problem Deserves a Company Now

Helloverify was founded in 2018, early enough to have built proprietary data partnerships and institutional knowledge before competitors recognized the opportunity. Several forces have since accelerated the market:

**Regulatory pressure** - Indian regulators (RBI, SEBI, IRDAI) have tightened KYC and employee verification requirements for financial services, creating compliance-driven demand rather than purely discretionary spend. Mandatory verification is stickier than optional verification.

**Gig economy scale** - India gig economy has grown dramatically; platforms onboarding millions of delivery partners, drivers, and service professionals cannot rely on manual background checks. They need an API-first, automated solution.

**Digital India infrastructure** - Aadhaar (national biometric ID), DigiLocker (verified document repository), and CIBIL (credit bureau) have created a foundation of machine-readable verification data. This infrastructure makes automated, instant verification feasible in ways that were not possible a decade ago.

**UAE expansion** - the company current website domain is helloverify.ae, suggesting geographic expansion into the Gulf Cooperation Council market, where Indian diaspora employment and regional hiring demands create a natural extension of the India platform.

---

## 3. What Customers Did Before

Before Helloverify, Indian employers managing background verification had four paths:

**Manual internal HR verification** - HR teams called former employers, emailed educational institutions, and manually checked court records. Turnaround time measured in weeks; quality highly variable; no audit trail for compliance purposes.

**Traditional background check firms** - legacy players like AuthBridge, First Advantage India, or KPMG background screening. These are largely manual operations with technology layers on top; slow (7 to 21 day turnaround), expensive at scale, and not designed for API integration into modern HR platforms.

**Skip verification entirely** - common in early-stage startups and small businesses, where the cost of comprehensive screening felt prohibitive relative to perceived risk. This is the do-nothing segment that Helloverify can expand by making verification cheaper and faster.

**Partial verification through reference calls** - cultural norm in India where personal references carry more weight than formal verification; leaves employers exposed to fraud that references either miss or collude in.

---

## 4. Product Mechanics

Helloverify platform automates the end-to-end background verification workflow:

**Data collection** - candidates submit documents and authorizations digitally; the platform eliminates the physical document collection that makes manual processes slow.

**Verification sources** - the platform connects to educational institutions (degree and certificate verification), former employers (employment history and exit status), court records (criminal background, pending litigation), credit bureaus (CIBIL score and credit history), identity databases (Aadhaar, PAN verification), and driving license verification.

**Automated matching** - the platform applies matching algorithms to reconcile submitted information against verified sources, flagging discrepancies for human review.

**Order management** - the workflow covers order creation, progress tracking, and final report delivery within a single interface, replacing the email-and-spreadsheet coordination that manual processes require.

**API integration** - for high-volume enterprise customers and ATS integrations, an API layer enables background check initiation and result retrieval programmatically.

The company scale (600 employees) suggests that while the platform automates data collection and matching, meaningful human review capacity is maintained for verification tasks that cannot be fully automated.

---

## 5. Key Wedge and Differentiation

**Data source relationships** - years of operating in India have allowed Helloverify to build direct partnerships with educational institutions, court record providers, and employer verification networks that competitors must replicate from scratch. This data access moat compounds over time.

**India-specific expertise** - the verification landscape in India is fundamentally different from the US or Europe: fragmented state-level court records, informal employment histories, widespread use of regional language documents, and unique identity infrastructure. Deep local expertise is not easily replicated by international players.

**Scale and operational excellence** - 600 employees managing verification at scale implies significant institutional knowledge about exception handling, fraud patterns specific to Indian markets, and the human workflows needed when automated systems hit edge cases.

**UAE/GCC expansion** - the helloverify.ae domain suggests geographic expansion beyond India; the GCC region has a large Indian diaspora employment market and its own emerging verification needs. Being the India-rooted platform with GCC presence positions Helloverify uniquely for this corridor.

**Price and speed** - the company explicitly competes on being cost effective and providing results instantly from trusted verification sources relative to legacy manual providers.

---

## 6. Customer Profile

**Tier 1 (high volume, API-driven):** IT companies, BPOs, and gig economy platforms hiring hundreds to thousands of employees/contractors per month. These customers need API integration, high throughput, and competitive per-check pricing. Examples: Infosys and Wipro-scale IT firms; Swiggy and Zomato-scale gig platforms.

**Tier 2 (mid-market, workflow-driven):** Growth-stage startups, mid-size financial services firms, and healthcare companies with 50 to 500 monthly hires. These customers use the platform workflow UI rather than pure API integration.

**Tier 3 (SMB, occasional use):** Small businesses and individual landlords or homeowners doing occasional verification (domestic staff, tenants, drivers). Higher friction to serve but large in aggregate; likely served through self-serve and prepaid check packages.

**Geographic profile:** Primarily India-headquartered employers; expanding to GCC-based employers hiring Indian workers or verifying candidates from India.

---

## 7. Business Model and Pricing

Background verification companies typically price per check or per bundle:

**Per-check pricing** - individual verification components (identity, education, employment, court, credit) priced separately; enterprise customers bundle into packages. Legacy players charge 5 to 0 per comprehensive check in India; Helloverify competitive positioning suggests pricing below this range.

**Volume subscriptions** - enterprise accounts commit to monthly check volumes with prepayment or minimum spend commitments; this provides revenue predictability and customer stickiness.

**API access tiers** - API-integrated enterprise customers typically pay a platform fee plus per-check fees; higher volume means lower per-check rates.

**SMB/individual packages** - prepaid check packs for smaller buyers who do not warrant enterprise agreements.

The company has 600 employees, a significant headcount for a verification platform, suggesting that meaningful manual verification capacity is built into the cost structure, which would compress margins compared to a more automated pure-software model. The key question is what the revenue per employee looks like and how automation is improving unit economics over time.

---

## 8. Competitive Landscape

**India-focused competitors:**
- **AuthBridge** - one of India largest background check companies; well-established but largely manual operations
- **IDfy** - tech-first background verification platform; similar positioning to Helloverify with API-first approach
- **Signzy** - digital KYC and verification platform; strong in financial services
- **SpringVerify** - newer entrant, API-first, SMB-focused

**International players in India:**
- **First Advantage** - US-based company with India operations; serves large multinationals
- **HireRight** - US enterprise background check company with India presence

**Adjacent competitors:**
- **CIBIL, Experian India** - credit bureau players adding verification services
- **Aadhaar-based verification APIs** - government infrastructure that commoditizes basic identity verification

**Key dynamic:** IDfy is likely Helloverify most direct comparable in terms of technology approach. The competitive advantage must come from data source breadth, turnaround time, pricing, and now potentially geographic expansion into GCC.

---

## 9. Expansion Path

**Phase 1 (established):** Dominate the Indian enterprise and mid-market background verification space for employment screening. Core product: employment, education, court, identity verification.

**Phase 2 (in progress):** Expand to UAE and GCC markets. GCC has 9+ million Indian expatriate workers and active hiring from India; employers in GCC need India-specific verification capabilities that local GCC verification firms cannot provide.

**Phase 3:** Build the GCC-specific verification layer - court records, identity verification against UAE national ID, Abu Dhabi TAMM integration - to serve GCC employers not just for Indian candidates but for regional hires.

**Phase 4:** Expand verification product categories - vendor/supplier verification, ongoing monitoring (rather than point-in-time checks), KYC-adjacent financial fraud detection, and tenant screening as property markets mature.

**Phase 5:** Platform play for HR tech - become the background verification API that powers ATS platforms, HRMS systems, and gig platform onboarding flows across South Asia and MENA. White-label infrastructure revenue with high margins.

---

## 10. What Is Missing from Public Data

- **Revenue and MRR** - the company has been operating since 2018 and has 600 employees; revenue is not disclosed but is the single most important number to understand at this stage
- **Revenue per employee** - 600 employees is large; whether this reflects healthy growth or cost structure inefficiency relative to revenue is unknown
- **Automation rate** - what percentage of verification steps are fully automated vs. requiring human review; this determines unit economics trajectory
- **Customer count and enterprise concentration** - how many enterprise vs. SMB customers, and whether revenue is concentrated in a few large accounts
- **GCC traction** - the UAE-facing website was inaccessible at data collection time; unclear how advanced the GCC business is
- **Competitive position vs. IDfy** - IDfy is a strong comparable; understanding how Helloverify differentiates from IDfy is critical
- **AI product specifics** - the company categorizes under AI, but the specific ML applications are not detailed; understanding the AI roadmap matters for margin improvement
- **Funding history** - Crunchbase link exists but no funding data is surfaced in the company profile

---

## 11. Founder Interview Questions

1. What is your current ARR and what has revenue growth looked like over the past 24 months - are you growing faster than the market, and what is driving growth acceleration or deceleration?
2. You have 600 employees - what is the revenue per employee, and how is automation investment changing that ratio over time?
3. What percentage of your verifications today are fully automated end-to-end versus requiring human review, and what is the three-year roadmap to improve that ratio?
4. IDfy is often mentioned as your closest competitor - where do you win against IDfy and where do they win against you, and what is your plan to widen the gap?
5. The helloverify.ae domain suggests UAE expansion - how many customers and what revenue are you generating in the GCC market today, and is this a meaningful business or still a pilot?
6. AI is listed as your primary industry category, but your core business appears to be operations-heavy background verification - what specifically is the AI application that creates a differentiated advantage vs. competitors?
7. The regulatory environment for background verification in India is evolving with data localization and privacy rules (PDPB). How is your data handling architecture positioned for compliance, and what is the compliance cost burden?
8. What is your gross margin today, and what do you believe it can reach as automation matures - is this a 60% gross margin software business or a 20% gross margin services business?
9. What are the largest fraud patterns you are seeing in India today that were not present when you started in 2018, and how has your platform evolved to detect them?
10. Karan, you have an MBA from Emory and a strong operational background - where is the technical leadership in the company, and how is the AI/ML capability being built given the technical complexity of the verification problem?
