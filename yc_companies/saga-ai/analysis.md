# Investment Memo: Saga AI

**Batch:** W24 | **Stage:** Early/Seed | **Location:** San Francisco, CA | **Team:** 2 | **Status:** Active

---

## 1. Executive Summary

Saga AI deploys AI agents that automate the back office of healthcare patient access â€” processing referrals, faxes, prior authorizations, eligibility checks, and intake documentation directly within existing EHR systems. Founded in 2024 by Jenica Zhong, a Harvard-trained mathematician and former Palantir product manager, Saga has built a HIPAA-compliant, SOC 2 Type II certified platform that goes live in under a month without replacing existing EHR infrastructure. The company is attacking one of healthcare's most chronic pain points: administrative overhead in patient access that drowns staff in paper, delays care, and drives burnout. The platform's reasoning-first architecture â€” reading unstructured documents and acting inside the EHR rather than creating parallel digital forms â€” represents a genuine technical differentiation in a large and under-automated market.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2024 |
| YC Batch | Winter 2024 |
| Headquarters | San Francisco, CA |
| Team Size | 2 |
| Primary Market | Healthcare patient access and back office |
| Compliance | HIPAA, SOC 2 Type II, BAA included |
| EHR Integration | Real-time, live writes back to EHR |
| Time to Deploy | Under one month |
| YC Partner | Jared Friedman |
| Website | usesaga.ai |

Saga's agents handle the most labor-intensive, repetitive work in patient access: reading unstructured documents (faxes, referrals, PDFs, handwritten notes), extracting structured information, and completing tasks inside the EHR. The company has evolved from an earlier product (Tile, an AI SQL notebook) to a focused healthcare vertical â€” a pivot that reflects founder learning and market responsiveness.

---

## 3. Problem

Healthcare's administrative burden is well-documented and worsening:

- **Referral and fax processing:** The average hospital receives hundreds of faxes daily. Patient access teams manually read, classify, and act on each document â€” a process that is slow, error-prone, and expensive.
- **Prior authorization delays:** Prior auth denials and delays are a leading cause of delayed care. Manual processing is the norm; automation has significantly lagged.
- **Staff capacity constraints:** Patient access staff cannot scale to meet demand. Burnout is high; turnover is frequent.
- **EHR friction:** Most automation tools create digital forms but stop short of completing work inside the EHR â€” leaving the last mile to humans.
- **Revenue impact:** Delayed or incorrect eligibility checks and prior auths result in claim denials and write-offs that directly reduce practice revenue.

The back office has been described as "underwater" â€” a characterization that resonates with clinical operations leaders who see their teams overwhelmed by administrative work that never stops.

---

## 4. Solution

Saga deploys AI agents that:

1. **Read anything** â€” faxes, referrals, PDFs, portal exports, handwritten documents â€” extracting key facts in structured, verified form
2. **Reason against the full chart** â€” each task opens with a live pull of the complete patient record (history, medications, insurance, prior auths, care gaps) so the agent has context, not just a document
3. **Act inside the EHR** â€” the agents complete work (filing to chart, submitting prior auths, updating eligibility) directly in the existing system, not in a sidecar tool
4. **Govern with humans** â€” high-priority or sensitive items route to a review inbox for human sign-off; every resolved task feeds back into protocols so the agent improves over time

The platform is HIPAA-compliant, SOC 2 Type II certified, and includes a BAA â€” removing the most common procurement barrier in healthcare. The live-in-under-a-month, no-rip-and-replace value proposition reduces switching risk and shortens sales cycles relative to full EHR replacement projects.

---

## 5. Market Opportunity

| Segment | Data Point |
|---|---|
| US healthcare administrative spend | ~$1 trillion annually (McKinsey) |
| Administrative waste from manual processes | ~$265 billion (CAQH) |
| US physician practices | ~230,000 |
| US hospitals | ~6,100 |
| ACOs | ~1,000+ |
| Prior auth transactions annually | ~1 billion |

Patient access automation is a large and growing segment of healthcare IT. The total addressable market for revenue cycle and patient access automation software is estimated in the tens of billions of dollars. Even capturing a fraction of the workflow automation spend across health systems and large group practices represents a substantial revenue opportunity. At a per-seat or per-transaction pricing model, Saga can expand within accounts as it proves ROI on each additional workflow automated.

---

## 6. Business Model and Unit Economics

Saga's pricing model is not publicly disclosed, but the likely architecture is one of:
- **Per-seat/per-FTE displaced** â€” pricing anchored to staff headcount reduction
- **Per-transaction/per-workflow** â€” usage-based, scaling with volume of referrals, auths, and records processed
- **Platform fee plus usage** â€” base contract for EHR integration plus consumption pricing for agent runs

Healthcare software companies with EHR-native integrations typically command premium pricing and multi-year contracts. The SOC 2 and HIPAA compliance infrastructure creates a durable moat and justifies higher ACVs. The platform's website shows live agent run counts (2,400+ runs, 3.1M tokens) suggesting early live customer deployments generating measurable volume.

---

## 7. Traction and Milestones

- **Live product with real workloads:** Website displays live agent run metrics (2.4K runs, 3.1M tokens processed, 98.7% success rate) indicating active customer deployments
- **Full compliance stack:** HIPAA, SOC 2 Type II, and BAA â€” substantial infrastructure for a 2-person team to have achieved
- **EHR integration live:** Real-time read/write to EHR systems is a technically hard integration; having it live is a meaningful milestone
- **Sub-1-minute average processing time** displayed (1.2m avg) â€” a performance metric that clinical operations teams will benchmark
- **Previous product launch (Tile):** Company launched an earlier product (AI SQL notebook) through YC before pivoting â€” showing founder adaptability

