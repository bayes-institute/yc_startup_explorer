# Harbor — Investment Memo

**Batch:** P26 (Spring 2026) | **Founded:** 2025 | **Location:** San Francisco | **Team:** 3 | **Stage:** Pre-Seed / Seed

---

## 1. Industry Reality and Underlying Pain

Clinical trials are the longest, most expensive, and most regulated step in the development of every new drug and medical device. They consume approximately 45% of all new drug and device development spend — a figure that maps to hundreds of billions of dollars annually across an $82 billion contract research organization (CRO) market plus direct sponsor spend. The core activities that absorb this cost — study design and database build, data capture, query management, source verification, monitoring, and database lock — are carried out by large teams of clinical research associates, data managers, and project managers at legacy CROs.

The operational inefficiency is systemic. A standard electronic data capture (EDC) system build — turning a clinical protocol into a validated database with case report forms and source documents — takes 8-12 weeks at most legacy vendors. That delay is not inherent to the technical work; it reflects manual processes, sequential reviews, and organizational handoffs at organizations that have never rebuilt their workflows around software automation. Once the study is live, site staff manually transcribe data from paper source documents into the EDC, a process that is error-prone, slow, and inconsistent across sites. Monitoring visits — required to verify that site data matches source records — are conducted in person or remotely by CRAs who spend the majority of their time on travel and administrative tasks rather than on actual data review.

The consequences are measurable: delayed time to first patient dosed, slow data visibility for interim analyses, high query rates from manual transcription errors, and a monitoring cost structure that scales linearly with the number of sites and subjects.

---

## 2. Why This Problem Deserves a Company Now

Three conditions converged to make Harbor viable now rather than five years ago.

**Foundation models can now read and parse complex medical documents reliably.** The ability to ingest a clinical protocol PDF and automatically generate validated CRFs and source document templates was not technically feasible at production quality before the 2023-2024 generation of large language models. The same applies to automated source data extraction: AI can now read a lab report or clinic note and extract the relevant data points with sufficient accuracy to reduce transcription time by 90%.

**The regulatory environment has been clarified.** The FDA issued guidance on computer software as a medical device and on the use of AI in regulated contexts. There is now enough clarity that a well-architected AI system can be built to meet 21 CFR Part 11 requirements (electronic records and signatures), HIPAA, and sponsor IT security requirements.

**Sponsor economics are under pressure.** The biotech funding environment of 2022-2024 forced smaller sponsors to demand faster, cheaper trial execution. The legacy CRO model of large fixed-cost teams does not serve this market. AI-native execution that compresses timelines and reduces headcount per trial is a compelling value proposition precisely when sponsors are cost-conscious.

---

## 3. What Customers Did Before

Clinical trial data management has historically relied on:

- **Legacy EDC systems (Medidata Rave, Oracle InForm, Veeva Vault EDC):** Market-dominant platforms with deep regulatory pedigree but slow database build cycles, poor UX for site staff, and no native automation of data entry or monitoring. Database builds typically take 8-12 weeks and cost $50,000-$200,000+ depending on complexity.
- **Large CRO service teams:** Covance, ICON, Parexel, and others provide full-service trial execution using large teams of CRAs, data managers, and project managers. High cost, opaque pricing, and slow responsiveness. The CRO model was designed for the pharmaceutical industry of the 1990s.
- **Paper and hybrid source documents:** Many sites still use paper source documents, creating the transcription bottleneck that Harbor AI extraction targets.
- **In-person monitoring:** Monitoring visits require CRAs to fly to sites, spend two to three days reviewing records, and write trip reports — a model that drives CRO labor costs and limits monitoring frequency.

The net result is that sponsors accepted slow build timelines, manual transcription errors, and high CRO costs as the cost of doing business. Harbor is the first company to rebuild the system of record from the ground up with AI automation as a first-class design principle.

---

## 4. Product Mechanics

Harbor operates as both a software platform and a full-service CRO — a deliberate combination that creates network effects between the two.

**The Software Platform (EDC system of record):**
- **Magic Build:** Upload a clinical protocol PDF and Harbor automatically generates draft CRFs and source document templates. A build that takes competitors 8-12 weeks takes Harbor 9 days.
- **AI-powered data capture:** Sites upload source documents (lab reports, clinic notes, imaging records). Harbor AI extracts data points directly into the EDC, reducing transcription time by 90%. Each extraction carries a confidence score and clinical relevance flag.
- **Risk-based remote monitoring:** Instead of in-person visits, monitors review source documents and EDC data side-by-side from anywhere. The system scores data points for extraction confidence and flags discrepancies for targeted review.
- **Compliance by default:** 21 CFR Part 11 compliant with immutable audit trails, eSignatures, and role-based access controls. FDA, HIPAA, and sponsor IT requirements are enforced architecturally.

