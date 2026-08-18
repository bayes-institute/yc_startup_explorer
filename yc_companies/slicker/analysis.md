# Slicker — VC Investment Memo

**Batch:** S23 | **Stage:** Early (2-person team) | **HQ:** London, UK | **Founded:** 2023

---

## 1. Industry Reality and Underlying Pain

Subscription businesses lose between 20% and 40% of revenue to involuntary churn from failed payments — not because customers want to leave, but because a card expires, a bank declines on a technicality, or a balance sits temporarily short. Payment networks issue soft declines, hard declines, insufficient funds flags, and issuer-specific quirks that generic billing systems cannot interpret or act on intelligently. Stripe, Chargebee, and Recurly all include basic retry logic, but their retry schedules are static — retry on day 3, day 7, day 14 — without reading the actual failure signal or the customer behavioral context. For a SaaS company with a $500 ACV and 10,000 subscribers, even a 2% involuntary churn rate represents $1M+ of annual revenue leaving without a single cancellation click.

The problem compounds globally. A corporate Amex in Singapore declined for velocity limits behaves completely differently from a consumer debit card in Germany hitting an overdraft. Rule-based systems apply one playbook to all of them.

---

## 2. Why This Problem Deserves a Company Now

**Machine learning is mature enough for meaningful retry models.** Payment networks expose granular decline codes (insufficient funds vs. do-not-honor vs. card lost) that an ensemble ML model can parse with far higher precision than human-defined schedules. Until recently, there was not enough normalized training data or compute efficiency to build this economically for smaller subscription businesses.

**Subscription economy has scaled into a massive installed base.** Hundreds of thousands of SaaS, media, health, and e-commerce subscription businesses now process recurring payments. The aggregate failed payment volume is enormous — creating rich model training signal and a very large serviceable market.

**Performance-based pricing removes adoption friction.** Slicker earns only when revenue is recovered. This aligns incentives perfectly with the customer and eliminates the usual SaaS adoption objection.

---

## 3. What Customers Did Before

Before solutions like Slicker, subscription businesses had four options:

1. Accept native retry logic from their billing provider — coarse, calendar-based, not personalized to failure type.
2. Hire dunning email vendors (Churnbuster, Stunning) — these send reminder emails but cannot touch retry timing or interpret decline reasons.
3. Build in-house retry logic — expensive, distracts engineering from core product, rarely sophisticated enough to beat static schedules.
4. Accept the loss — the majority wrote off involuntary churn as a cost of doing business without measuring it rigorously.

The baseline is largely passive: companies retry 2-3 times over two weeks and send a card-update email. Slicker's AABB testing framework makes this comparison explicit and auditable.

---

## 4. Product Mechanics

Slicker operates in four layers:

**Monitor:** Connects via native integrations to payment processors (Stripe, Chargebee, etc.) and ingests every failed transaction with its associated decline code and contextual metadata.

**Decide:** An ensemble of ML models evaluates each failure and answers three questions — whether to retry, when to retry, and how to communicate. Models incorporate network-level decline messages, gateway error codes, customer behavioral history, issuer-specific quirks, regional rules, and public holiday calendars. A corporate Amex velocity block gets a same-day retry; an insufficient-funds consumer card waits for likely paycheck timing.

**Act:** Slicker triggers a smart retry through existing payment rails or sends a hyper-personalized dunning email with a one-click payment link — only when customer action is the only viable recovery path. Communications are tailored by failure reason, sequence stage, and engagement history.

**Prove:** The evaluation layer runs AABB crossover testing — the same methodology used in clinical drug trials — to establish a statistically valid control group vs. treatment group. Slicker charges only when it demonstrably outperforms the baseline.

A payments analytics dashboard harmonizes one-time and recurring data across providers, with an AI assistant that answers plain-English questions about payment performance.

---

## 5. Key Wedge and Differentiation

**Statistical rigor as a sales tool.** The AABB crossover methodology is rare in the industry. Competitors claim recovery rates but cannot prove causality cleanly. Slicker runs a clinical-trial-style proof of value before charging — a powerful trust-builder that creates a contractual commitment to performance.

**Failure-type intelligence.** The model distinguishes between failure classes in a way rule-based systems cannot. A consumer debit hitting a balance limit needs entirely different treatment than a corporate Amex with a velocity block. This is genuinely differentiated when the model is trained on sufficient labeled data.

**Founder pedigree in payments infrastructure.** CEO Dani Penev built global bank transfer solutions at Stripe and Thought Machine — direct knowledge of issuer behavior, network rules, and retry economics that most founders lack.

---

## 6. Customer Profile

**Primary:** B2B and B2C SaaS companies, subscription media, subscription health/wellness, and DTC e-commerce with recurring billing. Sweet spot is businesses with $1M-$50M ARR — large enough to have meaningful failed payment volume, small enough that building in-house tooling is not justified.

