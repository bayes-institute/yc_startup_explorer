# Boom AI — VC Analyst Investment Memo

**YC Batch:** F25 | **Location:** San Francisco, CA | **Category:** AI Agents / Revenue Recovery / E-commerce / B2B SaaS
**Team:** 3 | **Founded:** 2025 | **Website:** https://useboom.ai
**Data Confidence:** Medium — YC profile, website, full enterprise customer agreement (publicly posted), subprocessor list, and ElevenLabs grant documented; no ARR, customer count, or funding beyond YC batch disclosed. The sophistication of legal documentation for a 3-person team signals active enterprise customers.

---

## Industry Reality and Underlying Pain

Every subscription and e-commerce business loses a predictable percentage of its revenue every month to involuntary and voluntary churn, failed onboarding, and cart abandonment. Industry benchmarks are consistent and sobering: SaaS companies lose 5–7% of revenue monthly to churn; e-commerce platforms see 60–80% cart abandonment rates; failed onboarding (users who sign up and never activate) represents 20–40% of acquisition spend wasted. In aggregate, for a $10M ARR business, churn, abandonment, and failed onboarding can represent $1.5–3M in annual recoverable revenue — revenue that was nearly acquired but slipped away.

The tools built to address this — email win-back sequences, in-app cancel flows, retargeting ads, push notifications — share a common failure mode: they are one-directional. The business broadcasts a message; the customer ignores it. The average marketing email in a win-back sequence generates 2–5% open rates. The customer has moved on, and a static message cannot re-engage them. The one intervention with documented effectiveness — a human phone call — does not scale. You cannot call every churned customer; the economics collapse at anything above a trivially small customer base.

## Why This Problem Deserves a Company Now

The technology to run scalable, genuinely conversational outbound contact — not robocalls, not static SMS, but actual two-way dialogue — became viable at commercial quality in 2024–2025. Prior to this, AI-powered outbound messaging meant rule-based chatbots with keyword detection, not agents capable of handling objections, understanding context, and adapting a retention offer based on what a customer says. The LLM generation changes this: an AI agent can now hold a natural, responsive conversation over SMS, WhatsApp, email, or voice that a significant percentage of recipients will engage with as if it were a human.

The business model alignment is exceptional: Boom's revenue recovery is directly measurable (recovered subscription revenue, recovered order value), making ROI simple to calculate and easy to justify to a budget-holder. A software company that recovers $50,000/month in churned revenue with Boom at $5,000/month cost has a 10x ROI on a quantifiable metric — a much cleaner value proposition than marketing spend or brand awareness investment.

## What Customers Did Before

Companies managing churn and abandonment prior to Boom relied on:

1. **Email win-back sequences** — low open rates (2–5%), cannot handle replies, cannot adapt to customer-specific circumstances; good for low-cost blanket outreach, poor for actual re-engagement.
2. **Cancel flow interventions (pause offers, discount popups)** — catch a subset of voluntary churners at the moment of cancellation but miss the much larger population who churn passively (credit card declines, accounts that go inactive without formal cancellation).
3. **SMS or push campaigns** — slightly higher open rates than email but still one-directional; cannot handle a genuine reply conversation.
4. **Human retention teams** — effective but expensive and unscalable; typically reserved for high-ACV enterprise customers; the unit economics of a $30/month SaaS subscription do not support a human retention call.
5. **Retargeting ads** — reach some churned users, but the cost per recovered customer is high and attribution is murky.

The structural gap is that none of these tools can do what actually works — have a real conversation with the customer — at the volume and cost point that most businesses require.

## Product Mechanics

Boom deploys AI agents that initiate and manage multi-turn outbound conversations with customers across SMS, email, WhatsApp, and voice. The product has three core motion types:

**Churn Recovery:** Reach out to customers whose subscriptions have lapsed, payments have failed, or accounts have gone inactive. The agent holds a genuine conversation — asking why they left, understanding the objection, offering a resolution (a pause, a discount, a feature tutorial), and facilitating re-activation.

**Drop-off Re-engagement:** Contact users who started but did not complete sign-up, free trial activation, or onboarding flows. The agent can answer questions, walk users through steps, and reduce the friction that caused the drop-off.

**Cart Abandonment Recovery:** For e-commerce, the agent contacts customers who added items to cart but did not complete purchase — offering assistance, answering product questions, and potentially surfacing a time-sensitive incentive.

