# Investment Memo: Gleam (gleam)
**YC Batch:** S23 | **Stage:** Seed | **Location:** San Francisco, CA | **Founded:** 2023

---

## 1. Industry Reality and Underlying Pain

Clinical research sites are the operational backbone of pharmaceutical development. They recruit and manage trial participants, collect clinical data, and ensure that sponsor-mandated protocols are followed -- all under the scrutiny of FDA regulatory requirements. At the center of their data workflow sits the Electronic Data Capture (EDC) system: the sponsor-defined database into which every data point from every patient visit must be entered, validated, and reconciled. EDC data entry is a significant operational burden. A clinical research coordinator (CRC) -- typically a nurse or research professional -- spends an estimated 30-50% of their working hours on data entry: transcribing values from source documents (paper charts, EHR printouts, lab reports, imaging reports) into the EDC field by field.

This manual transcription is not only time-consuming; it is error-prone. Data entry errors require query resolution between the site and the sponsor's data management team, generating back-and-forth that can delay trial timelines. Simultaneously, CRCs are undersupplied relative to the volume of trials being run -- research site staff turnover is high, and new staff require months of training to become proficient with a given trial's protocol and its corresponding EDC system. The bottleneck compounds across the 10,000+ research sites in the US and tens of thousands globally.

---

## 2. Why This Problem Deserves a Company Now

The confluence of two AI capabilities makes this the right moment. First, document understanding models (OCR combined with structured data extraction via LLMs) can now reliably extract structured values from semi-structured source documents -- lab reports, vital signs sheets, physician notes -- with accuracy sufficient to meet the high standards of clinical trial data integrity requirements. Second, browser automation and UI control technology has matured to the point where an AI can interact with EDC interfaces (which are web-based and largely standardized across a few vendors) without requiring formal API integrations -- a critical requirement given that EDC vendors do not expose APIs for third-party data entry.

---

## 3. What Customers Did Before

Before Gleam, research sites addressed data entry burden through: (a) CRC manual entry -- reading source documents and typing values into the EDC field by field, which remains the dominant workflow; (b) site monitors (CRAs) -- sponsor-employed or CRO-employed clinical research associates who review data quality and catch errors, but do not perform entry; (c) dedicated data entry staff at larger sites -- sites with high trial volume sometimes hire separate data entry personnel; (d) EDC vendor built-in eCOA or eSource tools -- some sponsors mandate electronic source capture that bypasses manual entry, but this requires device provisioning and is far from universal; (e) basic copy-paste from digital source documents where available. None of these approaches fundamentally eliminate the transcription burden.

---

## 4. Product Mechanics

Gleam positions as super-smart data entry that moves data from any source document to any EDC system, faster than ever, with full traceability.

Key mechanics:
- **Source-agnostic ingestion:** Gleam can read from paper-based source documents (via OCR), digital PDFs, EHR printouts, or any electronic source format -- the 'any source' positioning is critical.
- **EDC-agnostic output:** The company claims compatibility with any EDC without requiring complex installation or zero integrations -- this implies browser automation/UI scripting rather than direct API access.
- **Full traceability:** In clinical research, every data point requires an audit trail -- who entered what, when, and from what source. Gleam's traceability claim is essential for regulatory compliance; without it, the data would not meet 21 CFR Part 11 or ICH E6 GCP requirements.
- **No complex installation:** Deployment as a browser extension or overlay reduces the barrier to adoption at individual research sites.
- **CRC focus:** The product is designed to get coordinators back to care -- restoring CRC time from administrative work to participant-facing activities.

The value proposition maps directly to unit economics: if a CRC spends 50% of a $60,000-$80,000/year salary on data entry, a tool that saves 40% of that time is worth $12,000-$16,000 per year per coordinator in labor cost. Gleam can plausibly price at $5,000-$10,000 per site per year and represent a compelling ROI.

---

## 5. Key Wedge and Differentiation

The wedge is the zero-integration approach. Research sites cannot modify EDC systems -- those are sponsor-controlled. They cannot install software on sponsor-mandated systems. Any solution that requires integration work triggers a multi-stakeholder approval process that could take 12-24 months. Gleam's claim that it works with no complex installation and zero integrations is the unlock -- it positions the product as a site tool, not a sponsor tool, installed and paid for by the site to accelerate its own operations.

The traceability layer is the regulatory compliance moat. Building a data entry tool that satisfies FDA Part 11 audit trail requirements is technically non-trivial and creates a qualification hurdle that generic automation tools (UiPath, Zapier) cannot easily clear for clinical use.

---

## 6. Customer Profile

**Primary buyer:** Research site leadership -- the Principal Investigator (PI), Site Director, or Research Coordinator Manager at clinical research sites. These range from academic medical center research offices to dedicated commercial research site organizations (RSOs) and independent site networks.

**Secondary buyer:** Site Management Organizations (SMOs) that operate networks of research sites -- companies like Velocity Clinical Research, Javara, or Sarah Cannon Research Institute -- where a single purchasing decision scales to dozens of sites.

