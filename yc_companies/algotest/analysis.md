# AlgoTest -- VC Analyst Investment Memo

**YC Batch:** S22 | **Location:** Delhi, India | **Category:** Fintech, Trading Technology
**Team:** 40 | **Founded:** 2021 | **Website:** algotest.in
**Data Confidence:** Medium -- website crawled; India-specific market context well-documented

---

## Industry Reality and Underlying Pain

India has become one of the world's largest options trading markets by volume. The National Stock Exchange of India (NSE) regularly processes more options contracts per day than any other exchange in the world, driven by a retail trader base that has grown explosively since 2020. India options market has several structural features that make it uniquely attractive for retail algorithmic trading: weekly expiries on Nifty and Bank Nifty indices (creating frequent opportunities for short-dated strategies), high liquidity, and a regulatory environment that permits retail traders to trade futures and options with relatively low capital requirements.

The problem for retail traders is a severe information and tools asymmetry. Institutional traders and high-frequency trading (HFT) firms use proprietary systems built by teams of quantitative developers that can backtest strategies on years of historical data, simulate live market conditions, and execute orders automatically with microsecond latency. A retail trader who has an idea for an options strategy -- say, selling strangles on expiry day with specific entry and exit conditions -- has historically had no way to test that strategy on historical data, no way to paper trade it before risking capital, and no way to automate its execution during market hours without manually watching screens and placing orders.

The result is that retail traders either trade manually (making suboptimal decisions under stress, missing entries, and being unable to manage multiple positions simultaneously) or adopt strategies they have seen on social media without any quantitative validation of whether those strategies actually work. The financial consequences for under-tooled retail traders are severe: India capital market regulator SEBI has published data showing that approximately 90% of individual traders in F&O lose money.

## Why This Problem Deserves a Company Now

AlgoTest was founded in 2021 and participated in S22, at the precise inflection point where several conditions converged in the Indian retail trading market. First, the COVID-19 lockdown-era surge in retail trading: millions of new Indians opened demat accounts and began trading options for the first time, creating a large new cohort of retail traders who were sophisticated enough to think about systematic strategies but lacked professional tools. Second, the maturation of broker APIs: Zerodha, Upstox, Angel Broking, and other Indian discount brokers had built open APIs by 2020-2021 that allowed algorithmic trading systems to connect programmatically.

Third, the YC founder background is directly relevant: Raghav Malik started as an options market-maker in New York, then built low-latency trading software for Indian HFT firms. This is precisely the expertise needed to build a platform that replicates institutional-grade tools for retail traders. He understands both the strategies retail traders want to run and the technical infrastructure required to support them.

## What Customers Did Before

Retail algorithmic traders in India before AlgoTest had very limited options. Zerodha Streak offered simple strategy automation for Zerodha customers but was limited in its backtesting capability and strategy complexity. Opstra was a popular options analytics tool for visualization but not for systematic backtesting and automation. The alternative was to build custom solutions using Python with broker APIs -- requiring coding skills that most retail traders do not have. Many traders simply traded manually, relying on discretion and experience rather than systematic testing.

A significant portion of the market relied on Telegram channels and social media influencers who claimed to share profitable strategies -- a market with high noise, frequent fraud, and poor average outcomes for followers.

## Product Mechanics

AlgoTest is a no-code platform that enables retail traders to build, backtest, paper trade, and automate options strategies. A user defines a strategy using the AlgoTest visual interface -- selecting instruments (Nifty, Bank Nifty, individual stocks), entry and exit conditions, position sizing, and risk management rules. The platform then backtests the strategy against historical options data spanning multiple years, showing the trader what would have happened if they had traded that strategy historically.

The backtest results include key metrics: total returns, maximum drawdown, win rate, profit factor, and performance across different market regimes. Users can then paper trade the strategy in real market conditions without risking capital. Once satisfied, they can connect a broker account (60+ brokers integrated) and automate live execution. The free tier includes 25 backtests, with paid plans for additional capacity.

## Key Wedge and Differentiation

The key wedge is options-specific backtesting with India market data. Options backtesting is technically much harder than equity backtesting because it requires historical options price data (which is voluminous and expensive), proper handling of options Greeks and expiry, and simulation of realistic options execution (bid-ask spreads, liquidity at specific strikes). Most generic backtesting platforms either do not support options at all or do so with oversimplified assumptions that make backtest results unreliable.

