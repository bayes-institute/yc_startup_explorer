# Investment Memo: Glass Health (glass-health)
**YC Batch:** W23 | **Stage:** Seed | **Location:** Remote | **Founded:** 2021

---

## 1. Industry Reality and Underlying Pain

Clinical decision-making operates under conditions of extraordinary information density and time scarcity. The average primary care encounter lasts 15-18 minutes. During that window, a clinician must synthesize the patient's presenting complaint, medication list, lab values, imaging results, and relevant clinical history against a background of medical literature that doubles roughly every 73 days. The result is a well-documented gap: clinicians cannot possibly stay current with the relevant literature for every differential they encounter, and cognitive load contributes materially to diagnostic error. Diagnostic error is estimated to affect approximately 12 million Americans annually and contributes to 40,000-80,000 deaths per year.

Simultaneously, clinical documentation is a crisis of its own making. Physicians spend an estimated 34-55% of their workday on administrative documentation tasks, with EHR note completion representing the single largest time sink. Physician burnout, which has reached epidemic levels, is directly correlated with documentation burden. The documentation problem is both a quality-of-life issue for clinicians and a capacity constraint on the healthcare system.

---

## 2. Why This Problem Deserves a Company Now

The clinical AI moment is now because three capabilities converged simultaneously in 2022-2023. First, large language models demonstrated the ability to process and synthesize medical literature at a level approaching or exceeding specialist-level performance on clinical benchmarks (GPT-4 passing USMLE, Glass ranking above OpenAI and Anthropic models on the Harvard-Stanford ARISE NOHARM clinical safety benchmark). Second, real-time speech-to-text reached quality sufficient for ambient documentation without clinician editing burden. Third, the regulatory environment -- while still evolving -- has created pathways (software as a medical device, clinical decision support exemptions) that allow AI to assist clinical judgment without triggering full FDA device approval.

---

## 3. What Customers Did Before

Before Glass Health and comparable tools, clinicians relied on: (a) UpToDate and DynaMed -- subscription-based clinical reference tools that require the clinician to know what to look for and manually retrieve it; (b) PubMed search -- powerful but unstructured; (c) specialist consultation for complex differential diagnosis questions, which is expensive and slow; (d) medical education and personal experience -- the tacit knowledge a clinician accumulates over a career, subject to recency bias and coverage gaps; (e) manual note-taking and dictation with transcription services (Dragon Medical) for documentation -- accurate but not intelligent. None of these solutions provide a real-time, patient-context-aware clinical intelligence layer.

---

## 4. Product Mechanics

Glass Health operates on two tracks that are increasingly converging:

**Clinical Decision Support:** The clinician inputs a patient summary or clinical question. Glass synthesizes a differential diagnosis -- ranked by likelihood and supporting evidence -- and a corresponding clinical plan. Every response is grounded in peer-reviewed medical literature from leading journals. The system does not simply retrieve articles; it synthesizes clinical reasoning and cites the evidence base. This is the capability benchmarked in the Harvard-Stanford ARISE NOHARM evaluation, where Glass ranked above models from OpenAI and Anthropic.

**Ambient Scribing:** Glass listens to the clinical encounter in real time (via microphone, with consent-based recording), then generates a structured clinical note -- HPI, assessment, plan -- that the clinician reviews and approves rather than writing from scratch. This directly attacks the documentation time burden.

The product serves MDs, NPs, PAs, PharmDs, and DDSs across every major specialty and setting. The company reports clinicians in multiple countries. The platform targets practices and health systems rather than just individual clinicians, suggesting an institutional (B2B) go-to-market alongside a bottom-up (individual clinician) adoption path.

---

## 5. Key Wedge and Differentiation

The founding team's combination is unusual and defensible: Dereck Paul is an MD (internal medicine resident at Brigham and Women's/Harvard, medical student at UCSF) who can evaluate clinical output quality with physician-level judgment; William Hart is a serial 2x YC entrepreneur with a PhD in Physics from Imperial College. This founding composition -- domain expert with credibility inside the medical community plus technical operator with startup execution experience -- is the most defensible starting position in clinical AI.

The benchmark performance is a concrete differentiation signal. Ranking above OpenAI and Anthropic models on a physician-validated clinical safety benchmark is a real credential that matters in a domain where wrong answers can harm patients. This performance claim is verifiable and cited to a named academic evaluation (ARISE NOHARM), giving it credibility that a marketing claim would not.

The clinical literature grounding is a design decision, not just a feature. By anchoring every response in peer-reviewed evidence, Glass builds trust with the clinician community (who are trained to reason from evidence) and reduces hallucination risk in a domain where hallucinations are dangerous.

---

## 6. Customer Profile

**Primary user:** Practicing clinicians (MDs, NPs, PAs, PharmDs) at the point of care -- at a workstation or bedside, during chart review, or during a patient encounter itself for ambient scribing.

**Primary buyer:** For institutional deployment: health systems, hospital networks, large multispecialty practices. The economic buyer is typically a CMO, CMIO, or VP of Clinical Informatics. For individual adoption: self-paying clinicians who discover the product through word of mouth or professional community channels.

The clinical community is notably relationship-driven and trust-gated: physician adoption happens through peer recommendations, not cold outreach. A product used by a respected physician at a leading academic medical center spreads through their network in ways that traditional B2B SaaS distribution does not replicate.

