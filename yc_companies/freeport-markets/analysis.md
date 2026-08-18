# Investment Memo: Freeport Markets

**Batch:** F25 (Fall 2025)  
**Stage:** Early  
**Sector:** Fintech / Crypto / AI / Investing  
**Location:** New York City, NY  
**Team Size:** 3  
**YC Partner:** Garry Tan

---

## 1. Industry Reality and Underlying Pain

Retail and professional traders face a fragmented, high-friction landscape when accessing alternative asset classes alongside traditional equities. Pre-IPO secondary markets are opaque, illiquid, and historically reserved for institutional players and accredited investors with the right connections. Crypto perpetual futures live on separate platforms with different custody models, margin mechanics, and risk frameworks. Equities live on yet another set of brokerages.

The information layer is equally broken. Markets move on social media and niche financial media faster than any human can synthesize, but existing news aggregators either overwhelm traders with noise or add thin editorial value. There is no single platform that aggregates tradable instruments spanning pre-IPO, equities, crypto, and perpetual futures AND provides an AI-driven signal layer that converts the fire hose of social and financial media into actionable, prioritized trade ideas in real time.

The result: sophisticated retail traders and small prop desks maintain multiple accounts, pay multiple sets of fees, and cobble together fragmented information sources. Bloomberg terminals are too expensive, Reddit too noisy, Discord groups too anecdotal.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge to make this moment distinctive. First, the JOBS Act and subsequent SEC rule changes have widened access to pre-IPO secondary markets; platforms like Forge, EquityZen, and CartaX have proven retail demand exists but have not combined it with other asset classes. Second, large language models have crossed a capability threshold where parsing earnings calls, X/Twitter threads, and Substack newsletters and converting them into ranked trade signals is now tractable and cost-effective at scale. Third, crypto perpetual futures have become the dominant price-discovery mechanism for digital assets, but no brokerage has bridged that instrument set with equities and private markets under one account.

The window to build the multi-asset intelligent brokerage is open because incumbents are either legacy (traditional brokerages ignore crypto) or single-asset specialists (crypto exchanges ignore equities).

---

## 3. What Customers Did Before

Before Freeport, a trader interested in pre-IPO shares alongside crypto perpetuals would hold accounts on Forge or EquityZen for private market exposure, use Binance or dYdX for perpetual futures, use Robinhood or Interactive Brokers for equities, and consume market-moving news via a patchwork of Bloomberg, X, StockTwits, specific subreddits, and paid newsletters. No position aggregation across venues, no unified P&L view, no AI layer connecting information to actionable trade ideas across all asset classes simultaneously.

---

## 4. Product Mechanics

Freeport is a unified trading platform spanning four instrument categories: pre-IPO shares (secondary market), public equities, crypto spot, and crypto perpetual futures. The core differentiation is an AI analyst layer that ingests trusted social and financial media including news wires, X, earnings transcripts, and regulatory filings, and produces a real-time feed of market-moving signals ranked by predicted impact and urgency, with suggested directional trade ideas mapped to instruments on the platform.

The YC launch title described this as an Intelligent DeFi Investment Platform, suggesting the initial wedge may lean DeFi/crypto-native, with pre-IPO and equity access as the broader vision. The AI analyst layer differentiates by moving beyond generic news aggregation to generating specific trade actions tied directly to tradeable instruments, closing the loop between signal and execution.
---

## 5. Key Wedge and Differentiation

The sharpest wedge is the founding team trading pedigree applied to the AI information layer. Lihong Wang's Jane Street and IMC background means the team understands quantitative signal generation, market microstructure, and risk management at an institutional level, rare for a consumer or prosumer fintech. Most competitors who have built AI news aggregators such as Reflexivity and Danelfin do not operate their own execution platforms; most brokerages that handle multi-asset trading do not have systematic trading expertise on the team.

The moat hypothesis: the AI analyst improves as it accumulates data on which signals actually moved markets and how users acted on them, creating a proprietary feedback loop that generic LLM-based aggregators cannot replicate. If Freeport captures order flow data, trade outcomes, and user signal-to-action correlation, it builds a dataset that differentiates its models over time.

---

## 6. Customer Profile

Primary target: sophisticated retail traders and independent traders or small family offices who are crypto-native but also participate in public equities and have interest in pre-IPO secondary markets. Secondary target: prop desk operators who want multi-asset access with an AI overlay without building internal tooling. These users are comfortable with technical platforms (familiar with perpetual futures mechanics, options Greeks, DeFi protocols) and pay for premium information, a segment historically underserved by both TradFi brokerages (too crypto-hostile) and DeFi protocols (too complex, no fiat on-ramp, no equities).

---

## 7. Business Model and Pricing

