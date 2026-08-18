# Investment Memo: Simple AI

**Batch:** S24 | **Stage:** Seed (raised $14M) | **Team:** 11 | **Location:** San Francisco, CA

---

## 1. Industry Reality and Underlying Pain

Outbound and inbound sales calls are the highest-leverage, most labor-intensive activity in B2C and direct-sales businesses. A typical sales rep handles 50 to 150 calls per day, with performance varying enormously across individuals. Top performers may outperform median reps by 50-200% on revenue generated. Attrition in call center roles runs 30-45% annually, meaning institutional knowledge constantly leaks out. Training new reps to top-performer quality takes months and rarely succeeds at scale. The industry has tried scripted IVR systems (which customers hate), call coaching tools (which help at the margin), and offshore labor arbitrage (which trades quality for cost). None of these address the fundamental constraint: the best humans are not infinitely replicable.

AI voice technology crossed a capability threshold in 2023-2024 where latency, naturalness, and contextual understanding became sufficient for complex product conversations. The gap between what AI could handle and what a real sales call required narrowed dramatically, creating a window for purpose-built voice AI companies to displace human labor on commercially significant workflows.

---

## 2. Why This Problem Deserves a Company Now

Three capability shifts converged in 2023-2024. First, real-time speech-to-text and text-to-speech latency dropped below 500ms, eliminating the awkward pauses that made early voice bots feel robotic. Second, LLM reasoning became capable enough to handle multi-turn product Q and A with deep catalog knowledge without a script. Third, voice AI infrastructure matured to the point where a well-resourced startup could deploy enterprise-grade calling infrastructure without building from scratch.

The regulatory environment also shifted: FCC rules governing robocalls exempted AI-assisted human agent calls in certain configurations, and enterprise buyers began accepting voice AI as a legitimate channel. The combination of technical readiness and buyer acceptance created a narrow window for a company to move fast, establish reference customers, and lock in proprietary training data from real call outcomes before the market crowded.

---

## 3. What Customers Did Before

Enterprises in high-volume sales contexts relied on one of three approaches. The first was large inbound/outbound call centers staffed by human reps, accepting high labor costs and variable quality. The second was IVR systems with scripted decision trees, which deflected calls but converted poorly because customers felt talked at rather than sold to. The third was click-to-call digital experiences and web chat, which worked for high-intent buyers but failed to reach customers at the moment of declining engagement. None of these options replicated the experience of speaking with a knowledgeable, patient rep who knew the full catalog and could improvise based on customer signals.

## 4. Product Mechanics

Simple AI deploys voice agents trained on two inputs: the company's full product catalog (every SKU, attribute, pricing rule, and upsell path) and recordings or transcripts of the company's best-performing human reps. The resulting agent handles inbound and outbound calls end to end -- greeting, qualification, product recommendation, objection handling, order-taking or appointment booking, and CRM update -- without human involvement. The system supports real-time handoff to a human rep for escalations. Key mechanical differentiators: (a) deep product knowledge injection so the agent answers specific SKU questions without hallucinating, (b) rep-modeling so the agent's conversational style mirrors top performers, and (c) continuous learning where each call's outcome updates future agent behavior. Use cases span outbound sales, inbound qualification, lead follow-up, debt collection, customer surveys, and structured data collection.

---

## 5. Key Wedge and Differentiation

Simple AI's primary wedge is the performance claim: their agents outperform trained live reps by 30% on conversion and upsell. If this holds across customer cohorts, it is a durable competitive advantage because adoption is not about cost reduction alone -- it is about revenue generation that human reps cannot match. A 30% conversion lift is compelling enough ROI that enterprise buyers will accept integration complexity and switch costs.

The secondary differentiator is the training methodology. Most voice AI competitors focus on building better speech infrastructure or more general conversation engines. Simple AI focuses on the narrow problem of making the AI sell the way the company's best rep sells -- which requires access to call recordings, rep performance data, and catalog structures specific to each customer. Once a customer has trained Simple AI on their reps and catalog, replacing it means losing that institutional knowledge.

The third differentiator is the YC network effect through the founders. Catheryn Li spent four years at YC running the software team, giving Simple AI warm distribution into YC portfolio companies seeking sales infrastructure.

---

## 6. Customer Profile

