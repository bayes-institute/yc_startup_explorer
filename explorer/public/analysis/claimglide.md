# Investment Memo: ClaimGlide
**YC Batch:** W26 | **Stage:** Pre-Seed | **Location:** Seattle, WA | **Team Size:** 1

---

## 1. Executive Summary

ClaimGlide is an AI-powered prior authorization automation platform for private medical practices. Founded in 2025 and part of YC's Winter 2026 batch, ClaimGlide automates the end-to-end prior-authorization (prior-auth) process -- historically one of the most time-consuming and revenue-constraining administrative burdens in healthcare -- claiming to do so cheaper and more accurately than current manual or semi-automated solutions. The company is at the very earliest stage: single founder, no disclosed funding or customers, and no public product launch yet. The investment thesis rests entirely on founder-market fit, the structural severity of the prior-auth problem, and regulatory tailwinds from CMS electronic PA mandates, pending near-term traction data.

---

## 2. Problem

Prior authorization is a critical bottleneck in the US healthcare system:

- The American Medical Association estimates that physicians and their staff spend an average of 14+ hours per week per physician managing prior-auth requests.
- Denial rates on first submission run 10-20% across specialties, with each resubmission cycle adding days or weeks of delay and staff overhead.
- Private practices -- particularly those lacking the administrative scale of hospital systems -- bear the highest relative cost burden. Many employ dedicated staff solely to handle prior-auth workflows.
- Prior-auth denials and delays directly impair patient outcomes and practice revenue. Some practices write off procedures that cannot be authorized within patient tolerance windows.
- The total addressable cost of prior-auth administrative burden in the US is estimated at $31B annually, with private practices being the most underserved segment.

---

## 3. Solution & Product

ClaimGlide claims to automate the entire end-to-end prior-authorization process for private practices, delivering higher acceptance rates and faster authorization times than current manual processes, at lower cost.

Based on available information, the core product likely includes:

- **Automated submission:** Electronic prior-auth requests generated from EHR/clinical data and submitted to payers via API or portal automation.
- **Status tracking:** Real-time monitoring of auth status across payer portals, with automated follow-up on pending or stalled requests.
- **Denial management:** AI-driven identification of denial reasons and automated appeal generation with clinically appropriate supporting documentation.
- **Acceptance rate optimization:** Machine learning on submission outcomes to optimize documentation strategy per payer and procedure type.

The positioning emphasizes that ClaimGlide increases revenue for private practices by increasing prior-auth acceptance rate and speed to authorization -- a value proposition that ties directly to measurable practice revenue, making the ROI calculation straightforward for buyers.

---

## 4. Market Opportunity

The prior authorization market is large and structurally underserved:

- There are approximately 230,000 private medical practices in the US, the core addressable segment.
- The revenue cycle management (RCM) market is valued at $240B+ in total, with prior authorization automation representing a $3-5B serviceable addressable market for software solutions.
- Regulatory tailwinds are strong: CMS finalized rules in 2024 requiring payers to implement electronic prior authorization APIs by January 2027, dramatically lowering the technical barrier to automated submissions.
- The shift from manual to electronic prior-auth is a structural market transition -- analogous to the shift from paper to electronic claims -- that creates a window for software-native solutions to displace legacy RCM vendors.
- Private practices are an ideal initial beachhead: high pain intensity, lower IT complexity than hospital systems, faster sales cycles, and strong willingness to pay for solutions with demonstrable revenue lift.

---

## 5. Business Model & Monetization

ClaimGlide's pricing model is not disclosed, but the logical structures for healthcare RCM automation are:

- **Per-auth fee:** A transaction-based model where ClaimGlide charges per authorization request submitted or approved. Aligns incentives with practice outcomes.
- **Percentage of recovered revenue:** A success-fee model where ClaimGlide takes a percentage of incremental revenue recovered vs. the practice's baseline.
- **Monthly SaaS subscription:** Per-provider or per-seat subscription for platform access, potentially tiered by volume.

The most compelling model for this category is per-auth pricing or a hybrid subscription plus per-auth, as it directly aligns ClaimGlide's revenue with delivered value and simplifies the ROI calculation for practice buyers. Gross margins could be very high (80%+) if the product is software-driven rather than labor-augmented.

---

## 6. Traction & Validation

**Publicly known:**
- YC W26 acceptance -- the strongest available signal of idea and founder quality at this stage.
- Group Partner: Jared Friedman (YC Partner, serial founder and tech investor) -- suggests strong YC institutional support.

**Gaps / Unknowns:**
- No disclosed customers, revenue, or pilots.
- No product launch on YC platform or elsewhere.
- Single founder, team size of 1 -- pre-team formation stage.
- No news coverage or external validation.

At W26, it is expected that most companies are pre-revenue or very early revenue. The key diligence question is whether ClaimGlide has any paying pilot customers or LOIs from practices, and how quickly the founder can close first contracts given the regulatory and compliance complexity of healthcare sales.

---

## 7. Team Assessment

- **Nami Lindquist (Founder & CEO):** Penn M&T (Jerome Fisher Program in Management and Technology) undergraduate. Based in Bellevue, WA -- the Seattle/Bellevue healthcare technology corridor.

Penn M&T is a highly selective dual-degree program combining Wharton (business) and Penn Engineering, producing analytically rigorous founders with both technical and commercial foundations.

