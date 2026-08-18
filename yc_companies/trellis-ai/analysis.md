# Trellis AI -- VC Investment Memo

**Batch:** W24 | **Stage:** Active | **Team:** 34 | **Location:** San Francisco
**Tagline:** Accelerate Medication Access with AI
**Website:** https://runtrellis.com

---

## 1. Industry Reality and Underlying Pain

Specialty drug administration is one of the most administratively intensive workflows in healthcare. Specialty providers--infusion centers, ophthalmology practices, rheumatology clinics, oncology offices--must simultaneously manage prior authorization requirements from dozens of payers, ensure drugs are coded precisely (NDC-to-HCPCS crosswalks, J-codes, JW waste modifiers, MUE limits), track buy-and-bill economics under 340B and site-neutral payment rules, and maintain audit-ready documentation that survives payer reviews.

The financial stakes are enormous. A single biologic infusion (Eylea, Remicade, Opdivo) can cost tens of thousands of dollars. A denied or delayed claim typically means the provider has already administered the drug and absorbed the cost. Industry estimates suggest 15-20% of specialty drug claims are initially denied, and administrative overhead at a mid-size infusion center can run hundreds of thousands to millions of dollars per year in staffing costs alone. The pre-service window--benefits verification, prior authorization, pre-certification--is the most acute bottleneck because errors made here are irreversible after drug administration.

Payer policies for specialty drugs differ by drug, indication, payer, plan type, and geography. A single practice managing patients across commercial, Medicare Advantage, and Medicaid populations may track hundreds of distinct policy variations that change quarterly. The 2025 Executive Order on 340B, site-neutral rules, and prior authorization reform--combined with CMS changes to Medicare Part B drug pricing taking effect in 2026--are creating policy volatility that overwhelms manual tracking systems and forces constant staff retraining.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge in 2024 to make this solvable with AI in a way that was not possible three years ago.

First, large language models have matured to reliably parse the messy, unstructured content that characterizes payer policy documents, clinical notes, and authorization criteria. The prior generation of RPA-based automation could follow scripts but could not handle the ambiguity of a payer policy stating prior authorization is required if a patient has failed two lines of therapy as documented by the treating physician.

Second, specialty drug spend is entering a supercycle that multiplies administrative complexity. The arrival of biosimilar competition for Humira, Eylea, Remicade, and Opdivo is causing payers to update formulary and PA policies continuously. The average specialty infusion center now tracks more policy variants than any human team can reliably hold in working memory.

Third, existing software infrastructure is not equipped for this problem. Epic, Athenahealth, and general-purpose RCM platforms (Waystar, Change Healthcare) handle commercial claims broadly but do not encode the specialty drug knowledge needed to navigate infusion center buy-and-bill, ophthalmology anti-VEGF coding, or oncology drug administration complexity.

---

## 3. What Customers Did Before

Specialty providers relied on teams of prior authorization specialists--typically 3-5 FTEs per site--who manually pulled payer policies from portals, called insurance companies to check authorization status, re-submitted denials with appeal documentation, and tracked authorization timelines in spreadsheets or basic EMR task queues.

Some outsourced to revenue cycle management companies that provided offshore teams at lower per-hour cost but with high error rates, slow turnaround, and poor adaptation to payer policy changes. Others used general-purpose clearinghouse software that identified whether a PA was required but provided no guidance on how to satisfy payer criteria for a specific drug-indication combination.

Infusion pharmacy directors spent meaningful portions of their week on drug waste documentation, JW modifier compliance, and NDC-to-HCPCS crosswalk verification to avoid claim downcodes. Coding errors in specialty drug billing are systematically more expensive than in routine clinical coding because the drugs themselves are so high-cost.

---

## 4. Product Mechanics

Trellis embeds AI agents across the pre-service workflow for specialty providers through three core agent types: Copy, Capture, and Execute.

