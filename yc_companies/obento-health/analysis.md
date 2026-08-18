# Obento Health â VC Investment Memo

**Batch:** S23 | **Stage:** Early (2-person team) | **Category:** B2B SaaS, MedTech, CRM, AI

---

## 1. Industry Reality and Underlying Pain

Medical device and medtech sales is one of the most documentation-heavy sales motions in existence. Field reps selling surgical implants, diagnostic equipment, endoscopes, or orthopedic hardware operate in a world utterly unlike enterprise software sales. Their office is a hospital corridor, an operating room suite, or a clinic waiting area. They carry samples in rolling cases, navigate credentialing systems, and must track hundreds of HCP (healthcare professional) relationships across hospital systems, group purchasing organizations, and individual physicians.

The CRM tools they are forced to use were designed for B2B software sales. Salesforce Health Cloud and Veeva CRM were built with pharma in mind. The medtech rep reality is different: they need to track not just call notes but procedural volume, case support logs, product trial outcomes, competitive rep sightings, and coverage territory nuances. When a rep exits a scrub-in at 7am, they are not sitting down to fill out a structured Salesforce form. They are rushing to the next hospital. Documentation piles up. Relationship intelligence is stored in memory or in a personal spreadsheet, not in the CRM. CRM data quality degrades. Managers cannot trust pipeline views. Reps resent the system.

The deeper pain: medtech companies spend enormous sums training reps on products and relationship skills, then lose much of the intelligence those reps generate because the documentation infrastructure is broken. When a rep leaves or moves territories, the institutional knowledge walks out the door.
## 2. Why This Problem Deserves a Company Now

Three converging forces make 2023-2025 the right moment for a purpose-built medtech CRM co-pilot.

First, LLM-quality voice transcription and structured data extraction now works well enough to convert a 90-second voice memo recorded in a parking lot into a properly formatted call log, follow-up task, and relationship update without the rep reviewing every word. The latency and accuracy thresholds that matter for field use have been crossed.

Second, the medtech industry is under increasing commercial pressure. Post-COVID procedure volume recovery has normalized, but the all-in cost of a field rep (salary, benefits, sample inventory, travel) runs $150K-$250K per year. Any technology that measurably increases productive selling time has a strong ROI case that a VP of Sales can approve.

Third, existing CRM vendors have not moved fast enough. Salesforce is adding AI copilot features to Health Cloud but they remain generic. Veeva is pharma-centric. No major player has done the deep medtech vertical build covering integration with hospital credentialing databases, case-support workflows, and the specific call planning logic for surgical specialties.

---

## 3. What Customers Did Before

Medtech reps have relied on a chaotic patchwork: verbal mental notes post-case, sporadic CRM entry done on Sunday evenings before Monday morning call reviews, shared Excel files for territory coverage tracking, and text chains with clinical support teams. CRM data is logged because management mandates it, not because reps derive value from the act of logging. Many reps maintain a parallel personal system of phone notes and spreadsheets as their true source of truth.

CRM adoption in medtech field sales has historically been low. One industry estimate puts meaningful CRM utilization at under 40% of logged activities. The rest is retroactively reconstructed or simply missing. Sales managers compensate by requiring weekly call reports, adding yet another documentation burden on top of the broken CRM.

---

## 4. Product Mechanics

Obento positions as a CRM co-pilot, sitting alongside rather than replacing the underlying CRM (most likely Salesforce or Veeva in enterprise accounts). The core loop appears to be:

- **Capture:** Rep captures a quick post-interaction voice note or quick form entry from mobile, timed for the moment they leave a hospital or clinic.
- **Structuring:** Obento uses AI to parse that raw input and populate the appropriate CRM fields — HCP visited, products discussed, next steps, competitive intelligence flagged — reducing documentation time significantly.
- **Personalization intelligence:** By aggregating prior interactions, Obento surfaces context before a rep next call: last discussion topics, physician preferences, outstanding follow-ups, and relevant publications for that specialty.
- **Manager reporting:** Aggregated pipeline and activity views that managers can trust because data quality is higher.

Given the website was not accessible at crawl time and the team is 2 people, the product is likely in early design-partner stage with a handful of medtech companies, probably mid-size device makers rather than Stryker or Medtronic initially.

---

## 5. Key Wedge and Differentiation

The wedge is healthcare-workflow specificity. Generic AI CRM tools do not understand the difference between a clinical evaluation visit and a case support visit, do not know that certain promotional materials require HCP consent documentation under PDMA/HIPAA, and do not structure data around medtech reporting cadences (quarterly territory review, procedure volume by IDN, pull-through from GPO contracts).

The founder brings direct credibility: Naxin Wang spent years at Verily Life Sciences, a Google-backed precision health company serving biopharma and medtech clients. She understands not only the sales workflow but also the compliance sensitivities, the data infrastructure expectations, and the purchasing dynamics of a medtech commercial organization. That domain depth is difficult for a generalist AI company to replicate quickly and is the primary moat at this stage.

---

## 6. Customer Profile

**Primary buyer:** VP of Commercial Operations or VP of Sales at a medtech company, typically one with a field sales force of 30-500 reps. The economic case is straightforward: if each rep saves one hour per day of documentation time and increases active selling time by 10%, the ROI is measurable in weeks, not quarters.

**User:** The field sales rep. Adoption depends on the rep finding the tool easier than their current approach. The critical design constraint is mobile-first, low-friction capture — reps will not use a desktop tool.

