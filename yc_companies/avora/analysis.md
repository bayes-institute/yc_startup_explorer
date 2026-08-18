# Avora — VC Analyst Investment Memo

**YC Batch:** F24 (Fall 2024) | **Location:** San Francisco, CA | **Category:** AI / Dental Healthcare / Clinical Intelligence
**Team:** 2 founders (Daniel Bessonov, Justin Zhou) | **Founded:** 2024 | **Website:** https://www.getavora.ai
**Data Confidence:** High — website is extensively detailed with product screenshots, workflow descriptions, testimonials, and a research report covering 35,000+ patient visits. Multiple job postings suggest active hiring. Third-party logos (Airway Dentists) are visible. The company originally launched as ShowAndTell.

---

## Industry Reality and Underlying Pain

Dental group practices and DSOs (Dental Support Organizations) — organizations that own or manage multiple dental practices — face two interconnected operational problems that directly limit their revenue and quality of care. The first is clinical documentation burden: dentists and hygienists spend significant time after each appointment writing chart notes in their Practice Management Software (PMS), a task that takes anywhere from 5 to 15 minutes per patient and is universally described as the most annoying administrative task in dental practice. This documentation time is non-billable, creates appointment scheduling pressure, and contributes directly to provider burnout, which is a significant and growing problem in the dental industry. The second problem is case presentation quality: the rate at which patients accept the treatment plans their providers recommend. Industry data consistently shows case acceptance rates in the range of 40 to 60 percent for many practices — meaning that 40 to 60 percent of clinically appropriate treatment plans are declined or deferred, representing both lost revenue and unfulfilled patient care.

These two problems are connected because clinical documentation quality directly affects case presentation quality. Providers who are time-pressed skip documentation detail; incomplete records make follow-up harder and reduce the precision of treatment plan communication. DSOs, which aggregate multiple practices under a single operational structure, care deeply about both metrics because they are directly correlated with revenue per provider and patient lifetime value. A DSO managing 50 practices where average case acceptance improves by 10 percentage points across 250,000 annual appointments is looking at tens of millions of dollars in additional collected revenue.

The third problem — which Avora addresses through its coaching and analytics capabilities — is clinical consistency. In a multi-location DSO, provider performance varies significantly across locations: some providers have high case acceptance rates and excellent patient communication, others do not, and the DSO historically has no systematic mechanism to identify the gap, diagnose the cause, and address it at scale. This problem has historically been managed through periodic in-person coaching, mystery shopping, or manual review of appointment recordings — all of which are expensive, slow, and non-scalable.

## Why This Problem Deserves a Company Now

The combination of voice AI for medical documentation and LLM-based analysis of clinical conversations has crossed a capability threshold that makes Avora's product genuinely viable. Ambient clinical documentation — AI that listens to a clinical encounter and produces a structured chart note without requiring provider input — has been demonstrated in primary care (Nuance DAX, Suki) and is now moving into dental. The specific dental documentation challenge (dental terminology, treatment codes, perio charting nomenclature) requires purpose-built training data and domain models, which creates both a barrier to entry and a specialization advantage for companies like Avora that commit to the vertical.

The AI coaching layer — analyzing conversation quality, scoring case presentation behaviors, and providing provider-specific feedback — is enabled by the same underlying voice-to-text and semantic analysis infrastructure. The business case is compelling: Avora claims a 22% lift in treatment plan acceptance rate across 35,000+ patient visits, which is a verifiable, revenue-attributable claim that a DSO can validate against their own data within a 30-day pilot. This makes the sales cycle faster and the conversion more certain than most enterprise software categories.

## What Customers Did Before

Clinical documentation in dental has historically been a fully manual process: providers either dictate notes immediately after the appointment or, more commonly, complete chart notes at the end of the day from memory. Both approaches produce notes of variable quality and completeness. Some DSOs have experimented with scribes (dedicated staff who sit in the operatory and document in real time), but this approach is expensive (requires one additional hire per chair), adds complexity to the appointment environment, and has been resisted by many patients who prefer privacy.

Case presentation coaching has historically been managed through: periodic training sessions (dental continuing education on communication skills), ad-hoc manager observation and feedback, and in some more sophisticated DSOs, structured mystery shopping programs where trained observers sit in on appointments. All of these approaches are expensive, infrequent, and deliver feedback days or weeks after the appointment — by which point the provider has no recollection of the specific interaction that triggered the feedback. Avora's model of delivering automated, appointment-specific coaching within minutes of the encounter is a structural improvement over all historical alternatives.

## Product Mechanics

Avora works through a three-step workflow. The provider initiates a recording with a single tap at the start of the appointment. Avora listens in real time, capturing both the provider's clinical exam findings and the patient conversation. After the appointment concludes, Avora processes the recording and delivers two outputs: a structured chart note that appears directly inside the PMS (verified for clinical accuracy with source citations to the specific conversation moments), and a case presentation scorecard that grades the provider's communication performance across multiple behavioral dimensions.

The chart note is distinguished from generic AI clinical documentation by its auditability: every line in the note traces back to the exact conversation moment that generated it. This is critical in a healthcare context where chart note accuracy has legal and compliance implications. The PMS write-back integration means providers do not need to copy and paste from a separate tool — the note appears where they already work. The platform supports provider review and editing before final save.

The scorecard layer is where Avora's business model differentiation is clearest. The scoring rubric is customizable: each DSO can configure the specific communication behaviors they want measured (rapport building, clinical explanation clarity, financial objection handling, treatment urgency communication) and set their own benchmarks. The Agent Trainer module allows the DSO to encode its specific SOPs, verbiage preferences, and case presentation standards into the AI scoring model, creating a DSO-specific coaching system rather than a generic one. Group-level analytics aggregate provider and location trends, identify coaching queues (providers below benchmark who need intervention), and track improvement over time.

