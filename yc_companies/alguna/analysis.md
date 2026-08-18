# Alguna — VC Analyst Investment Memo

**YC Batch:** S23 | **Location:** London, United Kingdom | **Category:** Fintech / SaaS / B2B
**Team:** 10 | **Founded:** 2023 | **Website:** https://alguna.com
**Data Confidence:** Medium — Website crawled with good product context; no pricing page captured; seed round news available.

---

## Industry Reality and Underlying Pain

The quote-to-cash workflow in B2B SaaS is a well-documented failure mode. A growth-stage company selling software closes a deal with a custom pricing structure — say, a combination of seat licenses, an API call volume tier, and a professional services retainer — and then has to translate that negotiated reality into actual invoices. In practice, what sales agreed to in a Notion doc or a bespoke Excel quote template rarely matches what finance eventually bills. The gap between CRM deal terms and billing system configuration is bridged by human interpretation, introducing errors at every handoff.

The pain compounds as pricing models grow more complex. The shift toward usage-based billing — common in AI products, data infrastructure, and developer tools — makes the old subscription billing approach structurally inadequate. Stripe Billing, Chargebee, and Recurly were designed for recurring flat-rate or per-seat subscriptions. When a customer's invoice depends on API call counts, token consumption, or storage gigabytes, possibly with committed minimums, true-ups, and tiered discount schedules negotiated by a sales team, the system strain becomes visible. Engineering teams get pulled into billing work to write custom metering and invoice calculation logic. Finance teams manually reconcile usage exports against contracted terms. RevOps spends weeks per quarter in spreadsheets generating the "real" numbers before closing the books.

The geographic dimension is notable: London and broader European markets, where Alguna is based, tend to have more complex enterprise contracting norms, and VAT compliance adds another layer of complexity that US-centric billing tools handle poorly. For companies selling into enterprise across multiple geographies, the patchwork becomes genuinely unmanageable.

The specific pathology Alguna targets is the CPQ (Configure, Price, Quote) gap that sits between CRM and billing. Most companies either buy separate CPQ software (Salesforce CPQ, DealHub) and separate billing software (Stripe, Chargebee) with no integration, or they try to make CRM serve as CPQ with billing patched together in Stripe. Neither approach handles usage-based pricing or custom enterprise deal structures well. The result is what Haven AI, a named customer, called "Dark Fridays" — billing operations crises at month end.

## Why This Problem Deserves a Company Now

The timing case for Alguna rests on two structural shifts that have collided: the explosion of usage-based pricing as the monetization model for AI-era products, and the growing complexity of multi-motion sales (PLG self-serve alongside enterprise deals) that forces companies to maintain billing logic for both simultaneously.

Three years ago, most SaaS companies could get by with Stripe subscriptions plus manual work. Today, an AI company selling to enterprises might have token-based consumption pricing, a committed annual spend with monthly overage billing, a volume discount negotiated at deal time, and a separate professional services line — all in one contract. No off-the-shelf tool handles this end to end, and building it internally requires engineering investment that most growth-stage companies cannot afford.

The named customers in Alguna's marketing materials — Evervault (cryptography-as-a-service), Glyphic (AI sales tools), Haven AI, and ComplyAdvantage (AML compliance) — are precisely these usage-heavy AI and fintech companies. This is not a random customer set; it reflects deliberate targeting of founders who have already felt the pain acutely and are willing to switch away from incumbent tools. The fact that Evervault "left Stripe behind" is meaningful: Stripe has enormous gravity in this segment, so displacement signals real pain.

## What Customers Did Before

Before Alguna, companies in the growth-stage B2B SaaS segment dealt with the quote-to-cash problem through a combination of tools none of which were designed for the job. The most common approach was Salesforce or HubSpot for CRM with quotes bolted on, Stripe or Chargebee for billing, and Excel or Google Sheets as the connective tissue. A RevOps person would receive a signed order form from sales, manually enter the pricing terms into the billing system, and hope the mapping was correct.

For usage-based billing specifically, companies often built internal metering infrastructure — either a custom database tracking API calls with a cron job that calculated invoices, or something pieced together using Stripe Billing's metered feature. This required engineering time to build and ongoing maintenance to keep current as pricing changed. When pricing changed (which at growth-stage companies it does frequently), the billing system had to be reconfigured by an engineer, creating a dependency that slowed commercial experimentation.

