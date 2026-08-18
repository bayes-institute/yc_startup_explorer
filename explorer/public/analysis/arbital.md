# Arbital — VC Analyst Investment Memo

**YC Batch:** S26 (Summer 2026) | **Location:** Singapore | **Category:** DeFi, Crypto / Web3, Trading
**Team:** 2 founders (Steven Mulyawan — BD/Growth, Vincent Owen Toniwan — CTO/Engineering) | **Founded:** 2025 | **Website:** https://www.arbital.xyz
**Data Confidence:** High — detailed traction metrics disclosed in YC profile ($1.2B volume, 2,400 traders, $300M/month run rate); founders have directly verifiable prior track records at Aevo

---

## Industry Reality and Underlying Pain

Perpetual futures (perps) have become the dominant trading instrument in cryptocurrency markets, accounting for the overwhelming majority of crypto trading volume globally. Unlike spot trading, perps allow traders to express leveraged directional views without taking delivery of the underlying asset, and they have attracted a sophisticated class of market participants: proprietary trading desks, systematic funds, high-frequency traders, and high-net-worth retail traders who behave more like professionals than individual investors. The ecosystem of perpetual decentralized exchanges (DEXes) — dYdX, Hyperliquid, GMX, Aevo, and a growing list of newer entrants — has matured to the point where liquidity quality, market depth, and fee structures are directly competitive with centralized venues like Binance and OKX.

The pain in this market is structural and cuts in both directions. For exchanges, thin order books create poor price discovery, high spreads, and a degraded trading experience that drives professional traders back to centralized venues. Without deep, continuous liquidity, a perpetual DEX cannot attract the sophisticated volume that generates real fee revenue and token ecosystem health. Market making — the continuous provision of bid and ask quotes across multiple price levels to absorb order flow — is the solution, but it requires specialized infrastructure that most teams and individual traders cannot build. For traders who want to provide liquidity and earn maker fees and ecosystem incentive rewards (points, token distributions), the barrier to entry is high: they need to build execution infrastructure, manage inventory risk, understand exchange-specific fee rebate programs, and monitor positions in real time across multiple venues.

The additional complexity is that perpetual DEXes compete aggressively with each other for liquidity providers, offering maker fee rebates, liquidity mining incentives, and points programs that can significantly augment or even dominate the economics of market making. Navigating these incentive structures — knowing which exchange offers the best net economics for which strategy at which time — is itself a full-time analytical task.

## Why This Problem Deserves a Company Now

The timing for Arbital is driven by the simultaneous maturation of perpetual DEX infrastructure and the intensification of liquidity competition among those exchanges. In 2021–2022, perp DEXes were nascent and operated with wide spreads, reflecting immature infrastructure and low competition for liquidity. By 2025–2026, the DEX perp market has reached sufficient scale that exchanges are spending meaningful resources on incentive programs to attract market makers, and the economic opportunity for a well-run market making operation is substantial and measurable. Aevo — where both Arbital founders built their careers — scaled from $1B to approximately $100B in cumulative volume in part because of sustained effort to attract systematic liquidity providers. Arbital's founders have both the domain knowledge of that scaling process and the direct relationships with the major KOL, agency, and HNW trading networks that represent the demand side of the market.

The "memes and stocks" expansion in Arbital's YC description reflects a second timing driver: the tokenization of real-world assets and the emergence of prediction market instruments that trade like perpetuals. These new instrument classes need market making infrastructure, and they will likely migrate to similar platforms as they mature.

## What Customers Did Before

Traders and small funds that wanted to participate in perpetual DEX market making before Arbital faced two unattractive options. The first was to build their own execution infrastructure from scratch: low-latency order routing, position monitoring, inventory risk management, fee optimization logic, and integration with each DEX's specific API. For the typical HNW trader or small prop desk, this represents months of engineering work and ongoing maintenance overhead — a prohibitive cost relative to the capital being deployed. The second option was to use rudimentary bot frameworks (Hummingbot being the most prominent example) that provided a general-purpose foundation but required deep customization to function effectively on specific venues and lacked the sophisticated risk management, stealth execution, and fee-aware routing that professional market making demands. The result was that systematic, well-managed market making on perp DEXes was effectively only accessible to well-funded professional trading firms with dedicated engineering teams — a high barrier that Arbital is explicitly dismantling.

## Product Mechanics

Arbital provides a configurable market making engine that deploys systematic strategies across perpetual DEXes without requiring users to build infrastructure. The core configuration interface allows users to define execution mode (passive maker-only, aggressive, or hybrid), directional bias (net long or short inventory preference), inventory limits (maximum open position size), and loss thresholds (circuit breaker that halts trading when realized losses exceed a set amount). These parameters give users direct control over the risk profile of their market making strategy without needing to code the execution logic.

The engine integrates with multiple perpetual DEXes simultaneously, exploiting the ecosystem incentive programs — reduced maker fees, points multipliers, and volume-based rebates — by routing strategies to the venues offering the best net economics at any moment. Fee-aware execution means orders are placed exclusively as maker orders (avoiding taker fees), with volume-aware routing and spread management to optimize net P&L after all fee effects. The "stealth execution" feature randomizes order timing and uses adaptive quoting to reduce signaling — preventing other market participants from detecting and front-running the strategy's patterns. A real-time dashboard tracks live P&L, volume generated, and budget usage. The platform's landing page describes itself as a "trading terminal for perps, memes, and stocks," suggesting a planned expansion into tokenized equities and prediction market instruments, consistent with the YC description.

