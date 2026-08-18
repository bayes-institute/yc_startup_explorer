# Pharos -- Investment Memo

**Company:** Pharos
**Website:** https://pharos.health/
**Batch:** S24 (Summer 2024)
**Stage:** Seed ($5M led by Felicis Ventures, with Moxxie and General Catalyst)
**Team:** 5 (San Francisco)
**Sector:** Healthcare AI / Hospital Quality Management

---

## 1. Industry Reality and Underlying Pain

Hospital quality management is a regulatory and operational obligation that generates almost no direct revenue but carries enormous liability. Every US hospital must submit data to clinical registries (ACC, STS, NSQIP, and dozens of others), satisfy CMS quality reporting mandates, and maintain an internal quality improvement (QI) infrastructure to avoid costly penalties and accreditation risk.

The pain is mechanical: the data needed for these reports lives in unstructured clinical notes, discharge summaries, operative reports, and nursing documentation scattered across the EHR. Converting those narratives into structured data points -- a process called chart abstraction -- requires trained clinical staff to read records manually, extract specific facts, and enter them into registry software. A mid-size hospital system may employ dozens of nurse abstractors doing nothing but this. Industry estimates put the cost at roughly $10-15 per chart, and a single registry submission can require hundreds of data elements per case across thousands of patients annually.

The problem has three compounding layers: (1) labor cost is high and growing as clinical staff wages rise, (2) abstractors are a bottleneck that delays feedback loops that could prevent future harm, and (3) the retrospective nature of most reporting means that by the time a quality problem is spotted, patients have already been harmed.

---

## 2. Why This Problem Deserves a Company Now

Clinical NLP has existed for decades, but large language models crossed a threshold in 2023-2024 that earlier rule-based and ML systems never reached: they can reliably extract complex, context-dependent clinical facts from free-form text at near-human accuracy. Pharos claims human-level abstraction performance on the messiest medical data (presented at CMSS 2025), which is the first credible assertion of this kind for general-purpose registry abstraction.

EHR interoperability has also improved materially through USCDI and FHIR mandates, meaning Pharos can now ingest data from more hospital systems without custom integrations. The regulatory environment is moving toward AI: engagement with CMS at the Healthcare Leadership Council on AI in quality reporting signals a permissive regulatory posture. Staffing shortages make the labor-substitution story immediately compelling to hospital CFOs.

---

## 3. What Customers Did Before

Hospitals historically had three options: (1) hire and train in-house nurse abstractors, (2) outsource abstraction to specialist vendors (Ciox, Veradigm, Iodine Software, nThrive), or (3) use registry vendor tools with limited semi-automated extraction. None are satisfying. In-house teams are expensive and hard to scale. Outsourcing vendors are also expensive and introduce data-sharing complexity. Semi-automated tools require significant human review. Most hospitals used a blend of all three, with the human abstractor as the irreducible element. The result was a cost center absorbing millions in labor for outputs that arrived weeks or months after the care events they described.

---

## 4. Product Mechanics

Pharos connects to hospital source systems (EHR, ADT, lab systems) through integration connectors supporting standard interfaces (HL7, FHIR). The AI reads unstructured clinical documentation and extracts structured facts required by specific registry schemas or QI project definitions. Outputs feed directly into registry submission pipelines and a monitoring dashboard that lets quality and risk teams see where avoidable harm events are occurring in near-real time rather than on a quarterly reporting lag.

The core technical asset is a clinical abstraction model tuned for messy, real-world hospital data -- operative notes, nursing narratives, physician free text -- rather than clean structured datasets. The CMSS 2025 presentation on human-level performance is a meaningful technical and market signal: registry organizations are engaging with Pharos accuracy claims, which is a prerequisite for hospitals to trust AI-generated registry submissions.

Security is enterprise-grade: SOC 2 Type 2 certified and HIPAA compliant. Investors include Felicis Ventures, Moxxie, and General Catalyst.

---

## 5. Key Wedge and Differentiation

The wedge is registry automation with provable accuracy. Registry submissions are auditable -- errors carry financial penalties and damage public quality scorecards -- so hospitals need a vendor that can demonstrate accuracy empirically, not just claim it. The CMSS 2025 presentation is an early moat-builder: professional society validation of accuracy benchmarks makes it harder for a competitor to simply claim equivalent performance.

The second differentiator is real-time monitoring. Legacy abstraction is retrospective by design. Pharos architecture enables ongoing surveillance of quality metrics, shifting the product from a reporting tool (cost center) to a patient safety tool (clinical value proposition). This reframing expands willingness to pay and elevates the internal sponsor from a quality director to CMO or CNO level.

Felicis and General Catalyst as co-investors bring healthcare system network access that would take years to build cold.

---

## 6. Customer Profile

Primary buyers are hospital quality and patient safety departments at acute care hospitals and health systems. The economic buyer is typically the VP of Quality, Chief Quality Officer, or CMO. The department has a clearly defined mandate (registry submissions, Joint Commission accreditation, CMS program compliance) and a quantifiable labor cost that Pharos directly offsets.

