# FactIQ (factiq.com) — VC Analyst Investment Memo

**YC Batch:** W23
**Headquarters:** Singapore
**Category:** Financial Data Infrastructure / AI Data Layer / Investment Research Tools
**Team:** 3
**Website:** https://factiq.com/
**YC Partner:** Brad Flora
**Data Confidence:** Medium — strong product description and clear use case; limited public traction metrics; team has prior YC company history as Defog.ai

---

## The Industry Reality and Underlying Pain

Investment research depends on data. Every thesis about a company, a sector, or a macroeconomic trend rests on a chain of specific numbers: revenue growth rates, margin trends, employment levels, commodity prices, trade volumes, interest rate spreads, central bank policy rates, consumer sentiment indices. The analyst's job is not to know these numbers from memory — it is to assemble the right set of numbers, from the right sources, in the right time range, and reason about what they mean together.

The AI-driven transformation of investment research has created a new and acute bottleneck at exactly this point. Large language models are now capable enough to conduct sophisticated financial reasoning: identifying relevant indicators, building comparative analyses, testing hypotheses against historical data, and synthesizing complex multi-factor arguments. The limiting factor is no longer the reasoning capability — it is the data access. A model asked to analyze the impact of rising PPI on the margins of a US industrial company needs access to the actual PPI series, the company's gross margin history, their input cost disclosures, and ideally the employment data for their sector. Without these numbers, the model is reasoning with plausible-sounding approximations — which is the definition of a hallucination in a financial context.

The existing financial data infrastructure was built for humans writing code, not for AI agents querying in natural language. Bloomberg Terminal provides comprehensive data behind a proprietary query language that costs $25,000+ per year per seat. Refinitiv/LSEG is similar in cost and access model. Quandl and FRED provide excellent macro series but require programmatic API calls with specific query syntax. Company financials from SEC filings require either expensive third-party databases (Compustat, FactSet) or custom scraping pipelines. None of these systems are designed to be interrogated by an AI agent asking natural language questions about financial data.

The result is that AI agents used for investment research either hallucinate the numbers they need (confident but wrong), refuse to engage with quantitative questions (safe but useless), or require significant engineering work to connect to data sources (possible but slow).

---

## Why This Problem Deserves a Company, and Why Now

The market timing for FactIQ is driven by three intersecting shifts.

First, AI agents are actively being integrated into investment research workflows today. Hedge funds, asset managers, investment banks, and individual investors are using Claude, GPT-4, and Gemini for research tasks. The demand for accurate data access within these workflows is immediate. FactIQ is not building infrastructure for a future use case — it is building it for a use case that is already happening and frustrating practitioners daily.

Second, the existing data vendors are structurally unsuited to the AI agent market. Bloomberg's data model assumes a trained human analyst using a terminal. Its API, while extensive, was designed for programmatic access by developers, not for natural language queries by AI agents. The cost model ($25,000/year per seat) is incompatible with deployment as a background data layer for AI agent queries that might number in the hundreds per research session. A new data product built from the ground up for LLM query patterns — with natural language accessibility, response formatting, coverage breadth, and pricing that allows AI-scale query volumes — is what the market needs. Incumbents cannot easily build this without cannibalizing their existing pricing and distribution model.

Third, the Singapore and Asia angle addresses a genuine market gap. Asian equity markets — including India, China, Japan, South Korea, and Southeast Asia — are large, liquid, and globally relevant, yet high-quality, LLM-accessible data for Asian companies and economic series is harder to obtain than for US equivalents. FactIQ's stated coverage of 100M+ data series covering US and Asia, including sources like the RBI (Reserve Bank of India), IMF, and World Bank, addresses a real gap that US-centric data vendors have underserved.

The founders' prior company, Defog.ai — which built text-to-SQL infrastructure allowing AI agents to query structured databases accurately — is directly relevant technical ancestry for FactIQ. They have already solved the core technical problem of making AI agents accurately query structured data; FactIQ applies that infrastructure to financial data specifically and adds the data sourcing, cleaning, and standardization layer on top.

## What Customers Did Before

An investment analyst or AI researcher who needed accurate financial data for AI-assisted research had limited options:

1. **Bloomberg / Refinitiv Terminal.** Comprehensive data, but $25,000+/year per seat, not accessible to AI agents via natural language, and designed for individual human analysts. Even firms that have Bloomberg terminals cannot economically justify running AI agent queries through the API at research scale.

2. **FRED (St. Louis Fed) and similar free macro sources.** Excellent for US macroeconomic series; limited company-level data; Asian coverage sparse; requires programmatic API queries, not natural language; no integration layer for AI agents.

3. **Yahoo Finance / free scraped sources.** Incomplete, frequently unreliable (particularly for historical data and non-US companies), no standardization across sources, no data quality guarantees.

4. **Quandl / Nasdaq Data Link / Alpha Vantage.** Better programmatic access than free sources; stronger for commodity and macro data than company financials; still requires coded queries; Asia coverage limited; no native AI agent integration.

