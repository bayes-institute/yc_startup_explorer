# Avoca Systems — VC Analyst Investment Memo

**YC Batch:** S26 | **Location:** San Francisco, CA | **Category:** Healthcare IT / Radiology
**Team:** 8 | **Founded:** 2026 | **Website:** avocasystems.com
**Data Confidence:** Medium — Website crawled with product narrative, one named customer, no pricing

---

## Industry Reality and Underlying Pain

Radiology sits at a structural bottleneck in modern healthcare. Demand for imaging has grown relentlessly driven by aging populations, expansion of chronic disease monitoring, and clinical protocols that mandate imaging at multiple care touchpoints, but the operational infrastructure at most radiology networks has not kept pace. The average radiology network juggles inbound calls from referring physicians, direct patient inquiries, insurance verification, fax-based referrals, electronic referral portals, online scheduling requests, and result delivery, all flowing through fragmented systems staffed by human agents who are simultaneously fielding questions about scan preparation, contraindications, and appointment availability.

The pain is compounded by the clinical specificity of radiology bookings. Unlike scheduling a general practitioner appointment, booking an MRI or CT scan requires the scheduler to understand which modality is appropriate for the referral indication, whether the patient needs contrast and has appropriate renal function, which machine at which site has the right specifications, and whether the clinical urgency warrants bumping existing appointments. Generic scheduling software routinely fails at this level of specificity, pushing complex bookings back to human agents. The result is a workforce that is simultaneously overstretched and underutilized on the tasks that actually require clinical intelligence.

The commercial consequence is substantial. Every unanswered call is a booking that potentially converts to a competitor. Radiology networks in competitive markets report significant call abandonment rates during peak periods. A network with five to ten sites fielding hundreds of calls per day cannot staff to peak demand without carrying excess labor during off-peak hours, and after-hours demand is essentially unserved. The Avoca website quotes a customer testimonial in which the AI converted thirty bookings within half a day, described as equivalent to roughly two full-time employees at peak performance. The framing is precise: not automation for its own sake, but captured demand that would otherwise have leaked.

## Why This Problem Deserves a Company Now

The timing argument for Avoca rests on three converging conditions. Large language models have matured to the point where they can hold coherent, multi-turn conversations about complex clinical scheduling scenarios without requiring hand-coded rule trees. Prior to 2023, building a system that could correctly navigate a call about a diabetic patient needing contrast-enhanced MRI would have required expensive, brittle rule-based automation with heavy human fallback. That constraint has relaxed dramatically.

Radiology networks have been investing in Radiology Information Systems and digital infrastructure for a decade, creating integration surfaces that did not exist before. Avoca explicitly markets its ability to connect directly to existing RIS infrastructure, which is a prerequisite for genuine operational intelligence rather than a parallel scheduling layer that creates reconciliation overhead.

The labor market for healthcare administration in radiology has also tightened in most English-speaking markets. Experienced booking agents who understand clinical constraints are hard to hire and retain, and wage pressure has been significant since 2020. Networks that previously absorbed operational friction through headcount are now actively motivated to find alternatives. The S26 batch designation means this company was formed and funded in 2026, suggesting the founders moved quickly from insight to product with the benefit of the current AI infrastructure wave.

## What Customers Did Before

Before a product like Avoca, radiology networks relied on human call center staff, basic IVR trees, generic online booking widgets, and fax management workflows. The human call center model is expensive, capacity-constrained, and time-bound. Generic booking widgets fail on complex bookings because they lack clinical decision logic. Faxes remain astonishingly prevalent in radiology because many referring physicians still use paper-based referral workflows, requiring manual transcription into the RIS and introducing errors at each step. E-referral portals exist but require referring physicians to learn new systems, creating adoption friction.

Some larger radiology groups have attempted to purchase enterprise healthcare AI scheduling tools from vendors like Nuance, now part of Microsoft. These solutions are generally built for hospital systems rather than outpatient radiology networks, which have different workflow patterns, referral dynamics, and scan-type complexity. They are also expensive to implement and require significant customization. The net result is that most radiology networks operate with a hybrid of inadequate technology and high-cost human agents.

## Product Mechanics

Avoca integrates with a radiology network existing RIS and operational knowledge base, then deploys AI agents to handle incoming patient access workflows across multiple channels simultaneously. On the inbound call side, the AI handles the full conversation: verifying the referral, asking about contraindications, checking availability across the network sites, and completing the booking, rather than routing to a human unless the case genuinely requires escalation. The system supports voice calls, online booking, fax ingestion, and e-referral processing in a single multi-channel patient access layer.

The intelligence layer encodes clinical, operational, and resource constraints behind every booking, meaning the system learns which scan types can be performed at which sites, what prep requirements apply, what clinical urgency signals mean for prioritization, and how to optimize fill rates across machine capacity. A radiology network running multiple sites with multiple modalities has a complex resource allocation problem that generic scheduling systems cannot address. The patient relationship layer extends through the full journey from referral acknowledgment through appointment confirmation, preparation instructions, results communication, and follow-up scheduling, supporting patient retention and referring physician loyalty.

## Key Wedge and Differentiation

The core differentiation claim is domain specificity in radiology. The website states explicitly that unlike generic scheduling tools, Avoca understands the clinical, operational, and resource constraints behind every radiology booking. This is the correct framing because the competitive risk in healthcare AI scheduling is commoditization. If a general-purpose product can handle radiology adequately, domain-specific products lose their moat.

