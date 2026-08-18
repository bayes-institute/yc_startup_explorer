# Toothy AI â€” VC Investment Memo

**Batch:** W25 (Winter 2025) | **Stage:** Early / Seed | **Sector:** Healthcare AI / Dental RCM
**Location:** San Francisco, CA | **Team Size:** 15 | **Website:** https://www.toothy.ai
**Founders:** Johnny Chen (2nd-time founder, ex-Ford R&D), Matt Kerrigan (2nd-time technical founder), Tejas Konduru
**PMS Integrations:** Dentrix, Dentrix Ascend, Eaglesoft, Open Dental

---

## 1. Industry Reality and Underlying Pain

Dental practices are small businesses operating with a paradoxically complex back-office burden. A typical US dental clinic â€” staffed by 3-8 clinical and administrative employees â€” spends an estimated 160 hours per month on insurance-related tasks: verifying patient coverage before appointments, submitting claims, following up on denials and rejections, posting payments, appealing adverse decisions, and managing the accounts receivable aging report. This is not 160 hours of skilled clinical work; it is 160 hours of manual, repetitive, data-coordination labor that exists because the US dental insurance system is Byzantine by design.

The US dental insurance market involves approximately 1,400 distinct payers with different coverage rules, fee schedules, claim formats, attachment requirements, and portal interfaces. A single patient may have both primary and secondary insurance with coordination of benefits rules that differ by plan. A claims submission rejected for missing an X-ray attachment requires a human to retrieve the image, attach it to the claim, and resubmit â€” all manually. An insurance portal verification that takes a human administrative coordinator 20 minutes to complete could theoretically be done by software in seconds if the portal allowed it.

The financial stakes are significant: the average dental practice bills $800K-$2M annually, of which 40-60% flows through insurance. Delays in AR collections of even 30-60 days create meaningful cash flow pressure. Denial rates of 5-15% â€” most ultimately recoverable with proper follow-up â€” represent $40K-$150K in annual revenue that practices are often too understaffed to chase aggressively. Dental front office staff earn $18-28/hour, have high turnover, and require significant training investment before they can competently navigate the insurance workflow.

---

## 2. Why This Problem Deserves a Company Now

Several forces align to make this the right moment for an AI-driven dental RCM company. First, AI voice capability maturity: a significant portion of the dental insurance workflow requires phone calls â€” specifically, benefits breakdown calls to insurance carriers when electronic data is incomplete or unreliable. Modern voice AI agents can now navigate phone trees, identify themselves as the practice's billing representative, ask specific clinical coverage questions, and document the responses correctly â€” a capability that was not production-ready even two years ago.

Second, PMS integration feasibility: the dental PMS ecosystem has consolidated enough (Dentrix, Dentrix Ascend, Eaglesoft, Open Dental cover most of the US market) that building approved, deep integrations is now a tractable problem for a small team.

Third, dental service organization (DSO) consolidation: DSOs with 50-500 locations have enterprise-grade procurement sophistication and are actively looking for technology that can standardize and professionalize back-office operations across their network.

Fourth, regulatory pressure on billing accuracy: CMS and state dental boards have increased scrutiny of billing practices, creating compliance pressure that increases the value of a system that tracks and documents the verification-to-payment workflow accurately.


---

## 3. What Customers Did Before

The dental insurance workflow today is handled through: (1) In-house administrative staff who manually log into insurance portals before each appointment day, run eligibility checks, call insurance carriers for benefits breakdowns, enter results into the PMS, and handle billing, denials, and AR follow-up â€” full-time work for at least one FTE at even a small practice. (2) Dental billing services / RCM outsourcing: third-party billing companies handling claims submission and AR follow-up for 4-8% of collections or a flat per-claim fee â€” human-staffed offshore teams that are cheaper than US-based staff but introduce communication delays, lack PMS integration, and require the practice to handle verification separately. (3) Clearinghouses (Availity, Change Healthcare/Optum, DentalXChange): electronic data interchange services that process claims submission and basic eligibility responses but cannot provide full benefits breakdowns, navigate portals, or make phone calls. (4) Manual processes: Excel trackers, sticky notes, and institutional memory held by long-tenured front desk staff. When that staff member leaves, the practice loses critical knowledge about payer quirks, portal login credentials, and undocumented billing rules.

---

## 4. Product Mechanics

Toothy's product architecture covers the complete dental revenue cycle, divided into two primary modules.

