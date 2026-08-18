# Kebra -- Investment Memo

**Batch:** S26 | **Location:** San Francisco | **Founded:** 2026 | **Team:** 2
**Tagline:** Make your field service company AI-native

---

## 1. Industry Reality and Underlying Pain

Field service businesses -- HVAC contractors, plumbers, electricians, appliance repair technicians, pest control operators -- run on a fundamental information asymmetry. Technicians are expert at diagnosing and fixing equipment. They are almost universally poor at documenting their work. After completing 6-8 service calls per day, the notes a technician files are sparse, inconsistent, and missing exactly the details the back office needs to invoice correctly, file warranty claims, reorder parts, and follow up on upsell opportunities.

The consequences cascade across the entire business. Warranty claims are missed or filed incorrectly, costing $200-$500+ per job in recoverable revenue that is simply abandoned. Parts need to be reordered from memory or by calling the technician hours after the job closed. Invoicing errors create back-and-forth with customers, delaying payment. Follow-up sales opportunities -- the wear noted on an outdoor unit that could become a preventive maintenance contract -- are forgotten before the technician reaches the next job. Most critically, institutional knowledge lives entirely in experienced technicians heads and walks out the door permanently when they leave the company.

The field service industry processes roughly $700 billion in revenue annually in the United States alone. Documentation failure is not a fringe problem -- it is the default operating mode of the industry. Many field service companies employ 1-2 back office staff for every 3-5 technicians specifically to manage paperwork, chase down missing job details, and correct data entry errors.

---

## 2. Why This Problem Deserves a Company Now

Voice-to-text AI and multimodal AI have become production-grade in the past 18 months. The ability to capture what a technician says at the end of a job -- or analyze photos of equipment to extract model numbers, serial numbers, and condition assessments -- now exists at a quality level that makes reliable automated documentation feasible. Previously, voice transcription was too inaccurate to trust for technical documentation. Photo analysis could not extract structured data reliably from equipment in the field. Both capabilities have crossed the threshold needed to make Kebra core value proposition technically possible.

The field service software market is simultaneously mature (ServiceTitan, Jobber, and Housecall Pro have significant market share) and ripe for disruption -- these platforms have built excellent scheduling and invoicing tools but have not solved the data capture problem at the point of service. The data entry problem remains entirely human-dependent. Kebra is attacking the one gap that established FSM platforms have not closed.

---

## 3. What Customers Did Before

Field service companies managed documentation through:

- Paper job sheets filled out by technicians, then typed into the system by back office staff (24-48 hour lag, transcription errors)
- Technicians filling out digital forms on tablets after each job (compliance was poor; forms were typically half-completed)
- Dispatchers calling technicians post-job to extract missing information before invoices could be sent
- Back office staff reviewing job records and chasing down details before warranty claims could be filed (days or weeks after the job, past warranty claim windows)
- Warranty claims filed late, incorrectly, or not at all because documentation requirements were not captured at point of service

The status quo is extremely labor-intensive on the administrative side. Many contractors carry the cost of this back-office overhead without recognizing it as addressable -- it feels like the unavoidable cost of running a service business rather than a solvable problem.

---

## 4. Product Mechanics

Kebra captures field job data through a multimodal interface -- technicians interact via voice or photo at the job site rather than completing forms. Before the truck leaves the driveway, Kebra processes the captured information and executes across multiple downstream systems simultaneously:

**Complete job notes:** Structured, company-format documentation generated from unstructured voice and photo input.

**Warranty claim filing:** Correct serial numbers and part information extracted from field captures, claims submitted to manufacturer portals automatically.

**Parts reordering:** Replacement parts triggered for reorder based on what was used in the job, cross-referenced with truck stock.

**Follow-up sales queuing:** Field observations about equipment condition (wear, aging components, capacity concerns) converted into actionable follow-up opportunities assigned to the account.

**System synchronization:** Job information pushed into connected tools -- QuickBooks for invoicing, supplier portals for parts, email/SMS to customers with service reports.

**Company Brain accumulation:** Every job feeds a growing institutional knowledge repository capturing the diagnostic patterns, repair decisions, and expertise of the company best technicians. Over time this becomes a training resource for new hires and a quality control layer for the business.

---

## 5. Key Wedge and Differentiation

Kebra wedge is the point-of-service data capture that existing FSM platforms have not solved. ServiceTitan and Jobber are workflow orchestration systems that assume data arrives correctly -- they do not solve the upstream problem of technicians who will not or cannot document thoroughly. Kebra addresses the input problem, making all downstream systems (invoicing, warranty, parts, CRM) more accurate and more complete without adding friction to the technician workflow.

The "done before the truck leaves the driveway" framing is strategically important -- it makes the value proposition concrete and time-specific rather than abstract. Back office managers who experience the pain of chasing technicians for job details immediately understand the value of automating it at close.

The Company Brain is the long-term moat -- a continuously learning knowledge graph of equipment failure patterns, repair decisions, and diagnostic heuristics that becomes more valuable with each job processed. This is a compounding data asset that cannot be replicated by a new entrant without years of job history.

---

## 6. Customer Profile