The team is small (2 people) and the company is newly founded (2024), so revenue metrics are likely pre-scale. The technical depth and compliance posture suggest the founders are building for enterprise healthcare, not consumer.

---

## 8. Team Assessment

**Jenica Zhong â€” Co-founder and CEO**

Zhong brings an unusual combination of technical rigor and enterprise product experience. At Palantir for four years, she led product on Foundry (big data platform), TITAN (tactical intelligence), and Gotham (AI-assisted defense decisions) â€” all complex, high-stakes data products with demanding enterprise clients. Her Harvard math background (specializing in differential topology) provides analytical depth. She is also a math olympian, marathon runner, and nationally recognized oil painter â€” a founder profile that suggests high baseline capability and drive.

The key risk is the absence of a disclosed co-founder with healthcare domain expertise or a clinical operations background. Building for healthcare's operational culture requires understanding the workflow rhythms of patient access coordinators, coders, and medical directors â€” expertise that Zhong's Palantir background partially approximates but does not fully replicate.

The company's pivot from Tile (data apps) to Saga (healthcare agents) warrants scrutiny â€” specifically, whether the pivot reflects genuine market insight or opportunistic repositioning.

---

## 9. Competitive Landscape

| Competitor | Approach | Weakness vs. Saga |
|---|---|---|
| Thoughtful AI | RPA-based prior auth | Less flexible; rule-based rather than LLM-native |
| Olive AI | Broad automation suite (wound down) | Cautionary tale on over-expansion |
| Waystar / Availity | Revenue cycle clearinghouse | Not agent-based; transactional, not reasoning |
| Notable Health | Patient engagement AI | Front-of-funnel focused; less back-office depth |
| Ambience Healthcare | Clinical documentation AI | Ambient note-taking vs. operational back office |
| Manual / status quo | Staff-based processing | Expensive, slow, error-prone |

Saga's differentiation lies in the reasoning layer â€” the ability to read unstructured documents, reason against the full patient chart, and take action inside the EHR â€” rather than just digitizing forms. This positions it above basic RPA and below full revenue cycle management suites, in a space that remains relatively un-dominated.

---

## 10. Key Risks

1. **Tiny team:** Two people building for complex healthcare enterprise is a significant capacity constraint. Hiring is the single most critical operational risk.
2. **Pivot history:** Moving from Tile to Saga raises questions about product-market fit conviction. Investors should probe how deeply the founders understand healthcare operations.
3. **EHR partnership risk:** Real-time EHR integration is technically and contractually complex. Epic, Cerner/Oracle Health, and athenahealth control the integration rails and can impose constraints on third-party agents.
4. **Compliance as table stakes:** HIPAA and SOC 2 are now expected in healthcare software; they reduce risk but do not differentiate on their own.
5. **Sales cycle length:** Enterprise health system sales cycles are 6-18 months. A 2-person team will struggle to run multiple concurrent enterprise deals while also building product.
6. **Liability and hallucination risk:** If an agent files an incorrect prior auth or misclassifies a referral, the downstream clinical and financial consequences are severe.
7. **Incumbent response:** Large RCM vendors (Waystar, Change Healthcare) have distribution advantages and could replicate agent features.

---

## 11. Investment Thesis and Recommendation

**Thesis:** Healthcare's administrative crisis is structural, expensive, and worsening. Patient access is the specific front line where the pain is most acute and the automation opportunity is clearest. Saga is building a technically sophisticated, compliance-first platform that acts inside existing EHR workflows rather than creating parallel systems â€” a genuine architectural advantage. Jenica Zhong's Palantir background gives her experience managing complex, high-stakes data products for demanding enterprise clients, a relevant preparation for healthcare.

**Concerns:** The team is very small for the complexity of the market. The pivot from Tile to Saga is worth interrogating. EHR integration dependencies and healthcare sales cycles are real friction points.

**Recommendation:** High interest. Saga is attacking the right problem with a technically credible approach and a founder with relevant enterprise experience. The key diligence question is whether Zhong has genuine healthcare network and domain depth, or whether she is approaching this as a technical problem without sufficient clinical operations grounding. If she can demonstrate early customer engagement and retention, this is a compelling seed-stage bet.

---

## 10 Questions for the Founder

1. What drove the pivot from Tile (AI SQL notebook) to Saga AI in healthcare â€” was this a genuine insight from customer conversations or an opportunistic repositioning toward a hot market?
2. Who are your current customers, and what do their contracts look like â€” ACV, commitment length, and what workflow did you start with?
3. The website shows live agent runs (2.4K runs, 98.7% success). How do you define a successful run, and what happens when an agent fails or produces an incorrect output?
4. Which EHR systems are you integrated with today, and how did you get those integrations â€” direct API access, FHIR endpoints, or RPA-layer workarounds?
5. What is your liability position when an agent makes an error that affects patient care or a claim submission?
6. How does your governance model work in practice â€” who reviews flagged items, and how do you prevent review queues from becoming the new bottleneck?
7. You are currently a 2-person team. What are your next three hires, and what does your recruiting pipeline look like?
8. Healthcare enterprise sales cycles are long. How are you funding the business through that cycle â€” do you have signed contracts with any health systems or ACOs yet?
9. What is your pricing model, and how does it compare to the cost of the FTE time you are replacing?
10. Who are the specific clinical operations leaders (CMOs, VP Patient Access, Revenue Cycle Directors) who are championing your product inside health systems, and what does their champion profile look like?
