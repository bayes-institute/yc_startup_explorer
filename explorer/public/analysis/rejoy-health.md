# Rejoy Health -- Investment Memo

**Batch:** W21 | **Status:** Active | **Team:** 8 | **Location:** San Francisco, CA
**Founders:** Rituraj . (CEO), Ritu Ranjna (Engineering)
**Website:** https://www.rejoyhealth.com
**Industries:** AI, Healthcare

---

## 1. Industry Reality and Underlying Pain

The American healthcare system runs on a profound documentation deficit. Physicians spend an average of 1-2 hours per day on administrative documentation after seeing patients -- electronic health records that must be updated, notes that must be written in structured clinical formats, letters that must be drafted for insurance authorization, patient education materials that must be prepared. Collectively, this represents 10-15 hours per week of non-clinical work for the average physician. Physician burnout is at record levels, with documentation burden consistently cited as the top cause.

Beyond documentation, clinical knowledge access has a quality problem. Medical literature grows at a rate of more than 1 million new publications per year. No individual clinician can remain current across all relevant domains. When a physician needs to quickly verify a drug interaction, recall a treatment guideline, or confirm a dosing protocol, existing tools -- UpToDate, PubMed, Epocrates -- require active searching, return raw literature rather than synthesized answers, and are not integrated into the clinical workflow.

On the patient-facing side, front-desk operations are chronically understaffed. Appointment scheduling, insurance verification calls, and after-hours patient inquiries consume staff time at tremendous rates. Many practices are closed evenings and weekends, leaving patients unable to get basic questions answered during urgent but non-emergency situations.

## 2. Why This Problem Deserves a Company Now

Three trends make 2021-2025 an inflection point. First, large language models trained on medical literature now outperform general-purpose AI on clinical knowledge benchmarks. Rejoy Health specifically cites MedQA (USMLE) benchmark performance -- the ability to answer medical licensing exam questions is a reasonable proxy for clinical reasoning quality. Medical AI that was unreliable several years ago is now accurate enough to deploy in clinical workflows. Second, HIPAA-compliant cloud infrastructure has matured, making it feasible for mid-size healthcare AI startups to deploy HIPAA-compliant products without the compliance overhead that previously favored large incumbents. Third, physician burnout is a crisis with direct economic consequences: if a physician can see one more patient per day because AI handles documentation, that is $50-$200 in additional revenue per day per physician, producing a return that dramatically exceeds any software subscription cost.
## 3. What Customers Did Before

Healthcare teams relied on a fragmented collection of point solutions. **UpToDate / DynaMed** provided subscription clinical decision support tools with text-heavy, search-based interfaces that were slow to integrate into workflow. **Dragon Medical One (Nuance/Microsoft)** offered speech-to-text dictation that transcribes what a physician says but does not generate structured clinical notes -- physicians must "speak the note," not just have a conversation. **Epic SmartText and Dragon ambient** scribing is available to large health systems with full Epic deployments, not to the independent practice market. **Human medical scribes** (in-person or virtual) are effective but cost $30K-$60K per year per scribe and create their own workflow burden. **Virtual front desk services** (human-staffed answering services) are expensive and have limited availability. **ChatGPT** is increasingly used informally by clinicians for drafting letters and answering medical questions, but it is not HIPAA-compliant, not trained on current medical data, and not integrated into clinical workflow.

## 4. Product Mechanics

Rejoy Health has built a multi-product healthcare AI suite with six distinct tools. **RejoyGPT** is a clinical AI chat interface with access to peer-reviewed drug databases and journal-backed knowledge, designed to answer clinical questions with citations and claiming to save 12 hours per week of administrative work. **AI Scribe** is an ambient documentation tool that listens to doctor-patient conversations and generates structured SOAP notes automatically, HIPAA-compliant and EHR-compatible, reducing documentation time by up to 80%. **AI Receptionist** handles inbound patient calls 24/7 -- appointment scheduling, FAQ answering, basic triage questions. **AI Interpreter** provides real-time translation during clinical encounters, supporting English, Spanish, French, Chinese, Korean, and other languages. **Clinical Decision Support** delivers evidence-based recommendations and diagnostic insights. **AI Study Companion** is targeted at medical students and residents for USMLE and MOC exam preparation.