Small to mid-size field service companies: HVAC contractors (20-100 technicians), plumbing companies, electrical contractors, appliance repair franchises, commercial refrigeration services. Owner-operators who are technically excellent but operationally overwhelmed. Companies with 5-50 technicians where the owner is still personally managing back-office chaos. The pain point is acute enough that buyers will make fast decisions if the demo connects to the specific lost warranty revenue they have experienced. Secondary users: technicians themselves benefit from reduced paperwork burden, which aids adoption.

---

## 7. Business Model and Pricing

Not publicly disclosed. Field service software typically prices per technician per month ($40-$150/month per tech is common for FSM platforms). Kebra could price on a per-technician model, a per-job model, or a value-share model tied to warranty revenue recovered. Given that the warranty recovery pitch creates quantifiable ROI, a value-share component is a compelling GTM frame -- charging a percentage of warranty claims successfully filed makes the product self-funding from recovered revenue that would otherwise have been abandoned. At a $300-$400 average warranty recovery per job and hundreds of jobs per month for a mid-size contractor, even a 10-15% revenue share creates meaningful income for Kebra while delivering a net positive ROI to the customer.

---

## 8. Competitive Landscape

- **ServiceTitan:** Enterprise FSM platform, $9.5B valuation, focused on scheduling, invoicing, and dispatch. Does not solve point-of-service documentation. Has capital to build competing features if the market opportunity is proven.
- **Jobber:** SMB FSM platform, $100M+ raised, similar gap in data capture at job close.
- **Fieldwire:** Field documentation for construction, adjacent but different industry and use case.
- **Emerging AI scribes for FSM:** Several startups are attempting AI documentation for field service, but none with Kebra breadth (simultaneously handling warranty, parts, sales, notes, and system updates from a single capture event).

The competitive moat will be determined by how quickly Kebra can accumulate job data and deepen the Company Brain before well-capitalized FSM platforms build competing AI documentation features. The window is real but not indefinitely open.

---

## 9. Expansion Path

**Vertical depth:** HVAC is the most natural starting point (high warranty value, high part complexity, high documentation burden). Adjacent verticals -- plumbing, electrical, appliance repair, commercial refrigeration -- follow naturally as the data model and integration library mature.

**Company Brain as a standalone product:** Once the job data accumulates, the institutional knowledge repository could be licensed to field service training providers, franchise networks, or equipment manufacturers who want to understand real-world failure patterns. HVAC equipment manufacturers (Trane, Carrier, Lennox) could pay significant value for aggregated, anonymized diagnostic data from the field -- Kebra sits on a data asset with value far beyond the individual contractor relationship.

**Insurance and warranty underwriting:** Failure pattern data from thousands of service calls is highly valuable to insurers and extended warranty providers seeking to improve actuarial models. This creates a B2B2C revenue stream on top of the contractor subscription.

**Franchise network deployment:** Multi-location service franchise systems (HVAC franchises, pest control networks) could adopt Kebra at the corporate level and push it down to franchisees, dramatically accelerating customer acquisition.

---

## 10. What Is Missing from Public Data

- First customer deployments and pilot results (S26 is brand new -- the company may have very early pilot data)
- Technical details on the voice and photo capture interface and what the technician workflow looks like in practice
- Which field service verticals are being targeted first
- Integration list for FSM platforms and accounting software
- Pricing model
- Whether warranty claim filing is fully automated or human-in-the-loop for review
- Accuracy of parts identification from field photos
- Whether the Company Brain feature is live or roadmap

---

## 11. Founder Interview Questions

1. What does the technician experience look like in practice -- is it a voice memo at job close, a photo scan, a structured checklist, or some combination, and how much time does it add to the technician post-job routine?

2. Warranty claim filing varies enormously by manufacturer and requires specific portal integrations -- which warranty systems do you currently support, and how do you handle manufacturers without API access or that use proprietary web forms?

3. What is the false positive rate for warranty claim eligibility identification, and what happens when Kebra files a claim incorrectly or for a non-covered repair?

4. The Company Brain concept requires significant job volume to become useful -- at what job count does the accumulated knowledge start providing meaningful differentiation, and what is the data flywheel timeline for a typical contractor?

5. ServiceTitan and Jobber are aware of the documentation gap and have capital to build competing AI features -- what is your strategy for signing enough customers fast enough to create a defensible position before incumbents respond?

6. You are S26 -- what does your earliest customer deployment look like, what metrics did you observe in the first weeks of live use, and what surprised you about how technicians actually behaved with the product?

7. Field service companies are notoriously resistant to technology adoption -- how are you overcoming technician resistance to changing their post-job routine, especially for older technicians?

8. What is your monetization model -- per technician subscription, per job transaction, a percentage of warranty revenue recovered, or some combination?

9. The founders have strong ML and systems engineering backgrounds from Microsoft and Arista Networks -- where does the field service domain expertise come from, and how much time have you spent embedded with technicians actually running service calls?

10. What is the path to building network intelligence that spans multiple contractors -- is cross-company diagnostic intelligence (failure patterns across all HVAC jobs on a specific model) part of the product vision, and how would you structure that data sharing?
