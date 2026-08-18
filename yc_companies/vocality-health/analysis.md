# Investment Memo: Vocality Health

**YC Batch:** Winter 2025 (W25)
**Stage:** Early-stage / Seed
**Category:** Voice AI for Healthcare Communication and Interpretation
**Location:** San Francisco, CA
**Team Size:** 2
**Founders:** Brogan McPartland (Co-Founder & CEO)

---

## 1. Industry Reality and Underlying Pain

The United States has approximately 67 million people who speak a language other than English at home, and roughly 25 million who are classified as Limited English Proficient (LEP). Federal law -- specifically Title VI of the Civil Rights Act -- requires hospitals and health systems that receive federal funding (essentially all of them) to provide meaningful access to language services for LEP patients. This creates a mandatory, non-discretionary compliance market, not merely a nice-to-have efficiency play.

Despite this legal requirement, medical language access is shockingly inadequate. The dominant delivery mechanism remains telephone interpretation through call centers -- a model that is slow (average wait times of 5-15 minutes per call), expensive ($1-$3 per minute for over-the-phone interpretation, $150-$300+ per hour for in-person interpreters), prone to unavailability in rare languages, and operationally disruptive for clinical workflows. Hospitals collectively spend billions annually on language services. A 300-bed urban hospital commonly spends $500,000-$2,000,000 per year on medical interpretation. Video remote interpretation (VRI) is marginally better but still expensive and dependent on equipment carts that are often unavailable when needed.

The human consequence is severe: studies have repeatedly found that LEP patients experience significantly higher rates of medication errors, adverse events, hospital readmissions, and lower patient satisfaction scores than English-speaking patients -- driven directly by the inadequacy of current interpretation infrastructure.

## 2. Why This Problem Deserves a Company Now

Three simultaneous developments in 2024-2025 make AI medical interpretation viable for the first time. First, real-time multilingual speech-to-speech AI has crossed a quality threshold where it can handle conversational medical content with sufficient accuracy -- neural models trained on medical terminology are dramatically reducing the hallucination and mistranslation rates that made earlier AI translation tools clinically unsafe. Second, HIPAA-compliant cloud infrastructure has matured to the point where deploying real-time AI voice processing in a compliant manner is achievable without hospital-grade private infrastructure. Third, hospitals are under unprecedented margin pressure (post-pandemic cost inflation, labor shortages, reimbursement squeezes) and are actively cutting operational costs -- language services represent a visible, large, and historically unquestioned line item that is now scrutinized.

The combination of legal mandate, massive existing spend, and newly viable technology creates a textbook "regulatory floor plus technology unlock" investment thesis.

## 3. What Customers Did Before

Before Vocality Health, hospitals and clinics deployed one or more of the following approaches: (1) staff bilingual employees informally as interpreters, creating liability risk and quality inconsistency; (2) contracted with telephone interpretation services (Language Line, CyraCom, GLOBALINK) at per-minute rates; (3) purchased video remote interpretation carts (expensive hardware, limited availability, per-minute billing); (4) employed staff medical interpreters in their most common non-English languages while outsourcing rarer languages; (5) relied on family members as interpreters, a practice that violates both federal guidance and sound clinical practice. All existing solutions share three common flaws: high per-unit cost, variable availability especially for rare languages, and operational friction that delays care delivery.

## 4. Product Mechanics

Vocality Health offers two distinct but related products. The first is a Clinical Interpretation tool -- real-time AI-powered medical language translation that allows physicians and nurses to communicate with patients in over 100 languages. The system uses speech-to-speech translation with a medical terminology model that understands clinical vocabulary, medication names, symptom descriptions, and procedure explanations with higher precision than general-purpose translators. The workflow is designed to integrate into existing healthcare settings without requiring significant hardware changes.

The second product is a Voice AI Agent for handling inbound patient calls -- scheduling appointments, handling prescription refill requests, answering basic inquiries, and routing calls appropriately. This product competes in the healthcare call center automation space (alongside vendors like Nuance, Syllable, Luma Health) while also serving as a multilingual front door for LEP patients who currently cannot navigate automated phone trees.

Both products are HIPAA-compliant by design, which is a prerequisite for any sale into a health system.

## 5. Key Wedge and Differentiation

The wedge is the clinical interpretation product, which sits at the intersection of legal compliance, clinical risk reduction, and operational cost. Hospitals that purchase Vocality Health's interpretation tool are not making a discretionary purchase -- they are potentially replacing a mandated service with a cheaper, more available alternative. This makes the sales motion more like a cost-avoidance story than a feature upgrade story, which shortens sales cycles and aligns procurement with finance departments (who control language services budgets) rather than requiring clinical champion sponsorship alone.

The differentiation versus general-purpose AI translators is medical accuracy and HIPAA compliance -- the combination of which is genuinely difficult to replicate quickly. Trained medical terminology models that handle nuanced clinical language, dosing instructions, informed consent language, and emotional distress contexts require substantial domain-specific training data and validation.

The secondary product (Voice AI Agents for patient calls) broadens the TAM but competes in a more crowded space.

## 6. Customer Profile

The primary buyer is a health system's Chief Operating Officer or VP of Patient Experience, often working in conjunction with the Director of Language Services and the CFO's office. Decision-making in hospital procurement is notoriously slow (6-18 month sales cycles for a new enterprise system), but language services decisions may move faster when framed as cost substitution rather than new spend.