5. **Building a custom data pipeline.** Quantitatively sophisticated funds and fintechs sometimes build their own data infrastructure. This takes months to build, requires ongoing maintenance, and is prohibitively expensive for all but the largest organizations.

6. **Accepting inaccuracy.** The most common outcome for individual investors and smaller funds: use whatever data the LLM has in its training data, accept that it may be stale or wrong, and do not build workflows that depend on specific numbers.

---

## Product Mechanics

FactIQ provides a single unified financial data layer accessible to AI agents through natural language queries. The product has three layers:

**Data sourcing and standardization:** FactIQ sources data from company financials (earnings, income statements, balance sheets, cash flow statements), market prices (equities, fixed income, commodities, currencies), economic series (central bank data from BLS, BEA, Census, RBI, IMF, World Bank, and more), and satellite imagery (for economic activity estimation). The sourcing, cleaning, normalization, and standardization work is the data infrastructure moat that takes time to build and is difficult to replicate quickly.

**100M+ data series:** The scale of coverage is a key differentiator. A data product covering 10,000 series is useful for specific use cases; one covering 100M series can handle the broad cross-asset, cross-geography queries that real investment research requires. A margin question about a semiconductor company leads to a commodity question about chip-making materials, which leads to a labor market question about semiconductor manufacturing regions — FactIQ's breadth allows an AI agent to follow that chain without hitting a coverage gap.

**AI-native query interface:** The product is designed to be "absurdly obvious for any AI agent to accurately query." This reflects a specific technical philosophy inherited from Defog.ai: the query interface is designed so that an AI agent asking a natural language question about financial data can reliably retrieve the correct data series without hallucinating the numbers. The Claude plugin integration means the integration requires no custom engineering from the customer.

**Pricing tiers:**
- **Free:** Global macro, company, and market data at no cost. Seeds usage and creates a developer community.
- **Research:** Five years of premium intelligence for active individual research.
- **Institutional:** Broadest coverage, 10+ years of history, organizational pricing with no per-seat fees. The no-per-seat-fee model removes a friction point for enterprise adoption — a fund can deploy FactIQ across its entire research team without negotiating per-analyst licenses.

---

## Key Wedge: AI-Native Financial Data at Research Scale

The core insight that distinguishes FactIQ from incumbent data vendors is a principle of design, not a feature. Bloomberg and Refinitiv were designed for terminal users querying one time series at a time, with training and discipline to interpret results correctly. FactIQ is designed for AI agents querying across many series simultaneously, with data formatted and documented so that the AI can correctly interpret results without human guidance.

This design principle manifests in several specific ways: natural language query support that maps to specific data series without hallucination, coverage breadth over depth (better to have 100M accessible series than 1M with exhaustive depth), standardized naming conventions that LLMs can reason about, and pricing that allows query volumes appropriate for AI agent use.

The Claude plugin distribution is a powerful wedge. Claude has millions of active users, many using it for professional research including financial analysis. FactIQ embedded in Claude means every Claude user who does investment research is a potential customer, without FactIQ needing to build their own distribution.

The Defog.ai lineage — a successful YC W23 company that built text-to-SQL for AI agents — means the founders have already solved the hard technical problem of reliable AI-to-database querying.

## Customer Profile

**Individual investors:** Active stock investors, options traders, and macro-focused retail investors using AI tools for research. The Free tier acquires this segment; conversion to Research happens when they need more history or coverage.

**Investment analysts at funds:** Analysts at hedge funds, long-only funds, and multi-family offices integrating AI into their research process. These users need breadth of coverage, accuracy, and the ability to trace every number to its source.

**Quantitative researchers and data scientists:** Quants building AI-assisted research pipelines who need programmatic data access at scale. These are the power users who drive Institutional tier adoption.

**AI product builders:** Developers building investment research products, trading tools, and financial analysis features who need a financial data API that works reliably with AI agents.

**Institutional buy-side:** Larger asset managers and sovereign wealth funds for whom the no-per-seat organizational pricing model is attractive for team-wide deployment.

---

## Business Model and Pricing

**Free tier:** Broad coverage of global macro, company, and market data at no cost. Seeds usage and creates a developer ecosystem.

**Research tier:** Individual subscription covering five years of premium intelligence. This segment is large and has demonstrated willingness to pay for data quality (Bloomberg consumer product at ~$2,000/year, Koyfin at ~$500/year).

**Institutional tier:** Organization-wide license with broadest coverage and 10+ years of history. No per-seat fees. A single institutional contract could represent $10,000-100,000/year depending on organization size. The no-per-seat model removes a friction point for enterprise adoption.

**Gross margin:** Data businesses have excellent gross margins once the sourcing and cleaning infrastructure is built. The marginal cost of serving an additional query is primarily compute and API costs, which scale favorably.

**Revenue model:** Recurring subscription revenue with strong retention characteristics — once an analyst or fund integrates FactIQ into their research workflow, switching is costly because it requires finding an alternative data source and revalidating every dependent workflow.

