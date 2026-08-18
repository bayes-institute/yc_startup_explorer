# Investment Memo: Domu Technology Inc.

**Batch:** S24 | **Stage:** Growth | **Location:** San Francisco, CA | **Team:** 50
**Website:** https://www.domu.ai | **YC Profile:** https://www.ycombinator.com/companies/domu-technology-inc
**Founders:** Nick Diaz (CEO), Camila Zancanella | **YC Partner:** Tom Blomfield

---

## 1. Company Overview

Domu builds AI voice agents for debt collection and financial servicing in regulated financial services and healthcare. The platform deploys autonomous agents that handle inbound and outbound collections calls, text messages, and emails, operating within client-defined compliance policies, logging every interaction for full audit coverage, and automatically escalating to human agents when required. Domu's core differentiator is compliance-first AI in a domain where regulatory exposure (FDCPA, CFPB, state-level debt collection law) has historically blocked automation.

The company has grown from concept to 50 people within approximately 18 months, with named enterprise customers including Alorica (global BPO, 100,000+ employees), DigniFi (embedded auto financing), and Banco BV (one of Brazil's largest private banks). YC partner Tom Blomfield, founder of Monzo, sponsors the company: a strong domain-relevant quality signal.

---

## 2. Problem and Solution

**The Problem:** Debt collection is one of the most labor-intensive, cost-heavy, and regulatory-exposed operations in financial services. Collections call centers require large agent headcounts, face high turnover, carry significant FDCPA and TCPA liability on every call, and have limited scalability. Human agents generate inconsistent outcomes: compliance violations, missed follow-ups, and unpredictable conversion rates. US financial services and healthcare firms spend an estimated $13B+ annually on collections operations.

**The Solution:** Domu deploys AI voice agents that conduct fully autonomous collections conversations at a fraction of human cost. Every conversation runs inside client-approved policy scripts, is logged with full interaction records, and triggers immediate human handoff for regulated scenarios such as bankruptcy disclosures and sensitive situations. The system learns from production data, improving over time.

**Strategic insight:** Founder Nick Diaz frames this explicitly as taking on the hardest, most regulated part of financial services AI. The market is large precisely because the compliance barrier has kept competitors out. "We win by doing what nobody else is willing to do."

---

## 3. Market Opportunity

**US debt collection market:** Approximately $18B in annual revenue, with an estimated 150,000+ collection agents employed in the US. The global market is materially larger.

**Healthcare collections:** An adjacent market of comparable size where HIPAA compliance adds another layer of complexity that deepens the moat.

**AI replacement economics:** A Domu AI agent handling 48% of inbound inquiries autonomously (Alorica data) at a fraction of human agent cost ($15 to $25 per hour fully loaded) represents enormous unit economics. On a portfolio of 100,000 accounts, even modest automation rates generate millions in annual cost savings.

**TAM:** $10B+ in the US collections operations market that is automatable with AI voice. Global expansion (evidenced by Banco BV) potentially doubles the addressable opportunity.

**Regulatory moat as market shaper:** Compliance complexity creates a structural barrier to entry. Companies that prove compliance at scale with major institutions become de facto standards.

---

## 4. Business Model and Monetization

Domu's revenue model appears to be platform licensing plus usage-based pricing. Enterprise customers of Alorica's and Banco BV's scale suggest ACV contracts in the $500K to $2M+ range, given the deployment volume (16,000+ conversations managed for Alorica's equipment recovery use case alone).

**Key revenue drivers:**
- Per-conversation or per-minute pricing for voice interactions
- Platform licensing for compliance infrastructure, audit dashboard, and analytics
- Implementation and professional services for custom policy configuration
- Potential performance-based pricing sharing upside on recovered dollars, aligning incentives with bank customers

**Unit economics (inferred):** If Domu agents cost $0.10 to $0.30 per minute versus $0.50 to $1.50 per minute for human agents fully loaded, the ROI for enterprise customers is compelling. Domu's gross margin on AI conversation is substantially higher than traditional BPO margins.

---