The underlying infrastructure (documented in the subprocessor list) reveals the full stack: OpenAI and Anthropic for LLM inference, ElevenLabs for voice synthesis, Twilio for SMS, Meta WhatsApp Business API for WhatsApp messaging, Resend for email, AWS and GCP for hosting, and Upstash for workflow orchestration. This is a sophisticated multi-channel, multi-model orchestration layer built on top of commodity AI APIs — the value is in the orchestration, the conversation design, and the integration with customer data (Shopify connections referenced in the customer agreement).

Pricing uses a Usage Credits model — prepaid or postpaid — where credits are consumed per conversation or message. This aligns Boom's revenue directly with customer activity.

## Key Wedge and Differentiation

The primary wedge is measurable revenue recovery tied to a conversation-first architecture. Boom is not selling engagement metrics or impression counts — it is selling dollars recovered, with an ROI that can be calculated from a customer's own data within weeks of deployment.

The second wedge is multi-channel reach in the customer's preferred channel. A European customer is more likely to respond on WhatsApp; a US customer may prefer SMS; a high-ACV B2B customer may engage best over email. Boom's multi-channel capability means the agent meets the customer where they are rather than sending every message through a single channel.

The founding team's prior company — Atrato (YC W21), a BNPL platform in Latin America — is deeply relevant. Juan Casian scaled Atrato from $0 to $20M ARR before acquisition, operating as CTO and then CEO. Sergio Garcia was Atrato's CTO. Jose Toscano was Atrato's first engineer. This team has operational experience running a payments business in LatAm — a high-volume, high-churn, high-collections environment where outbound customer communication is existential. They are not building a theoretical product; they have personally managed the problem Boom solves.

The ElevenLabs grant signals early recognition from the voice AI ecosystem, and the maturity of the publicly posted enterprise customer agreement (covering SOC 2 Type 1, GDPR/DPA compliance, TCPA compliance language, and detailed sub-processor disclosures) indicates active enterprise customers with legal and compliance requirements.

## Customer Profile

**Primary:** E-commerce brands (Shopify-integrated, given the customer agreement reference to Shopify) that have measurable cart abandonment and order drop-off. The existing named customers visible in site assets — Wallbit and Mattilda — suggest the product already works across e-commerce and fintech subscription businesses.

**Secondary:** SaaS and subscription businesses (B2C and B2B) with measurable voluntary and involuntary churn, particularly companies in the $1M–$20M ARR range where a human retention team is not yet economically justified but churn is a meaningful drag on growth.

