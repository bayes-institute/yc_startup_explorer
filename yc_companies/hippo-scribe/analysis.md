# Investment Memo: Hippo Scribe
**YC Batch:** W23 | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 2 | **Founded:** 2023

---

## 1. Industry Reality and Underlying Pain

Physical therapists, occupational therapists, and speech-language pathologists (PT/OT/SLP) spend a disproportionate and deeply unpopular fraction of their professional lives on documentation. Documentation burden is the second most-cited driver of burnout among physical therapists. More than half of all physical therapists write clinical notes during their personal time -- off the clock, without pay -- spending up to two hours per day on paperwork that generates no direct patient value. This is not a minor inconvenience; it is a structural dysfunction in how allied health clinical care is delivered. The documentation is mandatory (required by insurers for reimbursement, by regulators for compliance, and by EMR systems for continuity of care), but the tools available to complete it efficiently are antiquated: paper-to-EHR transcription, cumbersome EMR interfaces designed for physicians rather than therapists, and no ambient listening technology tailored to the specific clinical vocabulary and documentation templates of PT/OT/SLP practice. The result is clinician burnout, reduced patient time, and a workforce that reports dissatisfaction with administrative burden at alarming rates.

---

## 2. Why This Problem Deserves a Company Now

AI medical scribing reached sufficient accuracy for general medical practice around 2022-2023 (Nuance DAX, Suki, Nabla). However, these tools were built for physicians and their documentation workflows -- SOAP notes, HIPAA-compliant dictation, ICD-10 coding -- not for the therapy disciplines, which have distinct documentation requirements: functional outcome measures (FIM scores, Berg Balance Scale), goal progress notes, Medicare-specific templates (POC, Progress Reports, Discharge Summaries), and highly specialized clinical vocabulary. The same underlying technology (ASR + LLM) that powers physician scribes can be applied to PT/OT/SLP documentation, but requires specialty-specific training data and template libraries that general medical scribes have not built. The 2023 window is precisely when this became technically feasible and commercially viable for a vertical-focused startup.

---

## 3. What Customers Did Before

PT/OT/SLP clinicians managed documentation through a painful combination of:

1. **Manual post-session EMR entry**: The standard workflow -- see patients all day, then spend 1-2 hours after clinic hours entering notes in the EMR (WebPT, Clinicient, Raintree, Prompt, TherapyNotes). Universally disliked, time-consuming, and cognitively fatiguing.

2. **Human medical scribes**: Some clinics hire scribes to take notes during sessions. Effective but expensive ($15-$25/hr), and real-world reviews of Hippo Scribe confirm that users were able to eliminate a paid human scribe after adopting the tool -- validating the cost-displacement story.

3. **Voice dictation (Dragon Naturally Speaking)**: Basic speech-to-text with no clinical intelligence -- captures words but requires the clinician to dictate in a structured format, does not generate note structure, and does not sync to the EMR.

4. **Templates and copy-forward in EMR**: Many therapists use copy-forward functions that pre-populate prior note content. Fast but creates documentation that may not accurately reflect the current session and creates compliance risk.

5. **End-of-day mental reconstruction**: Relying on memory at day's end to reconstruct what happened in sessions hours earlier -- chronically inaccurate and the source of the "I forget what I captured during treatment" problem cited in user reviews.

---

## 4. Product Mechanics

Hippo Scribe is an ambient AI scribe specifically designed for PT/OT/SLP clinical workflows:

1. **Ambient Listening**: The application listens to the clinical session in real time (or from a recording). No additional hardware required beyond a smartphone or tablet.

2. **First-Draft Note Generation**: Using an LLM trained on therapy-specific clinical language and documentation templates, the system generates a first-draft clinical note in minutes after the session in the format required by the clinician's specific EMR and payer requirements.

3. **Clinician Review and Edit**: The clinician reviews the draft, makes corrections or additions, and approves the note. The system learns from corrections over time ("It is amazing seeing the documentation improve as I train it to my desired style" -- user testimonial).

4. **EMR Sync in 2 Seconds**: Reviewed documentation syncs directly to the EMR. The speed of sync specifically highlights that EMR data entry is typically a multi-click, multi-screen process that adds significant friction.

