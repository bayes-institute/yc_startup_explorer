# Investment Memo: Orchid (Mental Health EHR)

**Batch:** YC W23
**Category:** Health Tech / AI / SaaS
**Stage:** Early Growth
**Team Size:** 4
**Founded:** circa 2022 (active by W23)
**Website:** https://orchid.health/
**Location:** Philadelphia, PA

---

## 1. Industry Reality and Underlying Pain

There are approximately 160,000 independent mental health practitioners in the United States -- therapists, counselors, clinical psychologists, and licensed clinical social workers operating their own private practices. This population faces a structural double burden: they are clinicians who chose independent practice for its autonomy, and they are simultaneously solo business owners responsible for all administrative infrastructure.

The administrative weight is crushing. A typical independent therapist spends 15-20 hours per week on non-clinical work: writing progress notes for each session, managing insurance prior authorizations, submitting claims, chasing reimbursements, scheduling appointments, collecting payments, and maintaining intake documentation. For a 30-hour clinical week, that is nearly a full additional day of administrative work that generates no revenue and prevents the therapist from seeing more patients.

Electronic Health Record systems were supposed to solve this. SimplePractice, TherapyNotes, TheraNest, and Jane App dominate the independent mental health practice market. But these systems were built for documentation compliance -- they are structured databases for storing session notes and billing codes, not tools designed to reduce the time those notes take to write. A therapist using SimplePractice still writes every session note from scratch, still manages scheduling through a separate interface, and still manually reconciles claims.

The mental health crisis has simultaneously increased demand for therapy while the therapist shortage has worsened. Every hour a therapist spends on administrative work is an hour they cannot spend seeing patients.

---

## 2. Why This Problem Deserves a Company Now

Two developments make 2023-2025 the right window for an AI-native mental health EHR.

First, AI clinical documentation became clinically viable. Companies like Nuance (Microsoft), Nabla, Abridge, and Suki demonstrated that AI can transcribe and structure clinical conversations into documentation with sufficient accuracy for physician review and signature. The technology transferred to mental health: session conversations can be transcribed, summarized, and formatted as progress notes in the SOAP or DAP format required by payers and licensing boards. A therapist who previously spent 15 minutes writing each session note can now review an AI-generated draft in 2-3 minutes.

Second, the independent practice segment was underserved by both legacy EHRs (which prioritized enterprise health system needs) and the first wave of AI scribes (which focused on emergency medicine, primary care, and specialty care). The 160,000 independent mental health practitioners represent a distinct segment with distinct workflow needs -- telehealth-first, insurance-heavy, note-format-specific -- that neither large-system EHRs nor generic AI scribes addressed well.

---

## 3. What Customers Did Before

Legacy EHRs (SimplePractice, TherapyNotes, TheraNest, Jane): These systems handle scheduling, billing, and note storage. They do not generate notes -- practitioners write everything manually. SimplePractice, the market leader, costs approximately $29-$99/month. Notes still take 15+ minutes each.

Generic AI scribes (Nabla, Freed, Heidi Health): Standalone AI documentation tools that transcribe clinical conversations and generate notes. These require practitioners to use two separate systems. Freed, targeting the mental health space specifically, charges approximately $99/month.

Manual workflows: Many independent practitioners, particularly those who graduated before EHRs were ubiquitous, use paper notes, scanning, and spreadsheets for billing.

The pain point Orchid is addressing is the integration gap: not just AI notes, but AI notes integrated into the same system that handles scheduling, billing, and practice management -- eliminating the friction of multi-system workflows.

---

## 4. Product Mechanics

Orchid is an AI-powered EHR designed specifically for independent mental health professionals, combining core practice management features with AI clinical documentation.

The core EHR layer: Orchid handles the standard EHR functions -- client intake, scheduling, session notes, billing, insurance claims, and payment collection. This is the table-stakes layer that every EHR provides.

The AI clinical documentation layer: Orchid HIPAA-compliant AI scribe listens to sessions (with client consent), transcribes the clinical conversation, and generates structured progress notes in the format required by the practitioner licensing board and insurance payers. Notes are presented as drafts for therapist review, edit, and signature -- the therapist retains clinical and legal responsibility.

The automation layer: Orchid automates manual administrative flows -- prior authorization requests, superbill generation, insurance claim submission, and payment posting.

The integration design: Rather than being an AI add-on to an existing EHR, Orchid built the EHR and the AI layer as a unified system. This eliminates the copy-paste workflow required when using separate tools and allows the AI to surface relevant clinical context as it generates each new note.

---

## 5. Key Wedge and Differentiation

Orchid wedge is vertical specificity: an EHR built for mental health practitioners only, not adapted from a generic system.

Mental health clinical documentation has distinct requirements that generic EHRs and even general AI scribes handle poorly. Mental health notes use specific formats (DAP, SOAP, BIRP) that differ from medical documentation formats. The clinical content is conversational, not examination-based. The regulatory requirements (HIPAA-specific provisions around psychotherapy notes, state licensing board requirements) differ from primary care.

The HIPAA-compliant AI scribe in a vertically integrated EHR is the specific differentiation. Orchid was one of the first EHR vendors to announce HIPAA-compliant AI scribe integration specifically for mental health (per Healthcare IT News coverage in July 2024).

---

## 6. Customer Profile

Target user: Licensed independent mental health practitioners -- Licensed Professional Counselors (LPCs), Licensed Clinical Social Workers (LCSWs), Marriage and Family Therapists (MFTs), psychologists, and psychiatrists in solo or small group private practices. These practitioners see 25-40 clients per week, accept insurance and/or private pay, and are currently using SimplePractice, TherapyNotes, or a competitor.

