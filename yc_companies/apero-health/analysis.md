# Apero Health — VC Analyst Investment Memo

**YC Batch:** S19 | **Location:** San Francisco, CA | **Category:** Health Tech / Digital Health / Enterprise Software
**Team:** 24 | **Founded:** 2019 | **Website:** https://www.aperohealth.com
**Data Confidence:** High — company website with product pages, FAQ, and feature comparisons crawled successfully

---

## Industry Reality and Underlying Pain

Medical billing in the United States is one of the most structurally broken administrative systems in any major industry. The problem directly costs providers billions in denied claims, delayed reimbursements, and uncaptured revenue, while simultaneously burdening patients with opaque bills they cannot understand or afford. The US healthcare system processes hundreds of millions of insurance claims annually, with denial rates at some large payers exceeding 15-20%. Every denial requires manual intervention: a coder or billing specialist must investigate the rejection, correct the claim, refile it, and track the response. This cycle can take weeks or months, during which the provider carries the cost of having already delivered care without payment.

The pain compounds for digital health companies and outpatient specialty practices, who are the core targets for Apero. These organizations scale rapidly, hire clinical staff faster than administrative infrastructure can support, and face a patchwork of payer contracts, eligibility verification requirements, and compliance obligations. Legacy electronic health record systems like Epic and athenahealth were built for large hospital systems and impose implementation timelines measured in months, steep licensing fees, and rigid workflows that do not accommodate the lean, API-first operating models of modern telehealth startups. Apero website quantifies one dimension directly: legacy approaches consume over twenty minutes per eligibility check, while Apero reduces this to under two and a half minutes. At volume, that gap translates directly into labor cost and claim accuracy.

## Why This Problem Deserves a Company Now

The proliferation of venture-backed digital health startups through 2018-2022 created a new category of healthcare provider: software-native, API-first, and scaling from zero. These companies cannot afford six-month EHR onboarding cycles or percentage-of-collections billing relationships that erode margins. The No Surprises Act and federal price transparency regulations, implemented in 2022, added urgency by requiring providers to deliver patient cost estimates in advance — a capability requiring real-time eligibility lookup integrated tightly with billing infrastructure. Legacy RCM vendors were not architecturally equipped to deliver this. Apero was founded precisely when the addressable customer base was expanding rapidly while the infrastructure gap remained unsolved and the regulatory environment was creating new mandatory capabilities that legacy tools could not handle.

## What Customers Did Before

Before Apero, digital health startups faced a trilemma: implement a full legacy EHR/RCM system (Epic, athenahealth, Kareo), outsource billing to a third-party medical billing company, or build billing infrastructure in-house. Each option carries significant costs. Legacy EHR implementations require months of setup, expensive consultants, and ongoing licensing fees that do not scale proportionally with practice growth. Third-party billing outsourcing surrenders visibility and control — practices receive revenue reports with multi-week lag, have no real-time insight into claim status, and pay percentage-of-collections fees (typically 4-8%) that compound at scale. Building in-house requires deep knowledge of EDI 837/835 transaction formats, payer enrollment, clearinghouse relationships, and compliance requirements that even strong engineering teams chronically underestimate.

## Product Mechanics

Apero is a comprehensive, modular practice management and revenue cycle management platform built API-first. The product stack encompasses scheduling, clinical note-taking, insurance billing, patient billing, e-prescriptions, real-time eligibility verification, and financial reporting. The eligibility module queries the relevant payer at check-in to confirm active coverage, retrieve deductible and copay details, calculate patient out-of-pocket responsibility, and surface network status. The claims workflow includes custom validation rules that catch common rejection triggers before submission. Apero has performed thousands of payer enrollments across all 50 states and publishes an average ERA enrollment timeline of 12 days. Denied claims route into a structured worklist and tasking system. Patient billing supports custom branding. The platform reconciles bank deposits, closing the loop between claim adjudication and cash received. E-prescribing supports controlled substances and all specialties. Security features include HIPAA and SOC II compliance, full encryption, IP geofencing, and background checks — a posture explained in part by one founder background at the National Security Agency.

## Key Wedge and Differentiation