**Key outcome metrics**: 70% faster documentation; potential to eliminate a paid human scribe; clinicians describe it as freeing them from "hiding behind a computer."

**Deployment**: Mobile-friendly; one testimonial highlights mobile and home health use case, where therapists see patients in non-clinical settings and need documentation tools that work outside a fixed workstation.

---

## 5. Key Wedge and Differentiation

Hippo Scribe's primary wedge is **vertical specificity within the allied health scribing market**. The general medical AI scribe market (Nuance DAX, Suki, Nabla, Abridge) has attracted enormous investment but has focused on physician workflows. PT/OT/SLP documentation has distinct requirements:

- **Functional outcome measures**: Documentation must capture standardized functional measures (ROM, MMT, FIM, PROMIS, etc.) that require specific clinical vocabulary recognition.
- **Payer-specific templates**: Medicare, Medicaid, and private insurance all require different documentation structures for therapy services -- the AI must understand these distinctions.
- **Therapy-specific goal language**: Progress toward functional goals ("patient will ambulate 200 feet with minimal assistance within 6 weeks") requires a different documentation model than physician SOAP notes.
- **Home health context**: A significant portion of PT/OT/SLP practice occurs in non-clinical settings (home health, schools, skilled nursing facilities) where mobile-first tools are critical.

The secondary differentiator is **learning from user feedback**: the system improves to match individual clinician style over time, creating personalized accuracy gains that a generic scribe cannot match.

---

## 6. Customer Profile

**Primary ICP**: Independent PT/OT/SLP practices, solo practitioners, and mobile/home health therapists. These clinicians have the most acute documentation pain (no hospital administrative support) and favor a self-serve, free trial model.

**Secondary ICP**: Group PT practices and outpatient therapy clinics with 5-50 therapists. At this size, a group subscription model with a single administrative decision-maker makes the sales motion manageable.

**Tertiary (future)**: Hospital-employed therapy departments, skilled nursing facility therapy contractors, pediatric therapy practices (SLP). These require more complex EMR integrations and compliance workflows.

**Geography**: US-focused given EMR integration specificity (WebPT, Clinicient, etc. are US-dominant) and US payer documentation requirements.

---

## 7. Business Model and Pricing

The YC launch title "Free AI scribe for PT/OT/SLP" suggests a freemium model with a paid tier. The website offers "free trial, no credit card needed." Likely pricing architecture:
- **Free tier**: Limited sessions per month (e.g., 10 sessions/month), serves as acquisition funnel.
- **Paid individual tier**: $30-$99/month per clinician based on comparable scribing tools (Suki is approximately $99/month). Given PT/OT clinicians earn $75-$100K/year, a $50-80/month tool that saves 1-2 hours/day has compelling ROI.
- **Practice/group tier**: Per-seat pricing with volume discount for practices with multiple therapists plus admin/reporting features.

The competitive pressure from free-tier scribing tools (many general AI tools can do basic dictation) means pricing pressure on the low end; the value prop must be anchored to specialty-specific accuracy and EMR integration quality.

---

## 8. Competitive Landscape

| Competitor | Category | PT/OT/SLP-Specific? |
|---|---|---|
| Nuance DAX (Microsoft) | AI medical scribe | No -- physician-focused |
| Suki | AI medical scribe | No -- physician-focused |
| Nabla | AI medical scribe | No -- physician-focused |
| Abridge | AI medical scribe | No -- physician-focused |
| WebPT (integrated AI) | EMR with AI features | Partial -- within WebPT ecosystem only |
| Prompt | PT-specific EMR | No AI scribing; workflow only |
| Cohere Health | Prior auth / documentation | Different workflow (payer-facing) |

The key competitive risk is that general medical AI scribes (Nuance, Suki) expand their template libraries to cover PT/OT/SLP workflows. Nuance in particular, backed by Microsoft, has enterprise healthcare distribution and could add therapy specialties without large incremental investment. Hippo Scribe's response must be deeper specialty specificity, superior EMR integration quality for therapy-specific platforms (WebPT, Clinicient), and community trust within the therapy clinician audience.

---

## 9. Expansion Path

**Phase 1 (Current)**: Individual PT/OT/SLP practitioners via freemium self-serve. Acquire clinicians one at a time through word-of-mouth in therapy practitioner communities.

