# Cenote - VC Analyst Investment Memo

**YC Batch:** W25 | **Location:** San Francisco, CA | **Category:** AI / E-commerce / Digital Health / Conversational Commerce
**Team:** 2 founders | **Founded:** 2024 | **Website:** https://www.joincenote.com
**Data Confidence:** High - Multiple detailed case studies with specific, attributable metrics (Rugiet: 42% more revenue per lead, 53% higher conversion; Brightmeds: ~$100K revenue impact in 2 months, 2x conversion rates). Named customers, integration details, compliance certifications (SOC2 Type 1 and 2, HIPAA). This is the most evidence-rich of the five companies reviewed.

---

## Industry Reality and Underlying Pain

E-commerce and direct-to-consumer (D2C) digital health brands have a fundamental unit economics problem: they pay substantial customer acquisition cost - typically $50-$300 per lead in competitive categories like men's health, weight loss, and wellness - only to convert a small fraction of those leads into paying customers. Industry average abandoned cart rates run 65-80%. For telehealth brands specifically, where the checkout process often involves medical form completion, prescription intake, and upfront product selection, the conversion funnel is even leakier.

The structural problem is a three-part mismatch: (1) **timing** - leads are engaged on the brand's site for a narrow window, and generic follow-up (drip emails, SMS blasts) arrives hours or days later when intent has cooled; (2) **personalization** - a shopper who abandoned checkout because they had specific medical questions about dosing or drug interactions cannot be converted by a generic "you left something in your cart" email; (3) **capacity** - inside sales teams can follow up with a fraction of the daily abandoned checkout volume, and they work fixed hours. High-volume D2C brands process thousands of abandonments per day; human reps realistically contact a few hundred.

For telehealth and prescription commerce specifically, there is an additional HIPAA compliance layer: any AI or automated system that handles patient health information must meet strict data handling requirements. This creates a moat for vendors who have invested in compliance infrastructure - it filters out generic chatbot tools and raises the bar for competitors.

Win-back campaigns (re-engaging churned subscribers) have a parallel structure: a growing subscriber base produces a growing backlog of churned customers, each representing sunk CAC and an addressable revenue recovery opportunity. Without automation, most churned customers are never contacted with personalized re-engagement.

## Why This Problem Deserves a Company Now

Voice AI quality and conversational AI quality crossed a threshold in 2023-2024 that enables genuinely helpful, two-way conversations at scale. The previous generation of chatbots and IVR systems produced interactions that customers recognized as automated and disengaged from. Current LLM-backed voice and SMS agents can hold contextual, multi-turn conversations that answer specific product questions, handle objections, and guide a prospect to purchase - capabilities that a human sales rep was previously required to deliver.

Simultaneously, A2P messaging compliance infrastructure (A2P 10DLC registration, STIR/SHAKEN for branded calls) matured enough to make compliant, high-deliverability AI outreach feasible at scale - a prerequisite for telehealth brands that must ensure their SMS and call campaigns are not flagged as spam.

The combination of good-enough AI conversation quality, mature SMS/call compliance infrastructure, and the HIPAA data handling requirements (which Cenote has evidently addressed with SOC2 Type 1 and 2 and HIPAA certification) creates a window where a well-executed vertical specialist can build a durable position before general-purpose AI outreach tools catch up on compliance.

## What Customers Did Before

Prior to Cenote, Rugiet and Brightmeds relied on: (1) **one-way SMS and email blasts** - generic, non-interactive, easy to ignore, no mechanism for the lead to ask questions; (2) **inside sales teams** - human reps who could have quality conversations but were overwhelmed by volume, worked fixed hours, and prioritized same-day leads, leaving older leads uncontacted; (3) **automated drip sequences** (Customer.io, Klaviyo) - slightly personalized but still one-directional and based on time triggers rather than real-time lead behavior. Rugiet specifically tried all three and found their abandonment conversion rates below 1% from traditional outreach.

## Product Mechanics

Cenote deploys AI agents that reach out to leads via SMS, voice calls, and WhatsApp (with email as an additional channel). The agent architecture is:

**Trigger and context ingestion:** Cenote listens for webhook events from the customer's existing stack (CRM, email platform, checkout system) - a cart abandonment, a churned subscription, a medical form left incomplete. Two to three webhooks is the total integration burden, taking zero engineering sprints.

**Immediate outreach:** Within minutes of a trigger event, the agent initiates contact via SMS or a call for higher-intent scenarios. Critically, this is interactive - the customer can reply and the agent responds in context.

**Contextual conversation:** The agent is trained on the customer's product catalog, pricing, medical/dosing information, and sales playbook ("clone your best reps' voices" suggests voice cloning and persona customization). It answers product-specific questions, handles objections, explains post-purchase processes, and guides the customer toward purchase or appointment completion.

**Escalation and handoff:** When a case requires human judgment - sensitive medical question, exception request, high-value negotiation - the agent escalates with full conversation context and a recommended next step, then resumes automated follow-up once the human has intervened.

**Compliance layer:** HIPAA-compliant data handling, A2P 10DLC registration, branded calls (STIR/SHAKEN), and SOC2 Type 1 and Type 2 certification. These are genuine compliance investments - Rugiet could not have deployed a non-HIPAA tool for men's health commerce.

**Integrations:** HubSpot, Customer.io, Calendly, Stripe, Salesforce, Slack - covering the core martech/CRM stack that telehealth D2C brands use.

Time to live: 1 week for Rugiet (two 30-minute calls, product notes exchange, brief QA). 2 weeks for Brightmeds.

## Key Wedge and Differentiation

**HIPAA + compliance-first positioning** is the primary moat. A generic AI outreach tool (Bland.ai, Retell AI, SMS chatbot platforms) cannot legally handle patient health information without HIPAA Business Associate Agreements, HITRUST controls, and data segregation architecture. Cenote has built this infrastructure, creating a compliance barrier to entry that filters out most competitors.

**The "two webhooks to revenue" integration model** is a GTM advantage. Zero engineering requirement from the customer's team means: no budget approval cycle for dev resources, no product roadmap dependency, no six-month implementation timeline. This compresses the sales cycle to weeks and eliminates the most common enterprise SaaS objection.

**Voice + SMS + WhatsApp omnichannel** coverage, with the agent maintaining conversation context across channels, is materially better than single-channel outreach tools.

## Customer Profile