Copy reads and extracts data from payer portals, EMRs, and clinical documentation--handling the heterogeneous, unstructured content that characterizes payer-facing information systems. Capture structures the extracted data against payer-specific authorization criteria for each drug-indication combination. Execute submits prior authorization requests, monitors authorization status, triggers appeals when denials are received, and routes exceptions to human staff with structured context.

The system is trained on specialty drug coding logic--NDC-to-HCPCS crosswalks, MUE tables, modifier stacking rules, J-code accuracy requirements--and on payer-specific PA criteria across major commercial payers and government programs. Blog content shows the product actively tracks payer policy nuances for drugs including Eylea (aflibercept), Remicade (infliximab), and biosimilar alternatives across major U.S. payers.

Published outcome metrics reference approximately an 11% improvement in a key rate metric, a 5x improvement in a workflow speed metric, processing times reduced to 10 minutes and 5 seconds for specific task types, a 7% improvement in another operational metric, and an automation rate of 80-90% for covered workflows. The 34-person team at W24 stage indicates substantial engineering investment consistent with the depth of healthcare-specific data integration and compliance requirements.

---

## 5. Key Wedge and Differentiation

Trellis's wedge is specialty-specific depth in pre-service workflows--particularly the intersection of prior authorization logic, buy-and-bill drug coding, and audit-ready documentation for infusion and ophthalmology providers.

General-purpose RCM automation handles commercial claims broadly but cannot encode the specialty drug knowledge required to navigate infusion center buy-and-bill, anti-VEGF ophthalmology coding, or oncology drug administration workflows. The differentiation is healthcare-native agents trained on specialty-specific coding rules and payer policies, not workflow automation layered on top of generic OCR and data extraction.

The blog content reveals a content strategy focused on the most technically complex specialty drug topics (340B optimization, JW modifier compliance, biosimilar adoption strategy, site-neutral payment implications), signaling genuine domain expertise. Tom Blomfield (Monzo founder) as YC group partner brings fintech-grade thinking about regulated, high-stakes transaction processing to a founder team with deep technical credentials from Stanford AI Lab, Cresta, Moveworks, and Amazon.

---

## 6. Customer Profile

Primary customers are specialty infusion centers, ophthalmology practices administering anti-VEGF drugs (Eylea, Lucentis, Avastin, Vabysmo), and rheumatology and oncology practices managing buy-and-bill biologics. Secondary customers may include specialty pharmacies and hospital outpatient departments operating infusion suites for high-cost IV medications.

The ideal initial customer is a mid-size independent infusion center or a regional group practice with 3-10 sites that is too small to justify a full in-house specialty RCM team but large enough that administrative overhead is a material margin problem. The buying decision sits with the practice administrator or director of revenue cycle, with clinical input from the infusion or pharmacy director.

Larger health system IDNs with infusion operations are a logical expansion target but involve longer sales cycles, compliance requirements, and EMR integration complexity that makes them a second-wave rather than first-wave customer.

---

## 7. Business Model and Pricing

Trellis most likely operates on a SaaS subscription model with per-site or per-provider seat pricing, potentially with a per-authorization-success or percentage-of-collections component that ties revenue directly to demonstrated value.

Healthcare AI companies in specialty RCM automation typically charge thousands of dollars per month per site, justified by the direct and measurable ROI: each prevented denial or accelerated authorization approval on a high-cost biologic is worth thousands of dollars in recovered or protected revenue. Value-based pricing components strengthen both retention and the sales conversation.

The blog content strategy and breadth of specialty drug topics covered indicate an intent to expand from initial pre-service PA automation into the full specialty drug revenue cycle: denial management, appeals automation, drug waste optimization, and audit readiness documentation--each representing an incremental ACV expansion opportunity per existing customer.

---

## 8. Competitive Landscape

The competitive map spans general-purpose RCM automation and specialty-focused point solutions.

General-purpose PA automation includes Cohere Health (focused specifically on prior authorization, well-funded, but not specialty-drug-specific), Infinx (PA automation for specialty practices), and Waystar (RCM giant with PA modules). None encodes the depth of specialty drug coding knowledge--J-code accuracy, MUE limits, buy-and-bill modifier rules--that makes Trellis's specialty positioning defensible.

