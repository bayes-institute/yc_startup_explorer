# Morphik — VC Investment Memo

**Batch:** P25 (Spring 2025)
**Stage:** Pre-seed / YC
**Team:** 2 founders
**Location:** San Francisco, CA
**Website:** https://morphik.ai
**Category:** B2B Healthcare AI / AI Workers for Long-Term Care Operations

---

## 1. Industry Reality and Underlying Pain

Skilled Nursing Facilities (SNFs) and Senior Living communities operate on margins of 1-3% on average — thinner than most restaurant businesses — while carrying enormous administrative burden. The typical 100-bed skilled nursing facility employs one to three billing specialists, a collections team, an accounts payable function, and multiple nurses who spend 40-60% of their shift on documentation rather than patient care.

The back-office of long-term care is a documentation and billing challenge by design: Medicare and Medicaid billing requires precise coding, MDS assessments, care plan documentation, and authorization tracking. Accounts payable involves dozens of vendor relationships across pharmaceuticals, dietary, housekeeping, and medical supplies — all manually reconciled. Collections on resident account balances in a population where many residents transition to Medicaid mid-stay involves constant follow-up across payers with different claims windows and adjudication timelines.

Net Operating Income (NOI) in this sector is directly impacted by billing accuracy (missed charges), collections lag (days outstanding), and administrative labor cost — all three of which are acute and underserved by existing software.

---

## 2. Why This Problem Deserves a Company Now

Long-term care is one of the last major healthcare verticals to be meaningfully penetrated by AI automation. Three forces create the current timing:

**Workforce crisis:** The post-COVID shortage of nursing and administrative staff in SNFs has not resolved. The American Health Care Association estimates 210,000 nursing home workers left the sector during the pandemic and have not returned. Operators are paying agency staff at 2-3x the cost of direct employees while maintaining the same documentation standards. The business case for AI administrative automation is stronger than at any prior point.

**Payer complexity at the breaking point:** The shift from fee-for-service to value-based care in Medicare Advantage has added documentation requirements without proportionally adding staff. SNFs now navigate Medicare Part A, Medicare Advantage (hundreds of plan variants), Medicaid (state-specific), commercial insurance, and private pay — often for the same resident across a stay. Manual billing for this complexity produces systematic underbilling and denial rates of 15-25%.

**AI capability maturity:** Document understanding, form extraction, and workflow automation have reached the quality threshold to handle specific document types in long-term care (UB-04 claims, 835 remittance files, MDS 3.0 assessments, care plans, physician orders) with high accuracy. Prior AI generations were too brittle for unstructured healthcare documents.

---

## 3. What Customers Did Before

SNF and senior living operators historically managed administrative operations through:

- **Legacy EHR and billing systems:** PointClickCare, MatrixCare, and American HealthTech are the dominant platforms. These systems record data but do not automate the labor-intensive steps around that data (prior authorization follow-up, denial management, collections calls, AP reconciliation).
- **Outsourced billing services:** Third-party medical billing companies handling claims submission and follow-up. Typical cost: 4-8% of collections. Operators give up control and visibility for overhead reduction.
- **Manual nursing documentation:** RNs and LPNs spending 30-60 minutes per shift on care plan updates, MDS entries, and incident reports — direct patient care capacity converted to paperwork.
- **Internal collections staff:** Full-time or part-time staff making phone calls and sending letters to pursue outstanding balances from Medicaid pending residents, private-pay families, and insurance carriers.
- **Manual AP processing:** Paper invoices and PDF statements matched against purchase orders and receiving logs by accounts payable staff.

The common thread: high-cost human labor performing repetitive, rule-based tasks with low creative content and high error rates under volume pressure.

---

## 4. Product Mechanics

Morphik positions its offering as "AI workers" — autonomous software agents that handle specific administrative workflows end-to-end rather than AI tools that assist human workers in performing those workflows:

**Accounts Payable Automation:** Ingests vendor invoices (PDF, email, EDI), extracts line items, matches against purchase orders and receiving records, flags discrepancies, routes for exception handling only, and posts approved invoices.

