# attimet — VC Analyst Investment Memo

**YC Batch:** F24 | **Location:** San Francisco, CA | **Category:** Artificial Intelligence, Finance, Trading
**Team:** 3 (Kirthi Banothu, Xiaoyu Li - Co-founders) | **Founded:** 2024 | **Website:** attimet.com
**Data Confidence:** Low — No product description provided in YC profile (tagline: "we predict stuff"); no crawled website content available. Analysis relies entirely on founder backgrounds and minimal public signals.

---

## Industry Reality and Underlying Pain

Quantitative trading and financial prediction markets sit at the intersection of data infrastructure, statistical modeling, and execution latency — three domains where small advantages compound into significant outperformance. The problem space is intentionally opaque, given that alpha is zero-sum: an edge disclosed is an edge eroded. The markets targeted by firms like attimet — futures, equities, options, and crypto — are dominated by well-capitalized high-frequency trading shops and systematic hedge funds that have been building proprietary data pipelines and prediction infrastructure for decades.

The gap that startups can exploit typically falls into one of three categories: access to novel data sources that incumbents have not yet priced in, more efficient model architectures that extract signal from existing data better than prevailing approaches, or execution infrastructure that is faster or cheaper than what mid-tier participants currently have access to. The last two years have introduced a fourth category: generative AI and large language models applied to unstructured data sources (news, earnings calls, regulatory filings, satellite imagery) that require fundamentally different processing capabilities than traditional quant models.

The "we predict stuff" tagline is deliberately minimal and reveals almost nothing about the specific domain. However, given the founders' backgrounds in high-frequency trading at Optiver and DRW, the most likely focus (inference) is on short-to-medium-frequency prediction in liquid derivative markets, particularly index options and equity options where one founder was explicitly a market-maker. This is a market where microsecond-to-millisecond execution advantages matter enormously, but so does the quality of the underlying prediction signal.

## Why This Problem Deserves a Company Now

The enabling condition for a new quantitative prediction company in 2024 is the convergence of large language models with real-time financial data. Traditional quant models are built on structured numerical data — price, volume, order book state, macro indicators. The new generation of models can ingest and process unstructured text at scale, potentially extracting signals from earnings transcripts, social media sentiment, regulatory filings, and news events faster and more accurately than existing approaches.

The second enabling condition is the democratization of compute. Cloud GPU capacity has made it economically feasible for small teams to train and serve models at a scale that previously required the infrastructure investments of a Citadel or Two Sigma. A three-person team can now access compute resources sufficient to run meaningful prediction experiments. The talent quality of the founding team — specifically the combination of HFT experience at top-tier firms with machine learning research credentials from MIT and Midjourney — suggests they are building a model-driven approach that benefits from these capabilities.

The third condition is the post-2022 crypto market maturation, which created a generation of sophisticated derivative markets in digital assets that are substantially less efficient than their traditional finance equivalents. A team with both traditional and crypto trading experience is positioned to exploit inefficiencies in a market that established HFT shops are still learning to navigate.

## What Customers Did Before

The framing of "customers" is potentially misleading for attimet. If the company is operating as a proprietary trading firm — using its own capital to make predictions and capture alpha — there are no external customers. In that case, the relevant comparison is against existing HFT infrastructure: expensive co-located servers, custom FPGA-based order routing, and proprietary model development. The cost of building competitive HFT infrastructure from scratch is estimated in the tens of millions of dollars.

If attimet is instead building prediction tools or data products for external customers (hedge funds, asset managers, trading desks), then the prior state is manual fundamental analysis, Bloomberg terminal-based research, and subscription-based alternative data vendors (Quandl, Refinitiv, Second Measure). These alternatives are expensive ($20,000-$100,000 per year for premium alternative data subscriptions) and are lagged by hours to days from real-time events.

The YC description and tagline provide insufficient clarity to definitively determine which model attimet is pursuing.

## Product Mechanics

No product information is available from public sources. The YC profile contains no description beyond the tagline "we predict stuff," and the website was not crawled or is not publicly accessible. Based entirely on founder backgrounds (inference), the product likely involves real-time prediction models applied to financial market data, potentially using machine learning techniques derived from Peter Flo's work on LLM steering at MIT and his experience at Midjourney processing large-scale unstructured data. Kirthi Banothu's background in low-latency trading systems at Optiver and DRW, combined with his sensor and ML work at Argo AI, suggests infrastructure-level capabilities in real-time data processing.