**Secondary:** Any business using Stripe, Chargebee, Recurly, or Braintree for recurring billing with card-on-file.

**Geographic focus:** UK and US initially, with European expansion plausible given the London base and Penev's background at Stripe and Thought Machine.

---

## 7. Business Model and Pricing

**Performance-based pricing** — Slicker earns a percentage of recovered revenue, with no fee if it fails to outperform baseline. Zero-risk trial for the customer means very short sales cycles and high conversion once the evaluation is complete.

The risk-reward is favorable: recovered payments are incremental revenue, not a transfer from existing revenue. At scale, a blended SaaS + performance model would improve revenue predictability.

**Gross margin profile:** Software-driven recovery with no capital at risk. COGS is primarily cloud compute and payment API costs. Gross margins should approach 70-80% at scale.

---

## 8. Competitive Landscape

| Competitor | Approach | Limitation |
|---|---|---|
| Churnbuster / Stunning | Dunning emails only | Cannot touch retry timing; no ML on decline codes |
| Stripe Revenue Recovery | Native to Stripe; basic smart retries | Tied to one processor; limited customization |
| Chargebee / Recurly native | Calendar-based retries | No failure-type intelligence; no cross-processor view |
| Paddle | Merchant of record model | Only for Paddle customers; no transparency into retry logic |

Slicker's cross-processor architecture and clinical-proof evaluation model are meaningful differentiators versus both billing-native tools (processor-specific) and dunning-only tools (no retry control).

Primary moat risk: Stripe could build this natively with their own data advantage. Slicker's defense must be (a) cross-processor unification — something Stripe cannot offer — and (b) the third-party analytics layer that aggregates across the full payment stack.

---

## 9. Expansion Path

**Near-term:** Deepen recovery across more processor integrations (GoCardless for ACH/BACS, Adyen for enterprise) and expand dunning communications with SMS and WhatsApp.

**Medium-term:** The analytics dashboard — with harmonized data across all payment providers — expands naturally into broader payments intelligence: churn prediction, payment method optimization recommendations, and fraud signal identification.

**Long-term:** Payment orchestration. With cross-processor visibility, Slicker could recommend or execute automatic routing to the processor most likely to succeed for a given transaction — a much larger market than recovery alone.

**Geographic:** US expansion is the priority given market size, followed by EU (strong SaaS concentration in UK, Netherlands, Germany).

---

## 10. What Is Missing from Public Data

- Actual recovery rates achieved — all claims are directional; no audited case studies with specific percentages are published.
- Revenue and customer count — with a 2-person team and no disclosed funding beyond YC, current ARR and live customer count are entirely unknown.
- Processor coverage breadth — which payment processors are natively integrated today versus on the roadmap is not disclosed.
- Model training data volume — the quality of ML models depends heavily on labeled failure data; unclear how much proprietary training data has been accumulated.
- Take rate — the exact percentage of recovered revenue charged is undisclosed; this is the single biggest lever on unit economics.
- Customer retention — whether subscription businesses stay long-term or churn after the initial evaluation is unknown.

---

## 11. Founder Interview Questions

1. What is your current ARR, and how many subscription businesses are actively live on the platform today — and what is the average recovery rate lift versus baseline you have achieved across those customers?

2. Walk me through the AABB testing methodology in concrete terms: how long does a typical evaluation run, what statistical significance threshold do you require before declaring a win, and have you ever had an evaluation where Slicker did not outperform baseline?

3. Which payment processors and billing platforms are you natively integrated with today, and what is the technical lift to add a new processor — weeks of engineering or days?

4. The take rate on recovered revenue is the core unit economics lever: what is it, and have you experimented with moving toward a hybrid SaaS plus performance model to improve revenue predictability?

5. Stripe has a smart retry product built natively. For a Stripe-native SaaS business, why should they use Slicker rather than enabling Stripe Revenue Recovery — and what is the concrete head-to-head recovery rate difference you have measured?

6. Your ML models interpret decline codes and issuer behavior — how much labeled training data do you have, from how many processors, and how does the model perform on processors you have only recently integrated versus ones with deep historical data?

7. What does the sales motion look like today — who is the buyer, what is the typical sales cycle length, and what is the conversion rate from evaluation to paid contract?

8. Have you seen any indication that Stripe, Chargebee, or Recurly could replicate your AABB evaluation methodology? What stops them from simply copying the clinical-proof framing?

9. You are a 2-person team. What does the next 12 months look like in terms of hiring — where do the first 3-5 headcount go, and how does that change the product roadmap?

10. The payments analytics dashboard covering one-time and recurring data across providers sounds like a second product. Is that a strategic land-and-expand motion or a retention feature — and how much of current customer usage time is spent in analytics versus the recovery workflow?
