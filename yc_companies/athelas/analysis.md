# Athelas (Commure) -- VC Analyst Investment Memo

**YC Batch:** Summer 2016 | **Location:** San Francisco, CA | **Category:** Healthcare AI / Clinical Operations
**Team:** 1,000 (Deepika Bodapati, Founder; Tanay Tandon, Founder) | **Founded:** 2016 | **Website:** http://athelas.com
**Data Confidence:** High -- website fully crawled with product details, case studies, and key metrics; extensive news coverage; $7B valuation as of recent fundraise; merged with Commure in 2023

---

## Industry Reality and Underlying Pain

Healthcare providers spend more time on administrative tasks than on patient care. Multiple studies estimate that US physicians spend 2 hours on administrative work for every 1 hour of direct patient care. The administrative burden -- writing clinical notes, coding diagnoses and procedures, submitting claims, managing prior authorizations, documenting patient interactions -- has driven a physician burnout epidemic and materially degraded the quality of care. The American Medical Association reports physician burnout rates of 50%+ across specialties, with administrative burden consistently cited as the primary driver.

The financial consequences match the human ones. US healthcare spends over $500 billion annually on administrative costs -- a figure that encompasses billing and claims processing, revenue cycle management, documentation, and regulatory compliance. A significant portion of this spend is traceable to the friction between clinical work and the administrative infrastructure that surrounds it. Revenue cycle inefficiency alone costs the average hospital 1-2% of total revenue in claim denials, late payments, and coding errors. For a $2B health system, that is $20-$40M in recoverable revenue sitting in administrative dysfunction.

The emergence of digital health and EHR adoption (accelerated by the HITECH Act of 2009 and Meaningful Use incentives) was supposed to reduce administrative burden. Instead, it increased it -- clinicians now spend more time on data entry than before, because EHR systems were designed by engineers for billing compliance rather than by clinicians for clinical care. The average physician spends 3.1 hours per day in the EHR.

## Why This Problem Deserves a Company Now

The timing thesis for Athelas rests on the convergence of two technologies: ambient AI documentation (real-time speech-to-structured-data transcription and note generation) and AI-powered revenue cycle automation.

Ambient AI documentation has reached production viability in 2023-2025. The combination of high-quality speech recognition, large language model summarization, and clinical ontology mapping enables a system to listen to a patient encounter in real time and generate a structured clinical note without physician intervention. Athelas claims 80% reduction in documentation time using their Ambient AI scribe -- a metric that, if accurate, directly addresses the primary driver of physician burnout.

AI-powered claims processing has similarly matured. The claim that "90%+ of claims require no human touch with our RCM automations" represents a genuine workflow transformation -- most claims are processed end-to-end by AI, with human review reserved for the exceptions that require judgment. This is meaningfully different from earlier rule-based automation that could automate simple claims but consistently failed on the complex ones.

## What Customers Did Before

Healthcare providers used a combination of approaches. For clinical documentation: dictation services (human transcriptionists, often offshore), voice recognition software (Nuance Dragon Medical, which required significant physician training and produced unstructured text), and manual EHR typing. For revenue cycle management: large internal billing departments or outsourced RCM firms (R1 RCM, Nthrive, Optum360). For patient communication: manual phone scheduling, basic automated reminder systems, and front desk staff.

None of these were integrated. A physician might dictate notes via Dragon, have those notes transcribed and then manually entered into Epic, have a billing team extract codes from those notes, submit claims through a clearinghouse, and follow up on denials through a separate denial management team. Each handoff added latency, cost, and error risk.

## Product Mechanics

Based on the crawled website, Athelas operates as an all-in-one AI operating system for healthcare practices, serving 500,000+ clinicians across hundreds of care sites nationwide, with $10B+ flowing through its systems and 100M+ patient interactions supported.

The product suite includes: Ambient AI Scribe (real-time documentation, 80% reduction in documentation time), Revenue Cycle Management (AI-automated claims processing, 90%+ no-touch claim rate), Air EHR (an AI-native EHR replacing traditional Epic/Cerner workflows), Voice Agents (AI phone agents handling scheduling and patient communication, 12.5% increase in new patients), and autonomous coding (AI-driven ICD/CPT code assignment). These products are designed to work together within a single platform rather than as point solutions requiring integration.

The case studies page references recent expansion news: a $70M raise at $7B valuation ("Athelas Raises $70M at $7B Valuation to Transform Healthcare Operations Using AI") and a previous merger with Commure in 2023 that created a $6B healthcare infrastructure company.

## Key Wedge and Differentiation

Athelas's core differentiation is the integrated platform strategy -- rather than selling point solutions (a documentation tool here, an RCM tool there), Athelas has built an integrated suite where each component feeds data into the others. The clinical documentation system generates the data that feeds the coding system, which feeds the claims system, which feeds the denial management system. This integration eliminates the handoff friction that plagues multi-vendor healthcare IT environments.

The second differentiator is the "Air EHR" -- an AI-native electronic health record built from scratch rather than bolted onto legacy systems. Epic and Cerner have decades of technical debt, were designed before AI existed, and are notoriously difficult to customize. An AI-native EHR can instrument data collection optimally for AI processing from the start, enabling better documentation, coding, and clinical intelligence outcomes.