## 5. Competitive Landscape

| Competitor | Positioning | Domu Advantage |
|---|---|---|
| Skit.ai | Voice AI for collections | Domu enterprise customer validation and compliance depth |
| Collect.ai | AI collections platform | Domu voice-first approach and human parity metrics |
| NICE, Verint | Legacy CCaaS with AI overlays | Domu is AI-native, faster to deploy |
| Interactions Corp. | Conversational AI for enterprise | Domu more collections-specialized |
| LiveVox | Collections-specific voice platform | Domu replaces agents rather than assisting them |
| In-house builds at large banks | Custom LLM agents | Domu proven compliance controls and 50-person specialized team |

**Key differentiator:** Human parity in the first month at Alorica is a powerful proof point. Banco BV achieving lower cost while maintaining the same performance as human agents within four months is a referenceable benchmark that is genuinely rare in regulated AI deployments.

---

## 6. Traction and Social Proof

This is Domu's strongest section and the primary reason the investment case is compelling.

**Alorica (global BPO, 100,000+ employees):**
- 2,565 inbound calls handled in the first 30 days
- 48% of inquiries resolved without a live agent
- Nearly $100,000 collected through AI-assisted payments, matching human conversion rates
- 87% payment success rate across AI-handled transactions
- 16,000+ equipment recovery conversations managed since January, with resolution rates climbing past 50%

**DigniFi (auto repair financing):**
- Full production deployment since early 2026
- Handles servicing questions, payment reminders, and renegotiation conversations autonomously
- Engagement running in production and growing in scope: durable partnership, not a one-off

