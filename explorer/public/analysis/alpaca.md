# Alpaca — VC Analyst Investment Memo

**YC Batch:** W19 | **Location:** San Francisco, CA | **Category:** Fintech / Developer Tools / API / Brokerage Infrastructure
**Team:** 150 (employees in 25 countries per about page; 250+ stated on about page) | **Founded:** 2015 | **Website:** https://alpaca.markets
**Data Confidence:** High — Website comprehensively crawled with product details, MCP server page, about-us page with company history, and multiple press articles; $320M total funding confirmed; 7M+ brokerage accounts opened disclosed on about page; 40+ countries stated.

---

## Industry Reality and Underlying Pain

Building a financial product that involves securities trading requires solving a regulatory and infrastructure problem that is genuinely hard: you need a broker-dealer license (which takes years to obtain, requires significant capital, and involves ongoing compliance obligations), clearing infrastructure connected to DTCC and FICC, a custody solution, a market data feed, and a compliant order management system. For a startup that wants to add investing as a feature — a neobank adding stock trading, a financial wellness app adding investment portfolios, a crypto exchange adding equities — building all of this from scratch is prohibitively expensive and slow.

Before the emergence of embedded finance infrastructure companies, a fintech startup that wanted to offer stock trading had two options: obtain their own broker-dealer license and build all the infrastructure themselves (minimum 2-3 years and $5-10M), or partner with a traditional broker-dealer via white-label agreement (expensive, slow, inflexible, often constrained to antiquated interfaces). Both options were poorly suited to developer-first fintech companies that wanted to iterate quickly and needed API-first access to trading functionality.

The pain for retail algorithmic traders is different but related. A quant trader or algorithmic trading enthusiast who wants to run automated strategies needs a brokerage that provides: commission-free execution (to make small-edge strategies viable), reliable API access with low latency (to execute strategies programmatically), sufficient market data for backtesting, and paper trading for strategy validation. Legacy brokerages (Interactive Brokers, TD Ameritrade) offered API access but were not designed for modern software development workflows — their APIs were often complex, their documentation poor, and their paper trading environments inadequate.

## Why This Problem Deserves a Company Now

Alpaca's founding in 2015 and its pivot from database/ML company to brokerage infrastructure API is a story of opportunity recognition from within: the founders were building financial data products and discovered the absence of a modern, developer-friendly API for securities trading. The W19 (Winter 2019) YC batch timing coincided with the zero-commission trading revolution (Robinhood had already established zero commission as the expectation) and the early wave of embedded fintech adoption.

The specific structural shift that opened the market was the consolidation of discount brokerages and the emergence of white-label clearing as a viable business model. As Robinhood demonstrated that commission-free trading was viable (through payment for order flow), the economics shifted to allow infrastructure providers like Alpaca to offer their Broker API to fintech companies who wanted to embed trading without building it themselves.

The more recent timing advantage is the rise of algorithmic trading by non-institutional investors and the emergence of AI trading tools. Alpaca's MCP (Model Context Protocol) server — allowing traders to execute trades through Claude, ChatGPT, Cursor, and other AI tools using natural language — is a genuinely first-mover position in AI-enabled retail trading infrastructure, launched in a period when MCP has become the standard protocol for AI tool integration.

## What Customers Did Before

For fintech companies wanting to offer trading, the pre-Alpaca options were: partner with Apex Clearing or DriveWealth for white-label brokerage infrastructure (both focused on different market segments and not API-first in the same way), build on top of Interactive Brokers' API (developer-hostile, minimum account requirements), or obtain their own broker-dealer license (the path taken by large fintechs willing to make the regulatory investment). None of these provided the developer experience that Alpaca offers — modern REST APIs, comprehensive SDK support across Python, Node, Go, and C#, and paper trading with realistic market simulation.

For algorithmic traders specifically, Interactive Brokers was the primary option, with a functional but notoriously complex API. Alpaca provided the same access to US equities in a dramatically more developer-friendly wrapper, with zero commissions and a modern interface.

## Product Mechanics

Alpaca operates two distinct but related products: the Trading API (for retail and institutional algorithmic traders) and the Broker API (for fintechs and financial institutions building embedded investing products).

