# Alt-X — VC Analyst Investment Memo

**YC Batch:** W26 | **Location:** Los Angeles, CA | **Category:** Fintech / Private Markets / AI Infrastructure
**Team:** 2 | **Founded:** 2025 | **Website:** https://alt-x.co/
**Data Confidence:** Low — Website did not yield substantive crawled content; relying primarily on company description and founder profiles. Very early stage.

---

## Industry Reality and Underlying Pain

Private markets have created trillions of dollars in wealth for founders, early employees, and early-stage investors — but that wealth is largely illiquid until a company IPOs or is acquired, events that now take 10-15 years on average for venture-backed companies. The median time to liquidity for a venture-backed startup employee who received equity in 2015 was over a decade; for employees who joined in 2019-2022, many are still waiting. This illiquidity has real consequences. Early employees and small investors who need capital for personal liquidity events (home purchases, life events, diversification) cannot access the value of their equity without either a formal company-level liquidity event or a secondary transaction, which is operationally complex and often legally constrained by right-of-first-refusal provisions, transfer restrictions, and company approval requirements.

The secondary market for venture-backed equity exists and has grown significantly — platforms like Forge, Nasdaq Private Market, Carta, and various broker-dealers facilitate secondary transactions — but it remains fundamentally inefficient. Price discovery is opaque because there is no continuous market with bid-ask spreads; transactions are one-off negotiated deals. Diligence is laborious because private company financials and cap tables are not publicly disclosed. Matching buyers and sellers is manual and relationship-driven. Legal execution is complex and expensive. Transaction costs (broker fees, legal fees, escrow) can run 5-10% of transaction value. The result is that secondary transactions happen primarily at the high end (transactions above $1-5M) because the fixed transaction costs make smaller transactions economically impractical.

## Why This Problem Deserves a Company Now

Alt-X's timing argument rests on two conditions. First, the AI-enabled automation of diligence and valuation is newly possible. The labor-intensive parts of a secondary transaction — reviewing cap table data, analyzing comparable company valuations, reviewing financial statements, identifying transfer restriction terms — can now be significantly automated with AI tools, reducing the fixed cost per transaction and making smaller transaction sizes economically viable. Second, the private market overhang from the 2019-2022 vintage is creating extraordinary supply-side pressure. Employees at companies that raised at peak valuations and have not yet IPO'd are increasingly seeking liquidity, and the traditional IPO window has remained constrained. This creates a demand-supply imbalance that a more efficient secondary market could address.

Founder Ryan Samadi's background at Citadel's commodities fund gives him direct experience with market-making and liquidity provision in complex asset classes — he has seen firsthand what functional price discovery looks like and what makes it work. Co-founder Michael Wachsman's infrastructure engineering background at Cornell and experience with investment team analysis tools grounds the technical implementation. The Stanford CS/AI background combined with Citadel quant investing suggests a quantitatively rigorous approach to valuation and matching.

## What Customers Did Before

The supply side (sellers — founders, employees, early investors) before Alt-X had limited options. Dedicated secondary brokers like Scenic Advisement, Industry Ventures, and SharesPost (now merged into Forge) would facilitate transactions, but minimums were high and fees were significant. Forge Global and Nasdaq Private Market provide liquidity for select pre-IPO companies but with limited breadth and high transaction friction. EquityZen and Stocklist address the smaller-end retail investor secondary market but are broker-dealer regulated with their own friction. For the demand side (buyers — accredited investors seeking exposure to pre-IPO companies), the alternatives were SPVs organized by AngelList syndicates, secondaries funds (which buy in bulk from employees), or direct relationships with company insiders. None of these provide efficient bilateral market discovery.

## Product Mechanics

Based on the company description (no website content was crawled), Alt-X is building an "AI-native liquidity layer" for private markets with an initial focus on venture-backed secondaries. The product appears to automate four functions: diligence (AI analysis of financial documents, cap table review, comparable company benchmarking), valuation (AI-generated fair market value estimates with uncertainty ranges), investor matching (connecting sellers with the most relevant buyers in the network based on investment thesis, stage preference, and sector), and transaction execution (standardized legal documentation and execution workflow). As of the company description, Alt-X has sourced over $1.5 million in transaction opportunities and assembled a network of 40 accredited investors representing hundreds of millions in investable assets.

The YC launch title — "AI Agents for Real Estate Underwriting & Financial Modeling" — suggests the company may have pivoted from or added a real estate underwriting angle to its initial private markets focus. This is notable and warrants clarification, as real estate underwriting and venture-backed secondaries are quite different markets requiring different expertise and regulatory positioning.

## Key Wedge and Differentiation

The core wedge is AI-driven automation of the transaction friction that makes private market secondary transactions expensive and slow today. If Alt-X can bring the all-in transaction cost (time + fees + complexity) below the threshold that currently gates out sub-$500K transactions, it unlocks a much larger addressable market: not just the $1-5M+ transactions that current platforms serve, but the $50K-$500K transactions from early employees and small angel investors who currently have no viable liquidity path. The network of 40 accredited investors is a starting two-sided market that gives the platform transaction capability at launch.

