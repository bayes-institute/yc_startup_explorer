# HealthSpark - VC Investment Memo

**Company:** HealthSpark | **Batch:** F24 (Fall 2024)
**Category:** Health Tech, Digital Health, AI, Healthcare
**Location:** San Francisco, CA | **Team Size:** 1 (solo founder)
**Website:** https://www.joinhealthspark.com

---

## 1. Industry Reality and Underlying Pain

Physical therapy in the United States is a $47 billion industry with a structural
paradox at its center: the clinicians who deliver the care are among the most skilled
workers in outpatient medicine, yet the majority work as employees of large chains or
hospital systems not because they prefer it, but because going independent is
operationally prohibitive.

The administrative stack required to run an independent PT practice is formidable.
Before seeing a single patient, a therapist must credential with insurance carriers --
a process that takes 3-6 months per payer and requires navigating opaque application
processes, documentation requirements, and enrollment timelines. Once credentialed,
each patient visit triggers a cascade: insurance eligibility must be verified, a
clinical note must be written (SOAP format, often 15-30 minutes of documentation per
visit), a claim must be coded and submitted (PT CPT codes and unit counting are
complex), a plan of care must be generated for Medicare patients and faxed to a
referring physician for certification, and collections must be tracked across insurance
payments, copays, and self-pay balances.

For an independent PT, this means either hiring a front-office staff member ($40,000-
65,000/year in fixed cost), outsourcing billing (typically 7-10% of collections), or
doing it themselves -- spending 2-3 hours per day on administration rather than treating
patients. The result: the majority of PTs remain employed in large group practices,
chains (ATI Physical Therapy, Athletico), or hospital systems, where administrative
burden is absorbed by shared infrastructure -- at the cost of clinical autonomy,
earnings, and patient relationships.

---

## 2. Why This Problem Deserves a Company Now

**AI scribing has crossed the clinical utility threshold.** Voice-to-structured-note
technology, powered by modern LLMs, can now draft SOAP notes, functional outcome
measures, and treatment plans from a recorded session with enough quality to be
review-and-sign rather than write-from-scratch. This removes the highest per-visit
time cost from the therapist's day.

**Documentation-to-claim automation is now technically feasible.** When an AI-generated
note contains structured CPT code-relevant language (therapeutic exercise, manual
therapy, neuromuscular re-education), it is possible to auto-generate claim lines with
correct units -- eliminating a separate coding step. HealthSpark has built exactly this:
"Your documentation becomes the claim."

**The PT market is large, mobile, and underserved by legacy software.** WebPT, the
dominant PT EMR with approximately 65% market share, is a documentation tool that does
not natively address credentialing, plans of care automation, or AI scribing. Independent
PTs are served by point solutions that do not talk to each other.


---

## 3. What Customers Did Before

Before HealthSpark, an independent PT's administrative stack was a patchwork:

**EMR software** (WebPT, Clinicient, TheraNest, Jane App): documentation-centric,
requiring manual note entry. Billing either handled separately or through an add-on
module. Plans of care require manual generation and manual faxing.

**Third-party billing service:** Many independent PTs outsource billing at 7-10% of
collections. The billing company is separate from the EMR, requiring duplicate data
entry.

**Manual credentialing:** PTs either attempt to credential themselves (complex,
error-prone, 3-6 months per payer) or hire a credentialing specialist ($500-2,000 per
payer per application).

**Manual plans of care workflow:** Medicare requires the PT's plan of care to be
certified by a physician before those visits are payable. In practice: the PT prints a
plan, faxes it to the referring physician's office, waits for the signed copy back,
re-files it, and tracks the recertification deadline manually. Many PTs lose revenue
due to uncertified claims.

HealthSpark's value proposition is to collapse this 5-6 vendor stack into a single
AI-native platform.

---

## 4. Product Mechanics

HealthSpark is a vertically integrated practice operating system for independent PTs:

**Insurance Verification (pre-visit):** Every patient's insurance is verified before
booking. The check identifies the actual plan (catching Medicare Advantage hiding behind
a Medicare card, inactive coverage, HMO/PPO distinction, Medi-Cal). Copay, deductible,
out-of-pocket max, and visit limits are surfaced to both therapist and patient at the
time of scheduling. Coverage is re-checked before every visit -- not just the first --
catching mid-plan-of-care changes automatically.

