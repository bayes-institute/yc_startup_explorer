# Autumn — VC Analyst Investment Memo

**YC Batch:** S25 (Summer 2025) | **Location:** London, United Kingdom | **Category:** Developer Infrastructure / Billing
**Team:** 2 founders (Ayush Rodrigues, John Yeo) | **Founded:** 2025 | **Website:** https://useautumn.com
**Data Confidence:** High — website and documentation are detailed, product is live, open-source on GitHub, and founders have relevant domain experience. YC profile and public docs together give substantial coverage.

---

## Industry Reality and Underlying Pain

Billing infrastructure is one of the most underestimated technical problems in software. For simple subscription products, Stripe handles the basics gracefully. But the moment a company introduces any combination of usage-based pricing, credit systems, rollovers, feature gating, tiered plans, or enterprise custom deals, the complexity balloons in ways that Stripe was not designed to absorb. Engineers find themselves building custom webhook handlers, credit ledger databases, race condition mitigations, and plan versioning systems — work that is critical to the business but is not differentiated, does not compound, and is painful to maintain as pricing strategy evolves.

For AI-native startups, this problem is acute and urgent. AI products are defined by consumption-based economics — tokens, API calls, compute minutes — that map poorly to the monthly subscription model that most billing infrastructure was built for. AI startups need to simultaneously support subscriptions (recurring revenue), credit bundles (prepaid consumption), usage limits (feature gating), and real-time enforcement (does this user have enough balance to make this call?). OpenAI famously wrote a blog post about the complexity of building their in-house billing system. For the typical YC-batch startup with two engineers and a tight timeline, the prospect of building all of this from scratch is both intimidating and genuinely dangerous — billing errors cost both money and customer trust.

The market structure of billing infrastructure also creates specific gaps. Stripe handles payment processing and basic subscription management. Orb and Metronome focus on post-hoc metered billing for enterprises. But neither category handles the real-time enforcement problem — the moment a user makes a call, the system needs to know instantly whether they are allowed to proceed, how much balance they have, and what to do if they are approaching a limit. That real-time, stateful layer is what Autumn addresses.

## Why This Problem Deserves a Company Now

The timing is driven by the explosive growth of AI-native startups that need credit and usage-based billing from day one. The S25 cohort alone includes dozens of companies that need to implement metered pricing, credit systems, and feature gating within their first 90 days of operation. For each of these companies, the build-versus-buy calculus has shifted decisively toward buy — not because billing is new, but because the combination of features needed has become sufficiently standardized that a shared infrastructure layer is now viable.

The open-source model is a particularly sharp strategic choice for this timing window. By making the core library open-source on GitHub, Autumn removes adoption friction, earns developer trust through code transparency, and seeds a community of contributors. This mirrors the playbook of successful infrastructure companies like PostHog, Supabase, and Neon — all of which used open-source as a distribution mechanism before monetizing on managed hosting or enterprise features. The YC community is a natural initial distribution channel given that YC companies are exactly the ICP.

## What Customers Did Before

Before Autumn, AI startups faced three imperfect options. The first was building in-house: writing custom Postgres tables for credit ledgers, building webhook handlers to sync Stripe subscription events, implementing gating logic in application code, and then rebuilding all of it when pricing changed. This approach is expensive in engineering time, typically one to three months for a competent team, and creates ongoing maintenance burden as edge cases surface in production. The second option was using Stripe directly and accepting its limitations — no real-time enforcement, no credit ledger, and manual handling of every edge case. The third was enterprise-grade metered billing tools like Orb or Metronome, which are designed for companies with significant engineering teams and mature pricing models, not early-stage startups moving fast.

The cost of the first option is not just the engineering time; it is the opportunity cost of engineers spending weeks on billing infrastructure instead of product. It is also the downstream cost of billing bugs, which erode customer trust, require refunds, and create accounting headaches.

## Product Mechanics

Autumn functions as a stateful middleware layer between a customer's application and Stripe. Rather than replacing Stripe, it sits above it and provides a higher-level abstraction: a source of truth for what each customer is allowed to do, what their current balance is, and what plan they are on. The application calls Autumn inline before executing an action — send an AI message, access a premium feature, add a team seat — and Autumn responds with an allow-or-deny decision along with the current state.

The credit ledger is the most technically differentiated component. Autumn manages real-time credit balances with support for periodic grants (monthly refills), one-time grants (purchased top-ups), rollovers, expiration, and concurrency control. Concurrency control is particularly important for AI applications where multiple simultaneous requests might each check the balance and see it as positive, resulting in overages. Autumn handles this atomically. The entitlement layer extends this to boolean features (SSO, API access) and metered features (seat counts, API call limits), all queryable inline from application code.

