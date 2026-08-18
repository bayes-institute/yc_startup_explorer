# AYC Fund — VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** Seoul, South Korea | **Category:** Crypto / AI / Quantitative Trading / Finance
**Team:** 1 | **Founded:** 2021 | **Website:** http://www.AYCFund.com
**Data Confidence:** Low — extremely limited public information; website reveals only a product called ZenSMA and a description of a quantitative trading interface; no AUM disclosed, no performance data, no named investors or fund structure details; single-founder team

---

## Industry Reality and Underlying Pain

Quantitative trading in digital assets sits at the intersection of two fast-moving domains: the structural inefficiencies of the still-maturing cryptocurrency markets and the application of algorithmic trading techniques originally developed for traditional financial markets. Unlike equities or futures markets, which have been subjected to decades of algorithmic arbitrage that have largely eliminated straightforward inefficiencies, cryptocurrency markets retain structural characteristics that create persistent alpha opportunities for systematic traders: 24/7 trading with no circuit breakers, fragmented liquidity across dozens of exchanges, regulatory arbitrage across jurisdictions, significant retail participation that introduces behavioral inefficiencies, and the continued emergence of new asset classes (DeFi tokens, perpetual futures, options) that are not yet efficiently priced.

The challenge for most market participants is that capturing these opportunities requires sophisticated infrastructure. A grid-trading strategy operating across multiple exchanges simultaneously requires low-latency execution, real-time position management, robust risk controls, and constant model recalibration as market conditions change. Building and maintaining this infrastructure is expensive and technically demanding, which historically limited systematic crypto trading to well-capitalized institutions and specialist quantitative funds. The retail trader interested in systematic strategies has generally been limited to simple bots and scripts built on platforms like 3Commas or Pionex, which lack the sophistication of institutional-grade systems.

The AI-native framing suggests that AYC Fund is positioning itself to use machine learning in its trading models, potentially to identify non-obvious patterns in order flow, on-chain data, or sentiment signals that traditional quant approaches might miss. The crypto market's unique data richness — on-chain transaction data, social media sentiment, exchange order book data, liquidation cascades — creates inputs for ML models that do not exist in traditional markets, which could theoretically support a genuine AI edge if the models are well-constructed and frequently retrained.

## Why This Problem Deserves a Company Now

The timing argument for an AI-native crypto fund is partially compelling and partially complicated. On the positive side, the crypto market has matured enough since the 2017-2018 cycle that institutional-grade infrastructure (regulated exchanges, prime brokerage services, derivatives markets) now exists, making it possible to operate systematic strategies at scale with proper risk controls. The regulatory environment in South Korea is also becoming more defined for crypto asset managers, which reduces the legal uncertainty that previously deterred institutional capital allocation. AI tools for time-series analysis and pattern recognition have also advanced dramatically, making it possible for a small team to build and run ML trading models that would have required a large quant research team a decade ago.

The complication is that the AI edge in systematic trading is highly contestable. Every sophisticated quant fund is now using ML, which means alpha from pattern recognition is being competed away rapidly. The advantage in quantitative trading has historically accrued to teams with either superior data access, superior infrastructure (lower latency, better execution), or superior research depth — none of which a single-founder company in Seoul is obviously positioned to lead. The YC association lends credibility to the founder's technical credentials, but the business model of a fund (returning capital to LPs) is fundamentally different from a SaaS business and raises questions about why this is a venture-backed company rather than a traditional fund vehicle.

## What Customers Did Before

The customers of a hedge fund are its limited partners — the investors who allocate capital to the fund in exchange for a share of returns minus management and performance fees. AYC Fund describes itself as serving qualified clients, which in most jurisdictions means accredited or institutional investors. Before specialized AI-native crypto funds existed, sophisticated investors seeking crypto exposure had limited options: buy-and-hold spot holdings through a custodian, allocate to generalist crypto funds like Multicoin or Pantera (which focus more on venture than systematic trading), or attempt to run systematic strategies on their own using retail trading bots. None of these options provided access to institutional-grade systematic crypto trading with AI-driven model generation for individual accredited investors, which is the gap AYC Fund appears to be targeting.

The specific product ZenSMA visible on the website suggests the fund may also have a retail or semi-institutional product that allows clients to connect their own exchange accounts and run the fund's systematic strategies on their own capital — a strategy-as-a-service or copy trading model rather than a traditional pooled fund. This would be a meaningful business model distinction from a traditional hedge fund, more similar to how platforms like Copin or eToro's copy-trading allow strategy replication without pooled capital. If that is the actual model, it shifts the competitive landscape significantly.

## Product Mechanics

Based on the limited website data, AYC Fund operates ZenSMA — a platform where clients connect a trade-only exchange account, validate permissions, and configure an HFT Grid strategy with entry disabled by default. This description suggests a grid trading bot (a systematic strategy that places buy and sell orders at regular price intervals around the current price, capturing profit from price oscillations) operating at high frequency. The trade-only API key requirement is a standard security practice in copy-trading platforms that ensures the platform can execute trades but cannot withdraw client funds — a meaningful trust and safety feature for clients skeptical of handing over full account control.

The HFT Grid label implies the strategy operates at high frequency within an exchange's order book, requiring low-latency execution infrastructure and careful attention to exchange fee structures. Grid trading as a strategy performs well in sideways or oscillating markets but can suffer significant losses in trending markets (particularly sustained downtrends), which makes risk management and market regime detection critical features of any responsible implementation. The AI-native positioning presumably refers to some ML component in the model — potentially for regime detection, parameter optimization, or signal generation — though the website does not describe this in detail.

## Key Wedge and Differentiation

