# Investment Memo: Rimba

**Batch:** YC Spring 2025 (P25)
**Stage:** Pre-seed / Seed
**Founded:** 2024
**Team Size:** 4
**Location:** San Francisco, CA
**Website:** rimba.ai
**Tagline:** Streamlining Data Capture to Report Creation for Heavy Industries

---

## 1. Industry Reality and Underlying Pain

Heavy industrial operators -- renewable natural gas producers, oil and gas facilities, chemical plants, supply chain operators -- run on data that was never designed to talk to each other. A typical RNG facility has a PI historian or OSIsoft system logging process telemetry, a SCADA interface for supplemental readings, an ERP for procurement and financial data, SharePoint folders housing PDFs, email threads carrying delivery manifests and Sustainability Declarations, and a set of Excel models maintained by a compliance specialist who bridges it all manually. None of these systems communicate natively. The compliance specialist downloads from each, reconciles the columns, checks for gaps, and assembles a report -- often only realizing at month-end that data recorded in week two was out of range or missing entirely.

In regulated programs like the U.S. Renewable Fuel Standard (RFS), this latency is not merely inefficient -- it is financially material. RIN generation depends on an unbroken, validated record of process data. An anomaly discovered in month three cannot be retroactively remedied in the way it could have been on the day it occurred. Quality Assurance Plan (QAP) audit findings arrive months after the fact, by which point engineers have rotated responsibilities, logs have been partially reconstructed from memory, and the window for cost-effective correction has closed. The compliance record becomes a liability rather than an asset.

The problem is structural. Legacy systems were purpose-built for operations, not for cross-system compliance workflows. Integrating them requires custom connectors, API expertise that most industrial operators lack in-house, and ongoing maintenance as vendors update their systems. The alternative -- hiring more compliance staff or external consultants -- scales linearly with operational complexity and does not eliminate the latency.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make this the right moment:

**Regulatory expansion.** The U.S. has expanded RFS obligations and LCFS programs (California, Oregon, and several other states) are proliferating, adding compliance surface area to facilities already struggling with existing requirements. Each new program layer compounds the integration burden.

**The energy transition build-out.** Capital is flowing into RNG, green hydrogen, and other clean fuel infrastructure at unprecedented pace. New facilities are being commissioned rapidly and developers need compliance infrastructure from day one -- they are not inheriting legacy manual configurations. Greenfield operators are open to software-native compliance from the start.

**Mature AI document processing.** The capability to parse unstructured industrial documents -- PDFs, scanned scale tickets, Bills of Lading, Sustainability Declarations -- with schema-level accuracy has become commercially viable. Agentic OCR that self-corrects in real time now enables extraction quality that compliance teams can rely on for regulatory submissions. Until roughly 2023, document parsing error rates were too high for high-stakes regulated use cases.

---

## 3. What Customers Did Before

Before Rimba, compliance and operations teams at facilities like Morrow Renewables assembled compliance records through a fragmented multi-step process:

- Data extracted manually from SCADA and historian interfaces on periodic cycles (daily or weekly pulls)
- Secondary reconciliation performed in Excel, with analysts applying substitution methods for data gaps
- Documents uploaded to SharePoint or emailed to external consultants who ran the final calculations
- A weeks-long lag between data collection and compliance reporting meant issues were discovered retrospectively
- Month-end review was described internally as a multi-day forensic exercise to reconstruct what happened and why
- QAP audit findings arrived months after RIN generation, leaving minimal remediation options

There was no real-time alerting, no shared operational view across compliance, engineering, and management, and no automated document extraction. Each stakeholder maintained their own slice of the data picture.

---

## 4. Product Mechanics

Rimba is a compliance and operational intelligence platform built around a modular AI document and data processing pipeline:

**Parse:** Agentic OCR that reads documents as a human would -- capturing layout, structure, and contextual meaning with self-correction on edge cases. Works on scanned PDFs, digital forms, and multi-page industrial documents.

**Extract:** Pulls structured data from documents at schema-level precision. Handles invoice fields, scale tickets, financial disclosures, and Sustainability Declarations with defined output schemas.

