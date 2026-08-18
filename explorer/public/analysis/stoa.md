# Stoa — Investment Memo

**Batch:** S26 | **Stage:** Seed | **Location:** San Francisco, CA | **Team:** 3
**Tagline:** The market behind AI hardware.
**Website:** stoaexchange.com

---

## 1. Industry Reality and Underlying Pain

The GPU secondary market is one of the largest informal commodity markets to emerge in decades, yet it operates almost entirely through private bilateral channels — broker texts, WhatsApp groups, phone calls, and spreadsheets. As AI capex has surged toward the trillions, the infrastructure underlying it (H100s, H200s, B200s, clusters) has become multi-billion-dollar collateral with no shared reference price. Data center operators, cloud providers, AI labs, and funds are all buying and selling enormous quantities of hardware in an information vacuum. A seller has no reliable benchmark for what the market will bear today. A buyer has no way to verify whether the quote on the table is fair. Brokers and dealers exploit this opacity as their core business model.

The absence of price discovery creates cascading problems: GPU-backed lending — a fast-growing asset class supporting cloud build-out — depends on knowing what collateral is worth. Liquidators entering distressed situations have no market clearing reference. Lessors cannot price residual value. Insurance underwriters are flying blind. The hardware has become financially material; the market infrastructure has not kept up.

GPU procurement trends show operators planning multi-year supply around constraints in power and cooling — hardware is being traded and recycled continuously, not simply bought once and retired. Secondary market velocity is high and growing.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge precisely now. First, GPU supply has become genuinely scarce and highly valued — an H100 cluster can be worth tens of millions of dollars, making the spread between informed and uninformed pricing enormous. Second, the financing ecosystem around AI hardware is maturing rapidly: GPU-backed lending is now multi-billion in aggregate, and lenders urgently need mark-to-market price discovery for risk management. Third, the regulatory and compliance culture around financial markets has matured enough that institutional buyers want vetted counterparties and audit trails — the informal market opacity is becoming a liability, not just an inconvenience.

The window is now because hardware generations are turning over (H100 to H200 to B200), creating a wave of secondary market activity that will only grow as enterprises refresh. A market platform that captures clearing data during this generational transition builds a moat in reference pricing that becomes more valuable with every trade.

---

## 3. What Customers Did Before

Before Stoa, institutional buyers and sellers of GPUs relied on:

- **Broker/dealer networks** operating via direct calls and messages, with no price transparency and significant information asymmetry in the broker favor
- **Bilateral private negotiation** between data center operators, facilitated by informal relationships
- **Manual RFQs** sent via email to a handful of known contacts, with no competitive quoting mechanism
- **Industry price trackers** that lag by days or weeks and are based on survey data, not executed trades
- **Word of mouth** for understanding what other operators paid — unreliable, delayed, and often deliberately obscured

Every participant systematically overpaid or undersold relative to where the market actually cleared. Lenders priced GPU-backed loans against internal estimates that were effectively guesses.

---

## 4. Product Mechanics

Stoa operates as a neutral institutional marketplace using a Request-for-Quote (RFQ) workflow:

1. **Application and KYB vetting**: Participants undergo know-your-business checks. Access is restricted to institutional counterparties (data center operators, hardware dealers, funds, lenders, liquidators).
2. **RFQ initiation**: A buyer specifies hardware SKU, quantity, condition, location requirements, and timing.
3. **Dealer response**: Participating dealers respond with live quotes including SKU, condition, location, timing, and counterparty quality context.
4. **Award and execution**: The buyer transacts at the level it selects. Payment is held and released upon delivery confirmation. Stoa is the venue, not a party to the trade.
5. **Market data capture**: Each executed trade enriches a reference dataset. The data partner program allows institutions to contribute anonymized trading activity in exchange for market access and insight.

The business earns a platform fee on completed transactions. It does not take custody of hardware or hold funds.

The data layer is the long-term structural asset: each trade enriches the reference price series, which attracts more sophisticated participants (lenders, insurers, analysts) who further legitimize the venue and deepen liquidity.

---

## 5. Key Wedge and Differentiation

Stoa's wedge is institutional trust combined with structured market data. The differentiation operates on three axes:

**Counterparty quality**: KYB-verified participants only. This network curation eliminates the counterparty risk that makes large institutional actors reluctant to transact through informal channels.

**Price discovery architecture**: The RFQ mechanism surfaces real clearing prices with full context. No existing venue produces this. GPU spot index data from research firms is survey-based and lagged; Stoa's data is transactional and real-time.

**Data as a flywheel**: Every trade enriches the reference dataset — creating a second revenue stream (data/analytics) that reinforces the core marketplace business. The more trades, the better the data; the better the data, the more participants want access; the more participants, the more trades.

The team backgrounds — quantitative trading systems (Kaan, oil and gas financial trading infrastructure), financial markets (Eren, interest rate derivatives at Citi), and AI/technology founding (Berat, walked away from xAI) — are unusually well-suited to building both the financial market structure and the technical systems underneath it.

---

## 6. Customer Profile

**Primary buyers:** Data center operators and cloud providers managing GPU refresh and capacity planning; AI labs and enterprises procuring additional compute capacity; funds and asset managers needing to rebalance or liquidate.

**Primary sellers:** Hardware dealers and brokers who gain competitive intelligence and a structured venue; enterprises and labs with surplus or aging inventory; liquidators handling distressed AI infrastructure.

**Data partners:** GPU-backed lenders needing mark-to-market pricing for risk management; insurance underwriters pricing hardware replacement value; analysts and researchers publishing GPU market coverage.

