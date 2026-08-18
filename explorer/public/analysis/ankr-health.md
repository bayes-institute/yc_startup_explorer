# Ankr Health — VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** Houston, TX | **Category:** Generative AI, Telehealth, Digital Health B2B
**Team:** 30 | **Founded:** 2022 | **Website:** ankr.us
**Data Confidence:** Low — website blocked by security verification during crawl; relying on YC profile and founder bios

---

## Industry Reality and Underlying Pain

Telehealth 1.0 — the video visit paradigm that exploded during COVID-19 — is failing at scale. Ankr Health's own framing is blunt: adoption has dropped to below 5% because it is inefficient and unintelligent. This is a credible observation. The pandemic-driven spike in telehealth utilization was a forced experiment that revealed the limitations of the model. A video visit replicates the visual component of an in-person appointment but does nothing to address the operational overhead that makes clinic care efficient: a front desk that pre-screens and schedules, a medical assistant who takes vitals, records chief complaint, and updates the chart before the physician enters the room, and a scribe who documents the encounter in real time. Remote the physician but leave everything else in place, and you have simply moved one node in a workflow that remains largely manual.

The result is that telehealth became a tool for simple, episodic care — prescription refills, routine follow-ups, minor acute complaints — and remained essentially unusable for complex or chronic disease management. The physician who uses telehealth without support staff is doing the clinical work and the administrative work simultaneously, which limits how many patients they can see and reduces the quality of documentation. The operational cost of running a virtual clinic without the infrastructure equivalent of physical clinic staff is high enough that most physicians have found the economics unattractive.

The specific pain point Ankr's founder Arpit Rao describes is visceral: his patient nearly died from a preventable brain bleed because they forgot to monitor their blood pressure at home. The failure was not clinical judgment — it was the absence of a system that could automate the monitoring reminder, surface the deteriorating data, and prompt clinical action without requiring the patient to self-manage. This is the gap between what telehealth promised and what it delivered.

## Why This Problem Deserves a Company Now

Generative AI creates the enabling condition that did not exist during Telehealth 1.0. The functions of clinic staff that are most amenable to automation — appointment scheduling and reminders, pre-visit symptom collection, insurance verification, post-visit documentation, prescription refill processing — are all language-intensive tasks that can now be handled by AI systems with sufficient quality for clinical use. A generative AI front desk can handle incoming patient messages, route them to the appropriate team member, and draft responses for clinical review. An AI medical assistant can collect structured history before the visit, allowing the physician to walk into the encounter with the relevant information already organized. An AI scribe can transcribe and structure the clinical encounter in real time.

The second enabling condition is the maturation of EHR integration standards. FHIR (Fast Healthcare Interoperability Resources) and the ONC's information blocking rules have created a more open data exchange environment than existed in 2015. A virtual clinic platform that integrates with a health system's existing EHR — rather than demanding a separate documentation system — can now be credibly positioned as an extension of the existing clinical workflow rather than a replacement for it.

The co-founder Shivani Rao's background running $135 million ARR subspecialty clinics and leading telehealth deployment in a top-20 health system is the operational insight that makes Ankr's positioning credible — she knows exactly what the staffing model looks like and what functions can be safely automated.

## What Customers Did Before

Clinics attempting virtual care without Ankr either staffed their telehealth program with the same ratio of clinical and administrative staff as their physical clinics (expensive, defeating the operational benefit of virtual), or they ran lean and accepted lower throughput and documentation quality. The workaround for physician burnout in telehealth was often simply seeing fewer patients — accepting a lower panel size in exchange for managing the administrative load personally. Some practices used point-solution tools: a separate scheduling tool, a separate patient messaging tool, a separate documentation tool — none of which were integrated into a coherent virtual clinic workflow.

The claim that an average clinic using Ankr generates $1M in new revenue per year is striking if accurate. This would imply that the primary value is not cost reduction but revenue generation — enabling physicians to see significantly more patients than they otherwise could by offloading the administrative work that constrained throughput. This is the right framing for physician buyers, who think in terms of revenue per patient rather than cost per interaction.

## Product Mechanics

Based on the YC description, Ankr recreates the functions of three specific clinic roles using generative AI: front desk (scheduling, insurance verification, patient communication), medical assistants (pre-visit history collection, vital sign monitoring prompts, care gap identification), and scribe (encounter documentation, structured note generation). These AI agents operate asynchronously and in real time to support the physician's workflow without requiring the physician to manage them directly.

The platform integrates with "all top EHRs" according to the YC description, which is critical for adoption in mid- to large-sized healthcare organizations. The website was inaccessible during the crawl (blocked by security verification), so specific product mechanics beyond the YC description are not available from public data.

## Key Wedge and Differentiation