For CPQ specifically, Salesforce CPQ was the enterprise incumbent, but its implementation cost and complexity ($50K+ implementations, 6-month timelines) put it out of reach for most growth-stage companies. DealHub, Docusign CLM, and PandaDoc served parts of the workflow but did not connect to billing. The net effect was weeks of delay between closing a deal and generating the first correct invoice.

## Product Mechanics

Alguna positions itself as an "end-to-end monetization platform" covering the full arc from pricing configuration through quoting, invoicing, and payment collection. Based on website content, the product works as follows: a company first configures its pricing models in Alguna — including support for usage-based metrics, subscription tiers, and custom enterprise deal structures. The no-code approach (explicitly called out on the website) means RevOps or finance can configure billing logic without engineering involvement.

From there, sales generates quotes within Alguna that reflect the configured pricing, eliminating the gap between what sales promises and what billing knows. When a deal closes, billing terms flow automatically into invoice generation, with usage data ingested to calculate variable line items. The website states Alguna "allows you to turnaround pricing proposals in minutes instead of weeks" and provides "a real-time overview for your whole revenue lifecycle from the first quote to the most recent payment."

The AI-native positioning (reflected in the tagline "AI-Native CPQ and Billing") suggests AI is used to assist in deal configuration, pricing recommendations, or contract parsing — though specific AI features are not detailed in the crawled content. Given the S23 batch timing and subsequent positioning, it is likely that AI assistance in generating quotes from deal context or flagging pricing inconsistencies has been added since launch (inference).

Alguna also explicitly serves PLG motions: the mention of ComplyAdvantage launching a "scalable PLG engine without engineering effort" confirms the product handles self-serve subscription plans as well as custom enterprise contracts simultaneously.

## Key Wedge and Differentiation

Alguna's sharpest wedge is the integrated CPQ-to-billing workflow purpose-built for usage-based and hybrid pricing models. The competitive insight is that the CPQ market and the billing market have traditionally been separate, and neither handled usage-based pricing well. By owning both, Alguna avoids the integration tax that companies pay when CPQ and billing are different vendors.

The specific differentiation versus Stripe Billing is configurability without engineering: a RevOps person can model complex usage-based billing in Alguna without writing code. The differentiation versus Salesforce CPQ is implementation speed and cost — Alguna is SaaS-native and designed to be operational in weeks, not months. The differentiation versus Maxio (formerly Chargify/SaaSOptics) is the AI-native framing and the unified quote-to-invoice workflow.

The founder backgrounds are genuinely differentiated. The CEO built a custom revenue management platform at Dojo (a Square-equivalent serving 600 GTM people) and then scaled payment ecosystems at Primer.io. The CTO was a founding engineer at Primer, scaling engineering from 30 to 100 people. This is a team that has built and operated revenue systems at scale — not a team guessing at the problem.

## Customer Profile

The primary buyer is the VP of Revenue Operations or Head of Finance at a growth-stage B2B SaaS or AI company, typically Series A through C with $2M-$30M ARR. The company has likely outgrown Stripe's standard billing capabilities but is not yet large enough to warrant a full Salesforce CPQ implementation. The user is a RevOps analyst or billing operations specialist who spends significant time in spreadsheets reconciling deal terms against invoices.

A secondary buyer is the CFO at a company preparing for its first enterprise deals, who needs a system that can handle custom contracts without building internal tooling. The evaluation is typically driven by a billing crisis — a "Dark Friday" event, an audit failure, or a lost deal due to slow quoting — rather than proactive planning.

The named customers (Evervault, Glyphic, Haven AI, ComplyAdvantage) are all UK or US-based fintech and AI companies, suggesting Alguna's initial customer base is concentrated in markets where the founders have relationships and where usage-based pricing is most common.

## Business Model and Pricing

Alguna's pricing is not publicly available on the crawled website, but the company's position in the CPQ/billing space suggests a SaaS subscription model likely priced on a combination of company revenue volume and number of billing configurations (inference). Enterprise billing platforms in this space typically price from $1,000-$5,000/month at the growth-stage entry point, scaling to $20,000+/month for larger enterprises. There may also be a transaction percentage on billed revenue, which is common in billing infrastructure (inference).