The Trading API provides programmatic access to US stock and options trading with zero commissions (for standard retail order flow), paper trading with $100K in simulated funds, margin trading (up to 4X intraday, 2X overnight), and short selling. SDKs are available in Python, .NET/C#, Go, and Node.js. The API supports limit, market, stop, and bracket orders, fractional share trading, extended hours trading (24/5 as of recent product launches), and multi-leg options strategies (spreads, straddles, condors per the product launch page).

Recent product additions highlighted on the website include 24/5 trading (allowing international users to trade in their local time zones), Fully Paid Securities Lending (allowing customers to earn passive income on held securities), High-Yield Cash (competitive APY on uninvested USD with FDIC sweep coverage up to $2.5M), and OmniSub (sub-accounting ledger for omnibus clearing structures). These additions suggest an expanding financial services offering beyond pure trading execution.

The MCP Server is Alpaca's newest and most strategically interesting product. It allows any AI tool that supports MCP (Claude Desktop, Claude Mobile, ChatGPT, Cursor, VS Code Copilot, PyCharm AI) to connect to Alpaca's Trading API through natural language. A user can ask "analyze my portfolio P&L this week and buy 10 shares of NVDA if I have available buying power" and have the AI research, decide, and execute the trade in a single conversational flow. The MCP page emphasizes auditability (seeing every prompt, parameter, and order payload before execution) and paper trading support, which positions it for sophisticated traders who want AI assistance with oversight rather than fully autonomous AI trading.

Alpaca is a self-clearing broker: they are a member of DTCC, FICC, and OCC, which means they handle clearing and custody in-house rather than relying on a third-party clearing broker. This is a significant operational capability and competitive advantage: self-clearing provides better economics per transaction and allows more control over the customer experience and product development.

## Key Wedge and Differentiation

Alpaca's primary wedge was being the first modern, developer-first brokerage API for US equities. The combination of zero commissions, modern REST APIs, paper trading, and comprehensive SDKs was meaningfully better than alternatives in 2019 and has been extended and maintained since. The self-clearing capability (achieved over time — most API broker startups rely on third-party clearing) is a significant operational moat: it allows Alpaca to offer better economics to Broker API customers and to build product features (OmniSub, securities lending, high-yield cash) that depend on directly managing the custody and clearing layer.

The MCP server is a current first-mover advantage: Alpaca is the first regulated broker-dealer with a comprehensive MCP server integration, which positions it as the default financial execution layer for AI trading workflows. As AI tools become more common in trading and investment workflows, the broker that developers choose to integrate with AI tools will capture a disproportionate share of the algorithmic trading market.

The 61,000 monthly active developers (MAD) metric disclosed on the about page is a significant indicator: this represents the developer community that uses Alpaca's APIs, generates data for product development, and represents the pool of potential Broker API customers (developers who start with the Trading API for their own trading often build products on the Broker API when they launch fintech companies).

## Customer Profile

Alpaca serves two distinct customer segments with different profiles. The Trading API customer is an individual algorithmic trader, quant fund, or prop trading firm that runs automated strategies. This includes retail quants who want to automate personal strategies, small hedge funds and prop firms that need commission-free execution with API access, and developers who build and test trading algorithms. The Broker API customer is a fintech company or financial institution that wants to embed investing in their product — neobanks, personal finance apps, international fintechs that need a US-licensed clearing and custody partner. The disclosed metric of 7M+ brokerage accounts opened across 40+ countries through the Broker API suggests significant scale in the embedded fintech market.

## Business Model and Pricing

Alpaca generates revenue through several mechanisms. For the Trading API, the primary historical revenue mechanism has been payment for order flow (PFOF) — receiving compensation from market makers for directing retail order flow to them. The 1.5ms order processing time and the 99.99% uptime claim suggest a mature execution infrastructure. Additional revenue mechanisms include margin interest (on margin balances), securities lending fees (both from Fully Paid Lending, which is passed partially to customers, and from the repo market), high-yield cash spread (margin between the yield earned on deposited funds and the APY passed to customers), and fees from premium features like the Elite Smart Router.

