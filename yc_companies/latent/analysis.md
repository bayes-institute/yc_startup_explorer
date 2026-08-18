# Latent - VC Investment Memo

**Batch:** W23 | **Stage:** Series B+ (~$600M valuation as of March 2026) | **Location:** San Francisco, CA | **Team Size:** 50
**Sector:** AI / Healthcare / Enterprise | **Website:** latenthealth.com

---

## 1. Industry Reality and Underlying Pain

The US healthcare system loses an estimated $350 billion annually to administrative overhead, and a significant portion of that loss flows through the prior authorization (PA) process - the mechanism by which health insurers require providers to obtain approval before a patient can receive certain drugs, treatments, or procedures. Prior authorization for specialty and high-cost medications is among the most labor-intensive and consequential administrative processes in healthcare.

For a pharmacist or clinical staff member completing a PA for a specialty drug, the workflow involves manually reviewing the patient's EHR for relevant clinical history, extracting the right data points (diagnosis codes, prior therapy attempts, lab values, clinical notes), populating a payer-specific form, submitting electronically or by fax, and then following up on denials. A single PA can take 30-90 minutes of skilled clinical staff time. A hospital pharmacy may process hundreds of PAs per month.

The human cost compounds: highly trained pharmacists and clinical staff spend hours on administrative work instead of patient-facing care. Patients face delays - sometimes days or weeks - in receiving life-saving medications while paperwork is in transit. Denial rates for specialty drugs run 15-30%, and many denials are appealed and overturned, meaning a significant fraction of the work is done twice. This is the structural inefficiency Latent targets.

---

## 2. Why This Problem Deserves a Company Now

Prior authorization reform has been the subject of federal and state legislative attention for years (the Improving Seniors Timely Access to Care Act, CMS rules on PA timelines), but regulatory change has been slow. The administrative burden has grown, not shrunk, as specialty drug pipelines expanded and payer requirements multiplied.

The 2023-2025 window created the right technical foundation:

**EHR interoperability:** The 21st Century Cures Act mandated FHIR-based EHR data sharing, creating a standardized API layer through which Latent can pull patient records programmatically. Without EHR interoperability, the core product - surfacing the right clinical data from the chart - would require manual data entry.

**Medical LLM maturity:** Clinical NLP advanced rapidly. Models fine-tuned on medical text (EHR notes, clinical documentation) can now extract and classify clinical information with accuracy sufficient for a pharmacist to trust and sign off on, particularly for structured tasks like PA evidence extraction where the relevant criteria are well-defined.

**Hospital pharmacy growth motives:** Health systems are actively seeking to grow their specialty pharmacy programs as a high-margin revenue center. PA inefficiency is one of the primary operational bottlenecks preventing pharmacy programs from capturing more patient volume. Latent's framing - enterprise pharmacy intelligence - aligns with health system financial priorities, not just efficiency arguments.

---

## 3. What Customers Did Before

**Manual PA processing:** Clinical staff (pharmacists, PA technicians, nurses) manually pulled charts, extracted relevant data, and completed PA forms. At scale, health systems staffed dedicated PA teams. The labor cost was significant and the throughput was limited - each staff member could handle 8-15 PAs per day.

**Prior auth software (legacy):** Point solutions like Verata (acquired by Olive), Infinitus, and Waystar provided some automation - electronic submission to payer portals, status tracking - but did not address the clinical data extraction and evidence assembly step, which remained manual. These tools automated the logistics without automating the clinical judgment.

**Outsourced PA services:** Some health systems outsourced PA processing to BPO firms (offshore or domestic), accepting lower cost but also lower quality and slower turnaround. Outsourced staff had less clinical context and made more errors.

None of these approaches eliminated the core bottleneck: a trained clinician still needed to read the chart and assemble the evidence. Latent addresses this bottleneck directly.

---

## 4. Product Mechanics

Latent's platform is described as enterprise pharmacy intelligence built on a clinical agentic engine with four primary modules:

- **Identify:** Surfaces every patient who may be eligible for a specific therapy, drug program, or financial assistance - finding patients the pharmacy might have missed. This is a revenue-generation function, not just cost reduction.
- **Access:** Automates the prior authorization workflow - analyzing EHR records, extracting clinically relevant data (diagnosis codes, labs, treatment history, clinical notes), and assembling the evidence package needed for PA submission. Reduces the skilled labor time per PA significantly.
- **Capture:** Secures prescriptions - ensuring that approved medications actually get filled through the health system's own pharmacy rather than leaking to retail or specialty pharmacy competitors.
- **Engage:** Supports patients through the medication access journey - adherence reminders, financial assistance enrollment, copay support - reducing abandonment after authorization is obtained.

