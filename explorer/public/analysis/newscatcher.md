# Investment Memo: NewsCatcher

**Batch:** S22 | **Founded:** 2021 | **Location:** Kyiv, Ukraine | **Team:** 22 | **Status:** Active

---

## 1. Industry Reality and Underlying Pain

The web is the world's largest real-time information repository, but it is fundamentally unstructured. Enterprise teams need to monitor events like regulatory actions, funding rounds, M&A activity, product launches, cybersecurity incidents, and corporate expansions across thousands of sources simultaneously. Traditional search engines optimize for click-through relevance, not recall completeness. A Google Search returns the top ten links; it tells you nothing about the ten thousand relevant pages you did not see. For long-list use cases where comprehensive coverage of a class of events is required, this is a fundamental architectural mismatch, not a product limitation.

Legacy news data vendors like Dow Jones Factiva, Bloomberg Terminal, and Refinitiv charge six-figure annual contracts, lock data into proprietary interfaces, and are not designed for programmatic consumption by AI pipelines. Open-source approaches such as RSS aggregators and manual scrapers fail on scale, freshness, entity normalization, and reliability. Enterprise teams either overpay for incomplete licensed data or build brittle internal scrapers that absorb significant engineering resources without delivering recall guarantees.

## 2. Why This Problem Deserves a Company Now

AI agents have become a genuine enterprise software layer. These agents need to query real-world state continuously, not rely on LLM training data frozen in time. RAG pipelines, competitive intelligence agents, regulatory compliance monitors, and financial risk detection systems all need a search primitive that returns structured datasets, not ranked HTML links. The LLM-native enterprise stack is being assembled right now, and the external world knowledge node in that stack is severely underserved by existing tools.

NewsCatcher is positioned at exactly that inflection point: a recall-first web search API designed for programmatic, agent-native consumption. The CatchAll product is a direct response to the limitation that no existing search API was architected with recall as the primary design goal. That gap exists because search engines were built to serve human browsers, not software agents that need complete datasets.

## 3. What Customers Did Before

Teams building real-world signal pipelines previously cobbled together: (a) licensed news feeds from Bloomberg, Refinitiv, or Factiva, expensive, siloed, non-developer-friendly, and covering only traditional news rather than the broader open web; (b) custom scrapers built and maintained internally, brittle and costly in engineering hours with no normalization or deduplication layer; (c) generic search APIs like SerpApi or Google Custom Search, optimized for top-ten relevance and architecturally unsuited for recall-first queries; (d) social listening tools like Brandwatch or Meltwater, focused on social media rather than structured event extraction from open web pages. None of these offered programmatic, structured, recall-first access to a comprehensive index of the open web at a price accessible to data teams rather than just trading desks.

## 4. Product Mechanics

NewsCatcher operates two primary products under a single data infrastructure.

**News API:** Continuously indexes 150,000+ news sources globally, refreshed in near real-time. Filterable by language, country, entity, topic, and source. Returns structured article data suitable for direct consumption by AI agents, analytics pipelines, and monitoring systems. The Entity Resolution layer ensures company and individual references are correctly disambiguated across sources and geographies.

**CatchAll (Recall-First Web Search API):** Takes a long-list query such as tracking all regulatory enforcement actions or all funding rounds in a sector, retrieves a large candidate set from a 2B+ page index, validates which pages actually match the query intent, deduplicates, and returns clean structured event records. Supports push delivery via webhooks for always-on monitoring with pay-per-result pricing. Claims 86% recall across 2B+ web pages. Integrates with Snowflake, Slack, and standard data stack components.

The underlying infrastructure is a proprietary global crawl and indexing network spanning 100+ countries, processing 100M+ data points daily with NLP and ML for event detection, at 99.99% claimed uptime.

## 5. Key Wedge and Differentiation

The recall metric is the architectural differentiation. Traditional search APIs optimize for precision: surface the most relevant k results. NewsCatcher optimizes for recall: do not miss any event that matches the query. These require entirely different indexing strategies, query engines, and validation layers. A competitor cannot retrofit a precision-optimized search API to achieve recall guarantees without rebuilding the underlying architecture.

The Entity Resolution capability reduces the downstream normalization burden that traditionally requires a dedicated data engineering step. The combination of structured output, entity disambiguation, and webhook-delivered streaming creates rising switching costs. Once an AI agent or analytics pipeline is trained on NewsCatcher's data schema and output format, migration requires refactoring every downstream consumer. The Ukraine-based engineering team provides a structural cost advantage on infrastructure and R&D expenditure relative to US-headquartered competitors.

## 6. Customer Profile