## Key Wedge and Differentiation

The key wedge is the combination of clinical documentation and case presentation coaching in a single platform, with the DSO-level analytics layer that makes it most valuable to the group operator rather than just the individual provider. Most ambient documentation tools (when they exist in dental) focus solely on the clinical note. Most sales coaching tools (in other industries) focus solely on conversation quality. Avora combines both in a way that creates a feedback loop: better documentation quality correlates with better case presentation quality because the provider is more confident in their clinical findings when they are not simultaneously trying to remember what to document.

The customization capability — the Agent Trainer module — is the primary moat against commoditization. A DSO that has spent several months encoding its clinical protocols, communication standards, and performance benchmarks into Avora's coaching model has built a proprietary coaching system that is specific to that organization. Switching to a competitor means losing that accumulated configuration. Combined with the time-series performance data that Avora accumulates across thousands of provider-level appointments, the switching cost compounds over time.

## Customer Profile

The buyer is a VP of Operations, Chief Dental Officer, or Regional Director at a DSO or dental group managing multiple locations. The user is the individual dental provider — hygienist, associate dentist, or treatment coordinator — who interacts with the product chairside. The evaluation criterion is demonstrated lift in case acceptance rate and reduction in documentation time, both of which can be measured quantitatively. Testimonials on the website from named DSOs (including one reporting "best month" for net collections and treatment acceptance after implementing Avora) provide the social proof that accelerates this evaluation. The claimed 22% lift in treatment plan acceptance across 35,000+ visits is the headline proof point that drives inbound evaluation from DSO operators.

## Business Model and Pricing

No pricing is disclosed publicly. The most plausible model (inference) is a per-provider or per-location SaaS subscription, with the DSO as the contracting entity. Dental practice SaaS typically ranges from $300 to $1,500 per provider per month depending on feature depth and integration complexity. A platform that is associated with a measurable 22% lift in case acceptance — which translates directly to revenue — can command pricing at the high end of this range and may justify value-based components (a percentage of documented revenue improvement). Implementation fees for the Agent Trainer configuration and PMS integration are likely for enterprise DSO contracts.

## Competitive Landscape

The primary competitive landscape includes: Nuance DAX Copilot and Suki (AI ambient documentation, primarily focused on medical rather than dental, less specialized for dental terminology and coding), Pearl AI and VideaAI (dental AI, but focused on imaging analysis — X-ray interpretation — rather than documentation and coaching), Dentrix Ascend and Eaglesoft (the incumbent PMS platforms, which could add ambient documentation features but have historically been slow to innovate), and generic sales coaching tools (Gong, Chorus) which are not purpose-built for clinical environments and lack HIPAA compliance for healthcare use cases.

Avora itself acknowledges Pearl AI and VideaAI as alternative comparisons on the website, explicitly positioning its documentation, perio, and coaching capabilities against their imaging-focused offerings. The competitive risk is Nuance (now owned by Microsoft) expanding its dental coverage, or a well-funded startup entering specifically with dental ambient documentation — but the coaching layer, which requires DSO-specific configuration and accumulates organizational data over time, is meaningfully harder to replicate.

## Expansion Path

The logical expansion path begins with deepening the dental DSO customer base (there are thousands of DSOs in the US, ranging from 2-location groups to 1,000-location chains), then expanding the coaching capability to additional dental roles (orthodontic treatment coordinators, oral surgery schedulers) and into adjacent healthcare verticals (primary care, optometry, chiropractic) that have similar documentation burden and case presentation quality problems. International expansion into the UK and Canadian dental markets, which have similar DSO consolidation trends, is a medium-term opportunity.

## What Is Missing from Public Data

The 35,000+ visit dataset underlying the 22% lift claim is referenced but not described in methodological detail — the patient population, the time period, and the comparison baseline are not specified. No specific DSO customer names are disclosed (though testimonials with titles and group names are provided). No revenue figures or ARR data are available. The depth of current PMS integrations — which specific practice management systems Avora writes back into — is not enumerated. The size and nature of the Airway Dentists deployment visible on the website is not described.

## Founder Interview Questions

1. The 22% lift in treatment plan acceptance across 35,000+ visits is your primary proof point. Can you describe the methodology: what was the comparison baseline, how was attribution determined, and what was the timeframe?
2. How many distinct DSO or group practice customers does Avora currently have, and what is the average number of providers per customer?
3. The Agent Trainer module is your primary moat claim. How long does it take for a DSO to configure their coaching model to the point where it is meaningfully better than the generic version?
4. What PMS systems does Avora currently write chart notes back into, and how does the integration work technically?
5. Nuance DAX Copilot has Microsoft distribution behind it. If Microsoft expands aggressively into dental, what is your defense?
6. HIPAA compliance in a product that records patient conversations is a significant compliance burden. Walk me through your data handling, storage, and patient consent approach.
7. What is your current ARR and net revenue retention, and how has growth trended over the last two quarters?
8. The company originally launched as ShowAndTell. What changed between that initial positioning and Avora's current focus, and what did you learn from the pivot?
9. What is the highest-friction part of the DSO sales process — is it IT security review, provider adoption, or the patient consent workflow?
10. What is the three-year product vision? Do you see Avora becoming the operating system for the DSO clinical workflow, or do you see it remaining focused on documentation and coaching?
