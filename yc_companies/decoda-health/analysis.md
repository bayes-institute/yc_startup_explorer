# Investment Memo: Decoda Health

**Batch:** YC S23 | **Stage:** Seed/Series A | **Location:** Toronto, Canada
**Category:** AI, SaaS, Digital Health, Healthcare IT
**Group Partner:** Garry Tan

---

## 1. Executive Summary

Decoda Health is an AI-native, all-in-one EMR and practice management platform purpose-built for the elective care vertical -- med spas, wellness clinics, and aesthetics practices. The company targets a fragmented market where operators stitch together 5-10 disconnected tools for scheduling, charting, payments, and patient communication. Decoda replaces this patchwork with a single platform deeply infused with AI: a 24/7 AI front desk, ambient clinical scribe, and automated patient follow-ups. With 150+ live clinics and $100M+ in annual transactions processed, the company has demonstrated meaningful early traction. The investment case rests on Decoda's ability to consolidate a fragmented, underserved vertical before better-funded horizontal competitors recognize the opportunity.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2023 |
| Batch | YC S23 |
| Team | 15 |
| Location | Toronto, Canada |
| Website | decodahealth.com |
| Founders | Daniyal Afzal, Kevin Cheng |

Decoda positions itself as the "operating system for elective care" -- a category it has effectively defined. The platform spans every operational layer of a med spa: inbound call handling and appointment booking (AI front desk), clinical documentation (ambient scribe), patient engagement (automated follow-ups), scheduling, payments, memberships, inventory tracking, and analytics.

---

## 3. Problem and Market Opportunity

**The Problem:** Med spas and elective care practices carry clinical workflows (charting, consent, treatment protocols) layered on top of retail/service workflows (booking, memberships, retail product sales, inventory). Existing solutions serve either the pure clinical side (traditional EMRs -- overkill and not designed for elective care) or the pure scheduling/booking side (Mindbody, Vagaro -- lacking clinical rigor). Operators end up running 5-10 disconnected point solutions, creating data silos, manual reconciliation work, and revenue leakage.

**Market Size:** The US medical spa market exceeded $15B in 2023, growing at approximately 14% CAGR and projected to approach $30B by 2030. There are an estimated 8,000-10,000 med spas in the US alone, with the broader elective care vertical (weight loss clinics, aesthetics, wellness) adding substantially more. A rough estimate: 10,000 clinics at $500/month SaaS plus a ~1% payment processing take-rate on $500K average annual clinic revenue implies a serviceable addressable market in the hundreds of millions, with meaningful upside as the vertical grows.

**Why Now:** The cost of building AI-native features (ambient scribe, conversational AI front desk) has dropped dramatically with foundation models. This creates a brief window for a vertical-native player to embed AI deeply before horizontal incumbents adapt their product roadmaps.

---

## 4. Solution and Product

Decoda covers the complete patient lifecycle with AI embedded at each handoff:

**Pre-visit:** AI front desk answers calls, responds to texts, and books appointments 24/7 with sub-4-second response time. Automated intake forms (medical history, consent, photo release) are sent and completed before patient arrival.

**During visit:** Ambient scribe listens to the patient-provider conversation and generates a structured SOAP note in real time. The chart is complete before the patient leaves the room, eliminating post-shift documentation burden.

**Post-visit:** Payment is collected with membership discounts auto-applied. Inventory is automatically decremented. Receipt is sent and next visit auto-suggested. Automated follow-up sequences keep the calendar full.

**Platform depth:** Scheduling, memberships, inventory, and analytics all live in one data model, enabling cross-functional reporting that fragmented tools cannot provide.

---

## 5. Business Model and Unit Economics

**Revenue streams:**
1. **SaaS subscription:** Monthly per-clinic fee (likely $300-$700/month per clinic based on comparable vertical SaaS comps)
2. **Payment processing:** Take-rate on transactions processed through the platform (likely 2.5-3.0%)

**Economics:** At a 2.5% take-rate, $100M+ TPV implies approximately $2.5M in payment revenue annually. Combined with SaaS from 150+ clinics at an estimated $500/month average, total ARR is likely in the $3-4M range.

**Expansion potential:** Multi-location clinic groups represent significantly higher ACV opportunities. As clinics grow on the platform, TPV and seat count grow without proportional CAC increase.

**Churn dynamics:** EMR replacement is high-friction. Once clinical workflows, patient records, and payment history are on Decoda, switching costs are substantial -- implying strong net revenue retention once clinics move past initial onboarding.

---

## 6. Traction and Metrics

| Metric | Value |
|---|---|
| Live clinics | 150+ |
| Annual transactions processed | $100M+ |
| Team size | 15 |
| Open job postings | 1 |

The $100M+ TPV figure is the strongest traction signal -- it implies real volume flowing through the platform, not early pilots. 150 clinics in roughly 18 months post-YC represents meaningful GTM velocity. Key unknowns: MoM growth rate, net revenue retention, and cohort churn curves.

---

## 7. Competitive Landscape

| Competitor | Positioning | Gap vs. Decoda |
|---|---|---|
| Boulevard | Scheduling + payments for salons/spas | No clinical charting; not AI-native |
| Zenoti | Enterprise spa/wellness management | Complex, expensive, not AI-first |
| Jane App | EMR for allied health | Not elective-care-specific; no AI front desk |
| Phorest | Salon/spa management | Limited clinical features; weak AI |
| Mindbody / Vagaro | Booking + scheduling | No clinical layer; consumer-focused |
| Aesthetic Record | EMR for aesthetics | Narrower feature set; weaker AI integration |

