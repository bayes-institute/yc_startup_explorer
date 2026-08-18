# Investment Memo: Coinrule

**Batch:** YC S21 | **Status:** Active | **Founded:** 2018 | **Team:** 7 | **HQ:** London, UK
**Investors:** Y Combinator, Pioneer Fund (Gabriele Musella as Venture Partner)

---

## 1. Company Overview

Coinrule is a no-code automated trading platform that enables retail investors to deploy algorithmic trading strategies across crypto exchanges, on-chain protocols, and stock/ETF brokers -- without writing code. Founded in 2018 and backed by YC Summer 2021, the platform supports 20+ exchanges and brokers including Binance, Coinbase, Kraken, Hyperliquid (on-chain), and Trading 212, E-Trade, and Webull for stocks. As of 2026, users have created over 1.39 million trading strategies on the platform. The company recently trained its AI on 1.7 million historical trading strategies and expanded into stock and ETF automation via 7 new broker integrations. It has also introduced Model Context Protocol (MCP) support, enabling ChatGPT, Claude, Gemini, and Grok to control Coinrule accounts through natural language.

---

## 2. Problem and Solution

**Problem:** Algorithmic trading -- the ability to automate buy/sell decisions based on market conditions -- delivers significant advantages over manual trading: 24/7 execution, elimination of emotional bias, consistent rule enforcement, and the ability to react to signals in milliseconds. These advantages are used extensively by hedge funds, proprietary trading desks, and professional traders. For retail investors, however, building automated strategies has historically required programming knowledge (Python, Pine Script, API integrations) and significant technical infrastructure. The result is that the most powerful trading tools are inaccessible to the 500+ million retail crypto investors and hundreds of millions of retail stock investors globally.

**Solution:** Coinrule provides a visual rule-builder with if-then logic (Buy BTC if it drops 5% in 24 hours; Take profit when ETH rises 10% trailing) that creates fully automated trading bots executable across all major venues. The platform also offers 350+ pre-built strategy templates for one-click activation. TradingView integration allows Pine Script signals to trigger Coinrule bots -- bridging professional technical analysis tools with automated execution. The AI layer (trained on 1.7M strategies) adds intelligence to strategy selection and optimization. The MCP integration positions Coinrule as the execution layer for AI assistants.

---

## 3. Market Opportunity

The global retail trading market is enormous. Crypto alone has 500M+ registered users globally across Binance, Coinbase, and similar platforms. The retail stock trading market is even larger -- estimated at 100M+ active traders in the US alone. A fraction of these users actively pursue automated or algorithmic strategies; Coinrule addressable market is the segment that has tried and failed to build their own automation, or has never tried because the technical barrier was too high.

Comparable platforms (3Commas, Cryptohopper) have demonstrated that this market can support subscription businesses with hundreds of thousands of users. The stock/ETF expansion materially multiplies TAM -- traditional retail brokerage is 10x+ the size of crypto by assets. The MCP/AI assistant integration creates an entirely new acquisition channel: AI assistant users who want execution capability.

Subscription pricing starting at $29.99/month with higher tiers and enterprise plans puts Coinrule in a competitive but serviceable range for retail traders who see ROI from even marginal strategy improvement.

---

## 4. Product

Coinrule product has four distinct layers:

**1. Rule Builder and Templates:**
- Visual if-then-else rule construction with 20+ technical indicators (RSI, MACD, Bollinger Bands, Moving Averages)
- 350+ pre-built strategy templates across DCA, grid trading, trailing stop-loss, momentum, and portfolio rebalancing
- TradingView webhook integration for external signal automation

**2. Exchange and Broker Connectivity:**
- 20+ supported venues: Binance, Coinbase, Kraken, KuCoin, OKX, Bybit, Bitget, Hyperliquid; on-chain on Base, Arbitrum, BSC; stocks/ETFs on Trading 212, E-Trade, Webull, Public, Alpaca
- Non-custodial: API keys with no withdrawal permissions; AES-256 encryption; Account Abstraction and Session Keys for on-chain trading
- 10,000+ supported assets across all venues

**3. AI and Intelligence:**
- AI trained on 1.7 million historical user strategies -- the largest proprietary strategy dataset in the retail automated trading space
- AI Marketplace for strategy discovery and sharing
- AI MCP for LLM-driven strategy creation, backtesting, and bot management

