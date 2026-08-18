# Investment Memo — Fini

**Batch:** S22 (Summer 2022) | **Stage:** Active / Growth-Stage | **Location:** Amsterdam, Netherlands
**Sector:** Generative AI / Enterprise SaaS / Customer Support | **Team Size:** 14 | **YC Partner:** N/A

---

## 1. Executive Summary

Fini builds AI agents that autonomously resolve up to 90% of enterprise customer support tickets across voice, chat, and email — with a claimed 99% accuracy rate and live-in-14-days deployment promise. Founded in 2022 by Deepak Singla (IIT Delhi, product) and Hakim K (Uber, engineering, Ecole Polytechnique), the company has been operating for four years post-YC S22, has grown to 14 employees, and has built a meaningful customer reference base including Wefunder, Peaksware/TrainingPeaks, DistroKid, Bitdefender, and Atlas. The pricing model ($0.49-$0.89 per resolution) is outcome-based and defensible. Key differentiators are a proprietary RAGless architecture, self-learning feedback loops, and deep integrations with enterprise helpdesk tools. Fini is the most operationally mature company in this review cohort.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Legal Name | Fini |
| Website | usefini.com |
| Founded | 2022 |
| Batch | S22 |
| Team | 14 |
| Location | Amsterdam, Netherlands |
| Industries | Generative AI, ML, SaaS, B2B, AI |
| GitHub | github.com/ask-fini |
| Crunchbase | crunchbase.com/organization/fini-ea8a |

Fini is positioned as "accuracy-first AI for high-stakes support" — specifically targeting regulated, high-consequence environments (Fintech, E-commerce, Gaming, Fitness tech) where incorrect AI responses have real business and compliance implications.

---

## 3. Problem and Market Opportunity

**The Customer Support Automation Problem**
Enterprise customer support is a massive, chronic cost center:
- Global customer support outsourcing market: ~$100B+
- Average cost per ticket: $5-$15 for human agents
- Current chatbot solutions have notoriously poor accuracy and user satisfaction — creating a real gap for a system that actually resolves rather than deflects

**The AI Agent Opportunity**
The shift from chatbots (scripted deflection) to AI agents (autonomous resolution with real actions) is the defining transition in the customer support software category right now. Fini is explicitly positioning for this transition with a "From chatbots to AI agents that maintain themselves" narrative.

**Vertical Market Focus:**
- Fintech: Complex workflows (KYC, refunds, 2FA, compliance); high accuracy requirements
- E-commerce: High volume, repetitive queries; cost sensitivity extreme
- Gaming: Global user base; 24/7 support needs
- Fitness Tech: B2B2C complexity; subscription management

**TAM:** Enterprise CX software market is ~$15B+; AI-augmented customer support is growing to $5-10B by 2028. At $0.49-$0.89/resolution, the revenue potential scales directly with enterprise ticket volume.

---

## 4. Solution and Product

**Core Technology Stack:**

- **RAGless Architecture:** Fini's most distinctive technical claim. Traditional AI support tools use Retrieval-Augmented Generation (RAG) — querying a knowledge base at inference time. Fini's "RAGless Toolkit" suggests a different approach to knowledge encoding that avoids the latency, retrieval failures, and hallucination problems of standard RAG architectures.

- **Self-Learning AI:** The system improves from every resolved (and escalated) ticket via an "Adaptive Learning Loop" and "Automated QA" — reducing human maintenance burden over time.

- **Real-time Conflict Resolution:** Handles contradictory information in knowledge bases (a common failure mode for enterprise AI).

- **LLM Supervisor (Decision Layer):** A meta-agent layer that decides when to act, what action to take, and when to escalate — the critical safety mechanism for regulated environments.

- **Fini Rulebook:** Deterministic rules combined with LLM reasoning — the key compliance/guardrail mechanism. Enables password resets, marketing unsubscribes, 2FA fixes, refund processing without human intervention.

**Channels:** Voice (AI Voice), Chat (widget + helpdesk), Email (via helpdesk integration)

**Integrations:** Zendesk, Salesforce, Intercom, Front (confirmed from Wefunder case study), and internal APIs — enabling real backend actions, not just question-answering.