**Billing and Collections:** Automates claim generation from clinical documentation, tracks prior authorization status, manages denial workflows (identifies denial reason, prepares appeal, resubmits), and pursues outstanding account balances through automated follow-up sequences.

**Nursing Administrative Work:** Reduces the documentation burden on clinical staff by automating routine record entries, care plan updates triggered by clinical events, and MDS data population from existing clinical notes.

The technical foundation is Morphik's open-source multimodal RAG system — a knowledge retrieval architecture that handles complex document types including diagrams, tables, and handwritten notes. This was Morphik's original product (launched as "open-source multimodal RAG that works on technical docs") and is now applied to the specific document universe of long-term care.

---

## 5. Key Wedge and Differentiation

**Domain specificity creates compounding accuracy advantages.** Generic AI document tools fail on healthcare billing because they are not trained on UB-04 forms, Medicaid state plan amendments, or MDS 3.0 terminology. Morphik's RAG foundation applied specifically to SNF document types produces higher accuracy and fewer exceptions requiring human resolution.

**AI workers versus AI assistants.** The market positioning as "workers" (autonomous execution) rather than "assistants" (human-in-the-loop) implies a different cost model (paying for outcomes rather than licenses) and a different ROI calculation (headcount reduction rather than efficiency improvement). This is a harder product promise but a dramatically larger value capture if delivered.

**NOI as the unit of measure.** Positioning around NOI improvement rather than individual task efficiency aligns with the CFO and CEO buying center in SNF organizations, who think about margin rather than FTE productivity.

**Open-source community as distribution.** The GitHub-published Morphik Core creates developer awareness and trust. Enterprise buyers in healthcare are increasingly comfortable with open-core vendors, and open-source publication accelerates pilot-to-production timelines by allowing technical evaluation without sales gatekeeping.

---

## 6. Customer Profile

**Primary:** Regional SNF operators and senior living management companies with 5-50 facilities. Large enough to have meaningful administrative cost burdens, small enough to lack internal IT resources to build custom automation. CFO or COO is the primary economic buyer; Director of Billing or Director of Nursing is the champion.

**Secondary:** National SNF chains (Genesis, Ensign Group, Brookdale) with hundreds of facilities. Higher ACV potential but longer sales cycles and more complex IT integration requirements.

**Tertiary:** Individual facility operators (1-3 buildings) who feel administrative burden acutely but have lower absolute spend capacity.

The ICP is an operator who has already experienced the pain of agency staffing costs for administrative roles and is actively looking for alternatives to headcount. Willingness to adopt AI workers is highest among operators already stretched by the nursing shortage.

---

## 7. Business Model and Pricing

As an AI workers product in healthcare operations, pricing likely follows one of two models: subscription SaaS (per-facility or per-seat monthly fee, tiered by facility size or workflow count) or outcome-based (percentage of collections improvement, cost-per-claim, or cost-per-processed-document). Given early stage, pricing is likely custom and contract-based with a sales-assisted motion. Healthcare procurement cycles are 3-6 months in SNF organizations of meaningful scale due to IT security review, HIPAA BAA requirements, and EHR integration validation.

Healthcare AI companies at this stage typically target $50K-$200K ACV for multi-facility operator agreements, scaling with workflow count and facility volume.

---

## 8. Competitive Landscape

| Category | Companies | Morphik Position |
|---|---|---|
| Healthcare AI broad | Notable, Abridge, Nuance (Microsoft) | Primarily clinical documentation; not SNF back-office |
| SNF-specific EHR | PointClickCare, MatrixCare | Transaction systems; not AI automation |
| Revenue Cycle Management | nThrive, Waystar, Olive AI | Hospital-focused; SNF is underserved relative to acute care |
| AP Automation | Tipalti, Bill.com | Horizontal; no SNF-specific knowledge or compliance layer |
| AI Workers horizontal | Cognition, Harvey, Lexi | General; lack SNF regulatory and document expertise |