**4. Testing and Risk Management:**
- Demo Exchange: forward-testing with virtual funds against real Binance order book data
- Backtesting: historical performance validation before going live
- Flat subscription pricing (vs. percentage-of-volume models) rewards high-volume traders

---

## 5. Business Model and Pricing

- **Free Plan:** Limited rules, demo trading only
- **Paid Plans:** Starting at $29.99/month
- **Business/Enterprise:** Custom pricing
- **14-day money-back guarantee** on all paid plans
- **Pricing model:** Flat subscription (not percentage of volume) -- a key differentiator for high-volume traders

The flat subscription model is strategically intelligent: it aligns with the high-volume trader who would be charged the most by competitors. A trader running $100K/month of trading volume would pay $500-$1,000/month on a 0.5-1.0% competitor platform vs. a fixed Coinrule subscription that is a fraction of that. This is strong pricing positioning for the most valuable user cohort.

Additional monetization vectors include: the AI Marketplace (potential revenue sharing or listing fees), enterprise/business plans for family offices or professional traders, and MCP access for AI assistant integration.

---

## 6. Traction and Validation

- **1,395,960+ trading strategies created** by users -- a meaningful volume of user-generated content that feeds the AI training data flywheel.
- **AI trained on 1.7 million strategies** -- proprietary dataset that compounds over time as users create more strategies.
- **388 App Store ratings** -- indicates meaningful consumer adoption.
- **20+ exchange integrations** -- demonstrates sustained engineering and business development effort over multiple years.
- **7 new stock/ETF broker integrations** in 2026 -- active product expansion.
- **YC S21 and recent news coverage** (Yahoo Finance, Bolsamania) -- commercial activity visible externally.
- **LI.FI partnership** (June 2025) -- DeFi liquidity aggregation integration suggesting institutional/on-chain traction.
- **Docufilm** (2025) -- indicates confidence in brand and community narrative.
- **3 open job postings** -- hiring, indicating investment and growth mode.
- **MCP integration** -- early-mover positioning in the AI assistant automation space.

Founded in 2018, the company has survived multiple crypto cycles (2018 bear market, 2020 COVID crash, 2022 FTX/Terra collapse, 2023-2024 recovery) -- a meaningful durability signal.

---

## 7. Competitive Landscape

| Competitor | Model | Weakness vs. Coinrule |
|---|---|---|
| 3Commas | Volume-based + subscription | Higher cost for active traders; no stocks |
| Cryptohopper | Subscription | Crypto only; no stock/ETF integration |
| TradingView | Analysis only | No automated execution |
| Pionex | Built-in bots, crypto only | Limited to Pionex exchange; no customization |
| Shrimpy | Portfolio rebalancing only | Narrow use case |
| DIY (Python/API) | Zero cost | High technical barrier; the original problem |

Coinrule key differentiation: (1) cross-asset (crypto + stocks + ETFs + on-chain in one platform), (2) flat subscription pricing benefiting high-volume traders, (3) 1.7M-strategy AI training data moat, (4) MCP/AI assistant integration as a new acquisition channel, (5) non-custodial security architecture.

---

## 8. Team

**Gabriele Musella (CEO, Co-Founder):** Design-driven entrepreneur with corporate experience across UBS Bank, Nokia, NHS, Vodafone, WPP, and Lloyds Bank. BS/MS from Polytechnic of Milan; Visiting Scholar at MIT; business programs at LSE and Harvard. Current Mentor at Google Accelerator and Venture Partner at Pioneer Fund. Strong commercial and design pedigree; the design-driven framing is evident in Coinrule relatively clean UX for a complex product.

**Oleg Giberstein (COO, Co-Founder):** Banking and Risk background at Citigroup; startup ecosystem development experience (Portland Trust, Palestine). DeFi-native (actively exploring DeFi protocols). Brings financial markets credibility and operator skill.

**Zdenek Hofler (Technical Co-Founder):** 20+ years of engineering experience across fintech, cybersecurity, automation, and trading infrastructure. Full-stack builder with architecture-to-operations ownership. Trading infrastructure is unforgiving; this technical depth is precisely what the product requires.

**Group Partner:** Harj Taggar (YC) -- co-founder of Auctomatic (acquired by Live Current Media), extensive YC partner experience. Relevant B2B and marketplace background.

