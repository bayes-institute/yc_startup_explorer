# AveryIQ — VC Analyst Investment Memo

**YC Batch:** W24 (Winter 2024) | **Location:** Austin, TX | **Category:** Proptech / AI Property Management
**Team:** 3 | **Founded:** 2025 | **Website:** averyiq.com
**Data Confidence:** High — website fully crawled with detailed pricing, feature descriptions, FAQ, and about page

---

## Industry Reality and Underlying Pain

Property management is one of the most operationally intensive small business categories in the United States, and one of the least well-served by technology. There are approximately 300,000 third-party property management companies in the US, the vast majority of which manage between 50 and 500 units. These companies operate like small call centers crossed with accounting departments: they receive dozens of inbound communications daily from tenants (maintenance requests, payment questions, lease queries), prospective tenants (tour scheduling, application status), and vendors (work order updates, invoice questions). Most of these communications arrive through a chaotic mix of phone calls, text messages, emails, and property management software portals — none of which are unified, and all of which require human triage to process.

The leasing workflow is the sharpest pain point. When a unit goes vacant, the property manager receives inquiries from dozens of prospective tenants across multiple listing platforms — Zillow, Apartments.com, Facebook Marketplace, direct website leads — each of which requires a timely response, qualification conversation, tour scheduling, application collection, and follow-up. The window between inquiry and signed lease is a conversion funnel that leaks badly at every stage. A prospective tenant who does not receive a response within hours of their initial inquiry typically moves on to the next listing. A tour that is not scheduled and confirmed promptly results in a no-show. A follow-up call that does not happen after the tour results in an application that never gets submitted. For a property manager handling 30 vacancies simultaneously across a portfolio, doing all of this manually with high quality is nearly impossible.

The maintenance workflow is a parallel problem. A property manager receives a maintenance request, must triage whether it is an emergency or routine, must identify an approved vendor, must communicate the work order to the vendor, must track completion, and must communicate resolution back to the tenant — all while managing dozens of other active requests at various stages. The failure modes are slow response times that create tenant dissatisfaction, lost work orders that result in the same problem being reported repeatedly, and vendor coordination chaos that delays resolution and drives up repair costs.

## Why This Problem Deserves a Company Now

The enabling condition for AveryIQ's timing is the maturation of AI voice and text agents to the point where they can handle multi-turn conversations about property-specific topics without constant human supervision. The critical requirement is not generic conversational ability but property-specific knowledge — the ability to answer questions about a specific unit's features, the building's pet policy, the lease terms, the move-in costs, the maintenance request status — and to take action based on that knowledge (schedule a tour at a specific time, open a work order in the property management system, send an application link).

The founder's background is directly informative here. Andrew Kouri managed properties for over 15 years before founding AveryIQ and experienced the leasing conversion problem firsthand. His prior engineering background at Tesla Autopilot — specifically working on autonomous systems with a focus on the final percentage of reliability — is an unusual credential for a proptech founder that maps directly to the challenge of building AI that handles edge cases reliably in property management conversations.

The secondary enabling condition is that the legacy property management software market is overripe for disruption. AppFolio, Buildium, Yardi, and similar systems were designed in an era when the central interface was a desktop computer and the dominant communication channel was phone or email. They have not kept pace with the shift toward text communication, the rise of multi-channel lead sources, or the expectation of 24/7 responsiveness.

## What Customers Did Before

Before AveryIQ, property managers used one of several coping strategies for the volume of repetitive tenant communications. The most common was sheer manual effort — the property manager or a dedicated leasing agent handles every inquiry, every tour scheduling call, every maintenance question, every after-hours call. This caps the portfolio size that a single manager can handle and creates burnout.

Virtual assistants — either US-based or offshore — represent the intermediate solution. A property management VA might handle email and text follow-up during business hours at a cost of $15 to $25 per hour. AveryIQ's website explicitly claims Avery is "up to 5x faster and more consistent than a Virtual Assistant" for relevant tasks. After-hours answering services (live telephone answering services) were the previous standard for after-hours coverage, typically charging $1 to $2 per minute of call handling plus a monthly base fee. These services are expensive at scale and produce inconsistent quality.

