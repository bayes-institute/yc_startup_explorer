# Tiriel AI — Investment Memo

**Batch:** S21 (Summer 2021) | **Stage:** Growth | **Team:** 20 | **Location:** San Francisco, CA
**Founded:** 2021 (formerly TrackChain)
**Founders:** Eduardo Narvaez (CEO), Hugo Alvarez (CRO)
**YC Partner:** Harj Taggar
**Website:** https://tiriel.ai | **Starting price:** $99/month

---

## 1. Industry Reality and Underlying Pain

US trucking is a $900 billion industry that runs on phone calls, whiteboards, and load boards. The dispatcher is the connective tissue of the freight market — a single person who must simultaneously monitor 14+ load boards for available freight, negotiate rates with dozens of brokers by phone, coordinate drivers across routes and time zones, manage paperwork and claims, and make rapid decisions that directly determine a trucking company's profitability. A skilled dispatcher can manage 10 to 15 trucks; a great one can manage 20. But there is a hard ceiling: every task requires a human on the phone, and there is exactly one dispatcher.

This ceiling creates a structural constraint for small and mid-sized trucking operators. They cannot profitably expand their fleet beyond what one or two dispatchers can handle without hiring additional dispatchers — an expensive, slow process that requires finding skilled people in a tight labor market, training them on company-specific standards, and managing a team. Many owner-operators with 5 to 20 trucks are chronically constrained not by capital or equipment but by dispatch capacity. The dispatcher bottleneck limits revenue, creates burnout, and ultimately caps fleet growth.

Beyond capacity, dispatch work is characterized by brutal time pressure. A good load on DAT disappears in minutes. A broker will negotiate with three carriers simultaneously and book the first to accept. A dispatcher who is on hold with one broker while missing calls from two others is leaving money on the table — not because of skill deficiency, but because one human cannot hold 10 conversations at once.

---

## 2. Why This Problem Deserves a Company Now

The intersection of voice AI, real-time data integration, and natural language negotiation capability has crossed a threshold in 2024 to 2025 that makes this problem tractable for the first time.

Previously, automating freight dispatch required either rigid rule-based systems that could not handle the conversational nuance of broker negotiation, or robotic process automation bots that scraped load boards but could not negotiate. Neither approach could handle the end-to-end dispatch workflow.

The availability of capable voice AI models combined with LLM-based reasoning for negotiation strategy and natural language driver communication creates a credible path to automating the full dispatch loop — not just the data gathering, but the actual phone-based negotiation and driver coordination that constitutes the majority of dispatch labor.

Tiriel's five-agent architecture (Scout, Closer, Coordinator, Auditor, Analyst) maps precisely to the natural decomposition of dispatch work. This decomposition is not academic — it reflects how real dispatch teams organize themselves at scale.

The founding team's 20-year family trucking background is essential context: this is an insider-built solution for a problem they have lived personally, not a generic AI agent framework pointed at trucking.

---

## 3. What Customers Did Before

Small and mid-sized trucking operators had three options before Tiriel.

**Hire more dispatchers:** Expensive ($40 to 70K per dispatcher annually), slow to ramp (2 to 4 months to full productivity), and constrained by labor market availability. Dispatcher turnover is high because the job is stressful, repetitive, and often thankless.

**Use traditional dispatch software (TruckLogics, Axele, Tailwind TMS):** These tools help dispatchers organize their work but do not automate it. They still require the dispatcher to make calls, negotiate rates, and manage communication. They reduce friction but do not remove the human bottleneck.

**Work with third-party dispatch services:** Outsourced dispatch services (often run from Eastern Europe, India, or Latin America) are a common solution for owner-operators. These services are cheaper than in-house dispatchers but introduce quality control challenges, language barriers with US brokers, and knowledge gaps about specific operators' rate floors and driver preferences.

Tiriel replaces all three with a workforce of AI agents that is available 24/7, scales with fleet size, never burns out, operates within the rate floors the operator sets, and records every call for audit and improvement.

---

## 4. Product Mechanics

Tiriel deploys five specialized AI agents, each with a defined role and single responsibility.

**Scout:** Monitors 14+ load boards (DAT, Truckstop.com, and 12 others) continuously and identifies loads matching the operator's equipment type, preferred lanes, and rate floors. Scout works 24/7 without fatigue, catching loads that disappear within minutes of posting.

**Closer:** The negotiation agent. Closer calls brokers by phone — not via messaging or email — and negotiates rates in parallel with multiple brokers simultaneously. The operator sets rate floors; Closer works within those constraints, attempting to maximize rate while maintaining carrier relationships. Every call is recorded and transcribed.

