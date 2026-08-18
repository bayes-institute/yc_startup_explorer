# OneChronos -- VC Investment Memo

**Batch:** S16 | **Status:** Active | **Location:** New York City, NY
**Founders:** Stephen Johnson, Kelly Littlepage
**Team Size:** 35 | **Founded:** ~2016
**YC Partner:** Jared Friedman

---

## 1. Industry Reality and Underlying Pain

Institutional equity trading in the US operates across a fragmented landscape of approximately 50+ registered trading venues -- exchanges, dark pools, and Alternative Trading Systems (ATSs) -- with order matching mechanisms that have changed little since the 1990s. The dominant paradigm is the continuous limit order book: orders are matched on a first-come, first-served basis by price, with time priority as the tiebreaker. This mechanism was designed for a world where execution speed was the dominant constraint. In 2026, high-frequency traders have exploited time-priority matching to extract adverse selection from institutional order flow at scale, and the gap between what institutional traders need to accomplish (minimize market impact while achieving complex multi-leg execution objectives) and what venues offer (fast, simple order matching) has never been wider.

Institutional traders -- asset managers, hedge funds, pension funds -- have developed increasingly sophisticated algorithmic execution strategies to work around venue limitations, but these algorithms operate within a market structure not designed for them. Voice trading between institutional desks solves this problem for large blocks but is slow, non-scalable, and creates information leakage risk.

## 2. Why This Problem Deserves a Company Now

Three factors converged to make OneChronos's market timing viable: (1) Computational economics -- the combinatorial auction algorithms at the heart of Smart Markets require solving complex optimization problems in milliseconds; improvements in hardware and algorithm design made this feasible at financial market speed and scale for the first time in the 2015-2020 timeframe; (2) Academic validation -- the 2020 Nobel Prize in Economic Sciences awarded to Paul Milgrom and Robert Wilson for auction theory directly validated the combinatorial auction mechanisms that OneChronos employs, providing regulatory and institutional credibility; (3) Market structure fatigue -- institutional participants have grown increasingly frustrated with lit market fragmentation, HFT adverse selection in dark pools, and the failure of existing ATSs to deliver meaningful price improvement.

The regulatory environment is also supportive: SEC scrutiny of payment for order flow (PFOF) and the broader market structure reform agenda has created political will for innovation in how orders are matched.

## 3. What Customers Did Before

Institutional equity desks used a combination of: (1) lit exchange order books (NYSE, Nasdaq) -- efficient price discovery but significant market impact for large orders; (2) dark pools (IEX, Virtu MatchIt, Goldman Sigma X, Morgan Stanley MS Pool) -- reduced market impact but poor price improvement and liquidity uncertainty; (3) block trading networks (Liquidnet, BIDS Trading) -- designed for large block matching but limited to willing sellers at specific price levels; (4) algorithmic execution (VWAP, IS strategies from bulge bracket and agency brokers) -- sophisticated but cannot express complex conditional logic; (5) voice trading -- allows full expression of trading intent but is slow, expensive, and creates information leakage risk. No existing mechanism allowed an institutional trader to electronically express a complex, conditional trading preference and have that preference matched optimally against counterparties with complementary objectives.

## 4. Product Mechanics

OneChronos operates as a registered US equities ATS (Alternative Trading System), regulated by FINRA and the SEC. The core innovation is Expressive Bidding -- a mechanism that allows market participants to submit orders expressing complex, conditional trading preferences, not just price and quantity. These preferences are matched using combinatorial auction techniques: a mathematical optimization engine that finds the set of matches that maximizes total surplus across all submitted orders simultaneously, rather than matching orders one at a time.

The auction runs periodically (not continuously), accumulates orders with their full expressed preferences, solves the optimization problem, and executes the matched set. This Smart Market structure eliminates time-priority racing (HFT firms have no advantage from being first to submit an order evaluated in a batch), allows expression of complex conditional logic, and generates outcomes -- price improvement, liquidity, trade size -- that traditional order-matching cannot achieve.

OneChronos offers brokers a mechanism to enhance existing algorithms (VWAP, IS, liquidity-seeking, multi-objective execution) by adding Expressive Bidding as an additional routing destination. A notable recent development (July 2025): OneChronos partnered with Auctionomics to launch a GPU compute market using the same combinatorial auction mechanism.

## 5. Key Wedge and Differentiation

OneChronos's structural differentiation is the Expressive Bidding mechanism itself -- no other registered ATS or exchange offers comparable order expressiveness combined with combinatorial optimization matching. This is patentable intellectual property, and the regulatory barrier to launching a competing ATS (SEC registration, FINRA membership, systems testing, broker-dealer connectivity) is high enough to provide meaningful lead time. The Nobel Prize imprimatur on the underlying mechanism is a powerful sales tool with institutional customers who need to justify routing decisions to compliance and investment committees. The wedge with brokers -- offering Expressive Bidding as an enhancement to existing algorithms rather than a replacement -- reduces adoption friction significantly.

## 6. Customer Profile

Primary customers are institutional investors accessing the venue through their broker-dealers: asset managers (long-only and hedge funds), pension funds, and sovereign wealth funds with large equity orders where market impact and execution quality matter. The immediate sales relationship is with the broker-dealers (bulge bracket and agency brokers) who must integrate OneChronos as a routing destination in their algorithms. The typical use case is large institutional orders (100,000+ shares, $5M+ notional) where the execution quality difference between a traditional dark pool and an optimized Smart Market is material.