**The CRO Services layer:** Harbor has expanded from pure software into full-service trial execution, taking on project management, monitoring, data management, site coordination, and analysis — the same services legacy CROs provide — but delivered using its AI-native platform. The first CRO contract is valued at $1.93 million over three years.

---

## 5. Key Wedge and Differentiation

Harbor primary wedge is the EDC build speed and AI-native data automation.

The 9-day database build (vs. 8-12 weeks at competitors) is a dramatic, quantifiable improvement that any sponsor can evaluate immediately. For early-phase trials at biotech companies where speed to first patient matters enormously, this represents weeks saved off the critical path.

The AI extraction of source data is the second wedge. A 90% reduction in manual data entry changes the operational model for site staff, who go from spending hours entering data to spending minutes reviewing AI-extracted fields. Sites that experience this change do not want to go back to legacy EDC workflows.

The CRO services layer is the expansion moat. If Harbor is already the system of record for the study data, it is positioned to take over the monitoring, data management, and statistical analysis workflows — expanding revenue from a software contract into a multi-year services contract while maintaining margins that legacy CROs cannot achieve.

Switching cost is high once a trial is in progress: changing the EDC system mid-study would require re-validation, data migration, and site retraining — a disruption that sponsors avoid at nearly any cost.

---

## 6. Customer Profile

**Primary buyer:** VP Clinical Operations, Clinical Data Manager, or CTO at early-to-mid stage biotech and medical device companies running Phase I-III clinical trials. Typically companies with 10-200 employees that are acutely sensitive to trial timelines and cost.

**Ideal initial profile:**
- Pre-IND to Phase II sponsor running 1-5 concurrent trials
- Has experienced the pain of a slow database build or high query rate from a legacy EDC vendor
- CEO or CMO directly involved in trial operations and cost-conscious about CRO spend
- Willing to work with a new vendor in exchange for meaningfully faster startup and lower cost

**Existing traction:** Seven trials on the software platform with $187k in contracted software revenue. One full CRO contract signed at $1.93 million over three years. This is a remarkable proof point for a company founded in 2025.

---

## 7. Business Model and Pricing

Harbor operates with a dual revenue model:

**Software (EDC) contracts:** Priced per study, likely structured as an upfront study setup fee plus a per-subject or per-site monthly fee. The $187k across seven trials suggests an average software contract size of roughly $25k-30k per trial, competitive against legacy vendors.

**CRO services contracts:** Full-service trial execution priced as a multi-year contract. The first contract at $1.93M over three years is a meaningful anchor, suggesting average annual CRO contract value in the $500k-700k range for this engagement.

The services contract margin is the key question. Legacy CROs operate at 15-25% EBITDA margins on large labor-heavy contracts. If Harbor AI automation reduces the labor cost to deliver equivalent services by 50%+, the margin profile could approach software margins — making the CRO business genuinely attractive rather than a low-margin services anchor.

The primary growth lever is CRO contract expansion rather than software subscription volume: the $1.93M CRO contract dwarfs the software revenue, illustrating that each sponsor relationship has multi-million-dollar revenue potential once trust is established.

---

## 8. Competitive Landscape

**Legacy EDC vendors (Medidata/Rave, Oracle InForm, Veeva Vault EDC):** Own the majority of large Phase III and commercial drug development studies. Extremely high switching cost within existing relationships but slow innovation and poor new customer experience. Harbor can win new trials at sponsors not yet committed to these platforms.

**Modern EDC startups (Castor, REDCap, OpenClinica):** Lower cost and easier to use than legacy EDC but have not built AI-native automation. Castor competes in the same early-phase segment as Harbor. None have replicated the AI-powered database build or source data extraction.

**Boutique CROs:** Hundreds of small and mid-size CROs compete on price and responsiveness for early-phase studies. They rely on the same legacy EDC platforms and manual processes as large CROs. Harbor AI cost structure should enable it to underprice boutique CROs while delivering faster timelines.

**Large CROs (Covance/LabCorp, ICON, Parexel, PRA):** Not a near-term competitive threat for the early-phase market Harbor is targeting. Become relevant if Harbor successfully moves upmarket into large Phase III studies.