For the Broker API, Alpaca likely charges a fee per brokerage account opened and/or a per-trade fee to the fintech company using the infrastructure.

The $320M in total disclosed funding (from Portage Ventures, Spark Capital, Tribe Capital, Unbound, Social Leverage, Horizons Ventures, SBI Group, and YC) suggests significant capital has been invested in building the regulatory and clearing infrastructure. At 250+ employees globally, annual expenses are substantial, making the path to profitability dependent on the revenue mix between high-volume PFOF revenue and higher-margin Broker API fees.

## Competitive Landscape

In the Trading API market, Interactive Brokers remains the most comprehensive alternative with global market access, options, futures, and forex. Alpaca is simpler and more developer-friendly but less comprehensive in market coverage. Tradier offers a similar API-first approach for US equities and options but with less developer community. Webull and Public are direct retail competitors but not API-first.

In the Broker API (embedded brokerage infrastructure) market, DriveWealth is the primary direct competitor — well-funded, global, and specifically focused on white-label brokerage for fintechs. Apex Clearing serves a similar market but through a more traditional institutional clearing model. Synapse (now defunct after bankruptcy) competed in the broader embedded finance market. International players like Saxo Bank serve the B2B brokerage market in European and Asian markets.

The MCP server is currently uncontested — no comparable regulated US broker-dealer has published a comparable MCP integration for AI tools, making Alpaca the de facto infrastructure for AI-driven retail trading at this moment.

## Expansion Path

From its current position as the leading API-first brokerage for algorithmic traders and embedded fintech, Alpaca's most natural expansions are: global securities access (the about page mentions "actively working on global stocks, index options, and more"), which would allow Broker API customers to offer international equities to their users; more sophisticated options capabilities (multi-leg options were recently launched, suggesting gradual expansion in this direction); institutional prime brokerage features for the hedge fund and prop firm segment; and deeper AI trading tools built on the MCP server foundation.

The OmniSub (sub-accounting) product suggests Alpaca is also building toward more complex fund administration and multi-account management capabilities that would serve fund managers and family offices.

## What Is Missing from Public Data

Revenue and profitability are not disclosed. The split between Trading API revenue and Broker API revenue is unknown, which matters for understanding margin profile (Broker API revenue is generally higher-margin than PFOF). The net revenue per active developer is not disclosed. The performance metrics of the MCP server (adoption rate, trade volume through MCP integrations) are not yet available given the product's recent launch. The number of Broker API customers (fintechs using the embedded brokerage) is not disclosed, only the aggregate 7M accounts across all of them.

## Founder Interview Questions

1. You have 7M+ brokerage accounts opened across 40+ countries through the Broker API — how many distinct fintech companies are using the Broker API, and what is the average account size and trading activity per customer?

2. Payment for order flow is under regulatory scrutiny in multiple jurisdictions — what is PFOF as a percentage of your revenue today, and what is your path to a sustainable revenue model if PFOF is restricted?

3. Your MCP Server is a genuinely first-mover position in AI trading infrastructure — what does adoption look like 3-6 months after launch, and which AI tools are driving the most trading volume?

4. Self-clearing (DTCC, FICC, OCC membership) is a major differentiator — what was the capital cost of achieving self-clearing status, and how does it change your unit economics versus when you were relying on third-party clearing?

5. DriveWealth serves a similar market for embedded brokerage — where do you win against them in competitive deals, and what is the primary reason a fintech chooses Alpaca over DriveWealth?

6. International expansion is mentioned as a roadmap item — what specific regulatory and licensing work is required to offer international securities through the Broker API, and what is your timeline?

7. The High-Yield Cash, Securities Lending, and 24/5 Trading products are recent launches — which of these is driving the most incremental revenue and account engagement, and how do they affect customer retention?

8. With 250+ employees and $320M in funding, what does your current monthly burn rate look like, and what is the timeline to profitability?

9. The 61,000 monthly active developers metric is interesting — what percentage of these eventually convert to paying Broker API customers, and what triggers that conversion?

10. Algorithmic trading through AI (the MCP server use case) raises regulatory questions about automated trading and market manipulation — how are you thinking about compliance and limits on AI-driven order flow through the MCP server?