The economic case for the site is clear: CRC time is expensive and scarce; data entry is a known pain point; FDA compliance cannot be compromised. The risk aversion inherent in the clinical research community means the sales process requires demonstrating regulatory compliance before a site will commit.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Likely model is a per-site monthly or annual subscription, potentially tiered by number of active trials or number of CRC seats. Market benchmarks suggest the right range is $500-$2,000/month per site ($6,000-$24,000/year), representing a small fraction of the CRC labor savings while remaining accessible for sites with 2-5 active trials. For large RSO networks (20-100 sites), enterprise contracts at $50,000-$500,000/year become plausible.

The business model benefits from secular tailwinds: the number of active clinical trials has grown year-over-year, and outsourcing of research operations to independent sites (rather than academic medical centers) is increasing, creating more price-sensitive buyers who need operational leverage.

---

## 8. Competitive Landscape

- **Veeva Vault CTMS / Medidata Rave / Oracle Clinical One:** Dominant EDC and clinical trial management system vendors. They are the systems Gleam enters data into, not competitors -- the question is whether they build data entry automation natively. To date, none have prioritized site-facing data entry automation.
- **Castor / REDCap / OpenClinica:** Smaller or academic-focused EDC platforms with some automation features, but primarily builder-of-forms, not filler-of-forms.
- **UiPath / Automation Anywhere:** RPA platforms that could theoretically automate EDC data entry but require extensive custom development, IT infrastructure, and have no clinical-specific traceability layer.
- **Florence Healthcare:** Manages research documents and regulatory binders -- complementary rather than directly competitive.
- **Emergence of similar startups:** The market is early; a few startups (Datavant, TriNetX) address adjacent data problems (data sharing, real-world data) but not the specific EDC data entry workflow.

The competitive landscape is currently favorable: no well-funded, widely adopted solution addresses exactly this workflow.

---

## 9. Expansion Path

**Near-term:** Expand the source document library (additional lab report formats, EHR export formats, imaging report templates) to increase the percentage of a site's data entry work that Gleam can handle.

**Medium-term:** Move from individual site sales to SMO and site network sales, where a single enterprise contract scales to 20-100 sites. This is the distribution leverage point.

**Long-term:** The data and workflow layer that Gleam occupies -- between source documents and EDC -- is an increasingly valuable position as the industry debates eSource and decentralized trials. Gleam could expand into: (a) eSource capture, serving as the source capture system for sites that want to eliminate paper; (b) protocol deviation detection, since Gleam reads source documents alongside EDC requirements and has visibility into data that does not match protocol-mandated windows or required labs; (c) site performance analytics, where aggregate data entry patterns surface operational efficiency insights for site directors and sponsors. The ultimate vision is the operating system for site data operations.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** Zero public data on current ARR, number of paying sites, or growth trajectory. With one founder listed and founded in 2023, the question is whether the company has reached commercial scale.
- **Regulatory validation:** Has Gleam's traceability layer been reviewed by FDA or subjected to a GCP inspection at a customer site? The regulatory compliance claim requires external validation, not just internal assertion.
- **EDC compatibility breadth:** Which specific EDC systems work today -- Medidata Rave, Oracle InForm, Veeva Vault CDMS, Castor? EDC market is concentrated but not monolithic.
- **Accuracy in production:** What is the real-world accuracy of field extraction from source documents, and what is the process when Gleam makes an error (which in clinical trials triggers a data correction that requires documentation)?
- **Founder background:** Oliver Keh's bio is sparse. Does he have clinical research domain experience, or is he approaching this as a technical founder? Domain credibility matters for selling to research site directors and PIs.
- **Competitive timing:** Given the attractiveness of the problem, are there funded competitors approaching the same wedge from different angles?

---

## 11. Founder Interview Questions

1. Walk me through the technical architecture of how Gleam interacts with EDC systems -- is it browser automation, and how do you handle EDC UI changes when vendors update their platforms?
2. Has any site using Gleam been through an FDA audit or sponsor monitoring visit, and how was the traceability documentation reviewed?
3. What is your current accuracy rate on source-document-to-EDC transcription across different document types, and what happens when the system makes an error?
4. How many paying research sites are currently using Gleam, and what are the typical trial types and therapeutic areas represented?
5. The regulatory environment for software in clinical research is complex -- have you engaged FDA or a regulatory consultant to assess whether Gleam's use as a data entry tool triggers any SaMD classification?
6. With a team of four, what are the primary bottlenecks to growth -- is it sales capacity, product breadth, or regulatory validation?
7. Site Management Organizations represent significant distribution leverage -- have you signed any SMO-level agreements, and what is the sales cycle compared to individual sites?
8. How do sponsors react when they learn a site is using a third-party tool to enter data into their EDC -- have any sponsors explicitly prohibited or approved Gleam's use?
9. What does your product roadmap look like beyond faster data entry -- are you thinking about protocol deviation detection, eSource, or site analytics?
10. Oliver, what is your background in clinical research specifically, and how did you come to this problem -- what gave you conviction that this was the right moment to build this?
