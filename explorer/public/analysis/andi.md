# Andi -- VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** Puerto Vallarta, Mexico | **Category:** AI, Search, Consumer, API
**Team:** 2 | **Founded:** 2021 | **Website:** https://AndiAI.com
**Data Confidence:** High -- website fully crawled including about page, pricing, and detailed product description

---

## Industry Reality and Underlying Pain

Web search is a product that most people use dozens of times per day, and it has been fundamentally broken in the same ways for at least a decade. Google search results are dominated by SEO-optimized content designed to rank rather than to inform: listicles that bury the answer in the fifth paragraph, affiliate-driven "best of" articles that are not independent reviews, and ads that are increasingly indistinguishable from organic results. Users have learned to ignore the top 3-4 results, scroll past the knowledge panel, and navigate to a Reddit thread or a Quora answer to get a real person's opinion.

The structural problem is that Google optimizes for ad revenue, which means maximizing page views and clicks. An AI system that gives you a direct, accurate answer in one response is bad for Google ad business -- it eliminates the clicks. This misalignment between Google's business model and user needs has been widely discussed but has not been resolved because Google has no incentive to resolve it. The privacy dimension compounds the problem: Google tracks searches, links them to user profiles, and monetizes that behavioral data through advertising. Users who are privacy-conscious have limited alternatives: DuckDuckGo provides marginally less tracking but the same link-based paradigm.

The pain is experienced differently by different user segments. Researchers need accurate answers with verifiable sources. Privacy advocates need a search engine that does not log their queries. Developers need clean, structured data from search that they can use programmatically. Gen-Z users are increasingly skeptical of ad-laden content and gravitating toward social search (TikTok, Instagram) even for factual queries. None of these segments is well-served by the current Google paradigm.

## Why This Problem Deserves a Company Now

The timing is driven by the emergence of LLMs capable of generating accurate, synthesized answers from multiple web sources rather than just returning a ranked list of links. Google, Perplexity, OpenAI (ChatGPT), and others all recognized this opportunity simultaneously in 2022-2023, creating a window of competitive disruption in a market that has been monopolized for 20+ years.

Andi was actually early to this space: the W22 batch was in early 2022, before ChatGPT launched in November 2022 and before the generative AI search wave began. This means Andi had roughly a year of head start in building an AI-native search engine with a privacy-first architecture. The specific timing advantage is that Andi built its own search index (Trantora) rather than relying on Google or Bing results, which provides independence from the incumbents and the ability to optimize for accuracy rather than SEO. PCMag recognized Andi as the best free AI search engine for three consecutive years through 2026.

## What Customers Did Before

Before Andi and the broader AI search wave, users had a handful of alternatives to Google: Bing (same paradigm, less market share), DuckDuckGo (privacy-focused but link-based), Brave Search (privacy-focused, building own index), and specialized academic search (Google Scholar, PubMed). None of these offered the answer-first, conversational interface that Andi provides.

The pre-product workaround was manual: Google search, open 5-10 tabs, read through multiple sources, mentally synthesize an answer, then check for credibility. For complex questions requiring synthesis across sources, this process could take 20-30 minutes of reading. The privacy workaround was using a VPN, deleting cookies, or using DuckDuckGo and accepting inferior results. Neither workaround addressed the fundamental link-first paradigm.

## Product Mechanics

Andi is powered by Trantora, its proprietary AI search index named after Asimov's Trantor planet and its Galactic Library. Trantora analyzes the meaning and credibility of web content at ingestion, scoring billions of pages before a user ever searches. Rather than matching keywords, it understands documents -- extracting facts, building a knowledge graph from top sources, and verifying information. This architecture is independent from Google and Bing results, which is a critical differentiator.

The user-facing product is a chat interface where queries produce synthesized answers with source attribution, plus traditional search results for deeper exploration. Key features include summarization (paste a URL to get a summary), explanation (simplify complex topics), and content generation from search results. The product is free with no account required, no ads, and no tracking. An API (Andi AI Search API) is available for developers and AI agents, priced per request with enterprise volume tiers. Andi Plus (a paid tier for consumers) is described as coming soon as of the crawl date. The product claims 87% accuracy on the SearchBench independent benchmark, beating Google (71%), ChatGPT (62%), and Perplexity (59%).

## Key Wedge and Differentiation

Andi's key wedge is the proprietary Trantora index, built independently of Google and Bing. This means Andi results are not downstream of the same SEO-gamed ranking signals that both Google and most AI search engines (which use Bing results as their web layer) rely on. The accuracy claim -- 87% on SearchBench versus 71% for Google -- is backed by a named independent benchmark, which is a credibility differentiator versus Perplexity and others making accuracy claims without benchmark citations.

The secondary differentiator is the privacy architecture: no logging, no tracking, no third-party data sharing. This is not merely a policy claim but an architectural one -- without an ad-supported business model, Andi has no economic incentive to collect and monetize user data. For privacy-conscious users (an increasingly large segment following years of data breach headlines), this is a meaningful differentiator. The tertiary differentiator is the developer API: by providing clean, structured web intelligence to developers and AI agents, Andi targets a B2B revenue stream that is not reliant on consumer monetization.