The defensible position, if Avoca executes well, is that accumulated clinical and operational knowledge from every integrated network becomes proprietary signal that a generic AI cannot replicate without equivalent data and domain-specific training. Every customer provides additional data about referral patterns, booking complexity distributions, and machine utilization optimization patterns.

Founder backgrounds are relevant. Max Shand was the first employee at Afterpay and helped scale from concept to a twenty-billion-dollar exit to Block, providing operational scaling credibility. Campbell Mercer-Butcher has principal engineering experience at Honey Insurance and led engineering at Ailo, an Australian property management platform, providing experience with complex B2B workflow software. Neither founder appears to have clinical radiology background, which means the clinical intelligence layer depends on how effectively they encode domain knowledge from customers (inference).

## Customer Profile

The buyer is the CEO, COO, or General Manager of a multi-site radiology network, typically a Diagnostic Service Organization or regional independent radiology group. These are operationally sophisticated buyers who understand scheduling economics and can calculate the dollar value of captured bookings. Radiologists themselves are largely uninvolved in patient access workflow. The users are patient access managers, booking agents, and front-desk staff. The value proposition to these users is elimination of repetitive high-volume task work, freeing them for exception handling and relationship-intensive interactions, though there is a change management risk if staff perceive the AI as threatening their roles. The use case concentrates on networks with five or more sites where booking agent headcount is meaningful and machine utilization optimization has real financial leverage.

## Business Model and Pricing

No pricing information is publicly available. The likely model is a SaaS subscription with per-site or per-network pricing, potentially with a usage component tied to call volume or bookings handled (inference). Healthcare AI scheduling products in adjacent markets price between five hundred and three thousand dollars per site per month. Given higher revenue per radiology booking versus primary care, willingness to pay should be higher. A per-booking or revenue-share model is also plausible given the clear ROI framing in the Jobfit testimonial, where the AI converting thirty bookings in half a day provides a precise economic anchor.

## Competitive Landscape

Nuance, now Microsoft, offers healthcare AI scheduling products targeted at hospital systems, which are too enterprise-heavy and expensive for most radiology groups. Klara, Luma Health, and Relatient offer patient communication and scheduling tools but are not radiology-specific and lack clinical constraint logic. RIS vendors including Intelerad, Merge Healthcare, and Karos Health provide workflow management tools but are not AI-native patient access layers and do not have conversational booking capability.

The most direct competitive risk is horizontal AI scheduling companies adding radiology-specific logic. If a company like Suki, Nabla, or a general healthcare AI player decided to build a radiology scheduling module, the moat depends on Avoca having accumulated meaningful proprietary data and customer relationships first. RIS vendors building AI scheduling layers on top of existing customer relationships and system integrations represent a second-order competitive threat.

## Expansion Path

The vertical expansion deepens from scheduling into network operational intelligence: capacity planning, machine utilization optimization, and staffing recommendations based on predicted demand. This is the operating system vision articulated in the company tagline. Horizontal expansion can address adjacent imaging-heavy specialties including cardiology, oncology imaging, and nuclear medicine where complex scheduling constraints and high-value bookings create similar economics. Geographic expansion from Australia to the US and UK is a natural path, though the US market introduces insurance verification complexity that would require meaningful product investment.

## What Is Missing from Public Data

There is no publicly available information about current revenue, number of customer networks, or ARR. The S26 batch designation suggests this company is extremely early. Only one named customer is referenced publicly, making it impossible to assess whether there is a genuine pattern of adoption. Specific RIS integrations supported are not disclosed. The clinical accuracy of the booking logic, including error rates and escalation rates, is not described. There is no information about regulatory compliance approach in Australia or the US for AI in clinical workflows. The go-to-market motion, whether direct sales or partnerships with RIS vendors, is not described.

## Founder Interview Questions

1. Walk me through exactly how the system handles a complex edge case such as a patient with unknown pacemaker compatibility calling to book an MRI, and what happens when the system cannot resolve the contraindication from the call alone.

2. The Jobfit testimonial is your primary public proof point. What is the size of their network, what is the ARR from this customer, and can we speak directly with their operations lead?

3. Neither founder has a clinical radiology background. Who on your team or advisory network has deep radiology workflow knowledge, and how do you validate that your clinical constraint logic is safe and accurate?

4. Which RIS systems are you currently integrated with, and what is the technical and contractual process for adding a new RIS integration at a prospective customer?

5. Your case study appears to be Australian. What is your strategy and timeline for entering the US market, and how does insurance verification complexity change your product requirements?

6. What does the sales motion look like in terms of champion identity, sales cycle length, implementation timeline from contract to go-live, and main reasons deals have stalled or been lost?

7. Can you describe a specific example of Avoca changing the booking mix at a multi-site network in a way that demonstrably improved scanner fill rate or revenue per machine hour, not just booking volume?

8. What percentage of bookings handled occur outside business hours, and how does the system handle clinical escalations that occur overnight when no staff is available?

9. What is your current MRR and monthly growth rate, and what does the unit economics look like on a per-site basis in terms of CAC versus LTV?

10. If Intelerad or another RIS vendor built an AI scheduling layer for their existing customers, what proprietary data advantage would Avoca have accumulated by then that would make the product defensible?