## Key Wedge and Differentiation

Arbital's most durable competitive advantage is the founding team's direct operational experience at Aevo, one of the most technically demanding perpetual DEX environments in the market. Vincent built and ran the backend and market-making infrastructure that powered Aevo as it scaled from $1B to $100B in volume, driving latency below 2ms at 100,000 events per second. He also built Aevo Degen — one of the first exchanges offering 1,000x leverage — from scratch. Steven personally onboarded 10,000+ traders during Aevo's scale-up and owns direct relationships with the major KOL networks, trading agencies, and HNW trader communities that represent Arbital's acquisition pipeline. This combination of technical depth and distribution network is genuinely difficult to replicate and represents a meaningful head start over any team building from scratch in this space.

## Customer Profile

Arbital's users fall into two segments. The first is systematic traders and small proprietary trading desks that have capital to deploy in market making but lack the engineering resources to build their own infrastructure — the most natural early adopter. The second is the broader community of crypto-native traders who understand DEX incentive programs and want to participate in market making for the fee and points income. The YC profile's disclosure of 2,400 traders and $1.2B in volume in seven months suggests strong early adoption from both segments. Evaluation is driven by ease of setup, P&L transparency, and the quality of the risk management controls — traders want to understand exactly what the bot is doing and be confident it will not blow up their account.

## Business Model and Pricing

Arbital's revenue model is not explicitly disclosed on the public website. The most likely models, given market norms in the market making infrastructure space, are: a percentage of profits generated (performance fee), a volume-based commission on trades executed through the platform, or a subscription model with usage-based components (inferred). Given the $300M/month trading volume, even a 1–2 basis point take rate on volume would generate $300,000–$600,000 per month in revenue — suggesting meaningful economic potential if the revenue model is volume-based. Alternatively, Arbital may currently be monetizing primarily through exchange referral fees and points farming, with a subscription or profit-sharing model coming later (inferred).

## Competitive Landscape

The closest direct competitor is Hummingbot, an open-source market making framework that is widely deployed but requires technical configuration and ongoing maintenance. 3Commas and Pionex offer retail-facing automated trading bots but are primarily focused on spot and simple DCA strategies rather than sophisticated perpetual DEX market making. Professional market making firms (Wintermute, GSR, Keyrock) compete for the same DEX liquidity provision opportunities, but they operate at institutional scale and would not serve the individual HNW trader segment. The most meaningful structural risk is that perpetual DEXes themselves build or white-label market making tools to attract liquidity — removing the need for an independent infrastructure provider. Hyperliquid, in particular, has shown willingness to build vertically integrated infrastructure.

## Expansion Path

Arbital's stated expansion into tokenized equities and meme tokens represents the natural product extension: as new instrument classes emerge on decentralized infrastructure, they require the same market making infrastructure that perps already need. The "social, mobile-first trading app" referenced in the YC profile suggests a more ambitious consumer-facing expansion — essentially becoming the trading terminal of record for crypto-native retail traders, where market making capabilities coexist with direct trading for personal accounts. This would transform Arbital from a B2B infrastructure play into a B2C trading product, a significant strategic pivot that would require different go-to-market and regulatory positioning.

## What Is Missing from Public Data

- Revenue model and current monetization specifics — how exactly does Arbital make money on $300M/month of volume?
- Breakdown of the 2,400 traders by segment (retail vs. systematic vs. institutional)
- Exchange relationships and whether Arbital has formal market maker agreements with DEXes that include fee rebates or token incentives
- Regulatory considerations — Singapore as a base implies MAS oversight for any activities that could be classified as financial services
- Token strategy, if any — whether Arbital plans to issue a token and how that would interact with the trading platform
- Gross margin and infrastructure costs at current volume

## Founder Interview Questions

1. You report $1.2B in volume from 2,400 traders in seven months — what is Arbital's actual revenue from that volume, and what is the revenue model (performance fee, volume commission, exchange referral, subscription)?
2. Perpetual DEXes are increasingly building their own market making tools and incentivizing in-house liquidity provision — how do you think about the risk that exchanges eliminate the need for an independent tool like Arbital?
3. The YC profile mentions a "social, mobile-first trading app" as part of the vision — is that a feature extension of the current product or a fundamentally different consumer product, and how does it relate to the market making infrastructure today?
4. Singapore is your operating base — have you encountered any regulatory scrutiny from MAS around the market making and trading infrastructure you are providing, and how are you thinking about compliance as volume grows?
5. Vincent built the infrastructure at Aevo that you are now essentially productizing — to what extent is Arbital's technical architecture based on what you built at Aevo, and what needed to be rebuilt for a multi-tenant SaaS context?
6. Your trader acquisition came substantially from Steven's existing network at Aevo — how scalable is that acquisition channel, and what does paid or self-serve acquisition look like beyond the initial network?
7. What is the retention curve for Arbital users — of the 2,400 traders who have traded through the platform, what percentage are still active today?
8. Hummingbot is a free, open-source alternative — what is the argument a sophisticated trader makes for paying Arbital rather than spinning up Hummingbot with custom scripts?
9. You are planning to add tokenized equities and meme tokens — what is the technical lift to support a new instrument class, and which of those expansions is closest to launch?
10. What happens to Arbital's business model if the perp DEX ecosystem consolidates significantly and three or four dominant venues emerge with their own in-house liquidity infrastructure?
