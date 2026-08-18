# Vetnio — Investment Memo

**Batch:** Winter 2025 (W25) | **Stage:** Early | **Location:** Stockholm, Sweden | **Team:** 6

---

## 1. Industry Reality and Underlying Pain

Veterinary medicine is one of the most documentation-intensive professions outside of human healthcare, yet it operates with far fewer administrative resources. A veterinarian in a small or mid-sized practice sees 20-30 patients per day — each requiring a SOAP note (Subjective, Objective, Assessment, Plan), prescription records, vaccine histories, and client communication summaries. Industry data indicates veterinarians spend more than 40% of their time on administrative tasks, with note-taking alone consuming over 20%.

The consequences are severe and compound. Clinical notes written under time pressure are incomplete, increasing malpractice risk and reducing the quality of care continuity when patients transfer between practitioners. Veterinarians suffer from burnout at rates comparable to physicians — a profession already facing a supply shortage relative to demand. In solo or small-group practices, there is no medical scribe or administrative team to offload documentation to, meaning the veterinarian absorbs every minute of paperwork personally.

The emotional dimension matters here too: veterinarians entered the profession to care for animals. Every minute spent on EHR entry is a minute not spent on clinical reasoning, patient interaction, or client education. The misalignment between professional purpose and actual time allocation is a core driver of attrition in the field.

---

## 2. Why This Problem Deserves a Company Now

The veterinary AI scribe opportunity is unlocking now for three reasons:

First, speech-to-text and clinical NLP have reached a quality threshold where they can handle the specific vocabulary, terminology, and contextual nuance of veterinary consultations without requiring extensive manual correction — making the product actually useful rather than aspirational.

Second, veterinary practices are under acute capacity pressure. Pet ownership surged through 2020-2022 and has not reversed; there are simply not enough veterinarians to meet demand. Anything that multiplies the effective capacity of existing vets — seeing more patients, spending more time on clinical work — has immediate economic value to practice owners.

Third, the human healthcare AI scribe market (Nuance DAX, Ambience, Suki, Abridge) has demonstrated that clinical AI scribes can achieve rapid adoption, strong retention, and compelling unit economics. Veterinary is an adjacent, less-competed market with the same underlying workflow pain and a similar willingness-to-pay profile, but with fewer well-capitalized incumbents.

---

## 3. What Customers Did Before

Prior to AI scribes, veterinary documentation fell into three patterns:

1. **Manual note-taking during or after the consultation:** The veterinarian types directly into the practice management system (PMS) while the patient is present, splitting attention between the animal and the keyboard. Alternatively, notes are completed after hours, adding unpaid time to already long days.

2. **Dictation with manual transcription:** A small number of practices used traditional dictation, with notes later transcribed by administrative staff. This added latency (notes available hours or days after the visit) and required additional headcount.

3. **Abbreviated/template-based notes:** Many veterinarians develop shorthand templates that capture the minimum required information but sacrifice clinical detail and continuity quality. Notes written this way often fail to capture the nuanced clinical reasoning that is valuable when another vet sees the same patient months later.

None of these approaches are satisfactory. The manual note-taking approach produces the most complete records but at the highest cognitive cost to the veterinarian. The template approach is fast but produces clinically thin records. The status quo is a direct contributor to both burnout and care quality issues.

---

## 4. Product Mechanics

Vetnio deploys an AI copilot that operates across three functional areas:

**AI Scribe (core product):** The system records the consultation conversation between veterinarian and client. Audio is processed in real time, and a draft SOAP note — tailored to the individual vet's tone, terminology, and clinical preferences — is generated and delivered for review. The system learns each veterinarian's language patterns over time, reducing the correction burden as the product is used more.

**VetsGPT (diagnostic support):** A diagnostic reasoning assistant backed by trusted veterinary literature sources. Allows vets to query evidence-based clinical guidance during or between consultations, surfacing relevant differential diagnoses, treatment protocols, or drug dosing information. This moves Vetnio from a documentation tool toward a clinical intelligence platform.