The sweet spot is mid-to-large institutional actors where deal size justifies the structured process and counterparty risk is material enough to warrant KYB verification.

---

## 7. Business Model and Pricing

**Primary revenue:** Platform fee on completed transactions. Based on analogous institutional marketplaces (bond trading platforms, private credit exchanges), fees in the 25-75 basis point range on gross transaction value are plausible. Even modest volume (e.g., $1B in annual GPU trades) implies $2.5M-$7.5M in revenue.

**Secondary revenue:** Data licensing and analytics products for lenders, insurers, and analysts. This is a classic two-sided information business where the data is separately monetizable from the execution venue.

**Future revenue:** Financing facilitation and insurance placement — natural adjacencies once Stoa owns the reference price.

The model is high-margin (software + marketplace infrastructure) with low variable cost per trade once the network is established.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Informal broker/dealer networks**: The status quo. High-margin for brokers, opaque for everyone else. They will resist Stoa actively since transparency commoditizes their information advantage.
- **Consumer GPU marketplaces**: Consumer-oriented platforms (TechReset, IT equipment liquidators). Not institutional-grade, not structured for KYB, not producing reference pricing.
- **Bloomberg / Refinitiv adjacency**: Large financial data terminals have no transaction infrastructure.

**Indirect threats:**
- **Hyperscaler marketplaces**: AWS, Azure, GCP secondary markets create conflicts with their primary cloud businesses.
- **NVIDIA-sponsored initiatives**: NVIDIA has interest in healthy secondary markets, but a neutral exchange creates channel conflicts with partners.

Neutrality is a structural requirement — any exchange sponsored by a manufacturer, broker, or large buyer will be viewed with suspicion. This mirrors the architecture of successful commodity exchanges (CME, LME) that emerged as neutral venues because no single market participant could credibly operate as the benchmark.

---

## 9. Expansion Path

**Phase 1 (current):** US institutional spot market in current-generation NVIDIA accelerators (H100, H200, B200, A100). RFQ marketplace with vetted dealers.

**Phase 2:** Data and analytics licensing to lenders, insurers, and researchers. Monetizes the reference dataset without requiring additional trading volume.

**Phase 3:** Geographic expansion (Europe, Asia) as AI infrastructure buildout accelerates globally.

**Phase 4:** Adjacent hardware categories — networking equipment (InfiniBand switches, DPUs), storage infrastructure, and other data center capex categories with the same price opacity problem.

**Phase 5:** Financial product facilitation — GPU-backed loan origination, hardware insurance placement, forward/futures contracts on GPU capacity. This is the path from marketplace to financial exchange.

The natural ceiling for Stoa is not a GPU marketplace but the financial infrastructure layer for the entire AI hardware asset class — the Bloomberg + CME of compute infrastructure.

---

## 10. What Is Missing from Public Data

- **Transaction volume and revenue**: No disclosed GMV, number of trades, or platform fee revenue. It is impossible to assess whether the marketplace has meaningful liquidity or is still pre-launch.
- **Dealer network depth**: The number of vetted dealers is not disclosed. An RFQ marketplace requires sufficient sell-side participation to generate competitive quotes.
- **Average transaction size**: GPU trades range from individual cards to full server clusters. Unit economics depend heavily on whether transactions are $50K or $50M.
- **Regulatory positioning**: GPU trading may intersect with export control regulations (ITAR/EAR) for certain hardware going to certain buyers.
- **Competitive response from brokers**: Whether established GPU brokers are attempting to replicate or block Stoa is not visible from public data.
- **Data partner commitments**: How many institutions have signed data partner agreements and what volume of flow do they contribute?

---

## 11. Founder Interview Questions

1. What is your current GMV run rate, and how many distinct institutional counterparties have completed at least one transaction on the platform? What does the month-over-month growth curve look like?

2. The value of an RFQ marketplace depends entirely on the depth of the dealer network. How many vetted dealers are actively quoting on the platform today, and what is your strategy to ensure competitive quote density for buyers?

3. GPU export controls (EAR/CCL classifications) create significant compliance complexity for cross-institutional hardware trading. How does Stoa handle KYB in the context of export compliance, and have you had any transactions flagged or declined for regulatory reasons?

4. Your data partner program is described as private by design — individual submissions are not exposed. Walk me through the technical architecture that enables this anonymization, and how you ensure dealers trust the privacy guarantee enough to contribute live flow data.

5. The incumbent broker/dealer network makes its living on information asymmetry. How have established GPU brokers responded to Stoa's emergence, and have any attempted to steer their institutional clients away from the platform?

6. Eren's background is in interest rate derivatives at Citi and Berat walked away from xAI. What specific insights from those contexts directly shaped the product design decisions you have made — and what decisions did you get wrong early on?

7. GPU-backed lending is a natural second business for Stoa given your price discovery position. Are lenders already using your data to inform loan decisions? Have any approached you about a formal data licensing or referral relationship?

8. Your US-only restriction makes sense for launch, but AI hardware is a global market — significant secondary market activity happens through Singapore, UAE, and European data centers. What is your international expansion timeline and which market comes first?

9. NVIDIA has a vested interest in healthy secondary markets since it supports primary market pricing and financing. Have you had any conversations with NVIDIA or its ecosystem partners about Stoa's role, and is there any risk that NVIDIA attempts to build a competing sanctioned exchange?

10. What is the single biggest reason a large institutional buyer or seller who heard your pitch chose not to transact through Stoa, and what would it take to close that objection?
