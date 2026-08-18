# VetRec — Investment Memo

**Batch:** Summer 2023 (S23) | **Stage:** Growth | **Location:** Seattle, WA | **Team:** 45

---

## 1. Industry Reality and Underlying Pain

Veterinary documentation is one of the most persistently painful administrative burdens in any licensed profession. A practicing veterinarian sees 20-35 patients per day, with each visit requiring a SOAP note (Subjective, Objective, Assessment, Plan) that documents the clinical examination, differential diagnosis, treatment administered, and client instructions. Industry estimates place documentation time at 20-30% of total working hours — hours that extend into evenings and weekends, directly contributing to the burnout crisis the profession faces.

The structural problem is a mismatch between the purpose of the job and how time is actually spent. Veterinarians complete 8+ years of professional training to diagnose and treat animals. They spend between one-fifth and one-third of their professional lives typing medical records. This is not just a productivity inefficiency — it is a quality-of-care issue. Notes written under time pressure are incomplete. Clinical reasoning that is not documented cannot be accessed by the next clinician who sees the patient. Veterinarians who burn out leave the profession, exacerbating an already severe supply shortage relative to demand for veterinary services in the US.

Unlike human healthcare — where medical scribes, nurse practitioners, and administrative staff can offload documentation — veterinary practices operate lean. Most practices are small businesses with thin margins; hiring a dedicated documentation assistant is economically impractical. The veterinarian must absorb the entire documentation burden personally.

---

## 2. Why This Problem Deserves a Company Now

The AI veterinary scribe opportunity is real and timely for converging reasons:

**Technical readiness:** Speech recognition and clinical NLP have crossed a quality threshold where they can handle veterinary-specific terminology, species-specific vocabulary, multi-speaker conversations, and background clinic noise with sufficient accuracy to be genuinely useful rather than a liability.

**Market validation from human healthcare:** Companies like Nuance DAX (acquired by Microsoft), Ambience Healthcare, Abridge, and Suki have demonstrated that AI scribes achieve rapid adoption, high retention, and strong willingness to pay among clinicians. These companies have collectively raised billions of dollars and validated the clinical AI scribe category. Veterinary is an adjacent market with the same workflow pain and similar economics, but with far fewer well-funded competitors.

**Pet ownership boom:** US pet ownership reached record levels post-2020. The demand for veterinary services has outpaced supply, creating a capacity crisis at practices nationwide. Any tool that enables a veterinarian to see more patients in the same day — by reclaiming documentation time — has immediate and measurable revenue impact for practice owners.

---

## 3. What Customers Did Before

Veterinarians have historically managed documentation through four inadequate methods:

1. **Typing notes during the consultation:** The veterinarian alternates attention between the animal, the client, and the keyboard. Documentation quality suffers; the client experience suffers; the clinician is mentally partitioned across two tasks simultaneously.

2. **After-hours note completion:** Notes are drafted after the clinical day ends. This extends working hours by 1-2 hours daily, directly converting documentation backlog into personal time lost and a primary driver of burnout.

3. **Template shortcuts:** Abbreviated macro-based templates capture the minimum legal requirements but sacrifice the clinical depth that is valuable for longitudinal care. A patient with a recurring condition treated by multiple vets over years suffers when prior notes are thin.

4. **Dictation with transcription lag:** Larger practices sometimes used traditional dictation, with administrative staff transcribing later. This added hours of latency before notes were available in the PMS and required additional staff cost.

VetRec automates this entire pipeline — recording, transcribing, structuring, and delivering draft SOAP notes for review in seconds after the consultation ends.

---

## 4. Product Mechanics

VetRec's core product is an AI scribe that automates clinical note generation for veterinary consultations. The functional pipeline is:

**Audio capture:** The veterinarian activates VetRec at the start of a consultation (likely via mobile app or web). The system records the conversation between vet, client, and any technical staff present.

**Transcription and NLP:** Audio is processed through speech-to-text, and the resulting transcript is analyzed by clinical NLP to identify SOAP note components: subjective findings (owner-reported symptoms, history), objective findings (examination results, vitals, diagnostics), clinical assessment, and treatment plan.

**Structured note generation:** A draft SOAP note formatted to the veterinarian's practice standards — and potentially customized to their individual documentation style — is generated and delivered for review.