**Edit / Fill:** Detects and populates blanks, tables, and form fields using data extracted from other documents. Eliminates copy-paste between systems. No pre-defined templates required.

**Reconcile:** Cross-matches data across documents -- supplier invoices against purchase orders, scale tickets against shipment manifests -- flagging discrepancies before they propagate into compliance records.

**Connect (Time-Series / SCADA Integration):** Integrates directly with data historians (PI, OSIsoft) and SCADA systems, maintaining continuous protocol-aware monitoring rather than batch-processing at month-end.

**Alert and Report:** Detects anomalies (missing data, out-of-range readings, flow variations, sensor dropouts) on the day they occur and routes structured notifications to compliance, engineering, and operations simultaneously. Auto-generates required compliance forms and audit documentation.

The workflow covers the full journey: ingest from fragmented sources, extract and reconcile data, monitor for compliance risk in real time, and auto-generate regulatory submissions.

---

## 5. Key Wedge and Differentiation

Rimba's differentiation is the combination of domain-specific compliance workflow knowledge with multi-source data integration at the industrial edge -- a combination that generic document processing tools cannot replicate.

The wedge is the RFS/LCFS compliance workflow for RNG facilities: a narrow, highly regulated, data-intensive use case where the cost of error is directly financial (invalid RINs have real dollar value) and alternatives are expensive consultants or overwhelmed internal staff. Winning in this niche gives Rimba:

- Deep connector integrations with historian and SCADA systems that no horizontal player has built
- Regulatory protocol knowledge embedded in the anomaly detection logic (what counts as a compliant reading, what triggers a substitution method)
- Audit-ready documentation trails that become switching costs as the compliance record accumulates
- Reference customers in a relationship-driven industry where credibility is prerequisite

The founder background as ex-head of compliance and ex-legal counsel for energy and mining supply chains is the moat in year one -- it drives the correct design of anomaly detection rules, the right integrations, and the vocabulary to sell to compliance specialists skeptical of software-first pitches.

---

## 6. Customer Profile

**Primary buyer:** Compliance managers and operations leads at RNG production facilities -- typically mid-to-large independent producers or subsidiaries of energy companies participating in the RFS program.

**Secondary buyer:** Project developers commissioning new RNG, LCFS, or other clean fuel facilities who need compliance infrastructure from day one.

**Tertiary expansion targets:** Oil and gas supply chain operators, chemical plants, and industrial facilities with analogous multi-system compliance reporting requirements.

Initial customer profile: 1-10 sites, RFS or LCFS participation, existing PI historian or SCADA infrastructure, a small compliance team (1-4 people) managing the process manually, and willingness to spend on compliance software given the financial stakes of RIN invalidation.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed, but the product architecture and customer profile suggest a SaaS subscription model priced per site or facility, likely in the range of $5,000-$30,000 per site per year depending on data volume, integration count, and programs covered. Additional professional services fees for custom integration setup are probable given the complexity of connecting to proprietary historian systems.

The economics favor a land-and-expand motion: win one facility of a multi-site operator, demonstrate compliance record quality improvement and audit cost reduction, then expand to remaining sites. Compliance software in regulated industries also tends toward high retention since switching means migrating an accumulated audit trail and re-implementing complex integrations.

---

## 8. Competitive Landscape

**Generic document processing platforms (ABBYY, Hyperscience, UiPath Document Understanding):** Capable of document extraction but lack domain-specific compliance logic, SCADA integrations, and RFS/LCFS regulatory knowledge. Require significant configuration and do not provide real-time monitoring or anomaly alerting.

**ERP vendors (SAP, Oracle):** Compliance modules designed for financial and procurement compliance, not operational data monitoring or RFS/LCFS credit generation. Integration with historian systems is typically out of scope.

**Industrial analytics platforms (Seeq, AspenTech, Aveva):** Strong in SCADA/historian visualization but not purpose-built for the compliance workflow. Operational optimization focus, not regulatory reporting.