Decoda is the only platform combining clinical EMR, practice management, payment processing, and AI-native workflows specifically for elective care. Competitors lack either the clinical layer or the AI layer.

**Primary risk:** Boulevard ($70M+ raised) and Zenoti (~$200M raised) could accelerate AI roadmaps and add clinical features. However, building a compliant ambient scribe for aesthetics workflows takes meaningful time and domain expertise -- Decoda has an 18-month head start in this specific clinical context.

---

## 8. Team Assessment

**Daniyal Afzal** and **Kevin Cheng** co-founded Decoda and took it through YC S23 under Garry Tan. Tan is YC president and one of the most respected figures in the ecosystem; his direct involvement as group partner suggests Decoda is a high-conviction bet within the S23 class.

**Team risk:** At 15 people, the team is thin for the product breadth being pursued. The AI front desk, ambient scribe, clinical workflows, payments infrastructure, and analytics are each substantial engineering efforts. Key hires in clinical AI and enterprise sales are likely critical near-term needs. Canadian location is not a disadvantage (strong engineering talent pool) but may slow enterprise US sales without a US presence.

---

## 9. Technology and Moat

**AI moat:** Decoda generates proprietary training data from 150+ clinic deployments -- the ambient scribe creates real clinical notes from real elective care encounters. This dataset cannot be easily replicated by a later entrant, and fine-tuned models on this corpus will diverge meaningfully from generic models in elective-care accuracy and terminology.

**Data moat:** The unified data model connecting patient records, appointment history, clinical notes, payment data, and inventory compounds over time. Cross-customer benchmarking (optimal follow-up timing, revenue per treatment by geography) becomes a defensible intelligence layer.

**Integration lock-in:** Once memberships, patient records, and historical charts are in Decoda, migration requires moving all of this data -- a high-friction event most operators will avoid absent a compelling reason to switch.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Well-funded horizontal competitors add AI plus clinical features | High | Accelerate AI moat via proprietary data; deepen vertical specificity |
| Regulatory risk (HIPAA, clinical documentation liability) | Medium | Compliance-first product design; BAA coverage |
| SMB churn during economic downturns | Medium | Payment revenue is volume-based (less volatile); membership model smooths cash |
| CAC escalation in competitive vertical | Medium | Referral-based GTM within tight-knit med spa community |
| AI model performance gaps in elective care | Medium | Proprietary corpus fine-tuning; human-in-the-loop review |
| Thin team executing broad product roadmap | Medium | Disciplined prioritization; key hires with next capital raise |

---

## 11. Investment Thesis and Recommendation

**Bull case:** Decoda captures med spa and elective care as its wedge and expands into adjacent categories (IV therapy, hormone clinics, weight loss, functional medicine) -- each with the same fundamental problem. With a strong AI moat from proprietary data and defensible integration lock-in, Decoda becomes the Veeva of elective care, commanding premium multiples as a vertical SaaS leader processing billions in annual transactions.

**Bear case:** Boulevard, Jane App, or a better-funded entrant accelerates into the same vertical with superior capital and wins on distribution. The med spa market proves more fragmented than projected, making national rollout slow and expensive.

**Verdict: POSITIVE -- Recommend further diligence toward investment.**

Decoda exhibits the core characteristics of a strong vertical SaaS bet: a real, underserved pain point; meaningful early traction (150+ clinics, $100M+ TPV); AI-native differentiation genuinely hard for incumbents to replicate quickly; and high switching costs. Key diligence items: gross margin across SaaS and payments, MoM growth rate, NRR, and founder backgrounds in healthcare compliance.

---

## 10 Key Questions for the Founders

1. **What is your current MoM growth rate in clinic count and TPV, and how has that trended over the last six months?** We need to understand whether 150 clinics represents an acceleration or a plateau.

2. **What is your blended gross margin across SaaS and payment processing revenue, and what is your payback period on customer acquisition?** Unit economics can be strong or mediocre depending on take rate and CAC -- we need to see the full picture.

3. **How are you handling HIPAA compliance for the ambient scribe -- specifically the consent flow and storage/processing of audio recordings?** Regulatory exposure here is a significant liability if not structured correctly from day one.

4. **What is your current net revenue retention, and what does churn look like in your earliest cohorts?** EMR churn curves are often back-loaded -- we want to understand whether early customers who have fully migrated are staying.

5. **Are your AI models sourced from third-party APIs (OpenAI, Anthropic) or are you building and fine-tuning proprietary models on your clinical data corpus?** This determines whether you have a durable AI moat or a replicable wrapper any competitor can deploy in 90 days.

6. **Which specific incumbent tools are you replacing in won deals, and how long does the full migration take for a typical clinic?** This tells us about the true switching-cost environment and implementation risk at the point of sale.

7. **Have you started selling into multi-location clinic groups or franchises, and what is the ACV on those deals relative to single-location clinics?** Enterprise motion into chains could dramatically accelerate revenue without proportional headcount growth.

8. **What is your current burn rate and runway, and what milestones are you targeting with the next raise?** At 15 people in Toronto, burn is likely moderate, but we want to understand the capital efficiency of growth to date.

9. **Are there any procedures in your current customer base that could trigger FDA SaMD classification for the ambient scribe?** This is a latent risk if the scribe begins influencing clinical decisions in ways regulators could classify as a medical device.

10. **Who are the two or three most critical individuals on your team to retain, and what retention structures are in place for them through the next 24 months?** At 15 people, key-person concentration risk is high, particularly on the AI and clinical engineering side.
