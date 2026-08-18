# Revion — VC Investment Memo

**Batch:** W26 | **Stage:** Pre-Seed/Seed | **Location:** New York City, NY | **Team:** 10 | **Founded:** 2025

---

## 1. Industry Reality and Underlying Pain

Automotive retail in the United States is a $1.2 trillion industry anchored by approximately 18,000 franchised dealerships and tens of thousands of independent service centers. The service and repair segment — fixed operations in dealer parlance — is the most profitable part of the business, generating roughly 49% of dealership gross profit from approximately 12% of revenue. Yet despite being the economic engine of automotive retail, the service department runs on an administrative structure that has changed little in thirty years.

The specific pain point Revion targets is technician administrative burden. Auto technicians — the skilled tradespeople who diagnose and repair vehicles — spend an estimated 30–40% of their working day on non-wrench activities: entering labor operation codes into dealer management systems (DMS) like CDK Global or Reynolds and Reynolds, writing repair order notes, looking up parts, documenting inspections, and navigating multi-step approval workflows. These systems were designed for billing compliance and warranty documentation, not for the way technicians actually work. The result is that a technician billing at $150–200/hour shop rate is spending the equivalent of 1.5–2 hours per day on data entry and administrative friction.

The downstream impact is measurable: lost revenue per bay per day. A service department that could recover 30 minutes of technician time per day per tech, across a 20-tech shop, generates roughly $75,000–$100,000 in incremental annual revenue without adding headcount or capacity. This is the economic case Revion can make to every service director who simultaneously watches come-back rates, CSI scores, and technician retention metrics deteriorate.

---

## 2. Why This Problem Deserves a Company Now

The timing argument rests on two developments that converged in 2024–2025.

**Voice AI reached production quality for specialized workflows.** The automotive service environment is loud, fast-paced, and vocabulary-specific. Technicians use shorthand, abbreviations, and OEM-specific terminology. Prior speech recognition systems were consumer-grade and failed on shop floor audio. Current ASR and LLM combinations can be fine-tuned on automotive vocabulary and perform reliably enough to capture and structure spoken repair notes and labor codes in real time.

**DMS integration has become more tractable.** CDK Global and Reynolds and Reynolds, the two dominant DMS providers (together serving roughly 80% of franchised dealers), have historically operated as closed systems with expensive or unavailable APIs. Both have opened integration pathways under pressure from regulators and industry consortiums — particularly following the CDK cyberattack in 2024, which exposed how fragile single-vendor DMS dependency was. This creates a window for third-party software to build on top of the DMS rather than replacing it.

**Dealer principal economics have compressed.** New vehicle gross margins have normalized from pandemic-era peaks (when supply constraints produced 10–15% new vehicle margins) back toward 2–4%. Dealers are under intense pressure to maximize fixed operations profitability. Any tool with a credible payback period under 12 months receives serious consideration in this environment.

---

## 3. What Customers Did Before

Auto service technicians have historically dealt with administrative burden through a combination of manual workarounds and resigned acceptance.

**Manual DMS entry.** Technicians enter repair order data themselves at shared workstation terminals or tablets, often at the end of a job or during slow periods. This is time-consuming, introduces errors (wrong labor codes, incomplete notes), and breaks workflow continuity.

**Service advisor mediation.** At many shops, the service advisor serves as the data intermediary — the technician communicates findings verbally, the advisor documents them. This doubles the communication loop, introduces translation errors, and creates a bottleneck whenever advisors are occupied.

**Paper-based systems.** Many independent shops still operate on paper repair orders that get transferred to digital systems later. Data quality suffers and real-time visibility is impossible.

**Legacy voice dictation.** Some shops have experimented with off-the-shelf dictation tools (Dragon NaturallySpeaking), but these require training on individual voices, fail on automotive terminology, and do not integrate with the DMS — producing text blobs that still require manual formatting and entry.

None of these approaches address the root problem: the DMS was designed by accountants for billing, not by operators for technician workflow. The gap between how technicians work and what the DMS requires is structural, and no prior solution has bridged it elegantly.

---

## 4. Product Mechanics

Revion is building an AI-native operational layer for automotive retail, starting with technician administrative automation. Based on available information, the product works as follows.

**Voice capture and transcription.** Technicians speak naturally during or after a job — describing diagnosis, parts used, labor performed, and any follow-up recommendations. Revion's AI layer captures this audio, transcribes it using an automotive-tuned ASR model, and extracts structured data.

