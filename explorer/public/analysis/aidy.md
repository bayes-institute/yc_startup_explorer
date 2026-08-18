# Aidy — VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** Digital Health / Consumer Health Services
**Team:** 3 founders (2 listed as active) | **Founded:** 2024 | **Website:** https://www.aidyhq.com/
**Data Confidence:** Medium-High — Website fully crawled with detailed product features; SMS-based interface documented; product appears live and accessible; YC profile is detailed

---

## Industry Reality and Underlying Pain

Inflammatory Bowel Disease (IBD) — comprising Crohn's Disease and Ulcerative Colitis — affects approximately 3 million Americans and tens of millions globally. It is a chronic, relapsing condition with no cure, characterized by unpredictable flares, complex medication regimens, significant dietary sensitivities, and substantial impact on quality of life. Unlike conditions that follow a predictable course, IBD is highly individual: two patients with the same diagnosis can have dramatically different trigger foods, different disease patterns, different medication responses, and different quality-of-life impacts.

The management challenge for IBD patients is fundamentally informational. Gastroenterologists see their patients every three to six months — a relatively rare touchpoint for a condition that changes continuously. Between appointments, patients are supposed to monitor their symptoms, adhere to often-complex medication schedules (including biologics requiring monthly infusions or biweekly injections), track dietary impacts, and identify patterns that help them avoid flares. In practice, most patients do this poorly: they journal inconsistently, lose track of medication timing, struggle to identify trigger foods without systematic tracking, and arrive at GI appointments unable to accurately report how they have been feeling. The GI physician then makes treatment decisions based on incomplete, retrospective patient recollection rather than longitudinal data.

The consequence is suboptimal care at significant cost. IBD is expensive: biologics (Humira, Stelara, Entyvio, Skyrizi) cost $20,000-60,000/year at list price. Hospitalizations for severe flares cost $20,000+ each and are often preventable with better early warning and intervention. Non-adherence to biologic treatment is a major driver of both treatment failure (costing the healthcare system when patients escalate to higher-cost treatments) and patient suffering (unnecessary flares). A tool that meaningfully improves adherence, helps patients identify triggers, and enables more productive GI appointments has a large potential impact.

## Why This Problem Deserves a Company Now

Aidy's founding in 2024 and YC W24 batch reflects a specific enabling condition: LLMs capable of having nuanced, empathetic conversations about health conditions. Previous attempts at IBD apps (including the App Store's thin catalog of symptom trackers) were limited by rigid questionnaire formats that patients quickly abandoned. The failure mode was universal: asking a patient to "rate your abdominal pain on a scale of 1-10" every day produces data that patients find tedious to enter and that does not capture the contextual richness of how they actually experience their condition.

Conversational AI changes this equation. A text message conversation with Aidy can capture the same clinical data ("How many times did you use the bathroom today? Any blood?") in a context that feels like checking in with a knowledgeable friend rather than filling out a medical form. The LLM can follow up naturally ("You mentioned cramping this morning — was that before or after you ate? What did you have?"), producing richer data than any structured questionnaire while requiring less effort from the patient.

The regulatory timing is also favorable: the FDA's 2019 De Novo authorization for digital health tools and the Digital Health Center of Excellence's frameworks have created a clearer path for apps that support, rather than replace, clinical decision-making. Aidy is positioned as a supplementary tool that helps patients communicate with their GI team, not as a diagnostic or prescribing system.

## What Customers Did Before

IBD patients before Aidy used a combination of paper symptom diaries, generic journaling apps, and the scattered collection of IBD-specific apps in the App Store (many abandoned, few well-maintained). The IBD App by Ferring Pharmaceuticals and GI Buddy by Salix are examples of disease-specific apps backed by pharmaceutical companies, but their primary purpose is adherence support for specific products rather than comprehensive disease management.