Legacy property management software like AppFolio or Buildium provided some automation (automated rent payment reminders, online lease signing) but no intelligent communication automation. The gap between "automated reminder email" and "AI that can answer any question a prospective tenant asks and schedule a tour" is the value Avery occupies.

## Product Mechanics

AveryIQ is positioned as a complete property management system — not just an AI communication layer bolted on to an existing PMS, but a full replacement for the software stack. The platform includes rent payment processing (ACH and card payments, rent ledgers), maintenance work order management (tenant-facing triage, vendor coordination), a leasing CRM (lead tracking, tour scheduling, application management), accounting and reporting (180+ report types including Schedule E and rent rolls), and the Avery AI agent that operates across all of these functions.

Avery, the AI agent, is the differentiating layer. It operates across inbound calls, texts, and emails with property-specific knowledge of each property in the portfolio. When a prospective tenant calls after hours asking about unit availability, Avery can answer questions about the specific unit, schedule a tour at a mutually available time, and send the prospect a confirmation text — all without human involvement. When a tenant texts about a leaking faucet, Avery can walk them through basic troubleshooting steps (often resolving the issue without a work order), or open a work order with an approved vendor if necessary.

The AI tokens model is interesting: the platform's AI features are optionally powered by a token consumption system, allowing customers to use the platform without AI features (standard automation only) or to add AI for a flat rate of $1.50 per door per month for unlimited AI usage. This pricing structure allows AveryIQ to capture the non-AI proptech market while incrementally upgrading customers to AI features.

The Human-Assisted Operations (HAO) tier is strategically important. It provides a human backup layer for moments where AI hands off: 11pm escalations, vendor coordination failures, bookkeeping questions. Priced at $129 per month for 90 minutes of human-handled time, with additional time at $1.50 per minute. This hybrid model increases trust for new customers who are not yet comfortable with full AI automation and creates a premium revenue stream.

Pricing is the most complete confirmed data in the crawl: Starter at $99 per year (up to 10 units), Professional at $299 per year, Enterprise at custom pricing. The Professional plan includes 2,500 SMS messages and 1,200 call minutes with overage pricing. AI tokens are $1.50 per door per month on a flat-rate plan.

## Key Wedge and Differentiation

The key wedge is the integration of AI communication with a full PMS stack, as opposed to competing as an AI overlay on top of AppFolio or Buildium. By owning the full technology stack, AveryIQ gives Avery access to all the property-specific data needed to answer questions intelligently — unit details, lease terms, payment history, open work orders, tour availability — without needing API integrations with a legacy PMS that may be limited or slow.

The specific metrics claimed are credible and specific: 5,000 plus lead conversions automated, 88 percent handled without human intervention, 1.7x boost in on-time tours. If these metrics hold for new customers, they represent a clear business case for a property manager: more leads converted per vacancy means higher occupancy rates, which at typical market rents translates directly into thousands of dollars of incremental revenue per vacant unit.

The after-hours coverage capability is a genuine wedge that legacy software cannot match. Property managers universally describe after-hours calls as one of their biggest pain points, and existing solutions (answering services, on-call staff) are expensive and inconsistent.

## Customer Profile

The sweet spot customer, as described explicitly on the website, is a property manager managing a mid-sized portfolio (inference: 50 to 300 units based on the "Pro plan" positioning). This customer is a professional property manager (not a self-managing individual landlord) who has a team of two to five people and is looking to extend their team's capacity without adding headcount. They are price-sensitive but will pay for tools that demonstrably pay for themselves — the pricing at $299 per year for the Pro plan is almost comically low for the value described, suggesting AveryIQ is deliberately pricing to capture market share rather than maximizing initial ARPU.

The buyer is the owner or president of the property management company, who makes purchasing decisions based on ROI to their business. The user is the leasing coordinator or property manager who interacts daily with the platform.

## Business Model and Pricing

