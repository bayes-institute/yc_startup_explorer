# Anakin -- VC Analyst Investment Memo

**YC Batch:** S21 (Summer 2021) | **Location:** Austin, TX | **Category:** Developer Tools, AI, API
**Team:** 2 founders (Mohit Prateek, Rashmi Bala) | **Founded:** 2021 | **Website:** anakin.io
**Data Confidence:** High -- website fully crawled with detailed product catalog, pricing exists; team has 70 employees

---

## Industry Reality and Underlying Pain

Web data extraction has been a persistent infrastructure problem for as long as the commercial internet has existed. Every company that needs to monitor competitor pricing, aggregate product listings, track market trends, generate sales leads, or train AI models on real-world text needs to extract data from websites at scale -- and almost every website makes this hard. Anti-bot systems (Cloudflare, DataDome, PerimeterX), JavaScript-rendered content, login walls, CAPTCHAs, rate limiting, and constantly changing page structures are the default state of the modern web. The proliferation of AI agents -- which need to interact with and extract data from the web as part of their core workflows -- has dramatically accelerated demand for reliable web data extraction infrastructure.

The specific pain is the gap between what AI agents need (clean, structured, deterministic data from any website with one API call) and what the web provides (inconsistent, JavaScript-heavy, anti-bot-protected, constantly-changing pages that require custom engineering effort per site). Building and maintaining a web scraper for a specific site is a significant engineering investment -- and that investment is constantly eroded as sites update their structure and tighten their anti-bot measures. Anakin's YC description -- "up to 10,000x lower cost than driving a browser" -- quantifies the infrastructure gap: headless browser automation (Playwright, Puppeteer) is the current gold standard for reliable scraping but is expensive, slow, and resource-intensive.

## Why This Problem Deserves a Company Now

The demand for web data infrastructure has increased dramatically with the rise of AI agents. In 2021 when Anakin was founded, the primary customers were data teams at tech companies, competitive intelligence platforms, and e-commerce monitoring services. By 2026, AI agents are the fastest-growing category of web data consumers: research agents (Perplexity, Deep Research), sales intelligence agents, coding assistants that need to read documentation, and autonomous business intelligence pipelines all need reliable, scalable web data access. Anakin's pivot from an e-commerce pricing tool (the original S21 pitch was an "Anakin's pricing tool gives e-commerce companies jump on competitors" positioning per TechCrunch 2021) to a general web data infrastructure platform for AI agents reflects this market evolution.

## What Customers Did Before

Before web data infrastructure platforms like Anakin, teams needing web data had three options. First, build in-house: hire engineers to write and maintain custom scrapers, manage proxy infrastructure, handle anti-bot bypass, and adapt to site changes. This is expensive (engineering salaries) and time-consuming (site maintenance is ongoing). Second, use raw proxy services (Bright Data, Oxylabs, Smartproxy) for IP rotation to avoid blocking, while still writing custom scraping logic. Third, use first-generation scraping APIs (Apify, ScraperAPI, Zyte/Splash) which help with JavaScript rendering and proxy management but still require custom extraction logic per site. None of these approaches provided the "one API call, clean structured data, deterministic output" that AI agent workflows need.

## Product Mechanics

Based on the crawled website, Anakin offers a comprehensive suite of web data products under a single API key. The product catalog includes: Scrape (markdown, HTML, JSON, or screenshots from any URL); Crawl (recursive site crawls with depth, filters, and per-page hooks); Search (web search that returns full page content, not just links); Research (plan-search-read-verify-answer with citations, for AI research workflows); Script (run any Puppeteer or Playwright script as one API call); Sitemap (every URL on a domain via sitemap + robots.txt + discovery); Auth (scrape behind logins with persistent, authenticated sessions); Bulk (bulk-licensed clean text from billions of pages, deduped and filtered); Docs (fresh, structured documentation at sub-second latency for every query); Action (browse, click, fill, extract via same SDK as scraping); and Enrich (turn a domain into 60+ enrichment fields across firmographics and news).

The platform also includes Wire -- described as "actions across the web" that allows agents to send LinkedIn messages, post to Twitter, and perform other web actions in a streaming format. The performance claims are "under two seconds average" for data delivery and "bypasses every major anti-bot stack." The pricing model is credit-based ("300 credits, no card" for the free tier) with pay-as-you-go options.

## Key Wedge and Differentiation

The breadth of the product catalog is itself a differentiator: Anakin is building toward "one API, the whole web" -- a single integration that covers the full range of web data access patterns that AI agents need. The specific technical claims -- bypassing every major anti-bot stack, sub-2-second delivery, self-healing APIs that adapt when sites change -- address the three core failure modes of existing scraping infrastructure. The "documented, self-healing APIs" claim is particularly interesting: it implies Anakin is maintaining structured extraction schemas for the 900+ sites it covers, and when a site changes its structure, Anakin updates the extraction logic rather than requiring the customer to do so.