---

## 7. Business Model and Pricing

Glass Health raised $5M in September 2023, with participation from Breyer Capital and Y Combinator. Pricing is not publicly disclosed. Likely model involves:

- **Individual clinician subscription:** A per-seat monthly or annual fee, potentially $50-$150/month per clinician, consistent with UpToDate's pricing of $600/year.
- **Institutional licensing:** Per-seat or per-organization enterprise agreements with health systems, including implementation support, security review (SOC-2 and HIPAA compliance requirements), and integration with EHR systems.
- **Ambient scribing as an add-on or bundled tier:** Scribing tools from competitors (Nuance DAX, Abridge, Suki) price at $150-$400/month per clinician or are included in enterprise agreements. Glass's ability to bundle decision support and scribing in one platform is a pricing and consolidation argument.

---

## 8. Competitive Landscape

The clinical AI space is densely populated and rapidly evolving:

- **Nuance DAX (Microsoft):** The dominant ambient scribing product, embedded in Epic via Microsoft-Epic partnership. Massive distribution advantage; does not offer clinical decision support.
- **Abridge:** Strong ambient scribing with academic medical center partnerships. Backed by General Catalyst.
- **Suki AI:** Ambient scribing with EHR integration focus. Lighter clinical intelligence layer than Glass.
- **UpToDate (Wolters Kluwer):** The gold standard for clinical reference. Not AI-synthesized; clinician must query manually. 2M+ physician users is a powerful network effect but also an acquisition opportunity for Glass.
- **Doximity AI:** Broad clinician platform with growing AI features. Distribution advantage but clinical intelligence not the core focus.
- **August Health, Cohere Health, Ambience Healthcare:** Various niches in clinical AI -- prior authorization, care coordination, scribing.

Glass's differentiated position is the combination of clinical decision support and ambient scribing on a single platform, with independently validated benchmark performance above major AI labs. No other company clearly owns this combination at scale.

---

## 9. Expansion Path

**Near-term:** Deepen EHR integration (Epic, Cerner/Oracle Health) to make Glass a native part of the clinical workflow rather than a parallel tool. EHR integration is the gating factor for institutional adoption.

**Medium-term:** Expand from individual clinician tool to full clinical workflow intelligence -- pre-visit prep, documentation, post-visit follow-up, and population health analytics. The ambient layer captures clinical encounter data that, with appropriate patient consent, becomes a longitudinal intelligence layer.

**Long-term:** The patient-facing product (navigating health with the clearest possible picture of healthcare records and data) is a massive adjacent market. A Glass layer for patients that synthesizes their own health record and communicates it in plain language represents the consumer health intelligence opportunity -- potentially larger than the B2B clinical market. International expansion is also notable: the company already reports clinicians in multiple countries, and clinical AI is broadly underserved outside the US where Nuance's distribution advantage is weaker.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** The $5M raise in 2023 was at an undisclosed valuation; ARR, paying customer count, and institutional contracts are not public. Given 7 employees in 2025, the revenue scale is likely early but the trajectory matters.
- **EHR integration status:** The current depth of Epic/Cerner integration is unclear. This is the key bottleneck for institutional adoption.
- **Clinical outcome evidence:** Benchmark performance on test sets (ARISE NOHARM) is credible but does not directly demonstrate improved patient outcomes or reduced diagnostic error in real-world clinical settings. Prospective clinical studies would be transformative for enterprise sales.
- **Regulatory posture:** Whether and how Glass is navigating FDA clinical decision support guidance (the 21st Century Cures Act's exclusions for CDS software) is a critical risk that is not publicly documented.
- **Retention and usage:** How deeply do clinicians embed Glass in their daily workflow? Daily active use versus occasional consultation is a material difference in the product's value delivery.

---

## 11. Founder Interview Questions

1. What is your current ARR and how many paying institutions versus individual clinicians are on the platform -- and how does that ratio reflect your go-to-market intent?
2. The Harvard-Stanford ARISE NOHARM benchmark result is compelling -- walk me through exactly what was measured, what Glass was competing against, and how the evaluation was conducted.
3. How are you navigating FDA clinical decision support guidance, and do you have a legal opinion that your product falls within the CDS software exemption under 21st Century Cures?
4. What is the current state of your EHR integration -- are you in Epic's App Orchard, and what does a typical institutional deployment process look like from LOI to go-live?
5. Nuance DAX is embedded in Epic for Microsoft and has an entrenched distribution advantage in ambient scribing -- what is your competitive strategy in accounts where Nuance is already deployed?
6. Dereck, as a practicing physician, how do you characterize the clinical cases where Glass's differential and plan are genuinely superior to what a good clinician would generate independently -- where does the product add the most value?
7. What is your patient-facing product vision and how soon do you plan to invest in that surface? Is it a distraction from the clinician product or a strategic priority?
8. What does your clinical advisory infrastructure look like -- who validates that the output Glass produces meets physician standards across specialties outside of internal medicine?
9. How do you handle the liability question when a clinician acts on a Glass-recommended differential diagnosis that turns out to be incorrect -- what is your contractual and ethical posture?
10. Given that you have 7 employees in 2025, what has constrained your growth and hiring, and what is the plan to accelerate in the next 18 months?