Current customers are telehealth and D2C health brands - Rugiet (men's performance medicine), Brightmeds (telehealth wellness), BetterMerx and Eden (visible in site logos, likely telehealth/pharmacy adjacent). The ICP is D2C brands with: (1) significant monthly lead volume (thousands of abandoned checkouts or churned customers per month); (2) meaningful CAC (paid acquisition makes each recovered lead economically valuable); (3) HIPAA obligations (telehealth, prescription medicine, mental health); and (4) limited sales team capacity. The sweet spot appears to be $5M-$50M ARR telehealth brands that have achieved product-market fit and are scaling acquisition but cannot scale their sales team proportionally.

## Business Model and Pricing

Not publicly disclosed. The most natural models are: (1) **monthly SaaS with a performance tier** - flat platform fee ($2,000-$10,000/month) plus a revenue-share or per-conversion fee, directly aligned with the "revenue lift" value proposition; (2) **volume-based** - priced per conversation or per outreach initiated, with a minimum monthly commitment. Given that Rugiet's 53% conversion lift at their scale could represent hundreds of thousands of dollars in incremental monthly revenue, Cenote has significant pricing power. A 10-15% revenue share on incremental attributable revenue would produce a self-funding model.

## Competitive Landscape

**Direct AI outreach competitors:** Bland.ai, Retell AI, Twilio Flex + GPT (custom-built) - general purpose, no HIPAA, limited healthcare context. **Email/SMS platforms with AI features:** Klaviyo, Customer.io, Attentive - strong on drip sequences but not conversational; adding AI features but not optimized for two-way health commerce conversations. **Conversational AI platforms:** Ada, Drift, Intercom - web chat focused, not outbound voice/SMS, no HIPAA specialization. **Human BPO alternatives:** offshore inside sales teams and call center operators (Alert Communications, West Corporation) - high cost, not scalable, no AI.

The most dangerous competitor is a well-capitalized general-purpose AI outreach platform that acquires HIPAA compliance and targets the same buyers. For example: if Salesforce deeply integrates conversational AI into Einstein, or if HubSpot's AI Breeze adds voice outreach. The compliance infrastructure moat is real but surmountable by a large platform with engineering resources. Cenote's time advantage is roughly 12-24 months before that scenario materializes.

## Expansion Path

(1) **Horizontal within telehealth:** Mental health, women's health, weight management, dermatology - all high-CAC, subscription-model telehealth verticals with the same funnel leakage problem. (2) **D2C e-commerce beyond health:** Luxury goods, subscription boxes, high-consideration purchases - removing the HIPAA requirement opens a much larger addressable market, though at lower ACV and with more competition. (3) **Lifecycle management:** From abandoned cart and win-back into subscription renewal, upgrade/upsell, and referral activation - extending the agent relationship across the full customer lifecycle. (4) **Inbound handling:** Full inbound AI agent capability (replacing live chat and phone support for D2C health brands) is a natural adjacency. (5) **White-label to agencies:** D2C growth agencies managing multiple health brand clients could license Cenote as a white-label service.

## What Is Missing from Public Data

- ARR and revenue growth trajectory (the case studies demonstrate product-market fit but not business scale)
- Average contract value and sales cycle length
- Customer count (how many brands are live beyond Rugiet and Brightmeds)
- Churn rate and renewal metrics - conversion-oriented products face risk if brands cycle through vendors after initial lift is captured
- Whether the W25 description as "online D2C brands" reflects current GTM or a planned pivot away from healthcare focus
- Kofi's role at Promise (YC 2018) and what was learned from that experience that applies to conversational commerce
- Whether voice cloning ("clone your best reps' voices") is proprietary or built on ElevenLabs/Cartesia/Resemble
- Fundraising status and runway beyond YC standard terms

## Founder Interview Questions

1. Walk us through the metrics for Rugiet and Brightmeds in detail - specifically, how are you attributing the 53% conversion lift to Cenote versus other simultaneous changes the brands may have made, and what does the holdout group methodology look like?
2. How many brands are currently live on the platform, what is your approximate MRR, and what does the sales cycle look like from first outreach to signed contract?
3. The HIPAA compliance infrastructure is a stated moat. Walk us through what that actually means architecturally - are you a Business Associate under HIPAA, do you have executed BAAs with customers, and what is your data retention and PHI handling policy?
4. You are currently a team of 2. The AI conversation quality, the integrations, the compliance infrastructure, and the customer success for Rugiet and Brightmeds are all significant workloads - how are you managing capacity, and who are your first two hires?
5. The "clone your best reps' voices" feature implies voice cloning of specific individuals. How do you handle consent, legal risk, and the scenario where a cloned rep leaves the company - and are you using a third-party provider for voice synthesis or building proprietary models?
6. Cenote was initially positioned as a medical clinic back-office automation product (per your first YC launch) and has evolved toward D2C conversational commerce. What drove that shift, and is the telehealth focus a permanent strategic choice or a beachhead into broader e-commerce?
7. What is your escalation rate - what percentage of conversations are handed off to a human rep - and how does that rate vary between win-back campaigns (more complex, higher churn reason diversity) and abandoned cart (simpler intent)?
8. Your integration model (2-3 webhooks, zero engineering) is a major competitive advantage. What is the most technically complex integration you have completed, and what is the upper bound of what the no-code integration model can support before it breaks?
9. How do you price the product today - is it fixed monthly, per conversation, performance-based revenue share, or some combination? And have you found a model that aligns customer incentives with your growth?
10. Kofi, you were at Promise (YC 2018) which focused on government financial services - and Kristy, you were at Watershed (climate fintech) and PayPal. What is the common thread in your backgrounds that makes you the right team for AI-powered telehealth commerce, and what did those experiences teach you about selling a behavior-change product to conservative enterprise buyers?