**Deployment:** 14-day live deployment promise; 30-day full autonomy timeline.

---

## 5. Business Model

**Pricing Structure (Public):**

| Plan | Included Resolutions | Overage |
|---|---|---|
| Growth | 2,000/mo | $0.89/resolution |
| Scale | 8,000/mo | $0.69/resolution |
| Enterprise | Unlimited | $0.49/resolution |

- **Voice:** Separate per-call and per-minute rates (volume tiered)
- **Commitment Discounts:** 2-year and 3-year term discounts available
- **Free Trial:** 90-day free enterprise trial — aggressive customer acquisition tool

**Model Assessment:**
Outcome-based pricing ($X per resolved ticket) is the ideal model for an AI support product — it aligns Fini's revenue directly with value delivered, reduces customer objection to paying for unproven automation, and scales naturally with customer growth. The $0.49-$0.89/resolution range is approximately 5-15x cheaper than human agent cost ($5-$15/ticket), creating a clear ROI story.

---

## 6. Traction and Validation

Fini has the strongest publicly documented traction of the five companies in this review:

**Named Enterprise Customers:**
- Wefunder (equity crowdfunding, 1,000+ emails/week to 15-min response time)
- Peaksware/TrainingPeaks (fitness tech, support queues cut 70%+)
- DistroKid (music distribution platform)
- LISA Hockey (support workload cut 50%)
- Atlas (fintech, automated 70% of support)
- Bitdefender (cybersecurity, named in company description)

**Verified Metrics (from Wefunder case study):**
- Response time: 7 hours to 15 minutes in first weeks
- Volume capacity: 2x previous throughput at same team size
- Fini handling 80%+ of outbound messages by week 2
- 2,000 emails resolved in first two weeks
- User NPS quotes uniformly positive even when users knew they were talking to AI

**Team Growth:** 14 employees (up from founding team of 2)

**GitHub:** Public organization (github.com/ask-fini) — signal of technical credibility

---

## 7. Team

**Deepak Singla — Co-founder (Product)**
IIT Delhi, Bachelor's in Mechanical Engineering + minor in Business Management. Leads product strategy. IIT Delhi is one of the most selective engineering institutions globally; the combination with business management suggests strong cross-functional thinking.

**Hakim K — Co-founder (Engineering)**
Ecole Polytechnique master's in Engineering Mathematics. 10+ years of software engineering and analytics across 4+ organizations. Most recently at Uber, where he met Deepak. Uber experience is directly relevant — Uber's support infrastructure handles tens of millions of tickets per year; Hakim has firsthand exposure to enterprise-scale customer support challenges.

**Assessment:** The founding team combines product strategy (Deepak) with deep technical infrastructure experience (Hakim). The Uber connection gives both founders direct exposure to the exact problem they are solving at massive scale. Four years of execution together post-YC, growing to 14 people with enterprise customers, demonstrates sustained operational competence.

---

## 8. Competitive Landscape

| Competitor | Positioning | Threat Level |
|---|---|---|
| Intercom Fin | Native AI in Intercom helpdesk | High — bundled; but Fini integrates with Intercom |
| Zendesk AI | Native AI in Zendesk | High — similar bundling risk |
| Salesforce Einstein | Native AI in Salesforce Service Cloud | High for large enterprise |
| Ada | AI customer service platform | High — direct comparable, well-funded |
| Forethought | Enterprise AI support automation | Medium — similar positioning, less case-study depth |
| Decagon | AI support for SaaS | Medium — newer entrant, similar thesis |
| Aisera | AI service management | Medium — ITSM focus more than CX |