The wedge is speed of onboarding combined with API-first architecture. The claim that a practice can begin submitting claims within one day stands in stark contrast to the weeks or months required by legacy RCM vendors. This speed matters existentially for digital health startups that need to be revenue-ready before their next fundraise. The API-first architecture allows Apero to serve both the small startup using the UI directly and the large digital health company embedding the billing engine into its own product. Legacy vendors built UI-first and added APIs as an afterthought; Apero built API-first and layered UI on top. The investor network — Paul Buchheit, founders of Doctor on Demand, Gusto, and Reddit — also functions as a direct distribution channel into the exact customer segment Apero is targeting.

## Customer Profile

The primary buyer is the COO, CFO, or Head of Operations at a digital health startup or outpatient practice. The evaluator is typically an operations leader or technical co-founder focused on API quality and integration speed. End users are billers, coders, front desk staff, and clinicians. The stated customer base includes practices associated with companies that have collectively raised over one billion dollars in venture capital, placing Apero firmly in the venture-backed digital health segment.

## Business Model and Pricing

Pricing is not publicly disclosed on the website. Based on RCM industry norms and positioning against both percentage-of-collections billing companies and flat SaaS EHRs, the model likely (inference) combines a SaaS platform fee with a usage-based component — either percentage of collections or per-claim transaction fees. A developer or startup pricing tier probably exists alongside enterprise tiers negotiated on claim volume and specialty.

## Competitive Landscape

At the large enterprise end, Epic, athenahealth, and Cerner dominate hospital systems and are not Apero targets. In the mid-market, Kareo (now Tebra), AdvancedMD, and CollaborateMD serve small-to-mid practices with legacy architectures. In the modern API-focused layer, Candid Health and Eligible compete directly for digital health company billing infrastructure. Candid Health positions explicitly as the modern RCM layer for telehealth and virtual care. Apero differentiation against Candid Health is product breadth — scheduling, clinical notes, e-prescriptions, and patient billing in addition to claims. Candid focuses narrowly on the billing API; Apero is building a comprehensive practice operating system. The risk of breadth strategy is maintaining quality across many modules while facing specialized point solutions in each category.

## Expansion Path

The logical expansion is deepening from billing infrastructure into the full financial operating layer — integrating with employer contracts, direct-pay agreements, and value-based care payment models. Apero already lists employer contract support in their feature matrix, suggesting this direction is underway. A second vector is the patient financial experience: payment plans, financing options, and price transparency tools, positioning Apero alongside companies like Resolve and PayZen in healthcare consumer finance. International expansion is possible in theory but healthcare billing is country-specific and US expertise does not transfer easily.

## What Is Missing from Public Data

Pricing is entirely absent from the public website. There are no revenue metrics, customer count, or retention figures in any public source. The team size of 24 provides no breakdown between engineering, operations, and sales. The specific list of digital health company customers is not public. Competitive win/loss data against Candid Health specifically would be valuable to assess market position. Claims processing volume and payer mix coverage are undisclosed. The company has not disclosed any post-YC funding round amounts.

## Founder Interview Questions

1. What is your current annual revenue run rate and how has it trended over the past 12 months, broken down between new customer acquisition and expansion within existing accounts?
2. Your website claims practices can submit claims within one day — what percentage of customers actually achieve that timeline, and what are the most common blockers that extend onboarding?
3. How does your pricing model work — flat SaaS fee, percentage of collections, per-claim fee, or a combination — and how does your take rate compare to Kareo or Candid Health?
4. In competitive evaluations against Candid Health specifically, what is your win rate and what is the deciding factor when you win versus lose?
5. What percentage of your customers came through warm investor introductions versus inbound or outbound channels, and how is that ratio shifting?
6. You support e-prescriptions for controlled substances across all specialties — what DEA registration and compliance infrastructure did you build to enable that?
7. What is your gross revenue retention rate and net revenue retention rate, and what are the primary drivers of churn versus expansion?
8. At the enterprise end of your customer range, what does average contract value and sales cycle length look like?
9. How has the former CTO of Doctor on Demand background on the founding team translated into specific product decisions in telehealth billing workflows?
10. How many payers are you fully enrolled with for electronic claims submission, and what percentage of the commercially insured US population can your platform cover today?