AlgoTest India-specific focus is also a wedge: the platform is built around NSE instruments, expiry calendars, and the specific options market structure that Indian retail traders use. The 60+ broker integrations mean that a trader on almost any Indian discount broker platform can connect AlgoTest to automate execution -- eliminating the need to switch brokers to get algorithmic trading capability.

## Customer Profile

The user is an Indian retail trader who trades equity derivatives (primarily Nifty and Bank Nifty options) with some level of systematic or semi-systematic approach. This is a person who has been trading for at least 6-12 months, has some understanding of options strategies (strangles, iron condors, calendar spreads), and is motivated to improve consistency and remove emotion from trading decisions. The buyer and user are the same person. The community aspect is important: Indian retail trading has active online communities (NSEIndiaTrading subreddit, various Telegram groups, YouTube channels) where traders share strategies and tools.

## Business Model and Pricing

AlgoTest uses a freemium model. The free tier includes 25 backtests (a limited but meaningful trial that allows users to evaluate the platform). Paid plans likely offer unlimited or high-volume backtesting, additional features, and priority support. Pricing is not listed on the crawled website but comparable Indian fintech tools price in the range of INR 500-2000 per month (approximately USD 6-25), which is affordable for active traders. The broker integration model may also create opportunities for referral or revenue-sharing arrangements with brokers.

## Competitive Landscape

The primary competitors are Zerodha Streak (largest user base, integrated with Zerodha which has the largest broker market share in India), Tradetron (automated strategy execution), and Opstra (options analytics focused). AlgoTest differentiates primarily on backtesting quality -- the depth and accuracy of the historical options data and the realism of the simulation. Secondary competitors are global platforms like QuantConnect or Backtrader that can be adapted for Indian markets by sophisticated users who code in Python.

The competitive moat AlgoTest is building is the combination of data depth (accurate historical NSE options data spanning multiple years), strategy breadth (the range of conditions and rules that can be tested), and the community of users who share and validate strategies on the platform.

## Expansion Path

The immediate expansion is additional instruments (mid-cap and small-cap stocks, currency derivatives, commodity derivatives) and more sophisticated strategy types. An institutional product for smaller hedge funds or prop trading desks that want to systematize their India options trading would be a higher-ACV revenue stream. International markets are a longer-term opportunity: the model could replicate for other high-volume retail options markets (South Korea, Taiwan, and eventually US equity options).

## What Is Missing from Public Data

Key unknowns include: current paid user count and monthly recurring revenue, the quality and depth of the historical options data (the most critical technical differentiator), user retention and churn rate, and whether the platform has attracted any institutional or semi-institutional users beyond retail traders. The SEBI regulatory environment for algorithmic trading is evolving -- regulatory risk around retail algo trading authorization is an important unknown.

## Founder Interview Questions

1. What is your current paid user count and monthly recurring revenue, and what does the free-to-paid conversion rate look like?
2. The accuracy of backtesting depends entirely on historical options data quality -- where do you source your historical NSE options data, and how complete is it (bid/ask, volume, open interest across all strikes and expiries)?
3. SEBI has introduced algorithmic trading regulations that require risk management controls for automated orders -- how does AlgoTest comply with these requirements, and has regulatory scrutiny affected your growth?
4. Zerodha Streak is integrated into the largest broker platform and has a large user base -- what is your win rate against Streak when users evaluate both platforms, and what drives the choice?
5. What is the user retention rate month-over-month, and do users who automate strategies have significantly better retention than users who only backtest?
6. What does the distribution of user profitability look like for traders using AlgoTest strategies -- are your users beating the 90% loss rate that SEBI reports for F&O retail traders overall?
7. You have 40 team members -- what is the split between engineering, data, and business functions, and what is the cost structure?
8. Have you considered a marketplace model where profitable strategy creators can sell or license their strategies to other users, similar to what QuantConnect allows?
9. What is your international expansion roadmap -- are you considering other high-volume retail options markets like South Korea or Taiwan?
10. Raghav background in US options market-making and Indian HFT is very specific -- how has this shaped product decisions that a founder without that background would not have made?
