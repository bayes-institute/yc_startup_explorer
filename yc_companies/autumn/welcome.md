# Welcome to Autumn - Autumn

**URL:** https://docs.useautumn.com/welcome
**Description:** Drop-in, open-source control layer for AI and SaaS monetization.

---

### On this page

What is Autumn?
Why use Autumn?
How is this different?
FAQ

## Welcome to Autumn

### ​
What is Autumn?

Autumn is your source of truth for billing and entitlements between your application and Stripe.

It manages subscription state, credit balances, feature entitlements, and usage enforcement — the logic you’d otherwise build and maintain across your codebase, database, and Stripe webhooks.

Your app can query Autumn inline to determine what a customer is allowed to do (send an AI message, access SSO, add a seat) and to track usage against their balance.

Because billing logic lives in Autumn, pricing changes and custom deals become a simple configuration change. No migrations or rebuild.

### ​
Why use Autumn?

AI monetization is harder than what came before. For reference, OpenAI wrote a post about their in-house system.

Area	What you’d build
Subscriptions	Checkouts, proration, schedules, add-ons, trials.
Credit ledgers	Real-time enforcement, periodic and one-time grants, rollovers, expiration, concurrency control.
Observability	Usage history charts, groups and filters, logs, ClickHouse.
Entitlements	Feature gating per plan, boolean and metered features, seat-based allowances.
Billing Controls	Spend caps, auto top-ups, overage handling, usage alerts.
Pricing changes	Versioning, grandfathering, migration scripts, backwards compatibility.
Enterprise	Custom contracts, tiered pricing, per-customer credit grants, expansion logic.
Edge cases	Plan switching, monthly↔annual changes, failed payments, 3DS, race conditions, refunds.

Billing starts with a simple checkout flow, and balloons in complexity as you add more features and scale. And when you want to change your pricing, you need to rebuild everything. Yet, it’s a critical part of your product that you cannot afford to get wrong.

You can choose to build this yourself, or use Autumn to offload all this logic out of your codebase. It’s less work, more flexible, and more reliable.

### ​
How is this different?

Other billing tools are designed for post-hoc invoicing: you send usage events, they generate invoices at end of period. Your app still owns access control, usage limits, and plan change logic.

Autumn is a real-time system of record. You can query it for the current state of any customer (plan, entitlements, balances) inline, via cache, or via webhooks. Because Autumn owns the state (not your code or database), edge cases like proration, failed payments, and concurrency are handled automatically. Pricing changes become config, not code.

Autumn builds on top of Stripe rather than replacing it. Your subscriptions, customers, and payment details stay in your own Stripe account.

While Autumn’s core focus is credit-based AI monetization, it handles any SaaS pricing model. Many of our users have no usage-based features at all, and just prefer the developer experience (eg, no webhooks).

### ​
FAQ

Do I still need Stripe?

Do I need to call Autumn before every action?

What if Autumn goes down?

How is Autumn different from Orb or Metronome?

Am I locked in?

Can you do the implementation for us?

Can you handle our event volume?

Reach out to us
We’ll help you model your pricing and go live in a couple of days.
Join us on Discord
Connect with us, other users, and get integration support within minutes.

### Reach out to us

We’ll help you model your pricing and go live in a couple of days.

### Join us on Discord

Connect with us, other users, and get integration support within minutes.