## 7. Business Model and Pricing

ATSs typically earn revenue through maker/taker or flat per-share transaction fees on matched volume. OneChronos's exact fee schedule is not public but would be competitive with dark pool pricing (typically $0.0010-$0.0025 per share for institutional dark pools). At institutional order sizes and volumes, even small per-share fees generate significant revenue. The key metric is matched volume -- the ATS only earns on trades that execute, creating strong alignment between venue quality and revenue. The GPU compute auction market may represent a second revenue stream and proof of concept for licensing Smart Market infrastructure in other asset classes.

## 8. Competitive Landscape

**Dark pools and ATSs:** IEX (known for speed bump/fairness), Liquidnet (block trading), BIDS Trading (block), Virtu MatchIt, Goldman Sigma X, Morgan Stanley MS Pool, JPMorgan JPMX -- the top dark pools collectively handle substantial institutional flow, but all use conventional order-matching mechanisms.

**Exchange innovation:** IEX's D-Limit order type and other exchange-level innovations have addressed some HFT adverse selection concerns but have not introduced Expressive Bidding.

**Regulatory moat:** Maintaining an ATS registration and FINRA membership creates a substantial barrier to entry for new competitors. The decade-long track record of operating a regulated venue is itself a competitive asset -- institutional compliance teams are deeply risk-averse about routing to unproven venues.

**Competitive risk:** If a large exchange (Nasdaq, NYSE) or a dominant dark pool operator (Goldman, JPMorgan) decides to implement combinatorial auction matching, they would have significant distribution advantages. The patent portfolio and first-mover market share are the primary defenses.

## 9. Expansion Path

Near-term: deepen institutional broker-dealer connectivity, grow matched volume in US equities, and expand Expressive Bidding order type coverage (options, ETFs, fixed income). The 6 active job postings suggest active team scaling, likely in technology and business development.

Medium-term: the GPU compute auction market is the most interesting expansion signal. If combinatorial auctions prove effective in allocating GPU compute resources -- a market characterized by complex, conditional demand (I need 100 A100s from 3am-6am, only if I can get them all simultaneously) -- the opportunity is enormous. Datacenter compute, cloud spot market optimization, and spectrum allocation are all markets where Expressive Bidding has theoretical advantages.

Long-term: OneChronos becomes a market design and operation company, not solely a US equities ATS. The core intellectual property could be licensed or deployed in derivatives, fixed income, foreign exchange, commodities, and digital assets.

## 10. What Is Missing from Public Data

- Matched volume data -- what is the actual trading volume on the OneChronos ATS, and how has it grown? This is the single most important indicator of product-market fit for a trading venue.
- Broker-dealer connectivity -- which brokers are currently routing flow to OneChronos?
- Revenue and growth trajectory -- as a regulated financial entity, some financial data may be available through FINRA/SEC filings, but public data is sparse.
- The GPU compute market details -- what is the mechanism design, who are the buyers and sellers, and is this live or still in development as of July 2025?
- Founder backgrounds in detail -- Stephen Johnson and Kelly Littlepage have limited public profiles; understanding their specific backgrounds in finance, technology, and auction theory is important for assessing team-market fit.
- Whether the company has been profitable or continues to require external capital -- S16 is a nearly decade-old company; the long gestation period for ATS businesses means the capital efficiency story is unusual.

## 11. Founder Interview Questions

1. You have been operating since S16 -- nearly a decade. What did the journey from idea to operating ATS look like, and what was the single hardest moment that almost killed the company?
2. Matched volume is the lifeblood of an ATS. What is your current average daily matched volume, how has it grown over the last 12 months, and what are the milestones you are targeting?
3. The Nobel Prize validation is a powerful narrative, but institutional investors are notoriously conservative about routing decisions. How do you break through compliance and execution committee skepticism to get a new broker to add OneChronos as a routing destination?
4. The GPU compute market with Auctionomics is a fascinating expansion. What was the genesis of that partnership, and what does the market design look like -- who are the buyers, who are the sellers, and how does the combinatorial auction mechanism address the specific dynamics of GPU spot markets?
5. If Goldman Sachs or Nasdaq decided to build a competing combinatorial auction ATS tomorrow, how long would it take them to get operational, and what is your sustainable competitive moat beyond first-mover and patent protection?
6. An ATS has a classic chicken-and-egg problem: liquidity attracts liquidity, but you need liquidity to attract liquidity. How did you solve this at launch, and are there any structural mechanisms you use to bootstrap liquidity in the early days of a new order type or market segment?
7. What is the Expressive Bidding order type that has been most adopted in production, and what does the actual usage data reveal about how institutional traders are expressing their preferences?
8. What markets beyond equities and GPU compute do you believe are most amenable to Smart Market mechanisms, and what is your timeline for entering those markets?
9. The SEC has been active on market structure reform. How has the regulatory environment -- particularly discussions around PFOF, exchange fees, and ATS transparency -- affected OneChronos's competitive positioning?
10. You have 6 open job postings -- what roles are you hiring for, and what does the organizational build-out over the next 18 months look like? Are you primarily investing in technology, market development, or regulatory and compliance capabilities?