**Intent classification and DMS mapping.** The extracted content is classified against the DMS schema — labor operation codes, parts numbers, customer-pay versus warranty designations, multipoint inspection results — and mapped to the appropriate repair order fields automatically.

**DMS write-back.** Structured data is pushed directly into the dealer's DMS (CDK, Reynolds and Reynolds, or others), eliminating the manual entry step entirely for the technician.

**Quality and compliance layer.** Given warranty claim requirements from OEMs, the system likely includes validation rules that flag incomplete or potentially non-compliant documentation before submission, reducing come-backs and claim rejections.

**Manager visibility.** Real-time dashboards likely give service managers visibility into shop throughput, technician productivity, and repair order status without requiring manual check-ins.

The "operating system for automotive retail" framing in the company description suggests the long-term vision extends beyond technician workflow to a broader suite of operational intelligence — parts procurement, scheduling optimization, warranty management, and customer communication.

---

## 5. Key Wedge and Differentiation

Revion's wedge is the technician workflow — the most painful, highest-frequency friction point in the service department — that incumbents have consistently underinvested in because their business model is DMS seat licensing, not productivity improvement.

The differentiation has several dimensions.

**Domain specificity.** Automotive service vocabulary, OEM-specific repair procedures, and DMS data schemas are not general knowledge. Building reliable AI performance in this environment requires training data and domain expertise that a general-purpose automation vendor cannot easily replicate. The more conversations and repair orders Revion processes, the better its models become relative to any new entrant.

**Integration depth.** A shallow integration that outputs text for humans to re-enter is not valuable. Revion's value depends on actually writing to the DMS, which requires navigating the integration complexity that has historically deterred competitors. Successfully doing this creates a meaningful barrier.

**Operational timing.** The W26 batch (Winter 2026) suggests Revion is extremely early. Being among the first to achieve reliable DMS write-back integration could establish relationships with dealership groups that become reference customers and preclude competitive entry.

**Founding team credibility.** CEO Zaki GW brings GTM experience from Multiverse (a YC and General Catalyst-backed company targeting enterprise workforce development) and investment banking backgrounds at Morgan Stanley and Citi — relevant for selling into large dealer groups. CTO Hanbo Xie brings engineering talent validated by Goldman Sachs and Imperial College Computer Science, with early startup experience from Terra (a YC-backed company). The pairing of a commercially-oriented CEO with a technically rigorous CTO is a strong founding configuration for an enterprise-facing vertical software company.

---

## 6. Customer Profile

**Primary buyer:** Service director or fixed operations director at a franchised automotive dealership. This person manages technician productivity, CSI scores, warranty claim rates, and labor revenue. They have budget authority for operational tools and are under continuous pressure from the dealer principal to improve bay throughput and gross profit.

**Secondary buyer:** Dealer group VP of operations, responsible for standardizing processes across multiple rooftops. A win at the group level creates rapid multi-location deployment.

**Ideal customer profile:** Franchised dealerships with 10–30 technicians where administrative overhead is visible and quantifiable, and where the service director is performance-oriented rather than change-averse. Volume franchises (Toyota, Honda, Ford, GM) with defined OEM warranty documentation requirements are natural early targets because the ROI on compliance accuracy is demonstrable.

**Market size:** Approximately 18,000 franchised dealerships in the US, each spending $2M–$5M annually on service department operations. Even modest penetration of the service software budget at a per-rooftop subscription of $1,000–$3,000/month represents a substantial TAM.

---

## 7. Business Model and Pricing

Revion will almost certainly operate on a SaaS subscription model, likely priced per rooftop per month with potential per-technician tiers. This is the standard pricing architecture for dealer-facing software (CDK itself charges per repair order or per seat).

Pricing will be benchmarked against the value delivered: if Revion recovers 1.5 hours/day/technician at a loaded labor rate of $150/hour, the annual value per technician is approximately $82,000. Even at pricing of $500–$1,000/tech/month, the payback period is measured in days, not months, making the economic argument simple.

The sales motion will likely combine direct outbound (targeting service directors at mid-to-large dealer groups), channel partnerships with DMS providers or dealer 20 Group networks, and OEM relationships (manufacturers care deeply about warranty documentation quality and CSI scores and sometimes subsidize or mandate software adoption).

---

## 8. Competitive Landscape