The key insight is going after the operational infrastructure problem that made Telehealth 1.0 fail rather than the clinical quality problem. Most telehealth companies focused on the physician-patient video interaction. Ankr is focused on the surrounding operational layer that makes the physician-patient interaction efficient — the same layer that physical clinics invest heavily in staffing. By making that layer AI-powered and therefore infinitely scalable, Ankr can theoretically allow a single physician to run a virtual clinic with the throughput and quality of a fully staffed physical practice.

The physician-as-customer insight is also important. Ankr is working with physicians and health systems rather than building a direct-to-consumer telehealth platform. The physician has the license, the patient relationship, and the clinical judgment — Ankr provides the operational infrastructure. This is a less capital-intensive model than direct-to-consumer telehealth, which requires building patient acquisition and clinical capacity simultaneously.

## Customer Profile

The buyer is the physician practice owner or medical director at a mid- to large-sized healthcare organization — someone who controls clinic operations budget and is accountable for both clinical quality and revenue per physician. The use case is broad across clinic types (the YC description mentions "all types of clinics"), but the $1M revenue per year claim suggests the ideal customer is a specialty or subspecialty practice where the per-visit revenue is high enough that increased throughput generates meaningful revenue. Oncology, cardiology, and chronic disease management practices are plausible priority targets given the founder's oncology background.

The decision to integrate with existing EHRs rather than displace them is critical for adoption in mid- to large-sized health systems, where the IT governance process for new EHR-touching software is substantial.

## Business Model and Pricing

No pricing data was available from the crawled website. The revenue model is (inferred) a SaaS subscription to physician practices or health systems, likely structured around number of physicians or patient encounters supported. The claim of $1M in new revenue per clinic per year suggests pricing well above typical SaaS tool rates — if Ankr captures 10-20% of the value it generates, that implies potential contract values of $100,000-$200,000 per year per clinic, which would be consistent with a mid-market or enterprise health IT pricing model.

## Competitive Landscape

Ankr competes in a rapidly crowding market of AI-powered clinical workflow tools. Abridge and Nabla focus specifically on AI scribe functionality. Suki AI builds voice-enabled AI assistants for documentation. Nuance (acquired by Microsoft) has DAX Copilot for ambient clinical intelligence. Commure focuses on healthcare workflow automation more broadly. The distinction Ankr is drawing is that these competitors address individual workflow functions while Ankr is building the complete operational stack for a virtual clinic — the full staffing replacement rather than a single tool augmentation.

The risk in this positioning is that best-of-breed point solutions in each function (AI scribe, AI scheduling, AI patient communication) might outperform an integrated suite in each individual capability, and that EHR vendors like Epic and Oracle Health are building AI features into their platforms that could make third-party workflow tools redundant.

## Expansion Path

The logical expansion from specialty virtual clinics is into hospital-employed physician groups and large health system ambulatory networks, where the operational efficiency argument is compounded by the scale of patient populations served. International expansion to health systems with similar structural challenges — the UK NHS, the Canadian provincial systems — is possible though regulatory and EHR integration complexity is significant.

A platform expansion into chronic disease management — where the front-desk, medical assistant, and scribe functions are supplemented by ongoing patient monitoring, medication adherence tracking, and care gap management — would deepen the value proposition and increase switching costs.

## What Is Missing from Public Data

The website was inaccessible during the crawl, which is a significant gap. No product screenshots, feature descriptions, pricing information, or customer case studies are available from the website. The $1M revenue per clinic claim is a strong assertion that requires validation — specifically, how many customers have achieved this, over what time period, and what is the attribution methodology. The EHR integration claim ("all top EHRs") requires verification of depth and completeness. Funding information beyond the YC batch is not available.

## Founder Interview Questions

1. The claim of $1M in new revenue per clinic per year is central to your value proposition — how many clinics have achieved this, over what time period, and how do you define attribution?
2. Your front desk, medical assistant, and scribe AI agents — are these separate modular products or a tightly integrated suite, and do customers buy all three or select individual components?
3. What does your EHR integration actually look like for your top three EHR partners — bidirectional data exchange, read-only, or something else?
4. Abridge and Nuance DAX are well-funded and focused on the AI scribe function — where specifically does Ankr outperform them, and is scribe part of your product?
5. Your co-founder ran $135M ARR subspecialty clinics — what specialty types are your current customers concentrated in, and is there a specific specialty where the unit economics work best?
6. What is your customer count and ARR as of your last closed quarter?
7. The telehealth adoption drop to below 5% is your stated market problem — what does your data show about adoption rates for Ankr-powered virtual clinics compared to Telehealth 1.0?
8. How are you selling — direct to physician practices, through health system procurement, or through channel partners?
9. Epic and Oracle Health are building AI into their platforms — what is your strategy if Epic releases an AI medical assistant and AI front desk as native EHR features?
10. Your founding story involves a patient nearly dying from a missed monitoring event — does Ankr have a patient monitoring or remote health surveillance component, or is the current product entirely focused on the clinic workflow side?