**Review and submission:** The veterinarian reviews, edits if necessary, and approves the note for submission to the practice management system.

Enterprise partnerships with IndeVets (mobile veterinary network), Bond Vet (55+ corporate locations), and Cornell College of Veterinary Medicine represent three distinct distribution channels: staffing/locum networks, corporate chains, and academic/training institutions.

---

## 5. Key Wedge and Differentiation

VetRec's primary wedge is **first-mover advantage in the US veterinary AI scribe market with enterprise validation**.

With a 45-person team, enterprise partnerships, and a YC S23 pedigree, VetRec is the most mature pure-play veterinary AI scribe company in the US. This creates several compounding advantages:

1. **Data flywheel:** More clinical notes processed creates more training data to improve the model's accuracy on veterinary-specific terminology, species-specific nomenclature, and drug dosing language — creating a quality gap that widens over time against new entrants.

2. **Enterprise relationship moat:** The IndeVets, Bond Vet, and Cornell partnerships represent distribution that would take competitors 12-18 months to replicate even if the technology were equivalent. IndeVets alone provides access to a national network of locum veterinarians.

3. **Academic credibility:** The Cornell partnership is a powerful trust signal in a profession that respects institutional validation. It also provides access to veterinary students who will carry product familiarity into their careers.

4. **Team scale:** A 45-person team at this stage suggests meaningful revenue justifying the burn, and the engineering depth to build integrations, improve accuracy, and expand the product surface.

---

## 6. Customer Profile

**Individual veterinarians:** Solo and small-practice vets are the most acute pain point and likely the fastest-adopting segment. They make their own purchasing decisions and have direct, personal exposure to the documentation burden.

**Corporate veterinary chains:** Bond Vet represents the corporate segment — 55+ locations, standardized workflows, professional management. These deals require more sales process but convert to large, stable, multi-seat contracts with low churn.

**Locum/mobile veterinary networks:** IndeVets is a network of independent veterinarians placed at practices on a temporary basis. Every new vet onboarded to IndeVets becomes a potential VetRec user across every practice they work at — a network distribution model.

**Veterinary schools:** Cornell represents the academic channel. Students trained on VetRec during their education carry the product preference into their careers — a long-cycle but high-lifetime-value acquisition channel.

**Practice owner buyer profile:** Typically the owner-operator of a 2-10 vet practice. Motivated by vet retention, capacity expansion, and quality of care. ROI case is clear: if a vet reclaims 1.5 hours of documentation time per day and converts even half of that to additional appointments at 00 average revenue, the monthly revenue uplift (,500-,000/month per vet) vastly exceeds any reasonable subscription price.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on the competitive landscape and enterprise deal structure:

**Per-seat SaaS:** Most likely a monthly or annual per-veterinarian subscription. Comparable products in the space are priced in the 0-50/month per vet range.

**Enterprise contracts:** Bond Vet (55+ locations) and IndeVets (national network) are structured as multi-seat enterprise agreements, likely with volume discounts and annual commitments. These provide predictable ARR and reduce churn relative to individual subscriptions.

**Potential premium tiers:** PMS integration depth, advanced analytics, multi-species specialization, and custom note formats are natural upsell features for enterprise customers.

**Unit economics:** Gross margins should be high (SaaS software infrastructure with LLM API cost as primary variable expense). As the model improves and internal fine-tuning reduces API dependency, margins should expand over time.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Vetnio (YC W25):** European-focused veterinary AI scribe with GDPR-compliant positioning and a broader copilot feature set. Less mature but directly competitive in European markets.
- **Scribenote:** Canadian startup, established early presence, serves a similar customer profile.
- **Talkatoo:** Veterinary dictation and voice recognition tool with an existing user base in the US market.
- **PetDesk, Weave:** Practice communication platforms that could add documentation features.

**Platform-level threats:**
- **IDEXX Laboratories, Covetrus, Shepherd:** Large veterinary PMS and services vendors with existing deep relationships across US practices. Any of these building native AI documentation features would be a significant competitive threat.
- **Nuance DAX (Microsoft):** The dominant human healthcare AI scribe. Not currently in veterinary, but Microsoft's distribution and the adjacency of the workflow make it a credible future entrant if the market proves large enough.

**VetRec's defensible position:** Enterprise partnership moat, data quality flywheel, and team scale create a lead that is difficult to close quickly. The more critical risk is platform competition from PMS vendors with existing distribution, not direct startup competition.