AveryIQ operates a multi-tier annual subscription model with optional add-ons. Starter at $99 per year for small portfolios, Professional at $299 per year, and Enterprise at custom pricing. AI features add $1.50 per door per month on the flat-rate plan. The Human-Assisted Operations tier adds $129 per month for 90 minutes of human-handled time. Setup fees apply for specific services (ACH processing: $79 KYC onboarding fee, phone number: $35 registration fee). The pricing structure is transparent and explicitly positions against legacy tools with a "save up to 90% switching from legacy tools" claim.

At $299 per year for the core platform plus $1.50 per door per month for AI (assuming a 100-unit portfolio, that is $150 per month / $1,800 per year), the total cost for a mid-sized portfolio is approximately $2,100 per year — a fraction of what a virtual assistant costs for the same function. This creates strong unit economics for the customer and suggests AveryIQ has significant pricing power headroom.

## Competitive Landscape

The property management software market is served by AppFolio ($28+ per month per unit at enterprise scale), Buildium, Propertyware, and Yardi Voyager. None of these platforms has an AI agent that handles live voice calls, texts, and emails with property-specific knowledge. They have automation (automated reminders, online payments) but not conversational AI.

The AI-native property management space has several emerging competitors: Knock CRM (leasing CRM with AI features), EliseAI (AI leasing assistant that has raised significant capital), and Funnel Leasing. EliseAI is the most direct competitor — it offers an AI that handles leasing conversations across text, email, and voice. EliseAI targets larger property management companies and enterprise-scale multifamily operators, while AveryIQ appears to target the mid-market. The competitive risk from EliseAI is real if that company decides to move down-market.

## Expansion Path

The most natural expansion is upmarket toward larger property management portfolios and institutional multifamily operators. The platform that can serve a 200-unit portfolio can serve a 2,000-unit portfolio with additional features (more complex reporting, more sophisticated maintenance management, more integrations with institutional accounting systems). Enterprise pricing would command significantly higher ACV.

A second expansion is into adjacent property types: commercial property management (retail, office, industrial) shares the maintenance and vendor coordination workflows, though the leasing process is meaningfully different. Short-term rental management (Airbnb-style) is another adjacency where the guest communication automation is a high-value problem.

## What Is Missing from Public Data

The customer count is not specified. The metrics cited (5,000 lead conversions, 88 percent without human intervention) appear on the website but are not attributed to specific customer case studies — they may be aggregate platform metrics or may be from a single large customer. The actual portfolio size distribution of current customers is unknown. The competitive response from EliseAI and AppFolio (which has an AI product roadmap) is not quantified.

## Founder Interview Questions

1. Your website claims 88 percent of communications handled without human intervention. What is the remaining 12 percent that requires escalation, and are there specific communication types where AI performance is materially lower?

2. You price the Professional plan at $299 per year, which is extremely low relative to the value described. Is this a deliberately aggressive land-and-expand strategy, and what does your ARPU look like when you include AI tokens, Human-Assisted Operations, and add-on fees?

3. EliseAI has raised significant venture capital and targets similar use cases. How do you differentiate from EliseAI in your customer conversations, and have you encountered them in competitive situations?

4. The platform includes full accounting and reporting. How do you handle the trust and accuracy requirements for financial reporting — property managers face liability if their accounting is wrong — and how do you position Avery's accounting features against specialized tools like QuickBooks or AppFolio's accounting module?

5. You have three people on the team. How is headcount allocated between engineering, sales, and customer success, and what are the biggest bottlenecks to growth right now?

6. Your after-hours answering and 24/7 coverage is a core value proposition. What happens when Avery mishandles a genuinely urgent after-hours call — a fire, a flood, a domestic disturbance — and how do you manage liability for emergency situations?

7. What is your current customer count, portfolio size distribution, and monthly churn rate?

8. AppFolio and Buildium both have announced AI feature roadmaps. How quickly do you expect these incumbents to add AI communication features, and what is your response strategy?

9. The Human-Assisted Operations tier is intriguing as a product design choice. What percentage of customers use HAO, and does it improve retention relative to software-only customers?

10. Andrew's background includes leading Tesla Autopilot engineering. How does that experience specifically shape how you think about AI reliability thresholds in Avery — what is your equivalent of the "five nines" standard for property management AI?