---

## Competitive Landscape

| Competitor | Type | Gap vs. FactIQ |
|---|---|---|
| Bloomberg Terminal | Comprehensive financial data | $25,000+/seat/year, not LLM-accessible, designed for human terminal use |
| Refinitiv / LSEG | Comprehensive financial data | Similar cost and access model to Bloomberg |
| Quandl / Nasdaq Data Link | Programmatic data access | Strong macro and commodity data; limited company financials; no natural language interface |
| Alpha Vantage | Market data API | Primarily US equity focus; no natural language interface; limited macro coverage |
| AlphaSense | NLP on earnings documents | Document search and analysis, not structured data series querying |
| Intrinio / Polygon | Raw financial data APIs | Developer-facing, no natural language interface, requires code integration |
| Koyfin | Financial analysis platform | Human-facing interface, not AI agent integration |
| FRED (Federal Reserve) | Free macro series | US-centric, no company financials, no natural language interface |

The key competitive observation is that no current competitor is purpose-built for the AI agent use case. Every incumbent was built for a different distribution model and is retrofitting AI compatibility. FactIQ is designed from the first line of code to be the financial data layer for AI agents.

## What Is Missing from Public Data

- **Revenue and user count** — no public traction metrics. The company has been operating since W23 (early 2023); understanding whether it has found PMF is not possible from public data alone.
- **The Defog.ai evolution** — the YC launch is listed as Defog.ai but the current product is FactIQ focused on investment research data. Understanding what changed is important for assessing strategic focus.
- **Satellite imagery use cases** — mentioned in the company description but not elaborated. How developed is this capability, and who is using it?
- **Asia coverage specifics** — what is the depth and quality of Chinese, Japanese, Korean, and Southeast Asian coverage? This is a critical differentiator claim that requires validation.
- **Team depth** — 3 people maintaining 100M+ data series suggests either significant automation in the data pipeline or a smaller current dataset than the number implies.

---

## Expansion Path

**Phase 1 (current):** Establish the Claude plugin as the primary distribution channel. Convert free-tier individual investors and analysts to Research subscriptions. Land first Institutional contracts with quantitatively sophisticated asset managers in Asia (where the competitive gap vs. Bloomberg is largest).

**Phase 2:** Expand the plugin ecosystem beyond Claude — GPT, Gemini, and any other AI platforms with financial professional user bases. Each new AI platform integration multiplies distribution without requiring new product development.

**Phase 3:** Expand asset class coverage — real estate (REITs, property price series), private markets (venture capital funding data), digital assets (crypto market data, on-chain metrics). Each new asset class expands addressable market.

**Phase 4:** The institutional data product becomes the foundation for a financial AI agent platform. Rather than providing data to third-party AI agents, FactIQ builds its own research agents that autonomously produce investment research reports.

**Geographic expansion:** Deepen Asian coverage — particularly India, where the RBI data relationship suggests existing investment, and where domestic capital markets are growing rapidly and under-served by existing data infrastructure.

---

## Ten Founder Interview Questions

1. The YC launch page lists you as Defog.ai but you are now operating as FactIQ focused on investment research data. What happened between the Defog.ai launch and FactIQ? Is FactIQ a pivot, a rebrand, or a new product built on Defog.ai infrastructure?

2. You claim 100M+ data series. Walk me through the most complex data sourcing challenge you have solved — a series that was difficult to obtain, clean, or standardize. How do you keep these series current as primary sources change their formats or publication schedules?

3. The Claude plugin is your primary distribution channel. What does the conversion funnel look like — of Claude users who install the FactIQ plugin, what fraction convert to paid Research or Institutional tiers, and what is the average time from installation to first paid conversion?

4. You mention satellite imagery as a data source. Is this currently live in the product, and if so, what specific economic variables are you measuring from satellite data and who is using it?

5. Institutional customers need to trust that your data is accurate. What is your data quality assurance process? When a number in your database is wrong, how quickly do you detect and correct it?

6. Rishabh, your bio mentions bootstrapping a data API company to 100M+ monthly end users. What was that company, and what did you learn about scaling data infrastructure and pricing at consumer scale that you are applying to FactIQ?

7. The no-per-seat-fee model for Institutional is a deliberate choice. What is the competitive reasoning — are you specifically trying to undercut Bloomberg's per-terminal model, or is this more about reducing friction for team-wide deployment?

8. Asian financial data is notoriously difficult — Chinese company filings are in Mandarin, data quality from smaller markets is inconsistent. What is the actual quality of your Asian coverage relative to US, and where are the gaps?

9. At 3 people, you are maintaining 100M+ data series, building and maintaining an AI query interface, and running enterprise sales. What is automated vs. manual in your data pipeline, and what breaks first as query volume scales?

10. What does the investment research data market look like if OpenAI or Anthropic decides to license Bloomberg, Refinitiv, or Factset data directly and offer it natively within their AI products? How does FactIQ remain relevant if the AI platforms internalize the data layer?