The system integrates natively with any EHR (Epic, Cerner, Meditech, etc.) via HL7 FHIR and proprietary connectors, giving it access to the clinical record without requiring manual data entry or chart access by staff.

A KLAS score of 94.5 - an independent rating based purely on customer feedback - is a strong external validation signal. KLAS scores in the 90s are rare and indicate high customer satisfaction in a category where enterprise software frequently disappoints.

---

## 5. Key Wedge and Differentiation

**EHR-native clinical extraction:** Latent's deepest technical differentiation is the ability to analyze unstructured EHR notes (physician notes, nursing assessments, lab reports) and extract clinically relevant evidence for PA criteria - not just pull structured data fields. PA criteria are written in clinical language; satisfying them requires understanding clinical reasoning. This is harder to build than it looks and has regulatory implications.

**Full-cycle pharmacy intelligence:** Most prior auth solutions are point solutions for a single workflow step. Latent's four-module architecture (Identify, Access, Capture, Engage) covers the full pharmacy revenue cycle. This positions Latent as a platform rather than a point solution, increasing ACV and switching costs.

**KLAS validation:** Independent third-party quality scores are rare in healthcare AI, where vendor claims are often unverifiable. A KLAS score of 94.5 is a hard-to-fake credibility signal that accelerates procurement conversations at conservative health system buyers.

**50+ health system customer base:** The enterprise sales moat in healthcare is real - procurement cycles are 6-18 months, involve multiple stakeholders (pharmacy leadership, IT, legal, compliance), and require careful reference checks. A 50+ health system customer base represents a significant accumulated sales motion that is not easily replicated.

**Repeat founder credibility:** Rishabh Jain is a repeat founder. Sri Somasundaram published AI research at ICML, ICLR, and Nature and was on the founding team of Hebbia (document AI for finance). The combination of operational and technical depth is rare.

---

## 6. Customer Profile

**Current:** 50+ leading US health systems. The Forbes coverage (March 2026) positions Latent as serving some of the country's largest health systems - regional academic medical centers, integrated delivery networks, and specialty pharmacy programs.

**Ideal customer:** A health system with a large specialty pharmacy program ($50M+ in specialty drug spend) that processes hundreds of PAs per month and has felt the staffing pressure as specialty drug volumes grew. The financial case is straightforward: if Latent reduces PA processing time by 70% and captures 15% more approved scripts, the ROI calculation is visible within 6 months.

**Decision-maker profile:** Chief Pharmacy Officer, VP of Pharmacy Operations, or Director of Specialty Pharmacy. Economic buyer is usually the CFO or COO, who approves the contract based on projected labor savings and revenue capture.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Enterprise healthcare SaaS in this segment typically follows one of several models:

- **Annual subscription:** Per-module or platform licensing fee, usually based on health system size (beds, pharmacy volume, or specialty drug spend).
- **Outcome-based pricing:** A portion of fee tied to measured outcomes - number of PAs completed, drugs authorized, revenue captured. Increasingly common in healthcare AI to align incentives with procurement risk tolerance.
- **Per-transaction:** Fee per PA submitted or per authorization obtained.

At a $600M valuation (March 2026, Forbes), implied ARR at typical healthcare SaaS multiples (8-15x) suggests a $40-75M ARR range. Team size of 50 with significant enterprise sales motion is consistent with this.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Cohere Health:** PA automation focused on musculoskeletal and behavioral health; raised significant venture capital; strong in non-pharmacy PA. Less focused on the specialty pharmacy revenue cycle.
- **Infinitus Systems:** AI voice agents for prior auth phone calls. Complementary rather than directly competitive to Latent's chart-extraction approach.
- **Verata (Olive):** Legacy PA automation, largely wound down after Olive's difficulties.
- **Waystar / Availity:** Clearinghouses with PA tracking and submission; large incumbents but limited AI-driven clinical extraction capability.

**Adjacent competitors:**
- **Epic / Cerner:** EHR vendors are building native PA automation capabilities. Epic's Payer Platform and Prior Authorization modules are in development. The risk is that as EHR vendors build PA automation natively, Latent's standalone integration layer becomes redundant for Epic shops.