**Direct competitors in automotive service AI:**
- **Tekion** — a modern DMS built from scratch with AI features; well-funded but focused on replacing the DMS rather than augmenting it, and primarily targeting new rooftop construction rather than retrofit
- **AutoLeap / Shopmonkey / Mitchell1** — shop management systems primarily targeting independent repair shops, not franchised dealers; smaller ACV and less DMS integration complexity
- **CDK Global AI features** — CDK launched its own AI assistant (CDK Neuron), but as an incumbent it moves slowly and its primary incentive is protecting DMS seat revenue, not maximizing technician productivity

**Adjacent players:** Conversational AI platforms (Retell AI, Bland AI) could theoretically address the voice capture component, but have no automotive domain expertise or DMS integration. Generic workflow automation tools require significant configuration and lack the automotive vocabulary layer.

**Revion's competitive risk:** The most serious near-term risk is from CDK or Reynolds and Reynolds deciding to invest heavily in AI-native technician workflow tools internally. Both companies have the installed base and integration access that Revion must fight to achieve. The mitigation is speed — establishing deep customer relationships and proprietary training data before incumbents move — and the historical pattern that DMS providers optimize for billing compliance rather than operational productivity.

---

## 9. Expansion Path

**Within automotive retail:** After capturing the technician workflow, the natural adjacent modules are: service advisor customer communication automation (writing service recommendations, following up on declined work); parts procurement intelligence (predictive parts ordering based on repair trends); warranty claim submission automation (the highest-compliance, highest-value documentation task); and technician scheduling and bay management optimization.

**Dealer group expansion:** Once Revion proves ROI at one rooftop, group-level deals (averaging 10–50 rooftops per group for larger chains) create multiplier effects. The top 100 dealer groups collectively operate several thousand rooftops.

**Adjacent verticals:** The core competency — AI automation of technician administrative work in a regulated, DMS-dependent environment — is portable to RV dealers, equipment dealers (agriculture, construction), and commercial truck fleets, each of which has analogous service department dynamics.

**International:** European and Australian automotive retail markets have similar service department structures and DMS complexity, and represent expansion opportunities once the US model is proven.

---

## 10. What Is Missing from Public Data

- Current customer count and whether any pilot customers have converted to paying contracts
- DMS integration status — has Revion achieved certified integration with CDK or Reynolds and Reynolds, or is this still in development?
- Specific product details confirming maturity of the voice capture and write-back layer
- Revenue or MRR figures
- Evidence of proprietary training data on automotive vocabulary and repair documentation
- Regulatory considerations — warranty claim documentation has OEM-specific compliance requirements
- How the company is handling the noisy, acoustically challenging shop floor environment in its voice capture layer
- Total capital raised and runway

---

## 11. Founder Interview Questions

1. How many dealerships are you currently working with, even in pilot or beta form? What does the conversion from pilot to paid contract look like in terms of timeline and objections?

2. DMS integration is the make-or-break technical challenge in automotive software. Where exactly are you in achieving certified, production-grade integration with CDK Global and Reynolds and Reynolds, and what has that process looked like?

3. The service shop floor is acoustically hostile — engine noise, air compressors, multiple simultaneous conversations. What is your word error rate on repair order dictation in real shop environments, and how does it compare to a technician typing manually?

4. Who specifically at a dealership champions Revion internally, and who resists it? How do you handle service directors who fear that productivity measurement data will be used to discipline technicians?

5. What does your current monthly burn look like, and how much runway do you have? Given you are W26, what milestones are you targeting to support a Seed round?

6. CDK launched their own AI assistant (CDK Neuron) in 2024. How do you differentiate your approach from what CDK is building, and how do you win in accounts where the dealer has a strong CDK relationship?

7. The "operating system for automotive retail" is a large vision. What is the minimum viable product that proves the core hypothesis, and what have customers told you about which additional modules they most want after technician admin automation?

8. Hanbo traded flow derivatives at Goldman before founding Revion — an unusual background for an automotive software CTO. What specifically drew you to this problem, and how did you develop the domain expertise needed to understand DMS integration complexity?

9. Dealer groups represent the fastest path to scale. Are you pursuing individual dealerships first to prove ROI, or approaching group-level buyers from the start? How does your current pipeline break down?

10. OEMs like Toyota and GM have an independent interest in warranty documentation accuracy. Have you had any conversations with OEM fixed operations or warranty teams about potential partnerships or co-marketing, and how receptive have they been?