**Compliance consultants and specialized firms:** The incumbent solution. Expensive, slow, and provides no real-time visibility. The comparison point that makes Rimba's value proposition most legible.

**Emerging vertical compliance SaaS:** Early-stage startups are beginning to address industrial compliance, but none appear to have Rimba's specific combination of document AI, historian integration, and RFS/LCFS protocol knowledge.

The market is largely greenfield for software-native solutions in RNG compliance. The main competitive risk is a larger industrial software vendor (Honeywell, Emerson, Aveva) deciding to build this capability, but their go-to-market cycles make rapid vertical entry unlikely in the near term.

---

## 9. Expansion Path

**Horizontal within RFS:** RFS covers not only RNG but also ethanol, biodiesel, and renewable diesel producers -- each with similar historian-to-compliance reporting workflows. Expanding into these feedstock categories multiplies TAM without changing core technology.

**Geographic expansion of LCFS-equivalent programs:** Washington state, Canada, and other jurisdictions implementing LCFS-equivalent programs represent new customer sets with near-identical technical requirements and the same structural data problem.

**Adjacent industrial compliance programs:** CEMS reporting for EPA compliance, ESG data collection for carbon disclosure frameworks (SEC climate rule, CDP, TCFD), and IRA supply chain traceability requirements all share the same underlying pattern: fragmented industrial data sources, regulatory reporting obligations, and high cost of error.

**Operator-side analytics:** Once Rimba holds the real-time operational data picture, it is positioned to expand into performance optimization recommendations -- predicting equipment degradation, flagging inefficient process configurations, and providing benchmarking across sites. This opens a second revenue layer beyond compliance.

---

## 10. What Is Missing from Public Data

- Revenue figures and ARR are not disclosed; the company is very early-stage (P25, founded 2024)
- The number of paying customers behind the "8+ sites deployed" figure is unclear -- could be two customers or eight separate relationships
- Pricing structure, ACV, and gross margin are unknown
- The depth and breadth of the SCADA/historian integration library is not detailed -- whether Rimba has built connectors to OSIsoft PI only or a broader set of historian vendors matters significantly for TAM
- Whether regulatory agencies (EPA, CARB) have formally recognized or validated Rimba-generated compliance records is unclear -- this kind of acceptance is a significant moat if true
- Competitive intelligence on who else is pitching into this specific RFS/LCFS SaaS gap is limited from public data

---

## 11. Founder Interview Questions

1. The compliance workflow is specific to RFS and LCFS programs -- when you talk to a biodiesel or ethanol producer rather than an RNG operator, how much of the product transfers without modification, and what does the incremental build look like?

2. Morrow Renewables is the featured case study. Walk me through the full sales cycle: who introduced you, who was the economic buyer, how long from first conversation to signed contract, and what was the price?

3. Your product monitors process data against RFS protocol requirements. To what degree have you encoded the actual RFS rule set versus relying on the customer compliance team to configure what counts as a valid reading?

4. Historian systems like OSIsoft PI are notoriously difficult to integrate -- they require site-specific configuration and often on-premise access. How have you solved the integration problem at the 8+ sites currently deployed, and what does that implementation timeline look like?

5. What is your current ARR, and what is the average ACV per site? What does net revenue retention look like for customers who have been live for more than six months?

6. The regulated compliance record Rimba generates -- has any customer used a Rimba-generated report in an actual QAP audit or regulatory submission? What was the outcome?

7. How do you think about the boundary between your product and the compliance consultants who currently do the human review? Are they becoming customers who use Rimba to serve their clients, or are they being displaced?

8. The founder background is deeply in compliance and legal -- what does the technical co-founding story look like? Who owns the engineering, and how was the data historian integration expertise developed?

9. Expanding from renewables into oil and gas or chemical compliance would significantly increase TAM, but those industries have different regulatory frameworks and entrenched software vendors. When do you pursue that expansion, and what is the sequencing logic?

10. YC has given you access to a network, but industrial energy sales are relationship-driven and often procurement-gated. What is your go-to-market strategy for reaching compliance leads at mid-sized RNG operators who are not plugged into the startup ecosystem?