**Key moat question:** Epic and Cerner collectively serve 85%+ of US hospital beds. If either builds PA automation that is good enough and bundled into existing contracts, it could compress Latent's addressable market to non-Epic/Cerner shops or hospitals that want best-of-breed rather than bundled solutions.

---

## 9. Expansion Path

**Near-term:** Deepen the four-module platform - capture and engage modules likely have lower penetration than access, representing upsell opportunity within existing accounts.

**Medium-term:** Expand into non-pharmacy PA workflows - medical prior auth (procedures, imaging, durable medical equipment) applies the same technical approach to a much larger volume of authorizations. The total PA market is 2+ billion requests per year across all payer types.

**International expansion:** The prior authorization burden is US-specific (most international markets do not use the same PA model), but analogous administrative workflows exist in other markets - formulary management, reimbursement approval, drug access programs in Europe and emerging markets.

**Data asset:** As Latent processes clinical data across 50+ health systems, they accumulate a proprietary dataset of PA outcomes, denial patterns, and payer behavior that could become a benchmark or analytics product sold back to health systems or to pharmaceutical manufacturers.

**Pharma manufacturer channel:** Drug manufacturers have strong incentives to help patients get through PA processes for their high-cost specialty drugs. A pharma-funded access program is a potential second revenue stream.

---

## 10. What Is Missing from Public Data

- Specific ARR, growth rate, and unit economics are not public. The $600M valuation implies significant scale, but the actual revenue figure is not confirmed.
- The KLAS score of 94.5 is a strong signal but the sample size of the underlying survey is unknown - KLAS often surveys a limited number of customers, and small samples can produce high scores with low statistical significance.
- Churn and expansion revenue dynamics are unknown. Healthcare enterprise SaaS often has high gross retention (switching costs are real) but whether Latent is expanding within accounts through additional modules is unclear.
- How Latent handles the clinical accuracy requirement: what is the false negative rate on PA evidence extraction, and what is the accountability framework when a PA is denied because the AI missed a relevant clinical note?
- The Epic/Cerner competitive risk is real but the timeline is uncertain. Whether large EHR vendors view Latent as an acquisition target or a competitive threat to neutralize is an important strategic variable.
- Regulatory exposure: the use of AI in prior authorization is increasingly subject to state laws and CMS rules. Any AI-based PA decision that could be construed as making coverage determinations triggers regulatory scrutiny.

---

## 11. Founder Interview Questions

1. Epic is building native prior authorization automation into their platform and serves 85% of US hospital beds. How do you think about that competitive risk specifically - is your value proposition strong enough to win against a bundled Epic feature, and what is your evidence from customer conversations?

2. Your KLAS score of 94.5 is impressive - how many health systems were surveyed for that score, and how has customer satisfaction evolved as you have grown from early adopters to 50+ systems?

3. What is your false negative rate on clinical evidence extraction - cases where the AI missed a relevant piece of chart documentation that a human pharmacist would have found - and how do you handle the liability exposure when a PA is denied as a result?

4. You describe the platform as covering Identify, Access, Capture, and Engage - what is the module penetration breakdown across your 50+ customers, and what does the upsell motion look like from single-module to full platform?

5. At a $600M valuation, you are a significant company. What is your current ARR and growth rate, and what are the primary drivers of growth - new health system logos, expansion within existing accounts, or both?

6. Healthcare AI is increasingly regulated: CMS has issued rules on PA timelines and algorithm transparency, and state legislatures are moving to restrict AI-driven coverage decisions. How does Latent's legal and regulatory positioning protect you from adverse regulatory changes?

7. Drug manufacturers have strong incentives to fund PA automation for their drugs. Have you explored a pharma manufacturer-funded access channel, and what are the conflicts of interest or regulatory concerns around that model?

8. Sri Somasundaram built language models for financial institutions at Hebbia before joining Latent. What specific model architecture choices came from that experience, and how does your clinical LLM differ from what a team building on top of GPT-4 would deploy?

9. Your website emphasizes without adding headcount - what is the actual FTE savings customers are realizing, and have you seen any pushback from clinical staff or pharmacy unions on AI-driven workflow changes?

10. What does your sales cycle look like end-to-end today - from first contact to signed contract - and how has that compressed (or expanded) as your reference customer base and KLAS score have grown?