**AI Scribe:** The session is recorded; the AI drafts it into structured sections --
SOAP note format, evaluation sections with plan of care language, progress notes,
discharge notes. The therapist reviews and approves rather than writes from scratch.

**Claims generation:** The structured note auto-generates claim lines with CPT codes and
units (97110 for therapeutic exercise, 97140 for manual therapy, 97112 for NMR),
checking that units match documented treatment minutes. The claim is submitted through
HealthSpark's clearinghouse -- no separate billing software required.

**Plans of Care:** HealthSpark auto-generates the plan from the therapist's documentation,
finds the referring physician's verified fax number (via NPPES, Doximity, Healthgrades,
hospital directories), faxes the plan automatically, matches the returned signed copy,
and tracks recertification and progress note deadlines.

**Physician Finder:** Integrated tool for looking up any physician's NPI, fax number,
phone, and address from verified medical-grade sources. Accepts a referral document and
pulls contact info automatically.

**Payment Tracking:** All revenue streams -- insurance payments, copays, self-pay, late
cancel fees -- tracked in a single ledger against the visit that generated them.

**Billing modes:** In-network (under payer contracts), out-of-network (patient pays at
time of service; HealthSpark files on the patient's behalf), cash-pay, and Medicare.

**Credentialing:** HealthSpark offers a provider group that therapists can join, through
which it handles credentialing, payer enrollment, and payment setup -- providing a
faster path to in-network status than solo credentialing.


---

## 5. Key Wedge and Differentiation

The critical insight is that **documentation and billing are the same workflow** in
physical therapy. Every claim requires the clinical note. If the AI can write the note,
it can also generate the claim -- eliminating the billing step as a separate activity.

This note-to-claim pipeline is the primary moat. Legacy EMRs (WebPT) treat documentation
and billing as separate modules, connected awkwardly. HealthSpark's architecture starts
from the note and flows naturally to the claim.

The secondary wedge is **plans of care automation for Medicare**. The fax-based physician
certification workflow is a genuine administrative nightmare causing significant revenue
leakage for PTs who miss recertification deadlines. No incumbent has solved this elegantly.
The physician finder tool -- which sources verified fax numbers from multiple medical-grade
databases -- eliminates hours of manual lookup per month and is concretely useful.

The tertiary wedge is **pre-visit insurance verification integrated with scheduling**.
Catching a Medicare Advantage plan hiding behind a Medicare card at booking rather than at
billing is the difference between rescheduling a patient and writing off a visit.

---

## 6. Customer Profile

**Primary target:** Solo or small-group PTs going independent or already independent,
specifically those:
- Leaving large chains (ATI, Athletico) or hospital systems to start their own practice
- Existing independent PTs on fragmented tool stacks (WebPT + separate billing service)
  looking to consolidate and reduce costs
- Mobile and in-home PTs who lack access to a front-office team entirely
- Medicare-heavy practices where plans of care compliance is a constant burden

**Secondary targets:** Occupational therapists and speech-language pathologists (adjacent
workflows, similar administrative burden); chiropractors.

The ICP is likely a newly independent PT with 1-3 years of experience, transitioning from
an employed setting, with a caseload of 20-40 patients per week.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The most likely model:

**Platform subscription:** A monthly SaaS fee covering EMR, scheduling, patient portal,
and AI scribe -- likely $150-400/month for a solo practitioner.

**Billing percentage or per-claim fee:** A percentage of collections (7-10% is the
industry norm for outsourced billing) or a flat per-claim fee. This aligns incentives:
HealthSpark earns more only if the therapist bills more.

**Credentialing fee:** One-time or annual fee for joining the HealthSpark provider group.

The long-term business model advantage is that billing percentage revenue is tied to
patient volume -- as a PT's practice grows, HealthSpark's revenue grows automatically.
The cost to serve does not scale linearly with revenue.

---

## 8. Competitive Landscape

**WebPT:** The dominant PT-specific EMR (approximately 65% market share).
Documentation-centric. Does not natively offer AI scribing, automated plans of care
faxing, or integrated credentialing. The primary incumbent to displace.

**Clinicient/Raintree:** Mid-market PT EMR. More feature-complete for larger practices
but similarly lacking in AI-native workflows.

**TheraNest / Jane App:** Smaller competitors with generalist therapy focus. Not PT-
specific; Jane App is Canadian-market-centric.

**Prompt Therapy Solutions:** PT-focused practice management with RCM. Growing but built
on legacy architecture.

**AI scribing point solutions:** Nabla, Suki, Abridge -- focus on the physician market
broadly. Not PT-specific and do not integrate with billing or plans of care.

HealthSpark's competitive moat is depth in the PT-specific workflow: plans of care
faxing, physician finder, Medicare-specific billing rules, and PT CPT code generation.
Generalist EMRs cannot replicate this without a ground-up vertical rebuild.


---

## 9. Expansion Path

**Near-term within PT:** Add group billing (multi-provider practice management); add
payroll and 1099 contractor management for mobile PTs; add liability insurance and
malpractice coverage distribution; add outcomes tracking and home exercise programs.

**Horizontal therapy expansion:** Occupational therapy (OT) workflow is nearly identical
to PT; speech-language pathology (SLP) has similar billing complexity; chiropractic
shares manual therapy billing codes.

**Distribution through credentialing:** The HealthSpark provider group is a powerful
distribution moat. Once a PT is credentialed through HealthSpark's group contract,
switching to a different practice management system requires re-credentialing -- creating
lock-in beyond software switching costs.

**Employer and payer-side expansion:** As HealthSpark processes claims across a growing
provider network, it accumulates data on PT billing patterns, outcomes, and payer behavior.
This data has value to employers managing workers' compensation cases and to payers
managing PT utilization.

**Practice financing:** Revenue-based financing for PT practices against the receivables
HealthSpark is already tracking -- a logical extension of the payment tracking product.

---

## 10. What Is Missing from Public Data

- **Customer count and ARR:** The most fundamental signal of traction. Solo founder at
  F24 with team size of 1 raises the question of how much customer development has
  happened versus product development.
- **Pricing:** No public pricing. SaaS vs. percentage-of-collections model choice has
  significant implications for revenue quality and growth trajectory.
- **Clinical accuracy of the AI scribe:** Whether drafted notes meet the clinical
  documentation standards required for Medicare and commercial payer audits. A denied
  claim or post-payment audit due to AI documentation errors would be a significant
  credibility risk.
- **Clearinghouse partnerships:** Which clearinghouse HealthSpark is connected to and
  how many payers are accessible through it.
- **Credentialing group payer contracts:** Which payers are available through the
  HealthSpark provider group, and how group contract rates compare to individual
  credentialing.
- **Plans of care fax success rates:** The physician finder's completeness and accuracy
  in finding physician fax numbers, and the percentage of faxed plans returned and
  matched automatically.
- **Founder background:** Stephen Grinich's bio is sparse. Prior experience in PT,
  healthcare, or SaaS is not disclosed -- critical for evaluating ability to navigate
  HIPAA compliance, payer contracting, and clinical product requirements as a solo founder.
- **HIPAA and compliance posture:** No public disclosure of SOC 2, HIPAA BAA process,
  or data security architecture.

---

## 11. Founder Interview Questions

1. What is your current ARR, active customer count, and average revenue per customer --
   and how does the split between subscription and billing percentage break down?
2. Walk me through the clinical accuracy of your AI scribe: what is the average edit
   time per note before a PT approves it, how often is a drafted note substantially
   wrong, and have any customers experienced payer audits or denials attributable to
   the AI-generated documentation?
3. You are a solo founder with team size of one -- how are you handling the product
   surface area across AI scribing, billing infrastructure, clearinghouse integration,
   plans of care faxing, and HIPAA compliance simultaneously?
4. The HealthSpark provider group for credentialing is your most defensible distribution
   moat -- how many payers are in the group contract, what are the credentialing
   timelines, and how many PTs have joined the group so far?
5. What is your clearinghouse partner, what percentage of submitted claims are accepted
   on first submission, and what is your clean claim rate?
6. WebPT has approximately 65% market share in PT EMR. What is your specific ICP within
   the PT market and what does your GTM motion look like -- direct outreach, PT school
   programs, continuing education channels, or something else?
7. How does the plans of care faxing module handle the case where a referring physician
   has no listed fax number across any of your medical-grade sources -- and how often
   does that failure mode occur?
8. What is your retention rate at 3, 6, and 12 months -- and when a customer does
   churn, what is the stated reason?
9. Physical therapy is a pathway business -- many PTs start solo and want to grow to a
   multi-therapist group. How does your product scale to a 5-10 therapist group?
10. Stephen, what is your personal background in healthcare and physical therapy -- do
    you have clinical training, prior health tech experience, or a founding story that
    explains why you are the right person to own this problem?