**Fini's Defensible Positions:**
1. **RAGless Architecture:** If technically valid, a meaningful accuracy advantage in real deployment
2. **Customer Reference Base:** Named enterprise customers with verified metrics — social proof that converts pipeline
3. **Self-Learning:** Proprietary feedback loop that competitors cannot easily replicate without deployment data
4. **Vertical Focus:** Fintech and regulated industries have higher switching costs once compliance requirements are met

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Helpdesk incumbents (Zendesk, Intercom) bundle AI natively | Very High | Integrations strategy + RAGless accuracy advantage + customer lock-in |
| "RAGless" claim not a meaningful moat if competitors replicate | High | Proprietary training data from resolved tickets creates compounding advantage |
| AI agent errors in regulated environments | High | Self-monitoring, shadow testing, rapid iteration; confidence guardrails |
| Pricing at $0.49/resolution compressed by scale demands | Medium | Volume discounts built into model; enterprise commitment discounts |
| Amsterdam-based: US enterprise sales harder remotely | Medium | Case studies are US-centric; team may have US presence |
| No fundraising news post-YC: runway risk? | Medium | Team of 14 with enterprise contracts likely has revenue cover |

---

## 10. Investment Thesis

Fini is the most mature and least speculative company in this review cohort. The investment thesis is built on operational fundamentals:

1. **Proven Customer ROI:** The Wefunder case study is one of the most transparent and compelling enterprise AI ROI documents available publicly. 7 hours to 15 minutes. 2x volume. Same team. Real numbers, real quotes, real company.

2. **Outcome-Based Pricing Alignment:** $0.49-$0.89 per resolution is a brilliant model. It commoditizes the old per-seat model and makes ROI calculation trivially easy for buyers.

3. **Self-Learning Moat:** Every resolved and escalated ticket makes the system smarter. Unlike a static model, Fini's deployed agents accumulate proprietary operational intelligence specific to each customer's support patterns.

4. **Enterprise Trust is Hard to Build:** Kai Moon at Wefunder noted: "The alternatives hadn't been around as long. They were kind of thrown together. Fini has been around for several years." Years of iteration plus case studies equals trust that new entrants cannot buy.

5. **AI Voice Expansion:** The addition of voice creates a new revenue stream and positions Fini as a full-channel solution, not just a chat tool.

---

## 11. Verdict / Recommendation

**Rating: High Conviction — Series A Target**

Fini is the most compelling company in this review cohort for an institutional investment. The product works (verified customer case studies with real metrics), the business model is clean and defensible, the team has four years of co-execution post-YC, and the market is large and growing. The primary risk is incumbent bundling — but Fini's RAGless architecture, self-learning loop, and enterprise customer lock-in create meaningful switching costs.

**Recommended action:** Engage immediately for Series A diligence. Key diligence questions: ARR, NRR (net revenue retention — critical for an outcome-based model), churn by cohort, pipeline composition, and technical deep-dive on RAGless architecture validity. Target $3-6M check in a $15-25M Series A alongside 1-2 co-investors. Prioritize before a larger platform player acquires or blocks.

---

## 10 Founder Questions

1. **What is your current ARR, and what is your net revenue retention rate?** For an outcome-based pricing model, NRR is the single most important indicator of whether customers are growing their usage and not churning.

2. **Walk us through the RAGless architecture.** What specifically does "RAGless" mean in your system, and what empirical evidence do you have that it outperforms RAG-based approaches on accuracy in production?

3. **What is your churn rate?** You have been operating for 4 years — what percentage of your S22-era customers are still on the platform, and what is the story behind any churns?

4. **The Wefunder case study mentions the bot claimed to complete actions it could not.** How common are these failure modes in production, and what is your systematic approach to detecting and correcting them?

5. **How does Fini win against Zendesk or Intercom when a customer says they already pay for Zendesk AI?** What is your specific objection-handling playbook?

6. **What percentage of your pipeline is inbound vs. outbound?** And what is the average ACV and sales cycle length?

7. **What is the 18-month product roadmap?** Specifically: what capabilities are you building that will make your self-learning loop meaningfully harder for competitors to replicate?

8. **Are you raising a Series A?** If so, what is the target raise amount, valuation expectation, and what milestones does this funding get you to?

9. **Why Amsterdam?** Are there specific advantages (talent pool, EU enterprise market access, regulatory environment) that outweigh the proximity challenge for US enterprise sales?

10. **Hakim, you came from Uber's support infrastructure. What is the one thing you learned at Uber about enterprise support at scale that shaped how you built Fini's architecture?**