The $4M seed round raised in September 2025 (reported by Fintech Futures) provides runway context for a 10-person team. At typical London SaaS burn rates for a team of this size, this is roughly 18-24 months of runway, suggesting the company is approaching or has passed product-market fit in its initial ICP.

## Competitive Landscape

The CPQ and billing space has several well-funded incumbents but none that own the full stack for usage-based pricing at the growth-stage. Stripe Billing remains the default billing infrastructure for SaaS companies, but its metered billing capabilities are limited and its CPQ functionality is absent. Stripe's position is as a payment processor with billing features bolted on, not a revenue operations platform. Maxio targets the subscription analytics and billing segment but has been criticized for outdated UX and limited CPQ capabilities. Chargebee is a closer competitor with subscription billing and some quote-to-cash workflows, but has been primarily focused on the subscription economy rather than usage-based models.

In the CPQ segment, Salesforce CPQ and DealHub serve enterprise with implementation costs that exclude growth-stage companies. Ironclad and Docusign CLM focus on contract lifecycle management with limited billing integration. Newer entrants like Sequence (UK-based, also targeting usage-based billing) and Lago (open-source billing) occupy adjacent positions — Sequence is the most direct competitor and the primary displacement target in the UK market.

The key competitive gap Alguna exploits is that no single vendor owns the full workflow from pricing configuration through CPQ through billing for companies with usage-based pricing and custom enterprise deals.

## Expansion Path

From its current position as a CPQ/billing platform for growth-stage SaaS and AI companies, Alguna's most logical expansions are: moving upmarket to larger enterprises as its customer base scales, which would require deeper Salesforce integration and more complex approval workflows; adding revenue recognition and ASC 606/IFRS 15 compliance features, which are the natural next purchase for finance teams managing complex contracts; building analytics and forecasting on top of the billing data it already owns; and expanding geographically from the UK/Europe base into the US mid-market.

The data moat is significant over time: a company that processes every invoice a B2B SaaS company generates has pricing benchmarks, payment behavior data, and contract pattern data that could power sophisticated pricing optimization and churn prediction features.

## What Is Missing from Public Data

The website does not disclose pricing, making it impossible to assess ARPU or revenue model mechanics with confidence. There is no information on customer retention or expansion revenue. The number of paying customers is not disclosed. The specific AI features behind the "AI-Native" positioning are not detailed in the crawled pages — it is unclear whether this refers to AI-assisted quote generation, intelligent pricing recommendations, or primarily a marketing label. The competitive differentiation versus Sequence (UK) and Lago is not articulated in public materials. Integration depth with CRMs and accounting systems is referenced but not specified.

## Founder Interview Questions

1. You position against Stripe Billing for your named customers like Evervault — what was the specific trigger event that caused each of those customers to switch, and what was the switching cost they had to absorb?

2. Your tagline says "AI-Native CPQ and Billing" — what specifically does AI do in your product today, and what is the attach rate of AI features among paying customers?

3. Sequence is a direct UK competitor in usage-based billing — where do you win against them head to head, and have you ever lost a deal to them?

4. What is your current ARPU, and what is the revenue model structure — pure subscription, percentage of billed revenue, or hybrid?

5. The ComplyAdvantage case study mentions launching a PLG engine — what does your product do differently for PLG self-serve versus enterprise deal management, and do customers typically start with one and expand to the other?

6. Revenue recognition (ASC 606/IFRS 15) is the natural adjacent pain for your buyers — do you have any roadmap toward automated revenue recognition, and have customers asked for it?

7. You serve both fintech and AI companies — do you see materially different retention or expansion patterns between those two segments, and which is showing higher LTV?

8. What does the integration setup typically look like for a new customer — which CRMs and accounting systems are you connected to today, and how long does implementation take?

9. At 10 people and a $4M seed round raised September 2025, what milestones are you targeting for a Series A, and what does ARR look like today?

10. The CEO's background is in payment orchestration at Primer and Dojo — do you see a path into payment processing or treasury as an adjacent revenue stream, and if so, when?