**Strengths:** Strong academic pedigree, analytically capable, presumably high-energy with ability to execute rapidly in the YC environment.

**Key concern:** Solo founder with no disclosed prior healthcare industry experience. Healthcare sales requires deep domain knowledge, regulatory literacy (HIPAA, AMA CPT coding, payer-specific auth requirements), and clinical credibility. Whether Nami has clinical, RCM, or payer experience is the most important unknown in this memo.

---

## 8. Competitive Landscape

| Competitor | Positioning | ClaimGlide Differentiation |
|---|---|---|
| Waystar / Availity | Established clearinghouse + RCM | Clearinghouse incumbents lack AI-native prior-auth specialization |
| Cohere Health | AI prior-auth for payers (not providers) | ClaimGlide serves the provider side exclusively |
| Infinitus / Notable | AI for healthcare admin tasks broadly | ClaimGlide is prior-auth specialized |
| Legacy EHR vendors (Epic, Athena) | Prior-auth modules within EHR suite | Typically inferior UX, not AI-native, locked to EHR ecosystem |
| Rhyme (formerly Olive AI subset) | Electronic prior-auth platform | Direct competitor -- differentiation unclear without product details |

The prior-auth automation space has attracted meaningful venture capital. The key differentiation question for ClaimGlide is whether its AI approach delivers meaningfully better acceptance rates and faster turnaround than incumbent RCM vendors and newer entrants -- and whether it can demonstrate that advantage with verifiable outcome data.

---

## 9. Key Risks

1. **Solo founder risk:** Healthcare is a domain where execution speed requires a team. A solo technical founder building B2B healthcare software faces extreme bandwidth constraints across product, sales, compliance, and customer success.
2. **Domain knowledge gap:** Without disclosed healthcare experience, the risk that the product misunderstands payer-specific workflows or authorization decision logic is significant.
3. **Healthcare sales cycles:** Private practices are faster than hospitals but still require procurement processes, HIPAA BAA execution, EHR integration validation, and often physician champion buy-in. Sales cycles of 30-90 days are realistic.
4. **Regulatory and compliance complexity:** HIPAA compliance, PHI handling, payer connectivity agreements, and evolving CMS regulations create overhead that disproportionately burdens early-stage teams.
5. **Competitor funding:** Well-funded incumbents (Waystar, Availity) and newer entrants (Cohere, Rhyme) have capital to respond aggressively to new entrants.
6. **Payer relationship dependency:** Authorization outcomes depend on payer cooperation. If payers restrict API access or require accreditation for automated submission, ClaimGlide's technical approach may require significant rework.

---

## 10. Investment Thesis

The bull case for ClaimGlide rests on structural market timing and problem severity: prior authorization is a $31B pain point with regulatory tailwinds (CMS electronic PA mandates) forcing market infrastructure modernization precisely when AI-native automation becomes technically viable. The private practice segment is the highest-pain, most accessible beachhead, with clear ROI quantification.

If Nami has deep domain insight (from a clinical background, a prior healthtech role, or a family member in practice management) that explains why she chose this problem, and if she can move quickly to signing 3-5 pilot practices in Q1-Q2 2026, the setup is compelling. The YC W26 stamp and Jared Friedman's involvement provide meaningful validation.

The bear case is a solo non-clinical founder building in a complex regulated domain with no disclosed traction -- a high-risk configuration where execution challenges compound quickly.

---

## 11. Conclusion & Recommendation

**Verdict: High-Risk Watch -- requires founder and traction diligence**

ClaimGlide addresses a real, large, and structurally underserved problem at an advantageous moment in the regulatory cycle. The YC W26 batch membership is a meaningful signal. However, at this stage the investment case is almost entirely dependent on (a) the founder's undisclosed domain insight and (b) speed to initial customer traction. This is a company to watch closely through YC Demo Day and the 90-day post-batch period. If Nami closes 3-5 paying pilot practices with measurable acceptance rate improvements, the investment case strengthens substantially.

---

## 10 Founder Questions

1. What is your personal connection to the prior authorization problem -- do you have clinical, RCM, or payer experience that informed this thesis, or did you arrive here through research?

2. Do you currently have any paying customers, pilots, or signed LOIs from private practices? If so, what do early outcomes look like on acceptance rate and turnaround time?

3. How does ClaimGlide connect to payers -- direct API integration, clearinghouse, or RPA/portal automation? How does your approach scale across payers with different technical infrastructure?

4. What is your EHR integration strategy, and how do you handle PHI in compliance with HIPAA?

5. What is your pricing model and your target economics per practice per month?

6. Who is your target buyer at a private practice -- the physician, the practice manager, or a dedicated billing/RCM staff member -- and how long is the typical sales cycle?

7. The CMS electronic prior-auth mandate (effective January 2027) is a tailwind, but it also means larger incumbents are actively building in this space. What is your timeline to reach defensible scale before the mandate accelerates competitive entry?

8. How do you think about the build-vs-partner question for EHR integrations? Athena, Epic, and Modernizing Medicine all have marketplace programs -- are you pursuing those channels?

9. As a solo founder, what is your plan for team formation -- are you actively recruiting a co-founder or key hires, and what roles are most critical in the next 6 months?

10. What does success look like at 12 months post-YC -- customer count, ARR, and what specific product or market milestone would make you raise-ready?
