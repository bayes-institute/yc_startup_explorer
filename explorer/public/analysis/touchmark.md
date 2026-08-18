# Touchmark — Investment Memo

**Batch:** YC S26
**Stage:** Pre-seed / Seed
**Location:** San Francisco, CA
**Team Size:** 2
**Tagline:** Market for future inference capacity

---

## 1. Industry Reality and Underlying Pain

AI inference is the fastest-growing compute cost category in enterprise technology, and it is priced like a 1990s on-demand software utility — metered by the unit, at a price set unilaterally by the provider, with no forward visibility, no price discovery mechanism, and no market structure. This creates two structural problems that grow larger as AI spend scales.

For buyers, the discount economics of AI inference only work if you commit forward — providers offer 20-30% discounts for reserved capacity — but the commitment has no exit. If an AI product pivots, usage drops, a cheaper model emerges, or a project is cancelled, the buyer is locked into paying for capacity they cannot use and cannot resell. The commitment-or-pay-list-price binary makes financial planning for AI infrastructure extremely difficult, especially for companies building AI-native products where usage forecasts are uncertain.

For providers, the capital structure of GPU infrastructure is fundamentally mismatched with the revenue model. A datacenter build-out is committed years in advance — the land, power, cooling, and GPU procurement happen 18-36 months before the first dollar of revenue. Yet revenue arrives month by month, on-demand, at whatever level customers choose to use. There is no mechanism for providers to see forward demand before committing capital, no way to lock revenue against buildout spend, and no transparent price signal to plan the next expansion cycle.

This is precisely the structure that commodity markets were invented to solve. Power, oil, natural gas, and agricultural commodities all face the same mismatch: production decisions must be made far in advance of delivery, buyers need price certainty, and sellers need revenue visibility. The solution in every case has been a forward market — a structured exchange where price discovery happens transparently, buyers and sellers can plan, and liquidity allows position adjustment.

---

## 2. Why This Problem Deserves a Company Now

AI inference spend has crossed the threshold where financial structure matters. When a company spends $5K/month on AI APIs, on-demand billing is operationally trivial. When that company spends $500K/month — an increasingly common budget for AI-native companies in 2025-2026 — the difference between on-demand pricing and an optimally structured forward commitment is a six-figure line item, and the inability to exit a bad commitment is a balance sheet risk.

The inference market is also large and growing fast enough to support liquid two-sided market structure. You cannot build a forward market without enough transactional volume to create liquidity on both sides of the book. The AI inference market has now reached a scale where monthly spending across large enterprise buyers is sufficient to seed an exchange.

Critically, the market is fragmenting across providers (OpenAI, Anthropic, Google, Moonshot AI, Zhipu, Mistral, Meta-hosted) and across models (each provider offers multiple tiers). This fragmentation creates arbitrage opportunities and comparative pricing questions that a transparent market could answer, similar to how commodity exchanges provided price transparency across regional energy markets.

The team’s timing is also notable: Touchmark is operating now, with live contracts on models like GLM 5.2 and Kimi K3 Fast — not theorizing. They have moved from concept to a functioning order book.

---

## 3. What Customers Did Before

Before Touchmark, buyers of AI inference had two options:

**Pay list price on demand**: Use the provider’s standard API, pay per-token at posted rates, with no commitment and no discount. Full flexibility but maximum cost. Works for unpredictable or small-volume usage.

**Negotiate a private reserved deal**: Engage the provider’s enterprise sales team to negotiate a committed capacity contract. This provides a discount (typically 20-30%) in exchange for a volume commitment. But the terms are opaque (different buyers get different prices), the contract cannot be resold, there is no way to reduce commitment if usage drops, and the negotiation process itself is slow and requires relationship with the provider.

Sophisticated buyers also used informal workarounds: routing traffic across multiple providers to achieve blended savings, batching non-urgent inference to off-peak hours, or building internal capacity optimization tools. None of these addressed the fundamental problem of commitment illiquidity.

There was no structured market, no posted price curve, no secondary market, and no standardized contract format — just bilateral negotiations conducted in private.

---

## 4. Product Mechanics

Touchmark is a two-sided exchange for AI inference capacity contracts. The mechanics are:

**Volume contracts**: A buyer purchases a fixed block of tokens on a specified model for a specified delivery window (e.g., 1 billion tokens on GLM 5.2 for September). The price is locked at the moment of purchase against a live order book best-ask. Delivery is fulfilled via an API key that draws down the token block at the pinned per-token rate from the start of the delivery month. Unused tokens expire at window close.