**Geographic:** Multi-language, multi-channel capability suggests strong initial fit with Latin American e-commerce and fintech companies (consistent with the founding team's Atrato background), with US and European expansion as the platform matures.

**ICP at the buyer level:** Growth, retention, or marketing leaders at e-commerce or SaaS companies who are measured on CAC:LTV ratios and who have clear revenue recovery metrics to defend a Boom contract.

## Business Model and Pricing

Usage Credits model documented in the customer agreement — prepaid blocks or postpaid billing in arrears based on conversation volume. This is highly favorable for Boom: it scales directly with customer success (more recovered revenue means more conversations means more credits consumed) and creates a natural upsell motion (successful customers expand usage).

The enterprise agreement structure (with legal indemnification, data processing addendums, SOC 2 references, and TCPA compliance language) indicates Boom is pursuing annual enterprise contracts, not month-to-month self-serve. Annual contracts with committed usage volumes improve revenue predictability and customer retention versus pure usage-based billing.

The pricing model mirrors successful AI infrastructure companies (Twilio, Segment, Braze) — a platform fee plus usage. If Boom can demonstrate 3–10x ROI on recovered revenue, the conversation is not about whether to pay for Boom but about how much usage volume to commit to.

## Competitive Landscape

- **Klaviyo / Braze** — dominant email and push notification platforms for e-commerce retention; excellent at broadcast but not conversational; Boom's positioning is explicitly that email gets ignored — a direct shot at these incumbents.
- **Attentive / Postscript** — SMS marketing platforms for e-commerce; high-volume outbound SMS but one-directional; no conversational AI layer.
- **Intercom / Drift** — conversational marketing platforms; focused on inbound and website chat more than proactive outbound recovery; not built for post-churn or cart-abandonment contexts.
- **Custom-built retention bots** — well-resourced companies build their own retention automation; for Boom, the question is whether the build vs. buy calculus favors Boom given the complexity of multi-channel orchestration plus conversation design expertise.
- **Human retention agencies / BPO** — for high-touch segments, outsourced retention teams are the incumbent; Boom competes on cost and scale, not quality of individual conversation.

The primary competitive risk is that Klaviyo, Braze, or Attentive adds a conversational AI layer. These companies have existing customer relationships, integration depth, and data on customer behavior that would make a conversation AI feature powerful immediately. Boom's head start in conversation design and multi-channel orchestration would need to translate into customer lock-in before the incumbents ship.

## Expansion Path

**Phase 1 (current):** E-commerce (Shopify) and fintech/subscription businesses; English-language and Spanish-language markets (LatAm, consistent with team background); churn recovery and cart abandonment as primary use cases.

**Phase 2:** Expand the conversation use case library — add post-purchase upsell, referral activation, loyalty re-engagement, and failed payment recovery (dunning) as new agent types. Each additional use case increases ACV per customer and reduces churn risk.

**Phase 3:** Enter BFSI and healthtech verticals — loan repayment conversations, appointment confirmation, medication adherence follow-up — where the conversation value is even higher and regulatory complexity (which Boom's compliance infrastructure already anticipates) creates a moat against lighter-weight competitors.

**Phase 4:** White-label or API product for agencies and platforms that want to embed Boom's conversational recovery capabilities into their own products — the Twilio model applied to conversation AI.

**Geographic:** The multi-language capability and LatAm founding team background suggest strong fit for Brazil, Mexico, and Argentina as growth markets. WhatsApp dominance in LatAm (over 90% messaging market share in many markets) makes Boom's WhatsApp channel immediately more relevant there than in the US.

## What Is Missing from Public Data

- ARR and customer count — no public disclosure; the enterprise agreement and compliance infrastructure suggest at least some paying enterprise customers, but scale is unknown.
- Conversation success rate benchmarks — what percentage of churned customers who receive a Boom outreach actually re-engage and pay? Without this, the ROI claim is asserted, not evidenced.
- Average deal size and sales cycle — the enterprise agreement suggests annual contracts, but no pricing tiers or minimum commitment values are disclosed.
- TCPA and messaging compliance in practice — outbound AI-powered messaging at scale sits in a legally complex space; the customer agreement places compliance responsibility on the customer, but has Boom had any customers receive regulatory complaints?
- Funding beyond YC — no seed announcement found; may be self-funded post-YC or in the process of raising.
- Shopify integration depth — referenced in the customer agreement as a specific integration; unclear whether it is a formal Shopify Partner listing or a custom API integration.

## Founder Interview Questions

1. What is your current ARR, and how many active paying enterprise customers do you have? The sophistication of your customer agreement and subprocessor list suggests you have real enterprise customers — who are they, and what are they paying?
2. What is your documented conversation recovery rate — for every 100 churned customers an AI agent contacts, how many re-activate, and how does that compare to the email win-back sequences your customers were running before?
3. Your customer agreement places full TCPA compliance responsibility on the customer. Have any of your customers received TCPA complaints or regulatory inquiries related to Boom-powered outreach, and how do you help customers structure their consent management to avoid liability?
4. The Atrato team scaled a BNPL business in LatAm — which itself had high-volume outbound collections and payment recovery. Are you using that network to close your first customers, and what percentage of your current pipeline is LatAm vs. US vs. Europe?
5. Klaviyo and Braze have enormous distribution into e-commerce and could add a conversational AI layer. Have any of your prospects told you they are waiting to see if Klaviyo ships this feature before committing to Boom?
6. You use OpenAI, Anthropic, and ElevenLabs — three AI providers — for inference. What is your blended AI cost as a percentage of revenue, and how does it change as conversation volume scales?
7. The Usage Credits model means your revenue is usage-linked. What does a typical month look like for a customer — how many conversations do they run, what does that translate to in credits consumed, and what is the average monthly spend?
8. Walk me through a specific customer win: who they were, what they were doing before Boom, how they implemented, and what the measured outcome was in dollars of recovered revenue.
9. You are three people. What is the division of responsibility — who handles enterprise sales, who manages customer success, and who is building the product? Is the SOC 2 Type 1 certification complete, or in process?
10. What is the one use case outside of churn recovery and cart abandonment that you think represents the biggest greenfield revenue opportunity for Boom, and when do you plan to build it?