Specialty pharmacy-focused competitors include AssistRx (specialty pharmacy hub services) and RxBenefits (pharmacy benefit management), which approach the specialty drug access problem from the pharmacy side rather than the provider side.

The most significant structural risk is that Epic and Athenahealth are both building AI features into their ambulatory platforms. If either adds specialty drug PA intelligence natively within an EHR workflow, it creates a distribution disadvantage for a standalone tool. The historical counter is that EHR vendors have consistently failed to build deep specialty billing intelligence, instead partnering with or acquiring point solutions.

---

## 9. Expansion Path

The natural expansion from the initial specialty infusion and ophthalmology wedge moves in two dimensions.

Horizontally, the company can extend to additional specialty types: oncology (where drug coding complexity is highest and financial stakes largest), neurology (multiple sclerosis biologics), rare disease (enzyme replacement therapies), and ambulatory surgery centers managing post-procedure drug administration.

Vertically, the pre-service automation wedge expands into post-service workflows: denial management automation, automated appeal letter generation with payer-specific argumentation, drug waste and JW modifier compliance tracking, and audit-readiness documentation packages.

A longer-term platform opportunity is a payer intelligence data product--aggregating and normalizing payer policy changes across thousands of specialty drug-indication combinations in near real time--that has standalone value to pharmaceutical manufacturers, specialty pharmacies, and pharmacy benefit managers. This data asset, built incidentally through the clinical operations product, could become the highest-margin product in the portfolio.

---

## 10. What Is Missing from Public Data

Revenue and customer count are not disclosed. The specific metrics cited on the product website (11%, 5x, 10 minutes, 5 seconds, 7%, 80-90%) lack the context needed to evaluate them: denominators, time periods, workflow stages, and customer segments are absent.

Payer coverage is unquantified--how many distinct payer-drug-indication combinations has the system encoded, and how quickly are payer policy updates reflected in the system?

EMR integration depth is unconfirmed. Whether Trellis has live bidirectional integrations with Epic and Athenahealth or is operating via portal-scraping and manual data input has significant implications for workflow fit, sales cycle length, and competitive moat.

The competitive differentiation against Cohere Health needs clarification in a head-to-head sales environment. Liability and regulatory posture around AI-generated authorization submissions that contain errors resulting in denied claims or patient access delays is not publicly articulated.

---

## 11. Founder Interview Questions

1. What is the current ACV per customer, and what is the largest single deal you have closed? How does pricing scale with site count, authorization volume, or drug spend under management?

2. How many distinct payer-drug-indication combinations has Trellis fully encoded in its authorization logic, and what is the operational process for incorporating payer policy updates that happen weekly or monthly?

3. What is your EMR integration strategy--do you have live bidirectional integrations with Epic or Athenahealth, or are you currently operating via portal scraping and manual data transfer?

4. The specialty drug coding domain--buy-and-bill, JW modifier, MUE limits, J-code accuracy--requires clinical billing expertise that is difficult to hire for at scale. Who on the team owns that domain knowledge, and how do you ensure accuracy as you expand to new drug types?

5. What is your gross margin on a per-customer basis when you account for human QA or oversight labor that is not yet automated in the cases the system routes to human review?

6. Cohere Health has raised significant capital specifically in prior authorization automation--how do you differentiate from them in a head-to-head sales cycle with a specialty infusion center that has evaluated both products?

7. What is the regulatory and liability framework when an AI-submitted prior authorization contains an error that leads to a denied claim or a patient delay in receiving medication--how is that risk allocated contractually and operationally?

8. How does your 80-90% automation rate break down by task type and by specialty type, and what are the specific conditions under which the system routes a case to human review?

9. What is your path to becoming the system of record for specialty drug administration rather than a workflow layer on top of existing EMRs and practice management systems?

10. With a 34-person team at W24 stage, how are you managing burn rate relative to revenue, and what milestone triggers your next fundraise?