**Phase 2**: Group practice and clinic-level deals. As individual clinicians evangelize within their practices, the product spreads to become a practice-wide tool. Requires adding admin features (usage reporting, multi-seat billing, role management).

**Phase 3**: EMR integration depth. Deeper certified integrations with WebPT, Clinicient, Raintree, and TherapyNotes create switching costs and distribution through EMR partner channels.

**Phase 4**: Expansion to adjacent therapy disciplines (respiratory therapy, recreational therapy) and to other documentation-heavy allied health professions (nursing, behavioral health counselors).

**Phase 5**: Population health and outcomes analytics. With a corpus of structured clinical documentation across thousands of patients, Hippo Scribe holds valuable outcomes data that could power benchmarking tools, payer reporting, and value-based care programs for therapy providers.

**Platform risk mitigation**: Partnership or acquisition by an EMR vendor (WebPT, Prompt, Clinicient) is a realistic exit path but also a risk -- if an EMR builds this natively, it removes the wedge. Hippo Scribe should build cross-EMR compatibility as an explicit moat.

---

## 10. What Is Missing from Public Data

- No user count or revenue data available; founding team of 2 and W23 batch suggests early revenue stage
- EMR integration specifics are not disclosed -- which EMRs are currently integrated, and what is the depth of that integration (read-only vs. bidirectional sync)?
- Pricing tiers are not publicly stated; unclear whether the freemium model is sustainable or is purely a user acquisition strategy
- Clinical accuracy validation is not disclosed -- what is the word error rate, and how often do clinicians need to make substantive edits to the generated note?
- HIPAA compliance and data security specifics are not clearly articulated on the public-facing site -- this is a significant concern for healthcare customers
- The solo founder listed is Yansen Zhou (software engineer); unclear who the second team member is and whether there is any clinical domain expertise on the team (a PT or OT advisor or co-founder would significantly strengthen clinical credibility)
- No information on whether the product supports offline mode for home health use cases where internet connectivity may be limited

---

## 11. Founder Interview Questions

1. The testimonials are strong, but what is your current active user count and monthly recurring revenue? What is the free-to-paid conversion rate from the freemium tier, and what is the primary trigger that converts a free user to paid?

2. One reviewer mentioned that their clinic "had to let go of one of our human scribes" after adopting Hippo Scribe -- that is a powerful displacement story. What is the typical annual savings per clinician (time saved plus scribe cost eliminated), and have you translated that into a formal ROI calculator for group practice decision-makers?

3. HIPAA compliance and PHI handling are non-negotiable for healthcare customers. What is your current compliance posture -- are you BAA-ready, and have you completed a SOC 2 audit? How do you handle the audio recordings and generated notes from a data retention and security standpoint?

4. PT/OT/SLP documentation has payer-specific requirements (Medicare 8-minute rule, progress note frequency requirements, functional outcome measure reporting). How deeply does the current system understand these compliance requirements, and have you had any cases where AI-generated documentation created a compliance issue for a customer?

5. You are a 2-person team building what is fundamentally a clinical AI product. Do you have PT, OT, or SLP clinical expertise on the team or advisory board? How are you validating clinical accuracy and avoiding documentation errors that could affect patient care or billing compliance?

6. Which EMRs do you currently have live integrations with, and what does "sync to EMR in 2 seconds" actually mean technically -- is this a direct API integration, a Chrome extension that fills EMR fields, or something else? The depth of the integration matters enormously for workflow adoption.

7. The general medical AI scribe market is attracting hundreds of millions in investment. If Nuance DAX adds PT/OT/SLP-specific templates in the next 12 months, how does your product remain competitive given Microsoft's healthcare distribution?

8. What is your customer acquisition strategy beyond the YC launch and word of mouth? Are you targeting PT continuing education conferences, PT/OT/SLP Facebook groups and forums, or building partnerships with therapy school programs to capture new graduates before they form EMR habits?

9. The home health and mobile therapy use case is highlighted in testimonials. What percentage of your current users are home health therapists versus clinic-based, and does the product work reliably in low-connectivity environments?

10. What does the path to 1,000 paying clinicians look like in the next 12 months, and at what revenue level would you feel confident raising a Series A to accelerate distribution into group practices and hospital-employed therapy departments?