The combination of HFT execution knowledge and modern ML research credentials is rare and potentially very valuable — these are skills that rarely exist in the same small team.

## Key Wedge and Differentiation

If attimet is a prop trading firm, the wedge is novel prediction capability (better models, better data, faster inference) that generates alpha in liquid markets. If it is a data or prediction service, the wedge is likely prediction quality or latency advantages versus existing alternatives. The specific nature of the differentiation is entirely opaque from public data.

What can be inferred from the founder team is that the relevant differentiation is likely in the intersection of low-latency systems engineering (Banothu) and model quality (Li, Flo). Xiaoyu Li's experience as an index and equity options market-maker at Optiver provides specific domain expertise in pricing and hedging complex derivatives — understanding where the market is systematically mispriced is a prerequisite for building a prediction product that captures those inefficiencies.

## Customer Profile

Indeterminate from public data. If proprietary trading: no external customers; investors would be the relevant audience. If B2B prediction product: hedge funds, systematic trading desks at banks, and sophisticated family offices would be the target customers. The buyer in that case would be a chief investment officer or head of quantitative research, with evaluation driven by backtested and live trading performance relative to existing tools.

## Business Model and Pricing

Business model is entirely unknown from public data. Proprietary trading firms operate on the spread between their prediction accuracy and market prices. B2B prediction services typically charge subscription fees, performance-based fees (a percentage of alpha generated), or some combination. Without any public product information, no informed inference is possible beyond noting that the financial services industry supports very high willingness to pay for genuine edge — sophisticated hedge funds routinely pay millions of dollars per year for alternative data that generates even marginal improvements in prediction accuracy.

## Competitive Landscape

Proprietary trading competition comes from Optiver, DRW, Citadel Securities, Jane Street, and dozens of other well-capitalized HFT shops. Prediction data services compete with Two Sigma's Venn platform, Quandl (now Nasdaq Data Link), Bloomberg, FactSet, and specialized alternative data vendors. The common thread across all competitors is that the incumbents have enormous capital advantages — they can spend more on data, compute, and talent than a three-person startup. The only viable competitive angle for attimet is a specific model or data insight that the incumbents have not yet developed, which requires either novel research or unique data access.

## Expansion Path

If the company establishes a prediction capability that outperforms in one asset class or market regime, the natural expansion is to apply the same methodology to adjacent markets: from equity options to rates derivatives, from US markets to European or Asian equivalents, or from liquid exchange-traded instruments to less liquid OTC instruments where information advantages are more durable. If the company is building a B2B product, expansion would follow the standard enterprise sales playbook: land with one asset class at one large fund, expand to other desks and eventually to other firms.

## What Is Missing from Public Data

Nearly everything is missing. There is no product description, no website content, no published research, no customer information, and no indication of the specific market segment or business model. The YC profile description is simply null, and the tagline "we predict stuff" is intentionally uninformative. This level of opacity is unusual even for early-stage financial services companies. It may indicate that the founders are building something that operates in regulatory grey areas (proprietary trading as a startup can trigger broker-dealer registration requirements), or simply that they are being strategically opaque to protect their approach.

## Founder Interview Questions

1. Is attimet a proprietary trading firm, a B2B data or prediction product, or some hybrid — and if B2B, who is the target customer and what does the product look like?
2. What specific market or asset class is the primary focus — equities, equity options, futures, crypto, or something else?
3. What is the core prediction technique — statistical ML, LLM-based signal extraction from unstructured data, or something else entirely?
4. Given your backgrounds at Optiver and DRW, what is the specific edge you are building that the HFT incumbents do not already have or cannot easily replicate?
5. How are you thinking about the regulatory structure — are you registered as a broker-dealer, trading as an exempt proprietary firm, or operating through a different structure?
6. Peter Flo's background is in LLM steering research and large-scale image moderation at Midjourney — how does that translate to financial prediction?
7. What is the target Sharpe ratio or information coefficient you are aiming for, and how does your current backtested performance compare to that target?
8. Are you using your own capital, external capital, or no capital at all (pure prediction service) at this stage?
9. What data inputs are you working with that are novel relative to what established quant funds already use?
10. What does success look like in 18 months — a specific AUM or revenue target, a live trading track record, or a signed enterprise customer?