The founding team's credibility in quantitative finance (Citadel) and infrastructure engineering is the differentiation from other marketplace-style platforms: the ability to actually build rigorous valuation models and reliable transaction infrastructure, not just a listing directory.

## Customer Profile

The supply side customer (sellers) is founders, early employees, and early investors in venture-backed companies seeking liquidity. The most active supply-side segment is employees at late-stage companies (Series C and beyond) where valuations are established, transfer restrictions are manageable, and the gap between current equity value and near-term IPO is large enough to create urgent liquidity demand. The demand side customer (buyers) is accredited investors — family offices, high-net-worth individuals, and smaller institutional investors — seeking exposure to venture-backed companies at prices below where they would IPO. The company currently has 40 such accredited investors in its network. The platform is two-sided and requires critical mass on both sides to function as a marketplace.

## Business Model and Pricing

Pricing is not publicly disclosed. The standard model in secondary transaction platforms is a take-rate on completed transactions — typically 3-7% of transaction value split between buyer and seller sides (inference). At $1.5M in total sourced transaction opportunities, and assuming a take-rate of 5%, gross revenue potential from those transactions would be approximately $75,000 — a very early figure consistent with the company's age. A viable business model requires significantly higher transaction volume. Monthly platform fees or listing fees are alternative revenue models but less common in two-sided transaction markets.

## Competitive Landscape

The private market secondary space has established players that Alt-X must displace or differentiate from. Forge Global (went public via SPAC in 2022) is the largest dedicated private company secondary marketplace. Nasdaq Private Market handles secondaries for a specific set of high-profile companies. Carta (cap table management) has secondary transaction functionality for companies using its platform. EquityZen and Stocklist serve the retail-adjacent accredited investor end of the market. At the institutional level, dedicated secondaries funds (Coatue, Partners Group, Lexington Partners) buy large blocks from employees and investors rather than facilitating individual transactions. Alt-X's differentiation claim — AI automation reducing transaction friction — is compelling in theory, but the established players also have capital to invest in AI capabilities and have the advantage of existing deal flow and liquidity networks. The real estate underwriting angle noted in the YC launch title suggests the company may also be competing in PropTech underwriting tools, a different competitive landscape entirely.

## Expansion Path

The logical expansion from venture-backed secondaries is to other private asset classes: private credit secondaries, private equity fund secondaries (LP stakes), and eventually real assets (the real estate angle mentioned in the YC launch). Each adjacent market has the same fundamental structure — illiquid assets with long hold periods, fragmented price discovery, and manual transaction workflows — and the same AI-automation opportunity. Geographic expansion to European private markets (where secondary liquidity is even more constrained) is another dimension. As transaction volume grows, proprietary valuation data becomes a competitive moat: having the most transaction data for private company secondaries provides pricing accuracy advantages that new entrants cannot easily replicate.

## What Is Missing from Public Data

The website content was not successfully crawled, leaving significant gaps. The YC launch title mentions "AI Agents for Real Estate Underwriting and Financial Modeling" while the company description focuses on venture-backed secondaries — this discrepancy needs resolution; either the company has pivoted, is serving two markets, or the launch title is from a prior product iteration. Current deal flow, completed transaction count, and revenue are unknown. The regulatory positioning is critical but undisclosed — secondary transactions in venture-backed companies are securities transactions subject to SEC broker-dealer registration requirements; how Alt-X structures itself relative to those requirements (registered broker-dealer, working with a registered intermediary, exempt transaction structures) is essential information. The 40 investor network and $1.5M in sourced opportunities are small numbers — the conversion rate from sourced to completed transactions is unknown.

## Founder Interview Questions

1. Your YC launch title mentions "AI Agents for Real Estate Underwriting & Financial Modeling" but your company description focuses on venture-backed secondaries. Are these two separate products, a pivot, or were they related? What is the current primary focus?
2. Secondary transactions in venture-backed equity are securities transactions. Are you a registered broker-dealer, or are you working with a registered intermediary? How does your regulatory structure work?
3. You have sourced $1.5M in transaction opportunities and have 40 accredited investors. How many transactions have actually closed, and what was the total transaction volume?
4. The core value proposition is reducing transaction friction via AI automation. What specific parts of the diligence and execution process are you automating, and what does the human-in-the-loop look like for transactions that require judgment?
5. Forge Global, Carta, and Nasdaq Private Market have significant existing liquidity networks. Why would a seller or buyer choose Alt-X over these established platforms?
6. How do you handle right-of-first-refusal provisions and company transfer approval requirements, which are the main legal complexity in secondary transactions?
7. What is the take-rate or fee structure for completed transactions, and what is your average transaction size?
8. The supply of secondary transaction opportunities from employees and early investors is highly variable. During bull markets, employees wait for IPOs; during bear markets, companies restrict secondary transactions. How does your business model fare through market cycles?
9. With a team of 2, what is your current division of responsibilities and what is the priority order for your next hires?
10. What is your current monthly transaction volume run rate, and what milestone do you need to hit to raise a Series A?