## Customer Profile

The primary customers are developers building AI agents and data pipelines that need reliable web data access. Secondary customers are data teams at tech companies, competitive intelligence platforms, and sales intelligence tools. The pricing model (credit-based with a free tier) and the developer-focused API documentation suggest a strong PLG (product-led growth) motion where individual developers adopt the API, prove value, and then upgrade to higher tiers as usage scales. The 70-person team suggests significant commercial scale has been achieved since S21.

## Business Model and Pricing

Anakin operates a usage-based API pricing model (confirmed from website: credit-based pricing, 300 free credits with no card required for trial). Pricing specifics beyond the free tier are not publicly detailed on the crawled pages. Usage-based API pricing for web data extraction typically ranges from $0.001-$0.01 per page depending on complexity, JavaScript rendering requirements, and anti-bot bypass needs. Given the product breadth and the 70-person team, ARR is likely in the $10-30M range (inferred from team size and market positioning), but no confirmed revenue data is available.

## Competitive Landscape

The primary competitors are: Apify (scraping platform with marketplace of pre-built scrapers), Zyte (formerly Scrapy Cloud, European web scraping platform), ScraperAPI (proxy and scraping API), Bright Data (dominant residential proxy network, also building structured data products), Firecrawl (newer AI-focused web scraping API, YC-backed), and Jina Reader/Jina AI (web content extraction for AI applications). Anakin's differentiation from Bright Data is: Bright Data is primarily a proxy network (IP infrastructure), while Anakin provides structured data extraction on top of proxy infrastructure. Anakin's differentiation from Firecrawl is: Firecrawl is newer and narrower (focused on clean markdown extraction for LLM input), while Anakin covers the full breadth of web data access patterns including actions and enrichment.

## Expansion Path

The logical expansion path is from data extraction to data delivery and transformation: once Anakin controls the data pipeline from web to API, it can add data enrichment (already begun with the Enrich product), data warehousing (routing extracted data directly to Snowflake, BigQuery, or Databricks), and real-time monitoring (alerting when specific web content changes). The Wire product (performing web actions like sending LinkedIn messages) is a particularly interesting expansion: it moves Anakin from a data extraction infrastructure company to a web action infrastructure company for AI agents, which is a much larger market.

## What Is Missing from Public Data

ARR and customer count are not disclosed. The 70-person team suggests significant revenue, but the specific figure is not public. The specific anti-bot bypass technology -- whether Anakin uses residential proxies, fingerprint rotation, or proprietary techniques -- is not detailed for obvious competitive reasons. The "self-healing APIs that adapt when sites change" claim needs validation: the engineering complexity of maintaining structured extraction for 900+ sites with automatic adaptation to site changes is significant, and the actual reliability of this system is not quantifiable from public data.

## Founder Interview Questions

1. You originally launched as a pricing tool for e-commerce companies per the 2021 TechCrunch article -- what triggered the pivot to general web data infrastructure for AI agents, and when did that transition happen?

2. You claim to bypass every major anti-bot stack (Cloudflare, DataDome, PerimeterX) -- what is the actual bypass success rate for the hardest targets, and how do you handle cases where your bypass is detected and blocked?

3. The "self-healing APIs that adapt when sites change" claim is technically ambitious -- what is the actual mean time to repair when a target site changes its structure, and what percentage of changes require manual engineer intervention versus being resolved automatically?

4. What is your current ARR, and what percentage of revenue comes from AI agent customers versus traditional data team customers?

5. Bright Data is extremely well-funded and is building structured data products -- how do you compete with a company that has the same residential proxy infrastructure you use plus significant additional capital?

6. The Wire product for performing web actions (LinkedIn messages, Twitter posts) is a qualitatively different product from data extraction -- what is the current revenue contribution from Wire, and is it being used by any AI agent companies in production?

7. You have 70 employees as of the YC profile -- what is the headcount breakdown between engineering, data operations (for maintaining the 900+ site integrations), sales, and customer success?

8. The credit-based pricing model creates natural expansion revenue as AI agent usage grows -- what is your average revenue per customer over the first 12 months, and what is the net revenue retention rate?

9. Legal risk around web scraping has increased with AI training data lawsuits -- how do you handle cases where a customer uses your infrastructure to scrape data in ways that may violate terms of service or copyright, and what is your legal framework for the Bulk product?

10. The e-commerce pricing tool was your original business -- do you still have significant revenue from that use case, and is there any strategic tension between serving e-commerce intelligence customers and AI agent infrastructure customers?