# Metriport — Investment Memo

**Batch:** S22 | **Stage:** Early Growth | **Sector:** Healthcare Data Infrastructure / API | **Location:** San Francisco | **Team:** 26

---

## 1. Industry Reality and Underlying Pain

US healthcare data is structurally broken at the exchange layer. A patient who has seen a cardiologist in Boston, a primary care physician in Phoenix, and an urgent care clinic in Atlanta has three entirely separate medical records that cannot find each other. The physician treating that patient in a fourth city starts clinically blind. The typical workaround — calling previous facilities, waiting for faxes, and having clinical staff manually abstract hundreds of pages of unstructured documents — takes days to weeks, delays treatment decisions, and frequently produces an incomplete picture anyway.

The fragmentation is not an oversight. It is the accumulated result of decades of incentive misalignment: EHR vendors (Epic, Cerner, athena, eClinicalWorks) were built to lock in health systems, not to interoperate. Health Information Exchanges (HIEs) emerged to bridge gaps but proliferated into hundreds of regional, state, and national networks with inconsistent coverage, incompatible data models, and wildly different participation levels. The 21st Century Cures Act (2016, enforcement beginning 2021) outlawed information blocking and mandated FHIR APIs, but compliance has been slow and uneven. The technical and contractual work to connect to even a fraction of this ecosystem — national networks like Carequality and CommonWell, state HIEs, payer claims feeds, pharmacy networks, lab systems — is enormous, typically measured in years of engineering effort.

The downstream cost is concrete: improper treatment from incomplete medical histories, 30-day hospital readmissions from poor care coordination, missed preventive interventions, redundant testing, and malpractice exposure. For value-based care organizations bearing financial risk on patient outcomes, these gaps directly hit the income statement.

---

## 2. Why This Problem Deserves a Company Now

Several forces have converged since 2021 to make healthcare interoperability commercially tractable for the first time:

**Regulatory tailwind.** The 21st Century Cures Act information blocking prohibitions and ONC/CMS FHIR API mandates have forced EHR vendors to open their data. This creates a technical surface area that did not exist at scale five years ago.

**AI pull.** Clinical AI applications — prior authorization automation, risk stratification, documentation assistance, care gap identification — require longitudinal patient data at scale. Every AI health company is blocked by the same data access problem. Metriport becomes infrastructure for an entire layer of AI health applications.

**Digital health maturation.** The post-2020 telehealth boom created hundreds of digital health companies with genuinely distributed patient populations, none of whom can rely on a single EHR relationship for patient history. These companies are natural API customers.

**Open-source moment.** Healthcare has been famously resistant to third-party software on trust grounds. The open-source model reduces the evaluation friction that kills enterprise healthcare sales cycles.

---

## 3. What Customers Did Before

Before a solution like Metriport, a digital health company or care management organization faced an ugly menu of options:

- **Manual chart requests:** Designated staff calling prior facilities, triggering fax-based release of information, waiting 5 to 30 days per request, and paying human labor costs to abstract the results.
- **Point-to-point HL7 integrations:** Negotiating direct connections with individual health systems, each requiring separate legal agreements, technical mapping, and ongoing maintenance. A mid-sized care management company might spend 2-3 years and millions of dollars to establish coverage across a limited geography.
- **Single-network HIE access:** Joining Carequality or CommonWell directly — expensive, technically complex, and providing only partial coverage.
- **Health data aggregators:** Vendors like Health Gorilla or Particle Health offered partial API access to HIE data, but coverage gaps and data quality issues forced customers to layer on additional connections.
- **Patient-mediated data:** Relying on patients to recall and authorize access to their own records — unreliable and incomplete by design.

None of these approaches yielded the real-time, comprehensive, standardized longitudinal record that modern care coordination requires.

---

## 4. Product Mechanics

Metriport core product is a unified API that pulls from the full ecosystem simultaneously:

- **Data Sources:** National HIEs (Carequality, CommonWell), state and regional HIEs, ADT feeds from hospitals, EHR systems via FHIR APIs, pharmacy networks, and lab systems.
- **Normalization Engine:** Incoming data is standardized to FHIR R4 / USCDI format, deduplicated across sources (the same patient record often appears from multiple sources with slight variations), and enriched into a longitudinal patient record.
- **AI Clinical Summarization:** Raw FHIR bundles are processed through AI to produce structured clinical summaries — active medication lists, current conditions, recent lab results, allergy lists — reducing physician review burden from hours to minutes.
- **Real-Time Event Streaming:** ADT feeds deliver push notifications when a patient is admitted to a hospital, discharged, picks up a prescription, or has a new lab result. This enables proactive care coordination rather than retrospective record retrieval.
- **Bidirectional Exchange:** Metriport enables organizations to write net-new clinical information back to HIE networks and directly integrate with Epic, Cerner, athena, and eClinicalWorks.
- **Open-Source Core:** The platform code is publicly available on GitHub, allowing procurement and security teams to audit the implementation directly.

---

## 5. Key Wedge and Differentiation

**Single API, full ecosystem.** What would otherwise require 10-15 separate integration relationships collapses into one API key and one contract. Every new data source Metriport adds benefits all existing customers immediately — the value of each new connection compounds across the entire customer base.

**Open-source trust moat.** The open-source model is a structural differentiator in a trust-skeptical industry: health systems can inspect the code, run it in their own infrastructure, and verify data handling practices. This is not a strategy any well-funded proprietary competitor can replicate without fundamentally changing their business model.

**AI-powered summarization layer.** Raw FHIR data is technically accessible but clinically unusable without significant post-processing. Metriport AI summarization converts a 500-page document set into a structured, actionable clinical summary — creating direct clinician time savings that are easy to quantify and justify to buyers.

**Real-time event architecture.** Most competitors treat patient data as a static pull. Metriport ADT-based event streaming converts the product from a lookup tool to a continuous care coordination fabric. This distinction matters enormously for care transition management and 30-day readmission prevention, both of which are financially consequential under value-based care contracts.

---

## 6. Customer Profile

Primary buyers are B2B organizations that need patient data as operational infrastructure:

- **Digital health companies** that need patient history for their AI or clinical workflows: telehealth platforms, specialty care networks, remote patient monitoring companies.
- **Care management organizations** (ACOs, MSOs) operating under value-based care contracts with financial incentives tied to avoiding readmissions and closing care gaps.
- **Payer-adjacent entities** including utilization management and prior authorization automation companies that need claims and clinical data together.
- **Health tech infrastructure companies** building applications that require patient data as an input: EHR-integrated clinical AI, revenue cycle automation, real-world evidence platforms.

Secondary buyers would be health systems themselves that want better cross-network data access without building their own HIE integrations from scratch.

---

## 7. Business Model and Pricing

Public pricing is not disclosed. The likely model based on comparable API healthcare data businesses:

- **Per-patient query pricing:** Charged per patient record retrieval or per API call, most common for high-volume digital health customers.
- **Per-active-patient subscription:** Monthly per-patient-under-management fee, preferred by care management organizations with defined populations.
- **Enterprise contracts:** Annual commitments with volume tiers for health systems or large-scale care management programs.

The AI summarization layer and real-time event streaming likely command premium pricing above raw data retrieval, following the infrastructure playbook of monetizing value-add services on top of a commodity data layer.

---

## 8. Competitive Landscape

Health Gorilla is a direct HIE API aggregator but is proprietary, has narrower source coverage, and lacks AI summarization. Particle Health offers Carequality API access but is single-network and does not have bidirectional write capability or open-source positioning. 1upHealth focuses on FHIR aggregation and analytics but has less real-time event capability. Datavant serves a different use case — de-identified data linkage for research and pharma — not live clinical workflows. CommonWell and Carequality require significant engineering investment to join directly and are the networks Metriport sits on top of, not competitors in the traditional sense.