Insurance Verification: Syncs directly with the practice scheduling system in the PMS (no manual uploads). Automatically verifies both primary and secondary insurance for every scheduled patient at configurable lead times. Pulls data from multiple sources in priority order: clearinghouse EDI (fastest, most structured), insurance carrier portals (more complete, requires navigation), and voice AI phone calls to carrier representatives (for complex coverage questions not answerable electronically). Writes the complete benefits breakdown back into the PMS in the practice standard note format â€” deductibles, co-insurances, maximums, fee schedules, frequency limitations, waiting periods, missing tooth clauses, and prior procedure history. Integrates with Dentrix, Dentrix Ascend, Eaglesoft, and Open Dental. Human QA by RCM specialists on every output (hybrid AI + human quality control).

Billing and Revenue Cycle Management: Claims submission with correct attachments (X-rays, perio charts, photos, narratives). Rejection review and correction within 24 hours. Payment posting per EOB with accurate adjustments and write-offs. Systematic AR follow-up on the 30-60-90+ day schedule. Appeals submission with proper documentation. The practice inputs are limited to uploading EOBs and checks/VCCs weekly and providing clinical documentation on request.

The product is designed as a managed service with AI automation underneath â€” the practice experience is "it just works" rather than a software product requiring active management.

---

## 5. Key Wedge and Differentiation

Voice AI for insurance calls: The hardest and most defensible part of the dental insurance verification workflow is the phone call to the insurance carrier for complex benefits breakdowns. This is also the most time-consuming task for human coordinators. Toothy's ability to execute these calls with voice AI â€” navigating IVRs, conducting structured interviews with human representatives, and accurately documenting results â€” is the most technically defensible capability in their stack.

PMS write-back: Writing structured, accurate benefits data back into the PMS in the practice preferred format (not a separate system requiring copy-paste) eliminates a manual step and reduces errors at check-in. Getting formal approvals from PMS vendors for deep read-write integrations is a moat that takes time, compliance work, and relationship development.

Full RCM coverage: By covering both verification and billing (claims through AR), Toothy captures more revenue per customer and creates deeper operational dependency than a verification-only or billing-only tool.

Human expert oversight layer: The RCM expert QA layer is a quality differentiator vs. pure software automation and serves as a training data flywheel â€” human corrections on AI outputs improve model accuracy over time.


---

## 6. Customer Profile

Primary buyer: Dental practice owner (typically the dentist) or, at larger practices, an office manager or practice administrator. At DSO level, the buyer is typically VP of Operations or Director of Revenue Cycle Management.

Ideal first customer: A solo or small group practice (1-3 dentists, 3-6 operatories) that is currently handling insurance in-house with 1-2 administrative staff, experiencing AR aging problems, and finding it difficult to hire and retain qualified billing staff. Practices that have recently lost a key billing coordinator are particularly motivated buyers.

DSO segment: A DSO with 20-100 locations is a high-value enterprise customer â€” but requires formal procurement, compliance review, and rollout playbook. The economics are compelling: a DSO standardizing on Toothy across 50 locations could generate $600K-$1.5M in ACV if priced at $12-30K per location per year.

Geographic prioritization: States with higher insurance complexity (large number of active payers, high Medicaid/CHIP dental populations) create more acute pain â€” California, Texas, Florida, and New York have large dental markets and complex payer mixes.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on the product architecture and market comparables, the likely structure is a monthly SaaS fee per practice location (likely $800-$2,500/month depending on practice size and modules activated) possibly with a percentage-of-collections component for the full billing/RCM module (competitive with the 4-8% charged by traditional billing services).

Economics comparison: A practice paying a human billing coordinator $55,000/year (loaded) plus spending time chasing denials they never recover is a strong candidate for a $15,000-$25,000/year Toothy contract that delivers better outcomes with less management overhead.

Target gross margins: The hybrid AI+human model will constrain gross margins in the near term. A service-blended model may deliver 40-60% initially, improving as AI automation displaces more of the human QA layer over time.

---

## 8. Competitive Landscape

Traditional dental billing companies: Dental ClaimSupport, Patterson Companies, Dental Revenue Group â€” human-staffed billing services. Slower, often offshore, no automation. These are the primary displacement target.

Clearinghouses with verification features: Availity, DentalXChange, Change Healthcare (now Optum) â€” provide EDI-based eligibility checks but not full benefits breakdown, no portal navigation, no phone calls, no PMS write-back for detailed benefits.

Dental-specific software: Vyne Dental, Zuub, Peerlogic â€” emerging dental revenue cycle software companies. Zuub focuses on treatment plan presentation and financial counseling; Peerlogic focuses on call analytics and practice coaching. None appear to have Toothy's full-stack verification+billing+voice automation scope.