**AI clinical trial platforms (Unlearn, Saama, Veeva AI):** These companies are applying AI to specific point problems in trial operations (synthetic control arms, data analytics) rather than rebuilding the system of record. They are potential customers or partners rather than direct competitors.

Harbor current differentiation: the only company that has rebuilt the EDC system of record natively on AI automation and then extended upward into CRO services using that system of record as the operational backbone.

---

## 9. Expansion Path

**Near-term (0-18 months):**
- Expand the study portfolio from 7 trials to 30+. Each new trial is both revenue and a training data set for improving Magic Build and AI extraction accuracy.
- Sign additional CRO contracts. The $1.93M anchor contract proves the model; the near-term goal is replicating that contract size with 5-10 additional sponsors.
- Expand service capabilities: site contracting and billing, subject engagement and retention, biostatistics, regulatory submissions preparation.

**Medium-term (18-48 months):**
- Move into Phase II-III studies, which are larger contracts but require deeper regulatory relationships and site network breadth.
- Build a site network: as Harbor runs more studies, it develops relationships with clinical sites that prefer Harbor EDC and AI tools. A preferred site network is a meaningful competitive advantage in CRO competition.
- International expansion: EU clinical trials are a large and growing market with equivalent complexity and pain.

**Long-term:**
- Full-stack clinical development organization: from protocol design through regulatory submission.
- Data network effects: as Harbor accumulates clinical trial data across therapeutic areas and trial phases, the models for query generation, anomaly detection, and protocol optimization improve continuously. Proprietary training data from validated clinical studies is a durable competitive asset.

---

## 10. What Is Missing from Public Data

- **Gross margin on CRO contracts:** The $1.93M CRO contract is disclosed but margin is not. If Harbor is staffing up significantly to deliver the CRO services, the margin could be low, undermining the thesis that AI automation makes the services business software-margin-like.
- **Trial types and complexity:** Which therapeutic areas and trial phases are the seven software contracts in? Complexity drives build time, query volume, and regulatory requirements.
- **Regulatory validation status:** Is the Harbor EDC system 21 CFR Part 11 validated? Has a regulatory authority reviewed or audited a study running on the platform? For Phase II and beyond, sponsors will require validation documentation.
- **Site network:** How many distinct clinical sites have run studies on Harbor? Site adoption is as important as sponsor adoption for scaling CRO services.
- **Competitive win/loss:** Against which EDC vendors and CROs is Harbor winning, and what does the typical decision process look like?
- **Burn rate and runway:** A team of 3 delivering $1.93M in CRO contracts implies significant hiring ahead. What is the current headcount plan and capital required to execute?

---

## 11. Founder Interview Questions

1. The $1.93M CRO contract is a remarkable early win for a 3-person team. What does the staffing plan look like to actually deliver that contract, and what is the gross margin you expect to generate after personnel and operating costs?

2. Your Magic Build engine generates CRFs and source documents from a protocol PDF in 9 days. What is the error rate on the AI-generated output, and what does the human validation and correction process look like before the database goes live?

3. Albert spent four years running clinical trials at Biolinq. Which specific operational pain points from that experience most directly shaped the Harbor product roadmap, and were any Biolinq collaborators or contacts early customers?

4. 21 CFR Part 11 validation requires documented evidence that the system operates as intended. Has the Harbor platform been through a formal validation process, and do you have the validation package (IQ/OQ/PQ documentation) that a sponsor IT or quality team would require?

5. Your AI extraction achieves a claimed 90% reduction in manual data entry. What is the current false extraction rate — cases where AI extracts incorrect data that passes human review — and what is the quality assurance process for catching those errors before database lock?

6. Large Phase III studies generate millions of data points across hundreds of sites and thousands of subjects. At what trial scale does Harbor current technology break down, and what is the engineering roadmap for scaling to late-stage studies?

7. The CRO market is dominated by relationships — sponsors typically stay with a CRO they trust across multiple programs. How are you building the sponsor relationships that turn a single trial into a multi-program partnership?

8. Regulatory agencies (FDA, EMA) have not yet inspected a study run on an AI-native EDC like Harbor. How are you preparing for the first regulatory inspection, and have you received informal guidance from the FDA on the use of AI extraction in data capture?

9. Nate built scalable software at Google and Ramp. Clinical trial software has compliance and validation requirements that are categorically different from consumer or fintech infrastructure. What has been the steepest learning curve on the technical side of building for GxP compliance?

10. If Harbor AI automation enables margins on CRO services that are 2-3x higher than legacy CROs, what prevents a legacy CRO from licensing your technology, building equivalent capabilities, or acquiring you rather than competing?