Target accounts are mid-size to large hospitals (200+ beds) with meaningful registry submission volumes. Academic medical centers and large regional health systems are the highest-value initial targets because they submit to multiple registries simultaneously and have the data infrastructure to integrate with Pharos. Community hospitals are a longer-term expansion opportunity, likely through GPO or EHR vendor channel relationships.

---

## 7. Business Model and Pricing

No public pricing. The model is almost certainly SaaS with per-registry or per-case pricing, potentially alongside an implementation fee. The value anchor is labor displacement: if Pharos automates work costing a hospital $500K-2M per year in abstractor salaries and vendor fees, a contract worth $150K-600K annually represents a strong ROI with high retention. Enterprise SaaS with annual contracts and EHR integration lock-in implies healthy gross margins (80%+) and strong net revenue retention as hospitals add registries and expand monitoring use cases.

The $5M seed round suggests early-stage ARR and a capital-efficient go-to-market through direct hospital sales. The Felicis/General Catalyst involvement is consistent with early but credible customer traction.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Iodine Software** -- AI-assisted clinical documentation and CDI; focused on coding/billing rather than quality registries
- **Veradigm (Allscripts)** -- Legacy abstraction outsourcing and registry software; not AI-native
- **Ciox Health (Datavant)** -- HIM and abstraction services; not AI-native
- **Wolters Kluwer** -- Clinical decision support adjacent; not abstraction
- **EHR vendors (Epic, Oracle Health)** -- Building embedded analytics but not registry-grade abstraction AI

The most important competitive dynamic is that EHR vendors are the incumbent data owners and have natural expansion paths into this market. Epic (Cogito analytics, Best Practice Advisories) could extend to registry abstraction. The risk is Epic building this internally or acquiring a competitor. Pharos defense is speed of specialized model development and the professional society validation a general-purpose EHR vendor cannot replicate quickly.

---

## 9. Expansion Path

1. **Horizontal registry expansion** -- Start with one registry (e.g., NSQIP or ACC) and expand to the full portfolio a hospital submits to. Each registry is incremental revenue with minimal additional CAC since the integration is already live.
2. **Real-time QI monitoring** -- Move from reporting to surveillance; monitor adherence to care protocols (sepsis bundles, VTE prophylaxis, falls prevention) in real time, triggering alerts rather than retrospective reports.
3. **Incident review automation** -- Automate root cause analysis documentation for adverse events and near-misses submitted to risk management.
4. **Payer and ACO quality reporting** -- HEDIS measures, Star ratings, and value-based care contract quality metrics use similar abstraction logic and represent a large adjacent market.
5. **CMS direct reporting infrastructure** -- Longer-term play if CMS moves toward AI-mediated quality reporting at a federal level.

---

## 10. What Is Missing from Public Data

- **Actual customer count and ARR** -- The public narrative mentions the seed round and investors but no revenue or customer metrics.
- **Abstraction accuracy benchmark details** -- Human-level is the claim; specific F1 scores, registry schemas tested, and failure mode characterization are not public.
- **Go-to-market motion** -- Whether Pharos sells directly to hospitals or through EHR-aligned channels is unclear. Hospital quality contracts typically take 6-18 months to close.
- **Registry organization relationships** -- Whether professional societies (ACC, STS, ACS) are formally endorsing or piloting the product is unknown.
- **EHR vendor competitive response** -- Whether Epic or Oracle Health has signaled intent to build competing functionality.

---

## 11. Founder Interview Questions

1. What is your current ARR or MRR, and how many hospitals are paying customers vs. pilots? What is the average contract value?
2. Walk me through the CMSS 2025 accuracy benchmark: which registry schemas were tested, what was the methodology, and what does human-level mean in terms of F1 or concordance metrics on held-out validation sets?
3. How long does a typical hospital implementation take from contract signature to live data extraction, and what are the main integration bottlenecks?
4. What is your go-to-market motion -- direct sales, EHR channel, registry organization partnerships -- and what does a typical sales cycle look like in terms of time and stakeholders?
5. Have any EHR vendors (Epic, Oracle Health) approached you about partnership or acquisition, and what is your defense if they decide to build competitive abstraction functionality natively?
6. How do you handle cases where the AI makes an abstraction error that gets submitted to a registry and later audited? What is the liability posture and error remediation workflow?
7. Which registry represents your first wedge, and why? What is the land-and-expand motion to additional registries within the same health system?
8. The real-time QI monitoring product implies an alerting and workflow layer that hospitals need to act on. Who owns that workflow inside the hospital and how does Pharos fit into existing patient safety huddle infrastructure?
9. Felix background is heavily quantitative (JP Morgan, vital.io) and Matthew comes from marketplace software. How did you build clinical credibility with hospital quality officers and what does the clinical advisory structure look like?
10. What would you use a Series A ($15-25M) to build, and what milestones in the next 18 months would make that raise inevitable rather than discretionary?
