# Pelica — VC Investment Memo

**Batch:** P25 (Spring 2025)
**Stage:** Seed
**Team Size:** 5
**Location:** San Francisco, CA
**Website:** pelica.com
**Investors:** Y Combinator, SurgePoint Capital, Upside Partnership, ISEED Ventures, Progressive Ventures

---

## 1. Industry Reality and Underlying Pain

Value-based care (VBC) is the structural shift in US healthcare from fee-for-service billing to risk-bearing arrangements where payers and providers share accountability for the total cost and quality of care delivered to a defined population. CMS Medicare Advantage (MA), Dual-SNP, and ACO programs are the dominant frameworks. Roughly 30 million Americans are in Medicare Advantage plans alone, and the federal government pays MA plans through a risk-adjusted capitation rate — the Risk Adjustment Factor (RAF) — calibrated to the documented disease burden of each enrolled member.

The operational challenge for VBC organizations — Independent Physician Associations (IPAs), Medical Service Organizations (MSOs), ACOs, and health plans — is managing a book of 50,000 to 500,000 members across five interdependent performance domains simultaneously: risk adjustment (ensuring HCC coding accurately reflects member disease burden), quality and Stars (closing HEDIS and CMS Stars gaps to earn quality bonuses), pharmacy and Part D adherence (hitting PDC thresholds for key drug classes), provider network performance, and care management (coordinating high-risk members to prevent avoidable utilization).

Each domain is data-intensive and time-sensitive. The data needed to manage all five domains sits across 8-15 vendor portals, SFTP drops, EHR systems, PBM portals, and payer reports. Most VBC organizations have invested in analytics: they have dashboards, gap lists, and monthly reports. The bottleneck is execution — converting insight into outreach, documentation, submissions, and closed gaps before the relevant submission window closes.

The fundamental pain: a VBC operations team of eight might be accountable for 100,000 members. They know who needs what. They do not have the bandwidth to act on it at scale, in time, without errors.

---

## 2. Why This Problem Deserves a Company Now

**The analytics layer is mature, the execution layer is not.** VBC organizations have spent a decade buying dashboards and reporting tools. They do not need another insight surface — they need an agent that closes the gap they already know exists. AI voice agents, document processing, and multi-channel outreach automation have reached production quality that makes automated gap closure viable.

**CMS scoring mechanics create hard deadlines.** Stars ratings close annually. RADV audits surface retroactively. Submission windows for HCC risk adjustment are fixed. These deadlines create acute, recurring urgency that justifies tooling spend.

**V28 transition is creating urgency.** CMS V28 HCC model transition (rolling out 2024-2026) is changing which conditions are counted for risk adjustment and at what weight. Organizations that fail to adapt their coding workflows risk significant RAF erosion and revenue loss.

**The IPA/MSO market is underserved.** Large health plans have internal analytics teams. IPAs and MSOs are often running operations with small teams and limited tooling.

**Founders have the right profile for healthcare.** Technical founders from Google with clinical research backgrounds (Catherine Zhao was a medical assistant at the SF Free Clinic and a Stanford clinical AI researcher) are rare in healthcare IT.

---

## 3. What Customers Did Before

VBC operations teams before Pelica managed their books of business through a fragmented stack:

- **PBM portals (Express Scripts, CVS Caremark):** Pharmacy adherence data in one silo, requiring manual export and reconciliation.
- **Payer SFTP reports:** Monthly or quarterly data drops in inconsistent formats requiring manual parsing.
- **EHR systems (Epic, Athena, eClinicalWorks):** Clinical data that is difficult to extract in bulk and not designed for population health queries.
- **Risk adjustment vendors (Cognisight, Apixio, Inovalon):** Retrospective HCC coding tools that surface opportunities after the encounter window has passed.
- **Analytics platforms (Arcadia, Innovaccer, Health Catalyst):** Dashboard and reporting tools that identify gaps but do not close them.
- **Manual coordination:** Phone calls, fax, spreadsheets, and email threads across teams.
- **Duplicate outreach:** Quality, pharmacy, and care management each calling the same member in the same week, in different languages, without knowledge of each other's outreach.

The cost is measurable: Pelica flagship customer (HealthCare Partners, roughly 1,000 providers, 200,000 lives) reports 120+ hours of note-taking saved in a single month and a week of manual work collapsed to minutes.

---

## 4. Product Mechanics

Pelica architecture is built around three layers:

**Layer 1 — Canonical data unification.** Pelica ingests claims (277CA, MAO-004, MMR, MOR), EHR data (FHIR/HL7), pharmacy (PDE/Part D events), lab results, ADT feeds, and payer SFTP drops. These are unified into a single member-level record that all downstream copilots read from. Tenant isolation, BAA coverage, and end-to-end encryption are in place; SOC 2 Type II and HIPAA compliance are confirmed.

**Layer 2 — Domain-specific AI copilots.** Five copilots, each tuned to a specific function:
- **Risk Adjustment copilot:** Sweeps claims against charts, surfaces HCC opportunities with supporting documentation, applies V28-aware trumping, routes to coders or providers, tracks submissions through the full lifecycle.
- **Quality and Stars copilot:** Converts gap lists from 12+ source formats into one prioritized worklist; voice AI calls pharmacies, prescribers, and members (TCPA-compliant, multilingual) to close HEDIS and Stars gaps; writes call notes automatically.
- **Pharmacy and Part D copilot:** Monitors PDC on triple-weighted measures (diabetes, RAS, statins); voice AI works pharmacies and prescribers; escalates to techs when judgment is needed.
- **Provider Network copilot:** Auto-builds a current, prioritized practice agenda for every field rep visit; surfaces opportunities via EMR overlay (Epic SMART-on-FHIR, Athena, eClinicalWorks); keeps the agenda live so it never goes stale.
- **Care Management copilot:** Coordinates high-risk member outreach; integrates with risk and quality to prevent duplicate outreach.

**Layer 3 — Action and audit trail.** Every copilot action carries documentation, provenance, and an audit trail. RADV-defensible chain-of-custody is built into the risk adjustment workflow. Outbound voice is logged; call notes are generated automatically.

**Proven outcomes at HealthCare Partners IPA:** 25,000+ HCC opportunities surfaced, 5M+ claims and charts unified, 96%+ medication adherence on triple-weighted Part D measures, 90-to-15 minute visit prep reduction, 80+ Provider NPS, 175,000 lives managed live on Pelica. Deployment: 2 weeks to a live copilot (vs. 6-12 months for legacy healthcare IT).

---

## 5. Key Wedge and Differentiation

**One canonical record across all five domains.** Every point vendor in the market solves one domain; Pelica solves the coordination layer. A quality copilot that knows what the pharmacy team and care management team are already working on for each member is categorically different from a point solution that operates on its own siloed data.

**Execution, not analytics.** Pelica explicit strategic positioning — "dashboards describe the problem, value is created when the work gets done" — targets the gap between the analytics tools VBC organizations already own and the execution they lack.

**V28-aware risk adjustment.** Automatic trumping logic for the V28 transition is immediately valuable and technically non-trivial.

**RADV-defensible documentation.** Every HCC capture includes the documentation chain of custody — changing the risk calculus for organizations burned by RADV clawbacks.

**Voice AI for outreach.** TCPA-compliant, multilingual outbound voice for member and pharmacy outreach is a significant differentiator over dashboard-only tools.

**2-week deployment.** A production deployment in 2 weeks versus 6 months is a competitive moat against legacy healthcare IT vendors.

---

## 6. Customer Profile

**Primary buyer:**
- IPAs and MSOs with delegated risk-bearing contracts, managing 50,000-500,000 members. Operations teams of 5-30 people. COO, Director of Risk Adjustment, Director of Quality, and VP Provider Network are the economic buyers.
- Medicare Advantage health plans (regional Blues, dual-SNP plans). SVP Stars, SVP Risk Adjustment, and SVP Pharmacy are the buyers.

**Secondary buyer:** ACOs and medical groups with risk-bearing contracts.

**Ideal first customer:** A mid-size IPA or MSO (100,000-300,000 lives) with an existing analytics layer but a small operations team, managing quality and risk for 3+ health plan contracts, and facing V28 transition pressure on risk adjustment revenue.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The likely model:

**Per-member-per-month (PMPM):** The standard unit in healthcare managed services. An IPA managing 200,000 lives at $1-2 PMPM is a $200,000-$400,000/year contract. At $5 PMPM (reasonable given demonstrated ROI), the same customer is worth $1M/year.

**Module-based:** Pricing by copilot activated with a base data platform fee plus per-module licensing.

**Value-based pricing:** Percentage of incremental RAF revenue captured or Stars bonuses earned. Highly aligned with outcomes but harder to operationalize.

---