**Champion:** A sales ops leader or district manager frustrated with CRM data quality who wants better pipeline visibility.

**Deal size estimate:** Likely $200-$600 per rep per year, implying a 100-rep customer is a $20K-$60K ACV deal. Enterprise medtech with 500+ reps could be $100K+ ACV. Pricing at this stage is likely custom and anchored to competitive sales-intelligence tools.

---

## 7. Business Model and Pricing

No pricing is publicly stated. The natural model for a CRM co-pilot is per-seat SaaS, billed annually, sold at the organizational level (company-wide) rather than to individual reps. This avoids the adoption problem where only some reps use the tool and CRM data quality remains inconsistent.

A plausible structure: base platform fee plus per-seat pricing. Enterprise deals likely involve IT security review with HIPAA BAA requirements given PHI could be proximate in clinical notes, extending sales cycles to 60-120 days for larger accounts. The flip side is high retention: once reps and managers rely on the system for relationship intelligence, switching cost is high.

---

## 8. Competitive Landscape

**Veeva CRM:** Dominant in life sciences CRM. Primarily built for pharma. Medtech clients use Veeva but often complain it does not fit their workflow. Veeva is unlikely to build a lightweight AI co-pilot for medtech reps specifically — too small a niche for them, but large enough for Obento.

**Salesforce Health Cloud with Einstein:** Generic. Salesforce partners with ISVs to build vertical overlays. Obento could eventually be an ISV on the Salesforce AppExchange, making it a distribution channel rather than a competitive threat.

**MedVantage, Skynamo, Map My Customers:** Smaller field sales tools with mapping and territory management features. Less AI-centric, less medtech-workflow-specific.

**Gong / Chorus:** Conversation intelligence for inside sales — does not translate to medtech field reps who are not on recorded phone calls.

**Broader AI CRM co-pilots:** Generic horizontal players without the healthcare compliance overlay.

The competitive moat is narrow at this stage but defensible if Obento accumulates proprietary data from medtech interactions (what follow-ups actually drive revenue, what HCP signals predict case volume) that makes the recommendation engine smarter over time.

---

## 9. Expansion Path

**Horizontal expansion:** Start with medical devices (surgical, orthopedic, capital equipment), then expand to diagnostics sales, specialty pharma (similar field-rep dynamics), and eventually dental/optics.

**Vertical depth:** Add automated expense reporting, sample inventory tracking, and case scheduling coordination — functions medtech reps currently manage through separate disconnected tools.

**Data network effects:** Aggregate anonymized HCP engagement data across multiple device companies to surface market intelligence (procedure volume trends, formulary shifts, competitive dynamics) that no single company can see alone. This mirrors what Veeva Nitro does for pharma and represents a substantial TAM and margin expansion.

**Workflow automation:** Move from co-pilot (helping humans document) to agent (proactively scheduling follow-ups, flagging at-risk accounts, drafting rep coaching insights for managers).

---

## 10. What Is Missing from Public Data

- Current customer count and ARR — the company is pre-revenue or very early and not disclosing; the website was inaccessible at crawl time
- Whether Obento is building on top of an existing CRM or building a standalone CRM — the distinction has major go-to-market and positioning implications
- The specific AI technology stack — whether they are using off-the-shelf LLM APIs or building proprietary models for medical terminology and field-sales context
- The plan for HIPAA compliance and how clinical adjacency is handled (field reps often discuss patient cases in their call notes)
- Whether the product has received formal feedback from medtech sales ops leaders or is still in design-partner phase with no contractual commitment
- Team-building strategy: how a 2-person team plans to hire sales and customer success people with medtech domain credibility

---

## 11. Founder Interview Questions

1. What is the current state of the product — are there paying customers using it today, and if so, how many reps are actively logging through Obento versus their previous method, and what does weekly active usage look like?

2. You are building on top of existing CRMs rather than replacing them — what has the integration experience looked like technically, and how do IT security reviews at medtech companies handle the data access requirements?

3. The medtech field is heavily regulated around HCP interactions via the Sunshine Act, PDMA, and state gift laws — does Obento incorporate compliance workflow, and have any customers required a formal BAA or compliance certification before signing?

4. Where does the wedge start: are you targeting the rep directly through bottom-up PLG or selling top-down to VP of Sales or Commercial Ops, and how long are your current sales cycles?

5. What does retention look like on your early design partners — are reps choosing to use Obento on their own after initial onboarding, or does usage require manager mandates to sustain?

6. The hard part of medtech CRM is not AI — it is getting reps to change behavior. What specific UX insight or mechanic have you discovered that makes the documentation moment actually happen in the field, rather than at home on Sunday night?

7. Veeva has been expanding into medtech, and Salesforce has a large field-sales AI roadmap — how do you think about the risk that the platform you sit on top of eventually builds what you are building?

8. You have a 2-person team and no stated capital beyond the YC batch — what is the fundraising plan, and what milestones will you achieve before your seed round?

9. The long-term value in a CRM is the data network — HCP engagement patterns across multiple device companies. Is aggregated intelligence part of your product roadmap, and how are you thinking about data rights and customer consent for cross-company insights?

10. If Obento were not a co-pilot but a full CRM replacement — what would it take for a mid-size medtech company to rip out Salesforce or Veeva entirely, and is that a path you are considering as the product matures?