Primary buyers are data engineers, ML engineers, and product teams at: (a) financial services firms running alternative data pipelines for credit risk, equity research, ESG monitoring, or regulatory compliance; (b) enterprise SaaS companies building market intelligence or competitive monitoring features; (c) insurance and risk firms, where the CEO's prior background in aviation, energy, and space insurance underwriting suggests a beachhead vertical with genuine domain credibility; (d) AI agent platform companies needing real-world grounding data. Secondary buyers include government agencies and defense/security contractors requiring open-source intelligence feeds with structured output.

The free-tier API access supports a developer-led growth motion where data engineers trial the product individually before driving organizational adoption.

## 7. Business Model and Pricing

API-based consumption pricing, likely tiered by call volume or result count, supplemented by enterprise contracts for high-volume or high-SLA use cases. The CatchAll webhook model aligns cost with value delivered: customers pay only when relevant events are detected, compelling for compliance and risk monitoring use cases. Enterprise contracts in financial services typically range from $50K to $300K ARR for news and alternative data API vendors. The developer-friendly free tier enables bottom-up discovery and self-qualification, reducing enterprise sales cycle length.

Gross margins on data APIs are typically high (70-85%) after infrastructure costs, though the proprietary crawl infrastructure creates a capital-intensive floor relative to pure software businesses.

## 8. Competitive Landscape

Direct competitors include NewsAPI.org (small index, no recall guarantees, no enterprise-grade SLA), Diffbot (web data extraction with broader scope but less structured event focus), Aylien (acquired by Quantexi, NLP on news), and the GDELT Project (free but unstructured and not developer-consumable at scale). Generic search APIs including SerpApi, Brave Search API, and Google Custom Search are precision-optimized and architecturally unsuited for recall-first queries.

Indirect substitutes include Bloomberg Terminal and Refinitiv (orders of magnitude more expensive, not developer-native), internal scraping teams (slow to build, brittle, no normalization), and Perplexity or web-browsing LLMs (not structured, not programmatic, not scalable for agent pipelines). The most serious competitive threat is Google or Microsoft broadening their enterprise search APIs explicitly for AI agent consumption, but their incentive to enable arbitrary recall-first queries against the open web is structurally constrained by their core business models.

## 9. Expansion Path

Near-term: Deepen vertical-specific event taxonomies in financial services and insurance with pre-built structured schemas for credit downgrades, M&A announcements, regulatory enforcement actions, executive changes, and ESG incidents. These reduce integration time from weeks to hours and increase product stickiness.

Medium-term: Build a dataset marketplace layer selling pre-built structured event datasets directly to financial data consumers, data brokers, and enterprise data teams that prefer bulk data licensing over API consumption. This creates a second revenue stream with different margin characteristics.

Long-term: Become the de facto real-world grounding infrastructure for AI agent platforms. As enterprises deploy more agents that need to act on current events rather than historical training data, demand for a reliable, recall-first, structured web signal layer grows with every new agent deployment. Geographic expansion from the current 100+ country coverage toward comprehensive geopolitical and emerging market coverage supports government and defense contracts.

## 10. What Is Missing from Public Data

Pricing tiers are not public. Customer names and contract sizes are not disclosed. Revenue and growth trajectory are unknown. The exact methodology behind the 86% recall claim, including benchmark dataset composition, sample size, and validation methodology, is not explained publicly, making independent verification impossible. Details on infrastructure costs and gross margins are absent. The competitive durability of the recall architecture as LLMs gain native web-browsing capabilities is not addressed in public materials. The operational continuity impact of the ongoing conflict in Ukraine on the Kyiv engineering team is not publicly discussed.

## 11. Founder Interview Questions

1. How do you define and measure the 86% recall figure, what is the benchmark dataset, who validates it, how large is the sample, and how do you maintain that figure as the web grows and query types evolve?

2. What is your current ARR and monthly growth rate, and which customer verticals are converting from free to paid at the highest rate?

3. How do you defend against Google, Bing, or Brave expanding their enterprise search APIs with structured output and recall-first capabilities specifically for AI agent use cases?

4. With your engineering team primarily in Kyiv, how have operational continuity and talent retention been affected by the ongoing conflict, and what geographic redundancy have you built into the team and infrastructure?

5. What is the revenue split between the News API and the new CatchAll product, and which product shows higher net revenue retention at renewal?

6. How does your Entity Resolution layer work technically, is it a proprietary trained model, a rules-based disambiguation system, or a licensed third-party NLP service?

7. What is your average customer acquisition cost versus lifetime value, and what share of revenue comes from inbound developer-led conversion versus outbound enterprise sales?

8. As LLMs gain native real-time browsing capabilities, what is your thesis for why enterprises will continue to need a dedicated recall-first API rather than routing web queries through general-purpose AI with browsing?

9. What does your data licensing relationship with publishers look like, do you have content licensing agreements with sources or do you operate under standard crawl terms, and how does that affect your legal exposure in different jurisdictions?

10. What is the ideal Series A use of proceeds across product depth in specific verticals, go-to-market expansion, infrastructure scale, or international coverage, and what milestone does that funding unlock?