**Synthetic unit contracts**: For unreleased models where token efficiency is unknown, capacity is quoted in synthetic units — standardized units of work measured on a fixed versioned benchmark set. When the model launches and its token efficiency is measured, each synthetic unit converts to a concrete token allocation. This elegantly solves the fundamental problem of pricing future capacity on models that do not yet exist.

**Graded blend contracts**: Contracts where the underlying model is not specified; instead, requests are routed to whichever model clears a performance floor (e.g., GPQA score of 0.62), verified by a Touchmark judge on every call. Failed calls are not charged. This is analogous to a grade specification in commodity markets.

**Price curve mechanics**: The market posts a discount curve where far-future delivery months trade at the maximum discount (currently 20% off list), and the discount compresses as a delivery month approaches maturity — incentivizing early commitment and creating term structure similar to a futures curve.

**Secondary market**: The stated intent is to allow contracts to be resold, enabling buyers who over-committed to recover value. This transforms a forward sale into a true market instrument. Currently pending provider consent for resale.

---

## 5. Key Wedge and Differentiation

Touchmark’s wedge is first-mover network effect in inference market infrastructure. An exchange only works if there is liquidity, and liquidity creates a winner-take-most dynamic: buyers go where providers list, providers list where buyers are. The first exchange to achieve critical liquidity on both sides will be very hard to displace.

The secondary market capability — resellable contracts — is the structural differentiator that makes Touchmark a market rather than just a forward-reservation system. Without secondary market liquidity, this is just a prepayment program. With it, it becomes a financial instrument with a spot price, term structure, and bid-ask spread — a genuine exchange.

The synthetic unit contract design for unreleased models is a particularly elegant innovation. It creates a mechanism for buyers to take positions on future models before those models ship — something that was entirely impossible before. If this gains adoption, it becomes a signal of forward AI model demand that providers can use to justify GPU buildouts.

The founding team’s quantitative finance backgrounds (Citadel quant research, Imperial mathematics and finance, NUS math/CS, IOI gold medalist) are highly relevant. Building a market requires understanding market microstructure, order book dynamics, price formation mechanisms, and settlement infrastructure. This background is not commonly found in AI infrastructure startups.

---

## 6. Customer Profile

**Buyers**: AI-native companies and enterprise AI buyers spending $50K+ per month on inference, for whom financial optimization of that spend is material. Specific profiles:

- AI SaaS companies with large inference bills serving end customers (coding assistants, document AI, customer service AI)
- Enterprise AI platform teams at large companies running internal AI infrastructure
- AI model trainers and researchers who run large inference-heavy evaluation pipelines
- Quantitative research firms using LLM inference at volume for financial analysis

**Sellers/providers**: AI model providers who want to lock in revenue before delivery months begin, improve capital planning for GPU buildouts, and reduce sales cost on committed volume. Initial providers appear to be Moonshot AI (Kimi) and Zhipu AI (GLM), suggesting an early focus on frontier model providers with differentiated competitive dynamics.

Early buyers are likely sophisticated AI-native companies that already think in terms of inference cost optimization, not traditional enterprise buyers who are still measuring AI ROI at the use-case level.

---

## 7. Business Model and Pricing

Exchange businesses earn revenue in multiple ways that become more valuable as volume scales:

**Transaction fees / spread**: The exchange captures a bid-ask spread or transaction fee on every contract that clears. This is the core revenue model for all exchanges. Even a 50-100 basis point take rate on large volume creates substantial revenue.

**Settlement and custody**: Holding buyer balances between funding and delivery creates float revenue. Buyers fund a USD balance from which purchases settle synchronously.

**Data and analytics**: Price curve data, forward demand signals, provider pricing histories, and model performance benchmarks become valuable data products for both buyers optimizing procurement and providers planning capacity.

**Premium services**: Priority execution, custom contract terms, private label deals for large enterprise buyers, or advisory services around AI cost optimization.

The exchange model is structurally capital-efficient: Touchmark does not own or operate any inference infrastructure. It is a pure marketplace. At maturity, CME Group generates approximately $5B/year in revenue from commodity futures with a $40-50B market cap. Even a small fraction of the AI inference market passing through an exchange structure implies a large revenue potential.

---

## 8. Competitive Landscape

**No direct competitor currently exists** in the form of a structured exchange for AI inference capacity. This is both an opportunity (first-mover advantage) and a risk (unproven demand at exchange scale).

**Adjacent or potential competitive responses:**

*Provider-direct reservation programs*: OpenAI, Anthropic, and Google all offer committed use discounts through enterprise agreements. These are bilateral, non-tradeable, and priced without transparency. A well-functioning exchange will be a direct competitive threat to provider enterprise sales teams, who may respond by improving their own terms or by refusing to list on Touchmark.