The breadth of the suite is notable: Rejoy is positioning as the all-in-one AI layer for a clinic rather than a point solution. If the products work together -- RejoyGPT for clinical questions, AI Scribe for documentation, AI Receptionist for front desk -- a clinic could cover most of its administrative burden in one platform from one vendor.
## 5. Key Wedge and Differentiation

The primary wedge is stated accuracy: Rejoy benchmarks against MedQA (USMLE) and claims to be more accurate than ChatGPT on clinical knowledge tasks. This is a meaningful claim for a clinical setting where hallucinated drug interactions or incorrect dosing guidance can cause patient harm. If substantiated, accuracy is a meaningful wedge against general-purpose AI tools. Secondary differentiation is HIPAA compliance as a baseline requirement, not a premium add-on. Healthcare organizations cannot use non-compliant AI for anything touching patient data, and Rejoy's compliant infrastructure removes a barrier that eliminates general-purpose tools from consideration. Third differentiation is the multi-product suite approach: instead of competing in the highly contested AI scribe market alone (Nabla, Suki, Abridge, Nuance DAX all compete here), Rejoy is building an all-clinic AI platform with one login, one vendor, and one Business Associate Agreement. The backing by Microsoft, NVIDIA, and Google (displayed as supporters on the homepage) is a credibility signal, though the nature of those relationships is not publicly detailed.

## 6. Customer Profile

**Primary buyer:** Independent clinics, private practices, and small medical groups (2-50 physicians). This segment lacks access to Epic's ambient scribing and large health system IT investments, has high administrative burden, and is actively seeking affordable AI tools. **Secondary buyer:** Telehealth platforms needing AI scribe and AI interpreter capabilities embedded in virtual care workflows. **Tertiary:** Medical students and residents seeking AI-assisted board exam preparation -- a potentially large, self-pay market with high volume and lower ACV. **Stated scale:** "Trusted by 20,000+ professionals at leading centres in the US." This implies broad deployment, though the breakdown between paid subscribers and free users is unclear. **Buyer persona:** The clinic owner or medical director for the practice suite; practice manager for front desk tools; individual physicians for scribe and clinical Q&A on a per-user basis.

## 7. Business Model and Pricing

Rejoy offers three tiers. **Basic (Free):** Access to RejoyGPT with occasional ads. Designed to build user acquisition and clinical trust. **Pay-As-You-Go:** Ad-free, flexible per-question pricing. No subscription commitment. Ideal for occasional users. **Enterprise:** Custom pricing for healthcare systems and large group practices, including bulk discounts, SLAs, EHR integration, customization, HIPAA compliance, and dedicated support. This tiering suggests a product-led growth motion: get individual physicians using the free tier, convert power users to Pay-As-You-Go, and sell enterprise contracts to practice managers for the full suite. AI Scribe pricing is not shown publicly but likely follows the market rate of $99-$299 per month per physician. AI Receptionist would likely be usage-based per call handled or per-seat.
## 8. Competitive Landscape

The AI scribe market is intensely competitive. **Nuance DAX (Microsoft):** The incumbent, backed by Microsoft's healthcare AI investments. Strong enterprise relationships, deep EHR integrations, but expensive and oriented toward large health systems. **Abridge:** Strong academic medical center relationships, high accuracy, strong clinician trust, and significant capital raised. **Nabla:** European company with strong UK/US presence, consumer and enterprise tiers. **Suki:** Voice AI assistant for physicians, expanding to full clinical documentation. **DeepScribe:** AI scribe for ambulatory care. **Freed:** Consumer-focused AI scribe for private practices, simple and affordable. In clinical knowledge and decision support: **UpToDate (Wolters Kluwer):** Dominant brand trusted by physicians globally, adding AI features. **Doximity:** Professional network for physicians adding AI clinical tools. **Glass.health:** AI clinical reasoning tool for differential diagnosis. Rejoy's multi-product approach differentiates it from pure-play scribe companies, but each individual product competes against a well-funded specialist. The risk is being outcompeted on depth in any single product category while the bundling strategy is still maturing.

