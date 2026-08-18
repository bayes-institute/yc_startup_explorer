# Investment Memo: Zeta Surgical

**Batch:** S19 | **Stage:** Commercial / Growth | **Sector:** Medical Robotics / Surgical Navigation
**HQ:** Boston, MA | **Team Size:** 12 | **Founded:** 2018

---

## 1. Industry Reality and Underlying Pain

Brain surgery and neuromodulation procedures operate with surprisingly little real-time spatial guidance given the stakes involved. Traditional surgical navigation systems -- made by Stryker, Medtronic, and BrainLab -- require rigid skull fixation (pinning the patient's head in a stereotactic frame), general anesthesia, and a large OR with specialized equipment. These requirements make precise neurosurgical navigation inaccessible in settings outside dedicated neurosurgery ORs, exclude patients who cannot tolerate general anesthesia, and consume OR time and resources that make even simple image-guided procedures expensive to schedule.

The specific failure modes are measurable. For external ventricular drain (EVD) placement -- a common emergency neurosurgical procedure -- freehand technique results in only 32% ideal catheter placement, 19% requiring revision surgery, and 28% adverse events. These are not acceptable numbers for a mature medical specialty. Similarly, transcranial magnetic stimulation (TMS) for psychiatric conditions (depression, OCD) requires precise, repeatable targeting of specific cortical regions across multiple sessions -- a problem that cannot be solved without continuous, accurate tracking.

The systemic problem is that precision guidance is locked behind infrastructure that cannot follow patients into the emergency department, ambulatory surgery center, or clinic. As the burden of neurological disease grows globally, the bottleneck is not surgical skill -- it is access to the environments where precision guidance exists.

## 2. Why This Problem Deserves a Company Now

Two forces make this the right moment. First, AI-powered computer vision has advanced to the point where marker-free, pin-free patient tracking at clinical accuracy thresholds is achievable with compact hardware -- previously, achieving sub-millimeter positional accuracy required large, expensive infrastructure or invasive skull fixation. Second, FDA has established a regulatory pathway for software-based medical devices that reduces the timeline and cost for AI-augmented navigation systems compared to traditional medical device development.

The clinical validation data is also coming in. Zeta Surgical's published results on EVD placement are striking: 100% single-pass catheter placement versus 81% freehand, 0% revisions versus 19% freehand, 0% adverse events versus 28% freehand. This level of clinical improvement creates a compelling cost-benefit argument even at premium device pricing, given that revision surgeries and adverse events carry large direct and indirect costs.

The TMS market is expanding as evidence for depression, OCD, and PTSD treatment accumulates, creating demand for precision targeting that enables consistent multi-session therapy -- a use case entirely unaddressed by incumbent navigation vendors who designed their systems for open surgery.

## 3. What Customers Did Before

For surgical navigation in the OR, hospitals used rigid stereotactic frames (Leksell, CRW) that require skull-pin fixation under general anesthesia, or electromagnetic navigation systems that suffer from field distortion in the presence of metal instruments. Image-guided surgery systems from BrainLab and Medtronic required expensive suite setups and were impractical for bedside use. For bedside procedures (EVD placement, biopsy), surgeons relied on anatomical landmarks and freehand technique -- the approach responsible for the high complication rates noted above.

For TMS therapy, clinicians used MRI-neuronavigation systems costing $100,000+ or relied on the "10-20 EEG method" -- a scalp measurement approach with known imprecision and poor session-to-session reproducibility. Neither approach is suitable for routine clinical deployment at the scale TMS adoption requires as treatment guidelines expand.

## 4. Product Mechanics

Zeta Surgical has developed a frameless, pin-free navigation platform that tracks patient position 20 times per second using AI-powered computer vision. The system works without general anesthesia, without skull fixation, and is compact and mobile enough to deploy in emergency settings, ambulatory surgical centers, and clinics -- not just dedicated neurosurgery ORs.

Two FDA-cleared products are commercially available in the United States:

**Zeta Navigation System:** Real-time surgical navigation for neurosurgical procedures. The system uses camera-based tracking and AI to continuously register the patient's anatomy against preoperative imaging, providing surgeons with sub-millimeter spatial guidance. Validated for EVD placement and tumor resections including cavernoma resections, where it enables procedures to be performed without cranial skull fixation in ambulatory settings, with estimated time savings of over two hours per procedure.

**Zeta TMS Navigation System:** Robotic guidance for TMS therapy that achieves less than 1mm positional accuracy and less than 1 degree angular accuracy. The system enables precise, repeatable targeting across therapy sessions -- a prerequisite for efficacy in multi-session TMS protocols. The first deployment occurred in May 2026 through NRx Pharmaceuticals' HOPE Therapeutics subsidiary treating patients with PTSD and depression.

Both products received FDA clearance in 2026, with the TMS system receiving clearance in July 2026. The company has been developing these products since the 2018 founding, suggesting a 7-8 year development and regulatory timeline -- typical for surgical navigation hardware.

## 5. Key Wedge and Differentiation

The core technical differentiation is frameless, pin-free operation with real-time continuous tracking -- the combination that makes the system deployable beyond the OR. Incumbent systems require skull fixation precisely because they cannot track continuous patient motion; Zeta's AI computer vision tracks at 20 Hz, enabling the system to follow patient movement in real time without rigid immobilization.

The portability advantage is not marginal. It enables an entirely new category of procedure: bedside neurosurgery at ICU level, TMS in psychiatric clinics, emergency EVD placement without OR setup time. These are markets the incumbent navigation vendors are not addressing and cannot address without redesigning their core technology stack.

The clinical outcome data from the EVD study (100% single-pass, 0% revisions) is the commercial wedge -- it directly addresses the reimbursement and clinical adoption conversation. Hospital administrators and department chiefs respond to complication rate reduction because adverse events and revision surgeries have direct cost implications that can be quantified against device pricing.

## 6. Customer Profile

**Neurosurgery:** Department chiefs and attending neurosurgeons at academic medical centers, regional referral hospitals, and ambulatory surgical centers. The immediate buying context is EVD placement volume (which is high at Level I trauma centers), but the longer-term driver is reducing OR resource consumption for procedures that can be moved to ambulatory settings.

**TMS/Neuromodulation:** Psychiatric practices and hospitals deploying TMS for depression and OCD treatment, including psychiatric research centers running clinical trials. NRx/HOPE Therapeutics is the first commercial deployment, suggesting the company is pursuing partnerships with TMS service operators who can use precision navigation as a differentiator for patient outcomes and payer relations.

**International:** The global neurosurgical navigation market is substantial, particularly in Europe and Asia. International regulatory clearances (CE Mark, PMDA) would be required for meaningful international expansion.

## 7. Business Model and Pricing

Surgical navigation systems are typically sold as capital equipment with recurring revenue from disposables, service contracts, and software updates. Comparable systems from BrainLab and Medtronic are priced in the $200,000 to $800,000 range for full navigation suites. Zeta's compact, portable form factor and focus on specific high-value use cases (EVD, TMS) may suggest lower ASPs initially, but the clinical outcome data supports premium pricing relative to the cost of the complications they prevent.

The TMS navigation market has a different economics profile: TMS devices (from Neuronetics, BrainsWay, MagVenture) are already deployed in clinics, making Zeta's navigation system an add-on that enhances existing investments -- potentially a more capital-efficient adoption pathway than replacing an entire OR navigation suite.

Service and maintenance contracts, software updates (as the AI tracking algorithms improve), and potentially per-procedure fees on connected deployments represent recurring revenue streams that are typical in the medical device industry.

## 8. Competitive Landscape

**Surgical navigation incumbents:** BrainLab (private, Germany), Medtronic Navigation, and Stryker Navigation hold the majority of OR navigation system placements. They are deeply entrenched in hospital purchasing relationships, have large sales forces, and benefit from surgeon training programs. Their products require skull fixation and are not portable -- their moat is distribution and installed base, not superior technology for the specific use cases Zeta targets.

**TMS navigation:** Nexstim (Finland, publicly traded) makes MRI-based navigated TMS systems, primarily for research applications. They do not offer real-time robotic tracking comparable to Zeta's claimed accuracy. The rest of the TMS market uses the 10-20 EEG method or approximate neuronavigation.

**Robotic surgery:** Intuitive Surgical (da Vinci), Globus Medical (ExcelsiusGPS), and Zimmer Biomet (ROSA Brain) operate in adjacent neurosurgical robotics. ROSA Brain provides robotic arm guidance for intracranial procedures but does not address the bedside/ambulatory use case.

**Structural moat:** FDA clearance for both products creates a meaningful regulatory barrier for new entrants. Clinical outcome data is a compounding asset -- each deployment adds to the evidence base, which is required for reimbursement discussions and clinical guideline inclusion.

## 9. Expansion Path

**Near-term:** Drive initial commercial adoption in the US through partnerships with academic medical centers (for publication and guideline-setting influence) and regional hospitals with high EVD volumes. Expand TMS navigation partnerships with TMS clinic networks and psychiatric hospitals.

**Medium-term:** Pursue CE Mark for European commercial entry, particularly in the UK (NHS has clear interest in reducing neurosurgical complications and OR costs) and Germany (large neurosurgery market). Expand clinical evidence base across additional procedure types (brain biopsy, DBS lead placement, stereotactic radiosurgery targeting).

**Longer-term:** Deep brain stimulation (DBS) for Parkinson's, essential tremor, and OCD is a substantial market adjacent to TMS navigation. If Zeta's robotic navigation platform can achieve the precision required for DBS lead placement, it addresses a significantly larger revenue opportunity. The core competency -- AI-powered frameless tracking at clinical accuracy -- is applicable to any interventional procedure requiring real-time spatial guidance.

## 10. What Is Missing from Public Data

- Revenue, unit shipments, and ARR are not disclosed. With two FDA clearances in 2026 and first commercial deployments in 2026, the company appears to be at early commercial stage after a long development cycle.
- Pricing for both the Navigation System and TMS Navigation System is not public. Understanding whether the company sells capital equipment, subscription, or procedure-based pricing is critical for evaluating business model attractiveness.
- Reimbursement status: whether CMS or private payers reimburse separately for navigation-guided procedures is critical for hospital economic justification. This information is not available in public data.
- Fundraising history: a 7-8 year development cycle for a medical device company with a team of 12 implies significant prior funding. Investment data is not detailed in public sources.
- Clinical validation depth: the EVD study results are remarkable -- it would be important to understand sample size, whether this was a prospective randomized study or retrospective analysis, and whether it has been peer-reviewed and published.
- International regulatory status: CE Mark, Health Canada, and other clearances would significantly affect commercial trajectory.

## 11. Founder Interview Questions

1. The EVD study results are remarkable (100% single-pass, 0% revisions) -- can you describe the study design, sample size, and publication status, and is the data sufficient for the clinical guideline bodies (AANS, CNS) to begin recommending navigated EVD placement?

2. You received FDA clearance for both the Navigation System and TMS Navigation System in 2026 -- what is the commercial trajectory in the first 12 months post-clearance, how many systems are placed, and what does a typical hospital sales cycle look like from first conversation to purchase order?

3. Surgical capital equipment sales require large direct sales forces to reach hospital procurement -- with a team of 12, how are you approaching commercial execution, and are you using direct sales, distribution partners, or a hybrid model?

4. Reimbursement is often the deciding factor for hospital adoption of new surgical technology -- is there a separate CPT code or reimbursement pathway for navigated EVD or navigated TMS procedures, and if not, what is the hospital's economic justification for purchasing the system?

5. The TMS market is your near-term commercial channel through HOPE Therapeutics -- is that relationship exclusive, and what is the broader go-to-market strategy for TMS navigation beyond that single partner?

6. BrainLab and Medtronic have established relationships with neurosurgery departments and large field sales organizations -- what is your strategy to displace or work alongside entrenched incumbent navigation systems in the ORs you are targeting?

7. Raahil Sha has a background in computational biology and computer science from Harvard -- how did the team develop the clinical relationships and domain expertise required to navigate FDA clearance and hospital selling without a background in traditional medical devices?

8. What is the per-unit manufacturing cost for the navigation system, and what is the target gross margin at scale? Medical device hardware at 12-person team scale is often challenged on COGS -- how are you managing manufacturing and supply chain?

9. Deep brain stimulation is a natural adjacency given your precision tracking capability -- is DBS on your product roadmap, and if so, what technical and regulatory hurdles stand between your current system and DBS guidance?

10. With 7 years from founding to first commercial clearance, what would you do differently in the development and regulatory timeline if you were starting over today, and where did the approach pay off relative to expectations?