**Coordinator:** Manages driver communication in any language — English, Spanish, or the fleet's native language. Handles check calls, delivery confirmation, ETA updates, and operational instructions.

**Auditor:** Handles administrative closure — paperwork, detention claims, TONU (Truck/Driver Not Used) claims, and Proof of Delivery (POD) processing. Missed detention claims and improperly filed PODs directly reduce carrier revenue.

**Analyst:** A continuous improvement agent that learns from the operation week over week — identifying patterns in successful loads, brokers who consistently hit rate floors, lanes that produce better margins — and uses that learning to improve the other agents' performance.

The architecture is deliberately hierarchical: the operator (or dispatcher, if there is one) directs, and the agents execute. Tiriel is not autonomous AI replacing human judgment — it is a force-multiplier that lets one dispatcher do the work of five, or lets an owner-operator dispatch without a dedicated hire.

The $99/month entry price is a deliberate land-and-expand strategy — low enough that any owner-operator can justify trying it, with natural expansion as fleet size grows and more agent capacity is needed.

---

## 5. Key Wedge and Differentiation

**Domain-insider founding team:** Eduardo Narvaez and Hugo Alvarez come from a family with 20+ years of trucking operations. They have lived the problem, which means their product specification is grounded in operational reality. Their credibility with the customer base is also a meaningful sales advantage — owner-operators trust people who speak the language.

**Voice-first negotiation:** The fact that Closer negotiates by phone — not via email or DAT messaging — is critical. Freight brokerage runs on phone relationships. A carrier agent that sends digital messages will be ignored by brokers who prefer to talk; an agent that calls behaves like the human dispatchers brokers are already dealing with.

**Parallel negotiation at scale:** One of the irreducible bottlenecks of human dispatch is serial negotiation — you can only be on one call at a time. Closer operates in parallel across multiple brokers simultaneously, compressing the time to book a load and increasing the probability of hitting a better rate.

**End-to-end coverage:** The five-agent architecture covers the full dispatch loop, not just load finding. Competitors in the space tend to focus on specific sub-problems (load board automation, TMS integration) without addressing the negotiation and driver coordination workflows. The ambition to be a complete dispatch workforce creates higher switching costs and larger ACV.

**Call recording and auditability:** Every Closer call is recorded and transcribed. This creates an audit trail valuable for dispute resolution, compliance, and ongoing training — and provides Tiriel with proprietary data on broker negotiation patterns that improves the Analyst and Closer agents over time.

---

## 6. Customer Profile

Tiriel's core customer is the small-to-mid-sized trucking operator: owner-operators with 1 to 20 trucks who cannot afford to hire and retain dedicated dispatch staff. At $99/month, even a single-truck owner-operator can afford the entry-level product, making the addressable market extremely broad.

The economic buyer and the daily user are typically the same person — the owner-operator themselves, or their single in-house dispatcher. The buying decision is short (no complex enterprise procurement), and the ROI is immediate and tangible: a load Scout finds at 2 AM that a sleeping dispatcher would have missed, or a rate Closer negotiates higher across many loads per week.

Secondary customer profile: mid-sized carriers (20 to 100 trucks) that have small dispatch teams and want to scale fleet capacity without proportionally scaling headcount.

The multilingual capability (English, Spanish, and others) reflects the demographic reality of US trucking — a significant portion of drivers and owner-operators are Spanish-speaking, and a product that works in their preferred language is meaningfully differentiated.

---

## 7. Business Model and Pricing

The $99/month entry price is a powerful acquisition strategy that removes price as a barrier for the target customer. The natural pricing expansion path includes tiered pricing by fleet size and agent capacity, per-agent pricing for premium features (more parallel Closer calls, enhanced Analyst reporting), and potentially success-based revenue sharing aligned with rate premiums negotiated above the floor.

At 20 team members with a $99 entry point, the company appears to be in an expansion phase — building product breadth and customer base rather than optimizing unit economics. Understanding the distribution of contract values across the customer base is important for assessing the revenue scale.

---

## 8. Competitive Landscape

**Traditional dispatch software (Axele, TruckLogics, Tailwind TMS):** Tools, not agents. They help dispatchers work but do not replace dispatch labor. They are potential integration partners rather than competitors.

**Outsourced dispatch services:** The most direct competition. Third-party dispatch companies typically charge $150 to 400/month per truck, making Tiriel price-competitive even at the outset. The quality comparison — consistent AI performance vs. variable human offshore service — is Tiriel's key differentiator.