Morphik's strongest moat is the SNF-specific document corpus and the regulatory knowledge embedded in its workflows. The long-term care sector is systematically underserved by AI vendors relative to acute care — the economics are less attractive per-facility but the aggregate market (15,000+ SNFs in the US alone) is substantial.

---

## 9. Expansion Path

**Near-term:** Establish 5-10 SNF operator reference customers, demonstrate NOI improvement metrics (reduction in denied claims, reduction in days-outstanding, reduction in AP processing time), and build the sales playbook around those metrics.

**12-24 months:** Expand from SNF to adjacent settings: Assisted Living, Memory Care, Home Health, and Hospice. These settings share significant administrative and regulatory overlap with SNFs but are currently served by different software vendors with similar gaps.

**24-36 months:** Expand from administrative workflows into clinical documentation reduction — the largest single labor cost in long-term care. AI workers that autonomously complete MDS assessments, care plan updates, and incident documentation from clinical data have tens of billions of dollars in annual labor cost as the addressable efficiency pool.

**Long-term:** Become the operating system for long-term care back-office operations — the platform through which all administrative AI workers for SNFs are deployed, monitored, and managed.

---

## 10. What Is Missing from Public Data

- Revenue, paying customer count, and which specific workflows are live versus in development
- The pivot story: Morphik launched as an open-source RAG tool for technical documents and is now described as healthcare-specific. When did the pivot happen, what drove it, and how much of the open-source community translated to healthcare GTM?
- HIPAA compliance status: handling resident billing and clinical data requires Business Associate Agreements with covered entities — whether this is fully implemented or in progress is critical for enterprise sales
- EHR integration depth: whether Morphik integrates natively with PointClickCare and MatrixCare or requires separate data pipelines
- Whether the two founders have any direct experience in healthcare operations or are approaching the domain cold
- How Adityavardhan's MongoDB database algorithms background and Arnav's Amazon Robotics experience specifically map to the SNF problem

---

## 11. Founder Interview Questions

1. You launched as an open-source multimodal RAG platform for technical documents, and you are now described as AI workers for skilled nursing and senior living. Walk me through the pivot decision: what did you learn from the RAG product, who was using it, and why did you choose SNF specifically as the vertical?

2. What does your HIPAA compliance posture look like today — do you have signed BAAs with your current customers, have you completed a SOC 2 Type II audit or are you in process, and how are you handling PHI storage and access controls?

3. Your open-source Morphik Core has a GitHub presence. Is the IP behind your SNF-specific AI workers open-source or proprietary, and how does the open-source community strategy interact with your enterprise healthcare go-to-market?

4. AP automation, billing and collections, and nursing admin work are three distinct workflows with very different data sources, integration points, and regulatory requirements. Which one are you deepest in today, which has produced the clearest customer results, and which is most aspirational?

5. How does Morphik integrate with PointClickCare and MatrixCare today — is it a native integration, an API connector, or are you working with data exports from these systems? What is the IT burden on the operator for deployment?

6. You have two paying customers noted in your description. What are their facility counts, what workflows are live, and what specific NOI improvement have they measured so far?

7. Arnav — you describe dropping out of Cornell after experiencing "terrible RAG and enterprise search" at Amazon Robotics. How does that experience specifically inform the SNF problem, and what was the turning point where you saw that SNF operations had the same document-intelligence gap?

8. Long-term care billing involves navigating Medicare Part A, Medicare Advantage (hundreds of plan variants), state Medicaid, and private pay — often for the same resident over a single stay. Which payer types does your billing automation handle today, and what is the roadmap for full payer coverage?

9. The long-term care sector has historically been resistant to technology adoption due to operator financial distress, IT staff limitations, and regulatory conservatism. What is your onboarding model — who at the operator deploys and manages Morphik, and what does a successful 90-day implementation look like?

10. You are competing for budget against agency staffing costs (which operators are already paying at 2-3x the rate of direct employees). How do you price Morphik relative to the specific FTE cost of a billing specialist or AP coordinator at a typical 100-bed SNF, and what does the payback period look like on a per-workflow basis?