Publicly available data is thin on pricing. The standard model for a hybrid brokerage/crypto platform would include: transaction fee revenue on trades (basis points on notional, tighter on liquid assets like equities and crypto, wider on illiquid pre-IPO), spreads on crypto pairs, and potentially a subscription tier for the AI analyst feed. The pre-IPO marketplace may charge a transaction fee comparable to Forge, which charges roughly 3-5% of deal size. The AI information layer could be a premium subscription ($50-$500/month for professional users) stacked on top of zero-commission equity/crypto trading, analogous to how Robinhood subsidized execution with PFOF while charging for Gold subscriptions.

---

## 8. Competitive Landscape

- **Traditional multi-asset brokerages** (Interactive Brokers, Tastytrade): Offer equities and derivatives, increasingly crypto; no pre-IPO access; no AI analyst layer; clunky UX for crypto-native users.
- **Crypto-native exchanges** (Binance, Bybit, dYdX): Best-in-class on perpetual futures; no equities; no pre-IPO; basic charting and news integration.
- **Pre-IPO platforms** (Forge Global, EquityZen, Hiive): Pre-IPO secondary market specialists; no crypto or equities; no AI overlay; long settlement timelines.
- **AI financial research tools** (Reflexivity, Danelfin, Finchat): Analysis layers that do not execute; no trading integration; no cross-asset synthesis.
- **Emerging hybrid brokerages** (Public.com, eToro): Moving toward multi-asset but early on AI analyst features and absent from pre-IPO.

Freeport's differentiation is the combination of all four instrument categories with AI signal-to-trade-idea functionality. No current competitor spans all four categories simultaneously with an AI overlay built by systematic traders.
---

## 9. Expansion Path

Phase 1: Prove the AI analyst layer drives measurably better trade outcomes for crypto and equities users; build trust and brand among sophisticated retail traders on X (already active at @freeportmrkts). Phase 2: Expand pre-IPO deal flow and secondary liquidity network, a supply-side constraint requiring partnerships with cap table management providers (Carta, AngelList) or direct corporate relationships. Phase 3: Launch API and programmatic access for small systematic traders to consume AI signals and route orders algorithmically. Phase 4: Move upmarket into small family offices and registered investment advisers who want a managed multi-asset brokerage with AI portfolio construction tools. International expansion into Europe and Southeast Asia follows regulatory groundwork.

---

## 10. What Is Missing from Public Data

- Actual regulatory status: Does Freeport hold a broker-dealer license (FINRA) or a money transmitter license? This is existential. If they rely on third-party clearing and a partner BD, the margin profile changes dramatically. Pre-IPO secondary market access requires specific exemptions under Reg D or ATS registration.
- Current trading volume and number of active accounts: The platform could be pre-launch or in private beta given the crawl timeout on the website.
- The DeFi angle in the YC launch title is ambiguous. Whether DeFi is literal (on-chain, non-custodial) or used loosely to mean crypto-native materially affects the regulatory and technical architecture.
- Revenue and unit economics: ARPU, take rate, cost of customer acquisition, and whether AI signal generation costs (GPU inference) are manageable at current scale.
- How the AI analyst is built: proprietary fine-tuned models vs. RAG on top of commodity LLMs vs. a mix. This determines defensibility.

---

## 11. Founder Interview Questions

1. What is your current regulatory structure, do you hold a broker-dealer license, and if not, who is your clearing and custody partner? How does that affect your economics and timeline to full multi-asset coverage?
2. The Jane Street and IMC background is compelling for the AI signal layer. Can you describe the specific quantitative methodology behind your AI analyst, and what makes it more defensible than a wrapper around a frontier LLM with a financial news prompt?
3. You launched with Intelligent DeFi Investment Platform as the YC title. Is DeFi the primary wedge, or is that framing going to shift? Where are you seeing the most user pull today?
4. Pre-IPO secondary markets have thin liquidity and slow settlement. How are you sourcing deal flow, and what is the expected time-to-close for a typical transaction on your platform?
5. What does your current user base look like in terms of size, activity level, and which asset class they are trading most heavily?
6. How do you think about competing with Binance or dYdX on perpetual futures liquidity, given that liquidity is the primary draw for sophisticated perpetuals traders?
7. What is your take rate or fee model across each instrument category, and how do you think about subsidizing lower-margin instruments (equities) with higher-margin ones (pre-IPO, crypto)?
8. How does the AI analyst feedback loop actually work? Are you capturing trade outcomes against prior signals, and how are you using that data to improve model accuracy over time?
9. What is your distribution strategy? Are you planning to grow organically via social trading communities, or do you have a paid acquisition or partnership model in mind?
10. Given that you are a 3-person team spanning brokerage infrastructure, AI model development, and product, where are the biggest execution risks in the next 12 months, and what does your hiring plan look like?