**Smart Communication Tools:** Automated handling of client calls and messages. This addresses the second largest time sink in practice operations — client-facing communication that currently either falls to the vet or goes unanswered.

The product integrates into existing workflows without requiring practice management system replacement — a critical adoption enabler given the fragmented PMS landscape (Ezyvet, Shepherd, IDEXX Neo, AVImark, etc.).

Security and GDPR compliance are explicitly highlighted, appropriate for a product handling protected health information in European markets.

---

## 5. Key Wedge and Differentiation

Vetnio's wedge is **veterinary-specific clinical intelligence** — not a generic transcription or AI assistant tool adapted for veterinary use, but a system built by and for veterinarians.

Differentiation operates on three dimensions:

1. **European market leadership:** Vetnio positions as "Europe's leading solution" in veterinary AI — a market where US-focused competitors (VetRec, Scribenote) have less presence. European regulatory complexity (GDPR, country-specific data residency requirements) creates a genuine moat for a European-native competitor who has already built compliant infrastructure.

2. **Copilot breadth:** By combining the scribe, diagnostic support (VetsGPT), and communication tools, Vetnio is building toward a comprehensive practice copilot rather than a single-function tool. This increases switching costs and lifetime value significantly compared to a standalone scribe.

3. **Audio processing expertise:** Founder Arman Karegar has 20 years of audio processing expertise — an unusual and relevant technical background for a product whose core function is capturing and interpreting spoken veterinary consultations accurately in real-time.

---

## 6. Customer Profile

**Primary customer:** Individual veterinarians and small-to-medium veterinary practices (1-10 vets). These are typically owner-operated businesses where the veterinarian is both the clinician and the economic decision-maker — compressed sales cycle, no IT procurement committee.

**Secondary customer:** Larger veterinary groups and corporate veterinary chains (e.g., IVC Evidensia, Linnaeus in Europe) looking to standardize documentation quality across locations and reduce burnout-driven attrition.

**Geographic focus:** Sweden and broader Northern/Western Europe in the near term, with expansion toward the US signaled.

**Buyer motivation:** The Nykopingsveterinarerna customer story — "Day zero to a fully booked practice" — signals that vets adopting Vetnio are not just saving time but using reclaimed capacity to see more patients, directly converting time savings into revenue. This is a compelling ROI story for practice owners.

---

## 7. Business Model and Pricing

Pricing is not disclosed publicly. Based on the competitive landscape and the veterinary practice economics:

**Likely model:** Monthly per-seat SaaS subscription, charged per veterinarian using the platform. Comparable products (VetRec, Scribenote) charge in the 0-50/month per vet range. Practices typically budget AI tools as a practice expense rather than a personal expense, meaning the buyer is the practice owner.

**Unit economics rationale:** A veterinarian reclaiming 2+ hours per day of documentation time — translating to 2-4 additional appointments per day at 5-00 revenue each — creates an ROI of 10-50x the product cost monthly. This makes price sensitivity low among the customer segment that has experienced the product.

**Upsell path:** VetsGPT and communication automation represent natural premium tier features, allowing Vetnio to expand revenue per seat as the product matures.

---

## 8. Competitive Landscape

The veterinary AI scribe space has attracted attention from multiple directions:

**Direct competitors:**
- **VetRec (YC S23):** The most directly comparable company — also a YC-backed veterinary AI scribe, US-based, with significant traction (45-person team, partnerships with IndeVets, Bond Vet, Cornell). VetRec is more mature and better capitalized, but US-focused, leaving European markets less contested.
- **Scribenote:** Canadian veterinary AI scribe startup, early mover in the space.
- **Talkatoo:** Veterinary dictation and transcription tool with an established user base.

**Indirect competition:**
- Generic clinical AI scribes (Nuance DAX, Suki) could theoretically extend to veterinary; to date, none have done so meaningfully.
- Practice management vendors (IDEXX, Covetrus) could build native AI documentation features — a credible long-term threat given their existing relationships with practices.