The competitive moat is the combination of breadth (multi-network aggregation), depth (AI summarization plus real-time events), and trust architecture (open-source). No direct competitor combines all three today.

---

## 9. Expansion Path

**Near-term:** Deepen clinical AI capabilities on top of the longitudinal record — automated risk stratification, care gap identification, readmission risk scoring. These are high-value products that justify significant price increases over raw data retrieval.

**Medium-term:** Payer-facing products. The same interoperability infrastructure that powers provider-facing care coordination is equally valuable for payers doing prospective risk adjustment, utilization management, and Stars quality improvement.

**Long-term:** Become the canonical healthcare data layer — the Plaid for medical records. If Metriport achieves sufficient coverage of patient lives, it becomes the de facto standard for healthcare data exchange, creating strong network effects: each new data source added benefits all customers, and each new customer adds data sharing capacity back to the network.

**International:** The NHS and comparable national health systems face related interoperability problems. FHIR is an international standard. A proven US API model can adapt internationally after the domestic market is established.

---

## 10. What Is Missing from Public Data

- **Revenue and growth metrics.** No ARR, growth rate, or unit economics are public. The 16 open job postings suggest active growth but not yet at scale.
- **Patient lives actually served.** The 300M+ individuals claim is an addressable coverage figure, not a customers-served figure. Unique patients queried per month is the operative metric.
- **Customer names and case studies.** The website references healthcare leaders but does not name them. Reference accounts would significantly de-risk the investment thesis.
- **Data quality and coverage metrics.** Breadth of source connectivity is not equivalent to completeness of any given patient record. Match rates, deduplication accuracy, and geographic coverage gaps are critical and undisclosed.
- **Regulatory and legal structure.** How Metriport structures HIPAA BAAs, Carequality and CommonWell participation agreements, and what legal liabilities it assumes as a data aggregator are important diligence items.
- **Gross margins.** Data access fees from HIE network participation can be significant. Understanding the unit economics of a patient query — cost to retrieve versus price charged — is essential for evaluating business model sustainability.

---

## 11. Founder Interview Questions

1. You describe coverage across 300M+ individuals — what is the actual patient match and retrieval success rate for a query against your network today, and what are the top three coverage gaps by data type or geography that you are actively working to close?

2. The open-source model is your stated trust differentiator — have you seen specific enterprise deals won directly because of open-source code availability, and what does the typical security and procurement review look like at a health system evaluating you?

3. Your real-time ADT event streaming is a significant differentiator from static query models — how many of your current customers are using the event-driven capability versus on-demand query, and which generates more revenue per customer?

4. Walk me through the unit economics of a patient query: what does it cost you to retrieve and process a record including data access fees, compute, and API costs, and what do you charge for it?

5. You support bidirectional data exchange back to Epic, Cerner, and athena — how many of your current customers are using the write capability, and what clinical use cases are actually driving demand for it?

6. What does the competitive dynamic look like with Particle Health and Health Gorilla in your active deal cycles — where do you win, where do you lose, and what is the deciding factor?

7. The 21st Century Cures Act information blocking rules are a tailwind, but EHR vendors have been creative in finding compliant workarounds. Where are you seeing the most resistance in data access, and how are you navigating it?

8. Your AI clinical summarization converts raw FHIR data into structured summaries — what models power this, what is the error or hallucination rate in production, and how do you manage liability if a summary influences a clinical decision incorrectly?

9. You have 26 employees and 16 open job postings — what are the three most critical roles you are hiring for, and what is the primary constraint to your growth today: sales capacity, data coverage breadth, or core platform technical work?

10. What is the milestone that creates irreversibility in this market — the point at which Metriport becomes the default healthcare data layer and a competitor cannot easily replicate your position — and how far are you from reaching it?