## 8. Competitive Landscape

**Analytics platforms (Arcadia, Innovaccer, Health Catalyst, Lightbeam):** Incumbent market leaders in VBC data and analytics. They surface gaps but do not close them. The risk: incumbents add agentic execution capabilities.

**Risk adjustment point solutions (Apixio, Ciox/Datavant, Episource, Edifecs):** Retrospective HCC coding tools with large market positions and deep health plan relationships.

**Quality management tools (Cotiviti, Inovalon, Pareo/Garner):** Similar dynamics — established relationships with health plans, adding AI features.

**Care management platforms (Wellframe, Accolade, Quantum Health):** Member engagement tools with different buyer profiles.

**New entrants:** Several well-funded AI healthcare startups in adjacent spaces (Cohere Health, Abridge, Navina).

---

## 9. Expansion Path

**Phase 1 (current):** Land IPA/MSO segment in the Northeast. Build the reference case for the integrated platform vs. point solutions narrative.

**Phase 2:** Expand geographically and to Medicare Advantage health plans. The health plan segment is 5-10x the deal size but requires more procurement complexity.

**Phase 3:** Add ACO market (MSSP, REACH) as CMS continues to push provider risk.

**Phase 4:** Expand into Medicaid managed care, commercial VBC programs, and international health system management.

**Platform expansion:** As the canonical record becomes comprehensive, Pelica can extend into adjacent workflows — provider contracting, quality incentive program administration, and eventually actuarial risk modeling. The data flywheel from aggregating multi-plan, multi-market member records across customers is a significant long-term asset.

---

## 10. What Is Missing from Public Data

- **Revenue and contract count.** One named customer (HealthCare Partners) is confirmed. Whether there are 2 or 20 paying customers materially changes the funding story.
- **Net Revenue Retention.** Understanding whether customers are expanding module usage is critical in a platform play.
- **Unit economics of voice AI outreach.** The cost of multilingual outbound voice at scale (telephony plus LLM plus TCPA compliance) versus the revenue earned per gap closed.
- **CMS regulatory posture.** How exposed is Pelica to a CMS policy shift that changes the value of HCC capture or Stars gap closure?
- **Go-to-market strategy.** Two Google engineers with a healthcare product need a distribution strategy that reaches IPA COOs and SVP Stars with a team of 5.

---

## 11. Founder Interview Questions

1. HealthCare Partners is an excellent flagship customer, but it is also exceptional — one of the largest IPAs in the country. Walk me through the next two or three customers in your pipeline: are they similar in scale and sophistication, or are you moving toward a different buyer profile, and what did you learn about the sales motion for each?

2. The one canonical record is your foundational differentiation. When you sit across from an Arcadia or Innovaccer customer who has already invested in their data platform, how do you make the case that Pelica record is worth ripping and replacing — or do you interoperate on top of it?

3. V28 is creating urgency in risk adjustment now. What is the next regulatory or market event that creates comparable urgency, and how are you tracking the pipeline of those catalysts to time product investment accordingly?

4. Voice AI for outreach is TCPA-regulated and compliance-sensitive. Walk me through how you handle consent management, opt-out tracking, and the specific failure modes — an agent calling a member at the wrong time, in the wrong language, or with wrong information.

5. Your deployment claim is 2 weeks to a live copilot. What does "live" mean at week two — how much of the member population is covered, which copilots are active, and what does the typical 90-day post-deployment trajectory look like as data quality improves?

6. The RADV-defensible documentation claim is specific and high-stakes. Has any customer gone through a RADV audit using HCC captures that Pelica surfaced, and what was the outcome?

7. Catherine clinical research background and experience at the SF Free Clinic give her a patient-centered perspective that is rare in healthcare IT. How does that perspective actively shape product decisions versus being primarily a credentialing story in sales?

8. The value-based care market is bifurcated: large health plans have enterprise procurement processes that can take 12-18 months, while IPAs are smaller but faster to close. What is your deliberate strategy on which segment to prioritize?

9. At 5 people, you are managing data integrations across EHR, pharmacy, claims, and payer systems — each with its own format, API quirks, and update cadence. What is the team capacity constraint you hit first as you add the 5th, 10th, and 20th customer?

10. If Pelica succeeds at scale, you will hold a canonical, cross-plan, cross-market member record for hundreds of thousands or millions of patients. What is your view on the long-term data strategy — is that asset purely operational infrastructure, or does it become a business in itself?