AYC Fund's stated differentiation is the combination of AI-driven model generation and the AI-native systematic approach applied to cryptocurrency markets. However, the nature of that AI differentiation is not specified in public materials, making it impossible to evaluate from the outside. In quantitative trading, differentiation is ultimately empirical — it is demonstrated by risk-adjusted returns (Sharpe ratio, maximum drawdown, annualized return) over a meaningful track record, not by architectural positioning. The YC credibility provides a marketing signal to potential LP investors, particularly in Korea where the YC brand is recognized as a quality signal for technology companies, even if the fund structure is unusual for YC.

The copy-trading or strategy-as-a-service model (if that is indeed what ZenSMA represents) has a differentiation from traditional fund structures: clients maintain custody of their own assets, eliminating the counterparty risk of allocating capital to a pooled vehicle. This is a meaningful selling point in the crypto context, where fund manager fraud and insolvency (FTX, Three Arrows Capital) have made investors deeply risk-averse about centralized custody arrangements.

## Customer Profile

AYC Fund's investors are (inferred) qualified or accredited investors — high-net-worth individuals and family offices in Korea and potentially across Asia — who seek systematic crypto exposure without needing to build their own trading infrastructure. The ZenSMA interface suggests there may also be a semi-institutional or sophisticated retail segment that connects their own Binance, OKX, or Bybit accounts to run the grid strategy on their own capital. The key customer evaluation criterion is performance track record, and without public performance data, the sales process likely relies heavily on the founder's personal network and the YC association as credibility signals.

## Business Model and Pricing

A traditional hedge fund structure charges a management fee (typically 1-2% of AUM annually) and a performance fee (typically 20% of profits above a hurdle rate). If AYC Fund operates a copy-trading or strategy-as-a-service model via ZenSMA, the pricing is more likely a subscription fee (monthly or annual) for access to the strategy, potentially plus a performance fee on profits generated. Without disclosed AUM, client count, or fee structures, the revenue model cannot be precisely characterized. The single-founder team and Seoul location suggest a lean cost structure that could generate meaningful returns on a modest AUM base, but the scalability of the business beyond the founder's personal capacity is an open question.

## Competitive Landscape

AYC Fund competes with a range of systematic crypto trading vehicles and copy-trading platforms. At the institutional level, specialist quant crypto funds including QCP Capital, Wintermute, Jump Crypto, and various Korea-based quant firms compete for LP capital. At the semi-institutional and sophisticated retail level, copy-trading platforms like Copin, Bitget's copy trading, Bybit's copy trading, 3Commas, and Pionex offer systematic grid and DCA strategies with varying degrees of AI sophistication. The competitive advantage claims of any systematic fund are ultimately testable only by performance, and without public data, this comparison cannot be completed. The YC backing is notable as a signal of founder quality, but is not itself a defensible moat in an empirically contested domain.

## Expansion Path

If AYC Fund's current model is strategy-as-a-service via ZenSMA, the expansion path includes adding new strategy types beyond HFT Grid (momentum, arbitrage, market making), expanding exchange connectivity to cover more venues, and growing the geographic customer base from Korea to broader Asia and eventually global accredited investor markets. If the model is a traditional pooled fund, AUM growth through institutional LP relationships is the primary vector. A B2B pivot — licensing the trading infrastructure or AI models to other funds or institutional desks — is a plausible longer-term path if the technology proves differentiated.

## What Is Missing from Public Data

- AUM is entirely undisclosed
- Performance history (returns, Sharpe ratio, drawdown) is not publicly available
- Fund structure (LP fund, family office, managed account, copy-trading platform) is ambiguous from public materials
- The specific AI methodology and model architecture are not described
- Number of clients or accounts connected to ZenSMA is unknown
- Regulatory status (registered investment advisor, exempt reporting advisor, or offshore fund structure) is not disclosed
- Any external funding beyond YC is not disclosed
- What exchanges ZenSMA integrates with and what the execution latency and infrastructure looks like are not described

## Founder Interview Questions

1. Can you describe the fund structure precisely — is this a pooled fund with LP investors, a managed account program, a copy-trading platform, or some hybrid of these, and what is the regulatory framework you operate under in Korea?
2. What is the actual AI or ML component of your trading model — what signals does the AI process, what decisions does it make autonomously, and what remains under human oversight?
3. What is your audited track record since inception — specifically, what is your annualized return, Sharpe ratio, and maximum drawdown across different market regimes (bull, bear, and sideways crypto markets)?
4. ZenSMA appears to be a client-facing product where users connect their own exchange accounts — how many active accounts are connected to ZenSMA today, and what volume of trades does the system execute monthly?
5. Grid trading strategies are known to perform well in oscillating markets but can suffer large losses in sustained trending markets — how do you detect market regime changes and what risk controls do you apply to protect clients in adverse conditions?
6. You are a single-founder company — how do you manage the concentration risk of the fund's performance and operations depending entirely on your own continuity, and what is the succession or business continuity plan?
7. The crypto quant space is intensely competitive, with well-capitalized firms like Wintermute, QCP Capital, and Jump Crypto having infrastructure advantages — what is your specific edge that allows you to generate alpha against those competitors?
8. How do you think about the regulatory trajectory for crypto hedge funds in Korea and across Asia — are you registered with Korean financial authorities, and how does the regulatory environment affect your ability to raise capital?
9. What is the purpose of the YC investment for your business — how are you using the YC network and capital in a way that specifically benefits a fund structure, as opposed to a SaaS or product company?
10. If we were considering an allocation or a follow-on investment, what would we be underwriting — a track record, a technology platform, a fund management business, or something else, and what do the capitalization table and fund economics look like?