The three-founder team covers commercial (Musella), operations/markets (Giberstein), and engineering (Hofler) -- unusually complete for a 7-person company. The founding team has been together since 2018 -- 8 years of co-founder durability is a significant positive signal.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Crypto market cyclicality -- bear markets reduce trading activity | High | Stock/ETF expansion provides non-correlated revenue stream |
| Regulatory risk -- trading bot regulation in EU, US | High | Non-custodial model reduces regulatory exposure |
| Exchange API dependency -- exchange changes can break bots | Medium | 20+ exchange diversification; robust engineering team |
| Competitive pressure from well-funded AI trading startups | Medium | 8-year head start; 1.7M strategy dataset; brand recognition |
| MCP/AI assistant adoption rate uncertainty | Low | Near-zero marginal cost to offer; upside option value |
| Consumer subscription churn during bear markets | High | Flat fee model reduces relative cost; strategy library provides ongoing value |
| Smart contract risk for on-chain trading | Medium | Account Abstraction and Session Keys; non-custodial limits exposure |

The most significant long-term risk is regulatory: jurisdictions may move to restrict or require licensing of automated trading services for retail investors, particularly in the EU (MiFID implications) and potentially the US (SEC/CFTC).

---

## 10. Investment Thesis

Coinrule has survived and grown through one of the most hostile environments for crypto companies (2022 was the worst year in crypto history by any measure), expanded its TAM with a credible stock/ETF move, built what is likely the largest proprietary retail strategy dataset in the space, and positioned itself as the execution layer for AI assistants -- a positioning move that is early and potentially very powerful.

The core thesis: automated trading for retail investors is a massive market that remains substantially underpenetrated because the UX barrier has never been fully solved. Coinrule combination of a no-code builder, 350+ templates, 1.7M-strategy AI, and AI assistant (MCP) integration represents the most comprehensive retail algo-trading stack available. The flat subscription pricing model structurally captures more revenue from the best customers (high-volume traders). The team 8-year durability, financial markets credibility, and technical depth are significant assets.

The secondary thesis: the MCP integration is a genuinely novel moat. As AI assistants become the primary interface for task execution, Coinrule becomes the last-mile execution layer for trading strategy ideas generated in ChatGPT or Claude. This could drive a fundamentally new acquisition channel at near-zero CAC.

---

## 11. Verdict and Recommendation

**Conviction Level: MODERATE-HIGH**

Coinrule is a durable, multi-year business with clear product differentiation, a growing proprietary data asset, and a savvy positioning move into the AI assistant ecosystem. The stock/ETF expansion de-risks the crypto cyclicality concern. The three-founder team is unusually complete and has demonstrated founder-level commitment through multiple market cycles. The primary risk is regulatory, which is real but manageable given the non-custodial architecture.

**Recommend:** Diligence on ARR, monthly active user trends across the last two crypto cycles, churn data by market condition, and regulatory counsel assessment on MiFID/SEC exposure.

---

## 10 Founder Questions

1. **What is your current ARR, and how does it correlate with crypto market cycles?** Understanding revenue volatility relative to market conditions is critical for modeling the business through future cycles.

2. **What is your monthly active user count and paid subscriber count today, and how has it trended over the past 24 months?** Separates nominal sign-ups from engaged, paying users.

3. **What percentage of your revenue comes from crypto users vs. stock/ETF users, and how fast is the stock/ETF segment growing?** Tests the diversification thesis.

4. **What is your average paid subscriber tenure, and how does churn correlate with bear market conditions?** Retention through down cycles is the key predictor of business quality in this market.

5. **Tell me about the MCP integration -- how many AI assistant users are you seeing connect to Coinrule, and what is their conversion rate to paid plans?** The MCP opportunity is exciting but needs quantification.

6. **How do you think about regulatory risk -- specifically, are you required to be a licensed broker, investment advisor, or trading venue in any jurisdiction?** This is the most important structural risk question.

7. **The 1.7 million strategy training dataset is a significant asset -- how are you using it to improve strategy recommendations, and what is the competitive moat vs. a well-funded competitor that builds a similar dataset?** Tests the depth of the AI thesis.

8. **What is your customer acquisition cost by channel, and which channels are working best today?** Understanding how the business grows against a crowded competitive field.

9. **What is the key growth unlock for the next 12 months -- more exchanges, better AI, stock expansion, or something else?** Tests the team clarity on where to invest.

10. **Why has Coinrule stayed at 7 people for what appears to be several years -- is this a deliberate capital efficiency choice, or does it reflect hiring difficulty?** Team size relative to product scope and revenue is an important efficiency signal.