Pricing changes become a configuration change in Autumn rather than a code migration. Because billing logic lives in Autumn rather than in the application codebase, changing from a credits model to a subscription model or adding a new tier does not require re-engineering the application. Autumn handles versioning, grandfathering of existing customers, and migration logic. The developer-facing interface is designed to be minimal: Autumn claims to handle all of the above in three functions and no webhooks.

## Key Wedge and Differentiation

The key wedge is real-time enforcement and the credit ledger, which neither Stripe nor post-hoc metered billing tools provide natively. Stripe's billing model is fundamentally designed around end-of-period invoicing. Orb and Metronome have similar architectural constraints and target much larger enterprises. Autumn is the only solution in the market that provides developer-grade simplicity with production-grade real-time enforcement and credit management.

The open-source positioning creates a moat that is harder to replicate than it appears. Once a startup integrates Autumn into their billing flow, the switching cost is substantial — billing infrastructure touches every revenue-generating call in the application. The open-source model also means that code is inspectable, forkable, and community-maintained, which is a genuine trust signal for a developer audience that is skeptical of vendor lock-in.

## Customer Profile

The buyer and user are typically the same person: the founding engineer or CTO of an AI-native startup who needs to implement billing within the first few weeks of operation. At scale, the buyer becomes the VP Engineering or CTO who owns infrastructure decisions. The evaluation process is almost entirely developer-led — developers try the library, read the documentation, and either integrate or reject based on API ergonomics and feature completeness. Sales cycles are effectively self-serve at the small end, with the potential for high-touch enterprise engagement as companies scale. YC companies are the stated ICP and natural early adopters.

## Business Model and Pricing

Autumn is open-source at its core and (inference) monetizes through a managed hosting and cloud service offering, similar to PostHog and Supabase. The core library is free to self-host; the cloud product likely charges based on transaction volume, number of customers managed, or a percentage of revenue processed. Enterprise pricing likely includes SLAs, dedicated support, custom contract handling, and priority feature development. No explicit pricing tiers were found on the website at the time of research, though the product is clearly live and serving customers.

## Competitive Landscape

The primary competitors are Stripe Billing (the incumbent, strong for simple subscriptions, weak for credits and real-time enforcement), Orb and Metronome (enterprise metered billing, high implementation overhead, wrong for early-stage companies), Lago (open-source metered billing, focused on post-hoc invoicing rather than real-time enforcement), and build-it-yourself (the most common alternative). No competitor in the current market cleanly combines open-source distribution, real-time enforcement, credit ledger management, and developer-grade simplicity for the AI-startup segment.

The risk of competition from Stripe itself is real but manageable in the near term. Stripe has added usage-based billing features over the past two years, but its architecture is fundamentally post-hoc and it is a platform company that moves slowly on specialized features. The greater risk is a well-funded startup entering the credit-ledger space specifically, or an incumbent like Chargebee expanding their feature set downmarket.

## Expansion Path

The logical expansion path begins by establishing Autumn as the default billing layer for the YC community and early-stage AI startups, then expanding upmarket to Series A and B companies that have grown into more complex pricing structures. The credit and usage intelligence that Autumn accumulates could be packaged into a pricing analytics and benchmarking product. Longer term, Autumn could expand its API to support adjacent financial operations (invoicing, tax compliance, revenue recognition), becoming a broader financial infrastructure layer rather than a pure billing tool.

## What Is Missing from Public Data

No revenue figures, customer count, or ARR data are publicly available. The specific pricing model for the managed cloud offering is not documented on the website. Information about which YC companies are currently using Autumn, and at what scale, is not available. The documentation does not detail the specific Stripe API features Autumn builds on or the exact concurrency control mechanism used for credit ledgers.

## Founder Interview Questions

1. What is the split between self-hosted and managed cloud customers today, and what is the conversion rate from self-host to paid cloud?
2. Billing infrastructure is a category where trust is earned slowly — what is your biggest competitive loss today and what objection do you lose to most often?
3. How do you handle the situation where Autumn goes down and a customer cannot process transactions? What is your uptime guarantee and how is downtime liability managed?
4. Orb and Metronome have both raised substantial rounds. What does Autumn offer a Series B company that those tools do not?
5. What is the current ARR or revenue run-rate, and what does the growth curve look like month-over-month since launch?
6. Open-source creates community and trust but limits pricing power. What is your theory for how the managed cloud product commands a premium over the self-hosted option?
7. How many YC companies are currently using Autumn in production?
8. What is the biggest technical challenge you have hit at scale — concurrency, latency, or something else — and how did you solve it?
9. As you move upmarket to larger customers with complex enterprise contracts, how does your product and sales motion change?
10. What is the risk that Stripe launches a native real-time credit enforcement API in the next 12 months, and how does Autumn defend against that?