**Vetnio's positioning:** European regulatory compliance and the "built by veterinarians" narrative are genuine differentiators against US-first competitors. The primary risk is that VetRec or a well-funded European competitor captures the market before Vetnio can establish the network effects and switching costs of deep practice integration.

---

## 9. Expansion Path

**Near-term:** Deepen European market penetration, particularly in markets with strong organized veterinary associations (UK, Netherlands, Germany, France) where a partnership or endorsement can accelerate adoption. Build out the communication automation feature as an upsell and retention driver.

**Medium-term:** US market entry. The US veterinary market is larger (0B+ revenue), less regulatory-complex from a data perspective, and has established corporate chains (Banfield, BluePearl, VCA) that could be enterprise customers.

**Long-term:** Expand the platform into full practice intelligence — including inventory management insights, appointment optimization, and financial performance analytics — derived from the rich clinical data the scribe generates. The scribe is the data flywheel; the downstream analytics and intelligence products are where durable margin lives.

**Potential adjacency:** Human healthcare AI scribes. The core technology is transferable; veterinary is a focused, less-competed initial market that allows for product refinement before the more competitive human health space.

---

## 10. What Is Missing from Public Data

- **Revenue and retention metrics:** No ARR, MRR, churn rate, or net revenue retention figures are public. The W25 batch timing suggests early commercial stage, but traction data is not disclosed.
- **Number of clinics using the product:** The customer story mentions one clinic, but the total customer count and geographic distribution of paying customers is unknown.
- **Clinical accuracy benchmarks:** The product claims to generate clinical notes but no accuracy benchmarks, error rate data, or clinical validation studies are published.
- **VetsGPT depth:** The diagnostic support feature is described but not elaborated — what data sources back it, whether it has been clinically validated, and whether it is in active use or still in development.
- **PMS integration status:** Which specific practice management systems Vetnio integrates with — and whether integration is native, via API, or via workaround — is unclear.
- **Competitive win rate against VetRec in markets where both operate.**
- **Pricing:** No pricing tiers or per-seat costs are disclosed.

---

## 11. Founder Interview Questions

1. Vetnio describes itself as "Europe's leading veterinary AI company" — what does that mean in concrete terms today? How many paying clinics, how many vets, and what is your MRR?

2. VetRec (YC S23) has a 45-person team, enterprise partnerships, and a two-year head start. In markets where you compete head-to-head, what is your win rate and what are the reasons vets choose you over them?

3. Your customer story is titled "Day zero to a fully booked practice" — that is a powerful claim. Can you walk me through what specifically happened at that clinic: how many additional appointments did they book, what was the note time reduction, and how long did it take to get there after adopting Vetnio?

4. Arman has 20 years of audio processing expertise — how is that directly embedded in your speech-to-text and NLP pipeline? Are you using commodity ASR (Whisper, Google, Azure) under the hood, or have you built custom audio processing components?

5. GDPR and data security are highlighted prominently. In practice, what does your data handling architecture look like — where is audio stored, for how long, and what happens to clinical note data after delivery? Have you completed any third-party security audits?

6. VetsGPT is described as providing diagnostic support "backed by trusted sources" — what are those sources specifically? Is this RAG over veterinary literature, a fine-tuned model, or something else? Has it been validated against clinical standards?

7. European veterinary practice management is fragmented across many PMS systems. Which systems are you integrated with today, and how do you handle practices running legacy or bespoke systems?

8. You are based in Stockholm with a 6-person team. When do you plan to enter the US market, and what is your go-to-market approach there — direct sales, channel partners, or corporate chain deals?

9. The communication automation feature (handling calls and messages) is a meaningful expansion beyond the scribe. What is the current state of that product — is it in beta, in production, and how many clinics are using it?

10. Both founders have backgrounds in industrial engineering and management, not veterinary medicine. Who are your clinical advisors, and how are practicing vets embedded in your product development process to ensure clinical accuracy and workflow fit?