Some patients used Cara Care (a gut health app) or MySymptoms (a general food and symptom tracker) but found these tools too general for IBD-specific tracking needs, particularly for biologic adherence and the clinical indices (Harvey-Bradshaw Index for Crohn's, Mayo Score for UC) that GI physicians use to assess disease severity.

The most common alternative — and the most telling indicator of unmet need — was simply not tracking. Most IBD patients arrive at their GI appointments with minimal data about how they have felt over the past three months, forcing the GI physician to make treatment decisions based on rough recollection. This is a known clinical problem that consistently frustrates both patients and physicians.

## Product Mechanics

Aidy operates through two modalities: a mobile app and an SMS-based text interface. The SMS interface ("Text Aidy to get started in seconds" with a dedicated phone number) is particularly thoughtful — it meets patients where they are without requiring an app download, and the conversational SMS format reduces the friction barrier that kills most health tracking apps.

The core product is a daily check-in system that tracks four domains: diet (snap pics or describe meals; the app identifies trigger patterns over time), symptoms (key symptoms for flare detection, captured with minimal friction), treatments (medication adherence reminders and logging for pills, injections, and infusions), and trend analysis (longitudinal disease activity using validated clinical indices).

The AI generates several types of insights: identifying dietary trigger patterns (which foods correlate with symptom worsening), tracking disease severity trends using validated clinical indices (the Harvey-Bradshaw Index for Crohn's, the Simple Clinical Colitis Activity Index for UC), and generating physician-ready reports that patients can share at their GI appointments.

The learning center is a distinctive content investment: hundreds of evidence-based articles covering every aspect of IBD management, organized by topic. This serves both as patient education and as SEO/organic discovery — patients searching for information about their condition find Aidy's content and are introduced to the tracking product. The articles appear to be actively maintained (article dates in June 2026 visible in the crawled data).

The insurance coverage tool is specifically useful: patients can look up whether their IBD biologic medication is covered by their insurer, what prior authorization requirements apply, and what step therapy is required. This addresses a specific practical pain that IBD patients universally experience: the insurance bureaucracy around expensive biologic medications.

## Key Wedge and Differentiation

The primary wedge is the conversational interface for health tracking. The core insight — that patients will engage more consistently with a conversational check-in than with a form-based symptom log — is well-supported by the behavioral science of habit formation and the failure rates of traditional health apps. If Aidy can achieve 5x the daily engagement of a form-based competitor, the longitudinal data quality becomes meaningfully better, which produces better insights, which increases patient value, which increases retention.

The clinical index integration is a genuine differentiator: using the Harvey-Bradshaw Index and similar validated scoring systems rather than proprietary "wellness scores" makes Aidy's output directly useful to GI physicians and creates a professional context for the app rather than a consumer wellness one.

The SMS-first design is also differentiated: SMS apps do not require App Store discovery, do not require app updates, and do not require the behavioral commitment of installing and learning a new app. The lower onboarding friction could drive meaningfully broader adoption within the IBD community.

## Customer Profile

The user is an IBD patient — adult, diagnosed with Crohn's Disease or Ulcerative Colitis, managing an ongoing chronic condition. The product is explicitly free ("All free" stated prominently on the website), suggesting Aidy is not yet charging patients directly and may be pursuing a different monetization model (pharmaceutical partnerships, healthcare system contracts, insurance company contracts).

The healthcare provider — the GI physician — is an important secondary stakeholder. If GI physicians start recommending Aidy to their patients, adoption rates would jump significantly. The physician-ready report feature is designed to facilitate this: a patient who shows their GI a well-organized Aidy report of their past three months of symptoms and diet changes is providing meaningful clinical value that the physician did not have before.

## Business Model and Pricing

The product is described as free, which raises the immediate question of the monetization model. The YC profile describes Aidy as a "mobile app helping people better manage chronic health conditions" — a consumer health services model. The most likely monetization paths are:

Pharmaceutical partnerships: pharma companies marketing IBD biologics (Abbvie for Humira, Janssen for Stelara, Takeda for Entyvio) have strong financial incentives to support adherence programs, as higher adherence means less treatment failure, less switching to competitor biologics, and better outcomes data. Abbvie has historically invested heavily in Humira adherence support programs.

Healthcare system contracts: hospital systems and large GI practices might pay for Aidy as a patient engagement tool that reduces unnecessary hospitalizations and improves the quality of appointments.

Insurance company contracts: payers who are covering expensive biologics have financial incentives to support adherence (reducing the cost of non-adherence) and to support proactive flare management (reducing hospitalization costs).

The "free" positioning may be a deliberate strategy to build a large patient user base first, then monetize through healthcare system or pharmaceutical channels — a common B2B2C strategy in digital health.

## Competitive Landscape

The IBD-specific app landscape is thin and fragmented. Direct competitors include: Cara Care (general gut health, not IBD-specific), GI Buddy by Salix (focused on a specific medication), IBD App by Ferring (similarly focused), and various generic symptom tracking apps (MySymptoms, Bearable). None of these combine conversational AI, clinical indices, physician-ready reports, and comprehensive content in the way Aidy does.

The broader competitive threat comes from large health platforms (MyChart / Epic's patient portal, Apple Health, Google Health) that could add IBD-specific tracking to their existing health data platforms. These incumbents have the distribution advantage of being the default digital health interface for patients, but they are unlikely to build disease-specific depth for IBD.

## Expansion Path

The IBD market is the validation wedge, but the model is explicitly transferable to other chronic conditions. The description says "beginning with Inflammatory Bowel Disease" — signaling intent to expand. The natural adjacencies are other GI conditions (IBS, celiac disease, gastroparesis), other autoimmune conditions with complex management (multiple sclerosis, lupus, rheumatoid arthritis), and ultimately any chronic condition where patient-generated longitudinal data, medication adherence, and regular check-ins are clinically important.

The content library (hundreds of articles on IBD) and the clinical index infrastructure can be replicated for other conditions. The conversational AI interface is condition-agnostic. The expansion path is to become the platform for managing chronic conditions across the spectrum, not just IBD.

## What Is Missing from Public Data

The business model and pricing are not disclosed — the product appears to be free, but how Aidy monetizes or plans to monetize is not clear from public data. User count, daily active users, and engagement metrics are not disclosed. The accuracy of the AI's trigger pattern identification — the core clinical claim — is not validated in public studies. The physician adoption and recommendation rate is not available. Whether Aidy has engaged with FDA as a regulated medical device (Software as a Medical Device) is not clear, which could be a significant regulatory risk for the clinical claims being made.

## Founder Interview Questions

1. The product is listed as free — what is your monetization model, and have you had any conversations with pharmaceutical companies or healthcare systems about partnership revenue?
2. What is your daily active user rate and what is the Day 30 retention for new users who start tracking — the common failure mode for health apps is engagement drop-off after initial enthusiasm?
3. The trigger pattern identification is the core value proposition — how do you validate that the patterns your AI identifies are statistically real rather than spurious correlations in small samples?
4. Have you engaged with FDA about the regulatory classification of your product — are you treating this as a wellness app or as a software as a medical device requiring clearance?
5. How many GI physicians have received and reviewed Aidy-generated reports from their patients, and what is their qualitative reaction to the data quality and format?
6. The SMS interface is distinctive — what percentage of your active users use SMS exclusively versus the mobile app, and which interface produces better retention?
7. You mention expanding beyond IBD — what is the trigger for expanding to the next condition, and have you started exploring what that expansion would look like?
8. The healthcare system and pharmaceutical partnership route is the logical monetization path — which is more promising based on your early conversations, and what would a first partnership look like?
9. Your content library has hundreds of articles updated through June 2026 — is this content primarily an SEO acquisition strategy, and how much organic traffic is it driving to the app?
10. What is the most common piece of feedback you receive from IBD patients who use Aidy regularly about how it has changed their experience managing their condition?