---

## 9. Expansion Path

**Near-term:** Deepen corporate chain penetration (additional deals like Bond Vet), expand the IndeVets relationship to capture more of their national network, and build out PMS integrations to reduce friction for practices on non-standard systems.

**Medium-term:** Expand feature set beyond the scribe — client communication automation, diagnostic decision support, inventory and prescription management integration — to move from a single-function tool toward a practice operations platform. This increases ARPU and creates switching costs.

**Long-term:** International expansion (UK, Canada, Australia are natural first markets — English-language, common-law veterinary licensing frameworks, similar practice management culture). The EU/European market is less straightforward due to GDPR and market fragmentation.

**Potential adjacency:** The technology stack (clinical audio processing, SOAP note generation, clinical NLP) is transferable to adjacent licensed professional markets: dental hygienists, physical therapists, occupational therapists — where documentation burdens are similar and the human healthcare AI scribe market has not yet reached.

**Acquisition candidate:** VetRec's enterprise partnerships and data moat make it an attractive acquisition target for IDEXX, Covetrus, or a human healthcare AI scribe company (Nuance/Microsoft, Ambience) seeking veterinary market entry.

---

## 10. What Is Missing from Public Data

- **Revenue and growth rate:** No ARR, MRR, or growth metrics are disclosed. With 45 people and enterprise partnerships, meaningful revenue is likely, but the scale is unknown.
- **Net Revenue Retention:** The single most important metric for a per-seat SaaS business — are enterprise customers expanding their seat count, and what is churn among individual subscribers?
- **Note accuracy benchmarks:** What is the measured accuracy of VetRec's generated notes versus manually authored notes, as assessed by practicing veterinarians? No clinical validation data is public.
- **PMS integration depth:** How many practice management systems are natively integrated, and what percentage of the customer base uses a supported integration?
- **LLM cost structure:** As a product built on top of foundation model APIs, the per-note LLM cost is the primary COGS driver. What is the gross margin, and how is it trending as the product scales?
- **Churn rate by segment:** Enterprise contracts and individual subscriptions likely have very different churn profiles. The composition of revenue and relative churn rates would materially affect valuation.
- **Competitive win rate against Scribenote, Talkatoo, and Vetnio in markets where they overlap.**

---

## 11. Founder Interview Questions

1. With 45 employees at the S23 stage, you have scaled the team aggressively. What does your ARR look like today, and what is the revenue per employee — are you at or near a sustainable unit economics profile, or is this still heavily investment-funded growth?

2. You have three distinct enterprise partnerships: IndeVets (locum network), Bond Vet (corporate chain), and Cornell (academic). Which of these channels is generating the most incremental revenue today, and which do you believe has the highest ceiling?

3. The Bond Vet partnership covers 55+ locations. Can you walk me through how that deal works — is it a per-seat subscription across all locations, how many active users are there, and what has been the measured impact on their documentation time and appointment capacity?

4. Cornell's partnership represents the academic channel. How many students are actively using VetRec in clinical training, and what data do you have on whether Cornell-trained vets adopt VetRec in their first-year practice?

5. Your core technical founders came from Microsoft's Data and AI teams. How much of the note generation pipeline is built on top of commodity LLM APIs versus proprietary fine-tuning or custom models? What does your COGS structure look like per note generated?

6. IDEXX, Covetrus, and Shepherd are in every practice and could theoretically add a documentation feature. How are you thinking about the platform risk from PMS vendors, and what level of integration depth have you achieved to create switching costs?

7. VetRec automates SOAP notes — what happens when a generated note contains an error that makes it into the medical record? What is your liability framework, and have you had any adverse events or customer escalations related to note accuracy?

8. Your product is explicitly positioned as "the veterinarian's best friend" — you are reviewing, not replacing, clinical judgment. Are there veterinarians or veterinary associations pushing back on AI-generated clinical documentation from a standards or liability perspective?

9. You are at 45 people — what is the functional breakdown of that team? How many are in engineering versus sales/GTM versus clinical/QA, and what does your hiring plan look like for the next 12 months?

10. What is the realistic competitive moat five years from now if a large PMS vendor or Microsoft enters this market with significant distribution advantage? What are you building today that would make VetRec the durable winner rather than the acquiree?