*Cloud compute marketplaces*: AWS, GCP, and Azure all operate spot and reserved instance markets for GPU compute. However, these are infrastructure-level (raw GPU hours) rather than inference-level (API token delivery on specific named models). The abstraction level and buyer profile differ.

*Fintech infrastructure for AI billing*: Companies like Orb (usage-based billing) or Metronome solve the billing side of inference monetization but do not create a secondary market or forward price curve.

**Key strategic risk**: If OpenAI, Anthropic, or Google decline to list on the exchange or actively discourage customers from using it, Touchmark’s addressable market is limited to smaller or non-Western providers. The current model based on Kimi and GLM may be a deliberate strategy to prove the model before approaching US hyperscalers.

---

## 9. Expansion Path

Near term: Achieve sufficient liquidity on current provider contracts (GLM 5.2, Kimi K3 Fast, Kimi-X) to demonstrate market viability. Enable secondary market resale (currently pending provider consent). Launch the graded blend contract series and synthetic unit instruments.

Medium term: Onboard major US providers (OpenAI, Anthropic, Google). This is the critical inflection point. US provider participation would expand the TAM dramatically and validate Touchmark as the inference market infrastructure layer rather than a niche exchange for non-US models.

Longer term: Expand the market to include compute-level instruments (GPU hours, training runs), quality-adjusted benchmarks as settlement standards, model performance derivatives, and potentially index products (a basket contract across multiple models). Each expansion creates new product lines and new buyer segments.

If the AI inference market standardizes around benchmark-measured performance units, Touchmark could become the benchmark setter — the price reference of AI inference, with all the systemic importance that implies.

---

## 10. What Is Missing from Public Data

- No trading volume disclosed — impossible to assess current market liquidity or whether the two-sided book has meaningful depth
- No provider onboarding details — unclear whether GLM and Kimi are formally partnered, whether there is a revenue share agreement, or whether Touchmark is reselling capacity unilaterally
- No data on buyer count, buyer concentration, or whether resale has been approved by any provider
- The secondary market — the most important feature — is described as coming and pending provider consent; timeline and likelihood of provider agreement are unknown
- No financial data: revenue, take rate, total settlement volume
- Legal and regulatory status unclear: depending on jurisdiction and contract structure, forward contracts on AI capacity could trigger CFTC commodity exchange regulation, securities regulation, or payment services regulation
- Team is 2 people running a functioning exchange with live contracts, multiple product types, a judge infrastructure, and provider relationships simultaneously
- The focus on Chinese model providers (GLM/Zhipu, Kimi/Moonshot) rather than US hyperscalers is not explained

---

## 11. Founder Interview Questions

1. What is the current trading volume on the Touchmark order book — total settled contract value, number of active buyers, and number of contracts cleared in the last 30 days? How deep is the order book beyond the best ask, and what is the spread?

2. GLM 5.2 and Kimi K3 Fast are the models currently listed. Are these formal provider partnership agreements with revenue sharing, or are you operating as a reseller purchasing capacity in bulk and subdividing it? What does your legal arrangement with each provider look like?

3. The secondary market (contract resale) is the feature that transforms this from a reservation system into a real exchange. What specifically is preventing provider consent today, what would providers need to see before agreeing, and what is your plan to unlock this?

4. Have you assessed the regulatory environment for forward contracts on AI inference? Depending on how contracts are structured, CFTC commodity exchange registration, FinCEN money transmission licensing, or securities regulation could apply. Have you engaged legal counsel on this, and what is your regulatory strategy?

5. You are notably not listing OpenAI or Anthropic contracts. Is this a deliberate sequencing strategy, a rejection from those providers, or a reflection of the economics not working at their current price structures?

6. The graded blend contract routes to whichever model clears a GPQA score floor, verified by a Touchmark judge. How does the judge work technically — is every call scored in real time, sampled, or scored on a rolling basis — and what is the latency and cost overhead of verification?

7. If an AI provider decides to build their own forward reservation market directly, what defensible position does Touchmark have that prevents disintermediation?

8. The synthetic unit contract for Kimi-X settles when the model launches and its token efficiency is measured. Who measures it, how is measurement standardized, and what happens if Kimi-X launches significantly more or less efficient than expected relative to the benchmark set?

9. You need liquidity on both sides of the book simultaneously. What came first — buyer demand or provider supply — and how are you managing the chicken-and-egg problem of exchange bootstrapping?

10. Two founders running a functioning exchange with live contracts, multiple product types, judge infrastructure, and provider relationships: what is your hiring plan, and what breaks first if you do not hire quickly?