Primary customers are mid-to-large enterprises in high-volume phone sales contexts: direct-to-consumer retailers (Omaha Steaks is cited in press coverage), subscription businesses, insurance carriers, financial services firms running lead qualification, and debt collection agencies. The common thread is a business where (a) phone is a primary sales or collection channel, (b) call volume is high enough that per-call labor costs matter, and (c) conversion rate variance between reps is substantial enough that AI-driven standardization at top-performer level is worth paying for. Secondary customers are smaller businesses seeking to extend sales capacity after hours or during peak volume without proportional headcount growth.

## 7. Business Model and Pricing

Public pricing is not disclosed, but the enterprise deployment model suggests a SaaS or consumption-based structure. Given the call center context, pricing is likely per call handled or per minute of agent time, potentially with a platform license for integration and training setup. The $14M raise in February 2026 suggests the company has achieved sufficient early revenue traction to attract institutional funding at scale. The 11-person team size indicates they are past proof-of-concept and building toward enterprise sales and engineering depth.

---

## 8. Competitive Landscape

The voice AI for sales market is crowded with well-funded competitors. Directly comparable companies include Bland AI, Retell AI, Vapi, and Air AI on the infrastructure/platform side, and Cogito, Cresta, and Dialpad AI on the sales enablement side. Larger incumbents (Salesforce, HubSpot, Five9, NICE) are building voice AI features into their platforms. Simple AI's competitive thesis is that vertical depth -- genuine specialization in the sales conversation, not generic voice API -- creates a moat that horizontal platforms cannot easily replicate. The 30% conversion lift claim, if verifiable, is the clearest separation point. The risk is that general-purpose LLM voice platforms close the capability gap faster than Simple AI can lock in customer relationships and training data.

---

## 9. Expansion Path

The natural expansion from outbound sales calls is inbound sales (handling inbound volume without staffing for peak demand), then adjacent phone workflows: customer success calls, renewal conversations, churn prevention outreach, and customer satisfaction surveys. All of these use cases are already listed on Simple AI's website, suggesting they are already being pursued. The longer-term expansion is into languages and geographies (non-English markets where the same structural need for scalable sales capacity exists), and potentially into non-voice channels (SMS, chat) using the same product knowledge and rep-modeling infrastructure. Enterprise accounts that expand into five or six workflow automations are the path to high NRR and defensibility.

---

## 10. What Is Missing from Public Data

No public information is available on the actual customer list beyond the Omaha Steaks reference. The 30% conversion and upsell claim is the most important number in this business and there is no independent verification of the methodology or customer cohort. It is unclear how the rep-modeling training process works at new customer onboarding -- specifically whether it requires weeks of recording access or can work from limited data. The competitive win rate against rival voice AI platforms is unknown. There is no public disclosure of churn, NRR, or contract sizes. It is also unclear whether the $14M raise is a seed or Series A and what the post-money valuation implies about investor expectations for near-term revenue milestones.

---

## 11. Founder Interview Questions

1. The 30% conversion and upsell improvement claim is your central value proposition -- what is the exact methodology behind that figure, how many customers contributed to it, and has it been consistent across industries and catalog types?

2. How does the rep-modeling training process work when a new enterprise customer onboards -- what data do you require, how long does it take before the agent reaches top-performer quality, and what happens with a customer whose best reps have no recorded call history?

3. Omaha Steaks is referenced in press coverage as an early customer -- what does the Omaha Steaks deployment look like in terms of call volume handled, revenue attributed, and whether they have renewed or expanded?

4. The voice AI platform market is moving fast, with well-funded general-purpose competitors like Vapi and Retell offering low-cost APIs -- what is your thesis for why a purpose-built sales-focused agent holds a durable advantage as the underlying models commoditize?

5. Your use case page covers sales, lead qualification, debt collection, surveys, and data collection -- which of these is driving the majority of revenue today, and which vertical are you most intentionally prioritizing for enterprise land-and-expand?

6. How do you handle compliance requirements in debt collection (FDCPA, TCPA, state-specific regulations) and financial services -- specifically, what happens when an agent call is challenged in a legal dispute?

7. What does your enterprise sales cycle look like -- who is the typical economic buyer, what is the average deal size, how long from first contact to live deployment, and what integration work is required?

8. The founding team came primarily from YC's internal software team -- what is your direct experience with the sales and call center industry, and who on the team has deep domain expertise in call center operations, compliance, and enterprise procurement?

9. As models improve, how do you think about the risk that a customer decides to build their own voice AI using commodity APIs and their own rep recordings, bypassing your platform entirely?

10. What does your ideal customer look like in terms of industry, call volume, existing tech stack, and current rep headcount -- and where have you found the best product-market fit so far?