**Banco BV (one of Brazil's largest private banks):**
- First major agentic-AI deployment for a Brazilian bank
- Lower cost than traditional operations while maintaining human-equivalent collection performance within 4 months
- CEO quote: "AI is the point of no return in collections, it eliminates most traditional costs"
- Banco BV Responsible AI function grew directly out of this Domu implementation: deep institutional integration

**Organizational scale:** 0 to 50 employees in approximately 18 months signals meaningful revenue generation and investor confidence. 10 active job postings indicate aggressive growth hiring underway.

---

## 7. Team Assessment

**Nick Diaz (CEO):** Exceptional enterprise sales pedigree. Self-reports closing 40+ deals with some of the world's largest banks and insurance companies. Relevant domain credibility in financial services from day one. Competitive background (national table tennis player) signals drive and resilience.

**Camila Zancanella (Co-founder):** Data science and analytics background from Rappi and Cloud Kitchens. Responsible for building models to personalize communication flows and decision-making processes. Directly relevant: Banco BV highlighted operational intelligence (knowing the best time, number, and channel to reach each customer) as a critical success factor: this is Camila's domain.

**Tom Blomfield (YC group partner):** Monzo founder and banking regulatory expert. His sponsorship is directly domain-relevant and provides credible guidance on navigating financial services compliance globally.

**Overall:** Strong founder-market fit on both sides. Nick brings enterprise sales credibility with regulated financial institutions; Camila brings the data science for personalization and outcome prediction. A rare combination.

---

## 8. Technology and Moats

**Core technical components:**
- Low-latency voice AI (Banco BV identified early latency as a critical challenge solved collaboratively with Domu)
- Policy compliance engine: every conversation runs against client-approved scripts with hard stops for regulated scenarios
- Full interaction logging: 100% audit coverage on all AI-handled conversations
- Continuous learning loop: real conversation data feeds fine-tuning for improved performance
- Multi-channel orchestration: voice, text, and email from a single platform

**Moats building over time:**
1. Compliance data network effect: each conversation generates training data improving compliance performance. The larger the dataset, the harder new entrants can match it without years of production data.
2. Enterprise trust: Banco BV Responsible AI function grew directly out of the Domu implementation. This level of institutional integration creates deep switching costs.
3. Collections domain expertise: the business logic of debt collection embedded in Domu's system is genuinely hard to replicate without domain experts.
4. Human parity benchmark: referencing human parity at a major financial institution accelerates subsequent enterprise sales cycles significantly.

---

## 9. Risks and Concerns

1. **Regulatory risk:** CFPB and FTC oversight of AI-powered debt collection is increasing. A regulatory action could pause deployments industry-wide. Domu's compliance focus is the right bet, but the regulatory environment is volatile.

2. **Competitive response from BPOs:** Alorica is a customer today, but major BPOs (Teleperformance, Concentrix) are building AI capabilities in-house. As AI becomes standard, BPOs may in-source Domu's function.

3. **Customer concentration:** Three named customers are a small base. If Alorica or Banco BV reduce scope, revenue impact is significant.

4. **Voice AI commoditization:** ElevenLabs, Hume, and others are aggressively commoditizing voice AI quality and latency. Domu's moat must lie in compliance logic, not voice rendering.

5. **Hallucination liability:** Banco BV's CFO explicitly named hallucination as the fear that keeps financial executives up at night. A single compliance failure triggers FDCPA/CFPB liability and could be existential.

6. **Healthcare expansion complexity:** HIPAA adds material compliance requirements. Entering healthcare collections requires significant additional compliance infrastructure.

7. **Scale at 50 people:** Rapid headcount growth creates organizational risk. Quality control and knowledge retention at this pace is a management challenge.

---

## 10. Investment Thesis

**Bull case:** Domu is Veeva for AI-driven collections: a vertical SaaS play with deep compliance DNA winning regulated enterprise contracts that generalist AI companies cannot touch. The $13B+ US collections market is ripe for AI disruption, and Domu has achieved human parity metrics at referenceable financial institutions. The compliance moat is real, the customer references are tier-1, and the team has demonstrated exceptional enterprise sales velocity. This scales to a $500M+ revenue company within 5 years.

**Bear case:** Regulatory headwinds compress the market opportunity. One hallucination incident could destroy category trust for years. Large BPOs and banks build in-house. Revenue is concentrated in three customers.

**Overall assessment:** One of the more compelling S24 companies from a traction-to-stage ratio. Named enterprise customers at the scale of Alorica and Banco BV, with quantified human parity metrics, in a notoriously hard-to-penetrate regulated market, is genuinely rare at YC stage.

---

## 11. Verdict and Recommendation

**Recommendation: Strong Interest, Move to Diligence**

Domu has the traction profile of a Series A-ready company: large enterprise customers, quantified performance metrics, compliance infrastructure, and a team growing to 50 people. The market is large, the regulatory moat is real, and the case studies demonstrate real-world production deployment, not demos.

Key diligence priorities: ARR and NRR, customer concentration risk, regulatory compliance history, and the state of the hallucination control system under adversarial conditions.

**Conviction level:** High, subject to financial diligence.

---

## 10 Founder Questions

1. What is your current ARR and net revenue retention rate? How much revenue is concentrated in your top three customers?

2. Walk us through the Banco BV implementation: what did the compliance guardrails look like, and have there been any production incidents where the AI deviated from approved scripts? How were they handled?

3. The hallucination risk in collections is existential. What specific technical controls prevent an agent from offering an unauthorized settlement or making a prohibited statement, and have you ever had a compliance failure in production?

4. What is the economics per conversation: what does a bank pay per minute or per conversation, and what is your gross margin on delivered conversations?

5. Alorica is both a customer and a potential competitor. How do you think about that dynamic, and do you have contractual protections?

6. Your team is growing rapidly to 50 people. What is the current monthly burn rate and how much runway do you have? What is the next fundraise size and timing?

7. What is your current sales pipeline: how many enterprise prospects are in active pilots, and what is the average time from pilot to production contract?

8. You mention healthcare as an adjacent market. What is your HIPAA compliance posture today, and is there a specific healthcare customer in the pipeline?

9. The Banco BV case mentions continuous tuning based on real call listening. Who owns the compliance and tuning function at Domu, how many FTEs does it require per customer?

10. What happens to your business if the CFPB issues guidance specifically restricting AI-only collection calls? Do you have a mitigation playbook?