## Customer Profile

Andi has three distinct user segments described on the website. Researchers use Andi for no-ad, no-tracking information retrieval with high accuracy. Privacy advocates use Andi specifically for its non-logging architecture. Developers use Andi for its search API to power applications and AI agents with web intelligence. The free consumer product serves all three segments. The paid API serves developers and enterprises.

As a two-person team, the product has scaled remarkably through product-led growth rather than sales. The consumer monetization (Andi Plus) is described as "coming soon" as of the crawl date, suggesting the company has prioritized growth over monetization to date. The developer API is the current paid product, with a $5 free credit for individual developers and enterprise volume pricing for high-volume use cases.

## Business Model and Pricing

Andi operates a freemium model with two revenue streams. The consumer product (Andi Search) is free with no account required -- the monetization path here is the planned Andi Plus paid tier, which is not yet launched (details not available). The developer revenue stream (Andi AI Search API) has a tiered pricing model: a Developer tier with $5 free credit and pay-as-you-go pricing, a Team tier (pricing not specified in crawled content), and an Enterprise tier with custom volume pricing, unlimited API keys, custom rate limits, and zero data retention.

The business model challenge is that consumer search monetization without ads requires either subscription revenue (which has proven difficult to drive at scale -- people are accustomed to free search) or API monetization from developers. The API path is more promising for unit economics: developers building applications that query search thousands of times per day are volume customers with clear ROI calculations for paying for API access. Backed by Y Combinator, Gaingels, and Goodwater Capital.

## Competitive Landscape

The AI search landscape is crowded. Perplexity is the most prominent funded competitor, having raised hundreds of millions of dollars at multi-billion valuations. You.com, Brave Search, Phind (developer-focused), and Kagi (subscription-based, no ads) all occupy related positions. Google Search Generative Experience (SGE) and Microsoft Bing Copilot represent the incumbent AI search responses. OpenAI has SearchGPT.

Andi's differentiation versus Perplexity: Perplexity relies on Bing for its web layer and has been criticized for citation accuracy issues. Andi uses its own Trantora index and claims higher accuracy on independent benchmarks. Andi versus Kagi: both are subscription/non-ad models with privacy focus, but Kagi charges a subscription for search access while Andi is free. Andi versus Brave: both build independent indexes, but Brave is primarily a browser-based product while Andi is search-first. The two-person team size is a significant disadvantage in a capital-intensive race to index the web.

## Expansion Path

The primary expansion lever is launching Andi Plus (the consumer paid tier) and converting the existing user base to subscribers. If even 1-2% of regular users pay $5-10/month, the economics would be meaningful. The secondary expansion is growing the developer API business -- as AI agents proliferate, the need for reliable web intelligence APIs grows with it. Agentic AI systems that need to query web information at scale are the fastest-growing customer segment for search API products.

A third vector is building vertical-specific search products on top of Trantora: a medical research search, a legal research search, or a financial research search that applies the same accuracy principles to specialized corpora would allow premium pricing and stickier use cases.

## What Is Missing from Public Data

The number of active users and any revenue metrics are not publicly disclosed. The specific pricing for Andi Plus (when it launches) is not known. The scale of the Trantora index (how many pages indexed, freshness of index) is not described. How a two-person team maintains and grows a web-scale search index is not explained -- whether they have significant infrastructure partnerships. The specific investors beyond YC, Gaingels, and Goodwater Capital and total funding raised are not fully detailed.

## Founder Interview Questions

1. You describe 87% accuracy on SearchBench -- who created and maintains this benchmark, and how do you validate that it reflects the queries real users care about?

2. Trantora is described as your proprietary AI index. How many pages are currently indexed, and what is your freshness/recrawl cadence? How do you fund the infrastructure required to maintain a web-scale index with a two-person team?

3. Perplexity has raised $500M+ and Google has billions in resources. What is your specific thesis for how Andi wins long-term despite this capital disadvantage?

4. Andi Plus is described as "coming soon." What is the planned pricing, feature differentiation, and timeline for launch? What conversion rate do you need to reach profitability?

5. The developer API seems to be your current monetization path -- how many API customers do you have, and what is the current API MRR?

6. You are based in Puerto Vallarta, Mexico with a two-person team. Does the geography create any challenges in hiring, customer relationships, or infrastructure access?

7. PCMag has recognized Andi as best free AI search engine three years running -- has this driven measurable user growth or API customer acquisition?

8. The YC launch record shows "Andi -- Making search fun, factual and interesting" as your first launch. How has the product positioning changed since W22, and what was the biggest pivot you made based on early user feedback?

9. What does "Trantora understands meaning" mean technically -- are you using embedding-based semantic search, a knowledge graph, or something proprietary?

10. If you could partner with one large technology company to accelerate Andi growth, who would it be and why?