Deployment targets are: (1) urban and suburban hospitals serving diverse populations -- particularly in regions with high LEP concentration such as California, Texas, New York, Florida, and Illinois; (2) federally qualified health centers (FQHCs) serving underserved communities where language access is operationally critical and budgets are extremely tight; (3) specialty clinics (dental, OB/GYN, pediatrics) where language barriers create elevated clinical risk. Secondary customers are telehealth platforms that need embedded interpretation to serve diverse patient populations.

## 7. Business Model and Pricing

Public pricing is not disclosed. The most likely model is a hybrid of: (1) a platform fee (monthly SaaS subscription) per facility or per health system, plus (2) usage-based fees tied to interpretation minutes consumed or calls handled. This mirrors how existing vendors like Language Line charge (per minute) and allows hospitals to see direct cost comparison against their existing per-minute billing.

An alternative model would be a flat subscription (unlimited usage within a tier) which would be attractive to hospitals trying to eliminate variable cost exposure. Given the cost structure of AI inference (which has predictable marginal costs), either model is viable.

The gross margin profile for AI voice services in healthcare is typically 60-80% at scale, significantly higher than human interpretation services. This structural advantage means Vocality Health can price at a substantial discount to human interpretation and still maintain attractive unit economics.

## 8. Competitive Landscape

Direct AI interpretation competitors: there are few mature AI-native medical interpretation startups. The primary competition remains incumbent human interpretation vendors (Language Line Solutions, CyraCom, Stratus Video, GLOBALINK) plus nascent AI entrants. General-purpose voice AI companies (Nuance, Suki, Nabla) focus on clinical documentation rather than patient-physician communication, leaving an adjacent but distinct space.

The Voice AI Agent product competes with Syllable Health, Luma Health, Cedar, and other healthcare call automation platforms -- a more established and competitive field. If Vocality Health attempts to compete head-to-head with these vendors on call handling, the moat is thinner than in interpretation.

The risk of a large language services vendor (Language Line) building or acquiring an AI layer is real but historically slow -- these incumbents are operationally complex businesses dependent on human interpreter contractors and have been slow to self-disrupt.

## 9. Expansion Path

Near-term: expand the clinical interpretation product into additional healthcare verticals (behavioral health, emergency medicine, home health). Each setting has language access requirements but different workflow contexts. Medium-term: build a data flywheel -- every clinical interpretation interaction generates training data that improves medical terminology accuracy, creating compounding quality advantages as usage scales. The team also has a natural expansion path into international markets where language diversity within a country creates similar dynamics (India, the EU). Longer-term: the Voice AI Agent product, once proven in language access, can become a general-purpose healthcare conversational AI platform for any patient population, not just LEP patients.

## 10. What Is Missing from Public Data

The founder listed is Brogan McPartland, with no co-founder listed by name despite the "co-founder" language in the bio and the two-person team size. The identity and background of the second team member is unknown. Clinical validation data -- whether any pilot hospitals have measured interpretation accuracy against established standards (ASTM F2575, NCIHC standards) -- is not public. Regulatory posture is unclear: while HIPAA compliance is claimed, whether the product has been reviewed by any hospital clinical risk or legal team in a live pilot is unknown. Revenue and any signed contracts are not disclosed. Brogan's background in computer vision (Fulltrack AI) is impressive but not directly applicable to medical NLP and clinical domain knowledge -- the depth of the medical model remains an open question.

## 11. Founder Interview Questions

1. How do you validate the clinical accuracy of your medical interpretation -- specifically, have you engaged any clinical linguists, translators, or medical interpreters to evaluate your outputs against NCIHC or ASTM F2575 accuracy standards, and what error rates are you seeing on nuanced clinical content like medication dosing or informed consent language?

2. You have two products -- clinical interpretation and voice AI agents for calls. Which one is generating the most early customer traction, and which do you believe has the faster path to a signed contract with a health system?

3. What does a hospital procurement cycle look like in your early conversations -- who is the economic buyer, who is the clinical champion, and what objections are coming up most frequently from legal or compliance teams?

4. Your co-founder background (Fulltrack AI / computer vision sports app) is impressive on execution, but what is the team's clinical domain expertise -- do you have medical advisors, clinical linguists, or health system insiders embedded in the company?

5. The Fulltrack AI sports app reached 4 million downloads and mid-six-figure MAUs. How does that experience translate to the fundamentally different sales motion of enterprise healthcare, where procurement, liability, and compliance dominate the buying decision?

6. What is your strategy for building training data across rare languages -- a hospital in a major metro may serve dozens of languages, some of which have almost no labeled medical translation data available?

7. How do you handle a misinterpretation in a live clinical encounter -- what is the error recovery mechanism, and what liability framework are you offering hospitals if a mistranslation contributes to an adverse event?

8. Language Line and CyraCom have deep relationships with health systems and existing EHR integrations. What is your theory for displacing a vendor with an entrenched relationship, and which part of the language services stack are you targeting first?

9. What is your go-to-market motion -- direct sales to health systems, channel through EHR vendors (Epic, Oracle Health), or through language services distributors -- and what does your early pipeline look like in terms of named prospects?

10. Brogan, you built Fulltrack to mid-six-figure MAUs without institutional capital. What is your perspective on how much capital this business requires before it reaches breakeven, and what milestones does the YC funding need to unlock?