**Emerging AI freight companies (Parade, Greenscreens, Transplace):** Address adjacent problems — load matching, rate benchmarking, carrier relationship management — but primarily serve brokers rather than carriers. Tiriel is on the carrier (supply) side, not the broker (demand) side.

**Convoy, Uber Freight (digital freight brokers):** Vertically integrated freight marketplaces that intermediate between shippers and carriers. They compete with traditional brokerage, which reduces the market for AI dispatch tools on open load boards — but the vast majority of freight still moves through traditional brokerage.

**Hyperscalers building voice agents (OpenAI, Google, Bland AI):** General-purpose voice AI platforms could theoretically be configured for freight dispatch by a sophisticated developer. Tiriel's moat against this is domain depth (14+ board integrations, trucking-specific negotiation training data, regulatory knowledge about detention/TONU) and the operator-facing product.

---

## 9. Expansion Path

**Fleet size expansion:** Moving upmarket to 20 to 100 truck carriers, and eventually to 100+ truck fleets, dramatically increases ACV per customer.

**Geographic depth:** Deepening market penetration in the highest-density trucking corridors (Southeast, Midwest, Texas) is a near-term priority. Canadian expansion is a logical next step given proximity.

**Broker-side integration:** If Closer becomes so reliably professional that brokers prefer dealing with Tiriel agents over disorganized human dispatchers, Tiriel could develop a network effect — brokers that recognize and trust Tiriel-dispatched loads could give preferred treatment.

**Data network effects:** Every negotiation call becomes proprietary training data. As Tiriel processes more calls, negotiation outcomes improve. Competitors entering later face a data deficit that compounds over time.

**Adjacent freight modes:** Tiriel's current focus is presumably dry van trucking. Expansion to flatbed, refrigerated, oversized, and intermodal freight extends TAM and creates vertical depth.

---

## 10. What Is Missing from Public Data

- **Customer count and ARR:** At $99/month entry, volume of customers matters enormously. Without knowing total fleet miles managed or total customers, revenue scale is opaque.
- **Negotiation success rate:** Does Closer actually negotiate rates meaningfully better than what a human dispatcher achieves? And at what volume and close rate?
- **Call quality and broker acceptance:** How often do brokers recognize they are talking to an AI, and does that affect negotiation outcomes?
- **Churn and retention:** The $99/month model is easy to cancel. Understanding whether customers stay, expand, and refer is essential.
- **Formerly TrackChain:** The company rebranded from TrackChain (S21) to Tiriel AI — this pivot suggests meaningful product evolution. Understanding why the original product pivoted is important context.
- **Regulatory exposure:** Dispatcher licensing requirements vary by state. Understanding whether Tiriel's agents operate within or outside regulatory definitions of "dispatch services" is a compliance question worth diligencing.

---

## 11. Founder Interview Questions

1. You rebranded from TrackChain to Tiriel AI — what did TrackChain build, why did you pivot, and how much of the original codebase or customer learning carried forward into Tiriel's current product?

2. Walk me through a specific week in which Closer negotiated a load by phone — what did the call sound like, what was the rate outcome relative to the floor you set, and have any brokers refused to do business with you once they realized they were negotiating with an AI?

3. What is your current customer count, average fleet size per customer, and what does your monthly recurring revenue look like — and has the $99 entry price driven the volume of customers you expected?

4. The family trucking business is a credibility differentiator — can you describe a specific operational insight from your family's 20-year trucking history that shaped a product decision no outsider would have made?

5. Scout monitors 14+ load boards — does Tiriel have API agreements with these boards, are you scraping, and what is the legal and contractual status of that data access?

6. How do brokers respond to Closer's calls in practice — do they know they are talking to an AI, does it matter, and have you experienced any backfire from brokers who objected to automated negotiation?

7. What is the average rate improvement (per mile or per load) that Closer achieves above the rate floor, and how does that compare to what a skilled human dispatcher would have negotiated in the same scenario?

8. Your five-agent architecture maps the full dispatch workflow — which agent is the most technically difficult to operate reliably, and where does the system most often fail or require human override?

9. At what fleet size does a customer's economics meaningfully shift — where does Tiriel become a no-brainer versus a nice-to-have — and what does churn look like among customers below versus above that threshold?

10. What is the competitive moat if Bland AI, Vapi, or another general-purpose voice agent platform decides to build a trucking-specific dispatch agent using Tiriel's publicly described architecture — what would take them longer to replicate than the product mechanics?