Generic AI RCM companies: Waystar, Availity, Olive (restructured) â€” primarily focused on medical (not dental) RCM. Dental has a different payer ecosystem and PMS infrastructure.

Toothy's strongest competitive moat at early stage: the combination of voice AI capability, PMS integration depth, and the human QA oversight layer â€” a combination that pure software competitors cannot quickly replicate and that human billing services cannot economically match.

---

## 9. Expansion Path

Phase 1 (current): Land in independent practices and small group practices with full-stack verification + billing product. Build reference customers and refine AI accuracy on diverse payer configurations. Phase 2: Move up-market to DSOs â€” larger ACV deals with formal procurement. Build DSO-specific features (multi-location reporting, centralized billing office workflows, performance analytics across the network). Phase 3: Expand the dental practice vertical beyond insurance to scheduling optimization, treatment plan follow-up, patient payment processing, and patient communication automation. Insurance is the beachhead; the full dental practice back office is the end state.

Phase 4: Adjacent healthcare verticals with similar dynamics â€” optometry practices, chiropractic, physical therapy, and other outpatient specialty practices that face the same insurance verification and billing burden but with different PMS ecosystems. The AI and RCM workflow expertise transfers; only the integrations and payer knowledge must be rebuilt.

Data moat: Over time, Toothy accumulates a proprietary dataset of payer-specific coverage rules, denial patterns, and verification outcomes across thousands of practices â€” increasingly valuable for training better AI models and for benchmarking practice-level RCM performance.

---

## 10. What Is Missing from Public Data

Pricing is not published anywhere on the website. Customer count and ARR are not disclosed â€” no testimonials or named customer references appear in publicly accessible content. The AI-to-human ratio in the QA layer is unknown â€” how much of the work is genuinely automated vs. human-reviewed, which drives unit economics significantly. Denial rate improvement and AR aging metrics for existing customers are not published â€” the most credible proof point for any RCM product. The depth of each PMS integration (truly bidirectional vs. read-only) is not clearly specified. The voice AI call capability is described but not demonstrated publicly. Founder backgrounds suggest strong technical and operational chops but limited deep dental domain expertise from the founding team directly â€” how domain expertise was acquired is unknown.


---

## 11. Founder Interview Questions

1. You describe the product as both AI-powered and supported by "experienced dental revenue cycle professionals" â€” what is the current split between AI-automated steps and human-reviewed steps in a typical verification or claim workflow, and what does your roadmap look like for increasing the AI-to-human ratio while maintaining quality?

2. Your PMS integrations (Dentrix, Eaglesoft, Open Dental) are central to your differentiation. How did you get approved for two-way write integrations, what did that process look like, and how do you handle the segment of the market on other PMS platforms (Carestream, Curve Dental, etc.)?

3. The voice AI call for benefits breakdown is arguably the hardest and most defensible part of your product. How does the voice agent identify itself to the insurance carrier representative â€” does it disclose it is an AI, and if not, how do you navigate the compliance and ethical dimensions of that?

4. Dental billing services typically charge 4-8% of collections. How are you pricing relative to that benchmark, and what is the ROI framing you use with practices â€” cost per verification, percentage saved on denied claims recovered, or cost vs. a billing coordinator's salary?

5. DSOs are the highest-ACV segment but also require the most enterprise-grade procurement and compliance review. Do you currently have any DSO customers, and if so, what did the sales cycle look like â€” who was the buyer, what compliance requirements did they have, and how long did it take from first conversation to live?

6. Dental insurance payers â€” particularly United Concordia, MetLife, Delta Dental, and Cigna â€” each have their own portal quirks and coverage rule edge cases. How do you handle payer-specific logic at scale, and what is your strategy for keeping payer coverage rules current as they change?

7. The founders' backgrounds include AI B2B tooling and ML experience but not deep dental industry backgrounds. How did you develop domain expertise in dental RCM workflows â€” who are your key domain advisors, and how early did you embed with actual dental practices to understand the workflow?

8. What does a Toothy onboarding look like from the practice perspective â€” how long from signed contract to the first automated verification, and what ongoing inputs does the practice need to provide?

9. Your current team is 15 people. How is the team split between engineering, AI/ML, dental RCM operations, and go-to-market â€” and what are the next 3-5 hires that are most critical to the business?

10. If a dental practice tries Toothy for 90 days and decides not to renew, what are the most common reasons â€” and what have you changed in the product or onboarding as a result of early churn data?