## 9. Expansion Path

**Near-term:** Convert the 20,000+ registered users into paid subscribers, particularly for AI Scribe where willingness to pay is highest and ROI is clearest. **Medium-term:** Enterprise contracts with mid-size medical groups (10-50 physicians) that want a consolidated AI platform covering scribe, reception, and clinical Q&A in a single vendor relationship. **Long-term:** Health system partnerships and EHR-native integration. Being embedded in Epic, Oracle Health, or Athenahealth as an AI layer gives access to the full hospital market. **International:** The AI Interpreter product specifically enables expansion to multilingual markets. US healthcare serves massive Spanish-speaking, Chinese-speaking, and Korean-speaking populations. International clinical markets (India, Southeast Asia, Middle East) have even more acute documentation shortfalls. **Data flywheel:** A platform used by 20,000+ clinicians generates enormous volumes of annotated clinical interactions. This data advantage compounds if Rejoy can retain customers long enough to learn from their usage patterns and improve model accuracy.
## 10. What Is Missing from Public Data

- Revenue breakdown: how much comes from free/freemium users vs. paying subscribers vs. enterprise
- Conversion rate from free to paid
- Actual clinical accuracy benchmarks with methodology (MedQA score is cited but not quantified)
- Nature of the Microsoft, NVIDIA, and Google relationships -- cloud credits, partnership agreements, co-marketing, or investment?
- AI Scribe completion and accuracy rates -- what percentage of generated notes require significant physician editing?
- Net promoter score or retention data for AI Scribe
- Number of EHR integrations and which systems are supported
- Total funding raised beyond YC
- Why the team is still at 8 people 5 years after founding (W21) -- constrained capital or deliberate pace?
- Competitive differentiation specifics: the MedQA accuracy claim needs quantification and methodology

## 11. Founder Interview Questions

1. You claim to be more accurate than ChatGPT on clinical knowledge tasks -- what is your MedQA score, what methodology do you use for evaluation, and how do you continuously validate accuracy as models and medical literature evolve?

2. The AI scribe market is crowded with well-funded competitors (Abridge, Nuance DAX, Nabla). What is your win rate against these companies, and what is the primary reason customers choose Rejoy over the alternatives?

3. "Trusted by 20,000+ professionals" is a significant number -- what percentage are paid users vs. free tier, and what does the conversion funnel look like from free to paid?

4. You have been operating for 5 years with 8 team members -- what has the growth trajectory looked like, and what is constraining team size: revenue, capital, or a deliberate decision to stay lean?

5. The AI Receptionist product enters a space with established players (Luma Health, Klara, Kyruus). What is the differentiation, and are you seeing clinics buy Receptionist as part of a bundle or as a standalone?

6. Microsoft, NVIDIA, and Google logos appear on your homepage -- what is the nature of those relationships, and do any include distribution channels or co-selling agreements?

7. EHR integration is the defining battleground in clinical AI -- which EHR systems do you support today, and what is your roadmap for Epic integration given its 30%+ market share?

8. AI hallucination in clinical contexts is a patient safety issue -- what is your approach to preventing and detecting hallucinated clinical information, and have you had any adverse events or near-misses traced to AI-generated content?

9. The AI Interpreter product supports 6+ languages and addresses a healthcare equity requirement -- is this a meaningful revenue contributor today, or primarily a differentiator for the bundle sale?

10. What is your thesis for why Rejoy becomes the default AI platform for independent clinics over the next 3 years, and what does the company need to accomplish to reach that outcome?