The scale metrics are meaningful: 500,000+ clinicians, $10B+ flowing through systems, 100M+ patient interactions. At this scale, the data advantage compounds -- each patient interaction improves the models, and the network effect of being embedded in so many care settings creates a switching cost moat.

## Customer Profile

Athelas serves two overlapping customer segments. The primary segment is independent and group practices -- physicians and mid-size medical groups who are not affiliated with large health systems and need all-in-one technology infrastructure without the IT resources of a hospital. The secondary segment is hospital-affiliated outpatient departments and specialty practices. The buyer in both cases is the practice owner/physician principal or the VP/Director of Operations in larger groups. The user is the clinical and administrative staff -- physicians (using Ambient AI and EHR), billers (using RCM automation), and front desk staff (using Voice Agents).

The 102 open job postings (from the YC profile) across a 1,000-person company suggests rapid growth and suggests the company is in an active scaling phase.

## Business Model and Pricing

Specific pricing is not disclosed on the website, consistent with a healthcare SaaS product sold through direct sales. The business model is SaaS subscription with per-seat or per-provider pricing across the product suite (inference). Given the 500,000+ clinician count and $10B+ in claims processed, the company likely generates hundreds of millions in annual revenue (inference), though this is not confirmed. The $70M raise at $7B valuation (recent) suggests a revenue multiple of 5-10x would imply $700M to $1.4B in ARR -- this is an inference from valuation norms and likely the upper end of what is plausible. The merger with Commure (2023, creating a $6B combined entity) and the subsequent $7B valuation raise represents significant value creation.

## Competitive Landscape

Athelas competes with a fragmented set of point solution competitors and a small number of integrated platform competitors. In ambient documentation: Nuance DAX (Microsoft-backed, dominant in health systems), Suki AI, and Abridge are the primary competitors. In RCM: R1 RCM, Change Healthcare (Optum), and Waystar are large established players. In EHR: Epic and Cerner (Oracle) are the dominant incumbents for larger systems, while ModMed, AthenaHealth, and eClinicalWorks serve smaller practices. In Voice Agents: Telephony AI companies like Hyro, Notable Health, and Klara.

Athelas's competitive advantage is breadth and integration: no single competitor offers the full Athelas stack. The risk is that the incumbents in each individual category (especially Nuance DAX in ambient documentation, backed by Microsoft's distribution) can bundle their offerings through existing relationships with health systems.

## Expansion Path

Athelas is already at significant scale (500,000+ clinicians, $10B+ in claims). The natural expansion is deepening penetration within existing customers (expanding from ambient documentation to RCM to EHR within the same practice) and expanding the customer count toward the total addressable market of 1M+ clinicians in the US. New product lines -- pharmacy automation, clinical decision support, population health analytics -- represent adjacent opportunities.

International expansion to other healthcare markets with similar administrative burden (Canada, UK, Australia) is a logical longer-term path, though the regulatory and reimbursement environment differences in each market require localization investment.

## What Is Missing from Public Data

Specific annual recurring revenue is not disclosed. The customer breakdown -- how many of the 500,000+ clinicians are using which specific products (Ambient AI vs. EHR vs. RCM) -- is not disclosed. Net revenue retention (a key SaaS health metric indicating expansion within existing customers) is not disclosed. The Commure merger terms and the financial contribution of Commure versus the original Athelas business are not clearly differentiated. Profitability and burn rate are not disclosed.

## Founder Interview Questions

1. The 500,000+ clinicians figure is impressive but what is the active usage rate -- of those clinicians, how many are using Athelas Ambient AI every working day versus using the platform occasionally or primarily for billing?

2. Your claim of 90%+ no-touch claims -- what is the definition of "no-touch," and how does your first-pass acceptance rate compare to the industry benchmark, and how does this translate to days in accounts receivable for your customers?

3. The Air EHR is an AI-native replacement for Epic and Cerner -- how many of your customers have completely moved off Epic or Cerner to Air EHR, and what is the migration timeline and cost?

4. Nuance DAX (backed by Microsoft) has very deep penetration in health systems through the existing Dragon Medical install base -- how are you competing for health system customers where Microsoft has an existing relationship?

5. You raised $70M at $7B valuation recently -- what does this capital fund, and what is the key milestone that drives the next significant value creation step?

6. The Commure merger in 2023 created a $6B combined entity -- what capabilities did Commure bring to Athelas that you did not have, and how has the integration of those capabilities affected your product roadmap?

7. The 12.5% increase in new patients through Voice Agents is a compelling metric -- can you describe the specific mechanism (is this primarily through faster appointment scheduling, after-hours access, or conversion of inbound calls) and how generalizable it is across practice types?

8. With 1,000 employees, what does your go-to-market motion look like -- are you primarily selling through direct enterprise sales, through health system IT relationships, or through physician group administrators?

9. The Athelas S16 batch context is relevant -- you have been building this for almost 10 years. What is the product you are most proud of that did not exist five years ago, and what was the key insight that unlocked it?

10. What is the single largest threat to Athelas's current market position -- Epic/Cerner building AI documentation natively into their platforms, or Microsoft/Nuance leveraging their install base, or something else?