The buyer is also the user: Unlike enterprise health systems where IT departments make software decisions, independent practitioners make their own software purchases. This compresses the sales cycle and aligns incentive.

The switching motivation: An AI scribe that saves 10 minutes per session, for a practitioner seeing 30 clients weekly, saves 5 hours per week -- the equivalent of 2-3 additional billable sessions at $100-$200 per session. That math ($200-$600/week in recovered billable capacity) is highly compelling against an EHR cost of $99-$199/month.

---

## 7. Business Model and Pricing

Orchid uses a SaaS subscription model, standard for mental health EHRs. Specific pricing is not disclosed, but the comparable market context is:

SimplePractice: $29-$99/month (Starter, Essential, Plus tiers)
TherapyNotes: $49-$59/month per clinician
Freed (AI scribe only): $99/month

An AI-integrated EHR in this market would reasonably price at $99-$199/month for a solo practitioner, representing a premium over legacy EHRs justified by the AI scribe value and time savings.

---

## 8. Competitive Landscape

SimplePractice (acquired by Internet Brands/WebMD): The dominant market leader in independent mental health EHRs. Has announced AI features but moves slowly due to scale. The primary incumbent to displace.

TherapyNotes: Focused specifically on mental health practitioners. Solid scheduling and billing, no meaningful AI capability as of mid-2025.

Upheal: AI-specific mental health practice platform (therapy notes plus insights). More direct competitor to Orchid than SimplePractice -- similar vertical focus and AI-first positioning.

Freed: AI scribe focused on therapy sessions, priced at $99/month. Standalone tool that does not replace the EHR -- creates the multi-system friction that Orchid integrated approach resolves.

Jane App (Vancouver): Popular EHR for allied health practitioners including therapists, particularly strong in Canada. Limited AI integration.

---

## 9. Expansion Path

Near-term: Deepen the AI documentation capability -- better formatting options, more note formats, integration with specific insurance requirements by payer. Expand integrations with telehealth platforms since a significant portion of post-COVID mental health practice is telehealth-first.

Medium-term: Expand to small group mental health practices (2-10 clinicians). This is the natural growth segment -- practices that are too small for enterprise health system tools but large enough to have coordination needs that solo-practitioner tools handle poorly.

Long-term: Expand to adjacent behavioral health specialties -- substance use disorder (SUD) treatment, psychiatric nurse practitioners, neuropsychological evaluators. Further expansion could address primary care providers who also provide behavioral health services.

The platform play: An EHR is a data asset. Clinical documentation from thousands of therapy sessions, anonymized and aggregated, is potentially valuable for population health analytics and treatment outcomes research.

---

## 10. What Is Missing from Public Data

Customer count and ARR: No disclosed metrics. The company has 4 people and the Healthcare IT News and Healthcare Innovation coverage in mid-to-late 2024 suggests they were still in relatively early customer development at that point.

Pricing: No published pricing on the website.

AI scribe accuracy: No published metrics on note generation accuracy, clinician edit rates, or time savings. These are the core selling points and the absence of benchmarks is notable.

EHR switching costs: Migrating from SimplePractice requires moving client records, treatment histories, billing data, and re-establishing payment integrations.

Founder background: Joseph Pomianowski (solo listed founder) has limited public information on clinical or technical background.

Payer integration status: Mental health billing requires integration with insurance company APIs or clearinghouses (Availity, Change Healthcare). The status of these integrations is not disclosed.

---

## 11. Founder Interview Questions

1. SimplePractice has over 200,000 practitioners on its platform and has been building AI features. What specific capability gaps do you exploit in the incumbent, and why does a practitioner who has been on SimplePractice for three years switch to Orchid today rather than wait for SimplePractice to catch up?

2. The HIPAA-compliant AI scribe is your core differentiator. What is the current accuracy of the note drafts -- what percentage of the AI-generated note do clinicians typically edit, and how does edit rate change over time as the AI adapts to a practitioner style?

3. The mental health documentation space has a specific regulatory layer -- psychotherapy notes have additional HIPAA protections beyond standard medical records (45 CFR 164.508). How does Orchid handle the distinction between psychotherapy notes and progress notes in the AI system, and what was the legal analysis on appropriate retention and access policies?

4. With 4 people, how are you allocating between engineering, clinical AI, sales, and customer success? What is the ratio of therapist customers to team members currently, and what is your capacity to onboard and support customers today?

5. What is your current MoM growth rate in new practitioner sign-ups, and what does the retention curve look like after 3, 6, and 12 months on the platform?

6. Healthcare AI has a specific trust dynamic: clinicians will not use a tool they do not trust with patient data. What is your strategy for building clinical trust -- certifications, reference customers, clinical advisory board, or something else?

7. Insurance billing and claims integration is the technically and operationally hardest part of an EHR. Which payers are you currently integrated with, what is your claim acceptance rate, and what is your average time-to-payment for claims submitted through Orchid?

8. Upheal is building a similar AI-native mental health practice platform. What do you know about their traction, and how does your product differ beyond the integrated EHR versus standalone distinction?

9. Group practice is the natural next segment above solo practitioners. What are the additional product requirements for a practice with 5-10 clinicians -- scheduling coordination, shared client records, billing aggregation -- and how far is your current product from supporting that use case?

10. What is the revenue model at scale? At 10,000 practitioners paying $150/month, you have $18M ARR. What does the path to that customer count look like, what is your customer acquisition cost today, and what LTV do you see from practitioners who stay on the platform?
