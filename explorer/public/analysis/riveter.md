# Riveter - Investment Memo

**Company:** Riveter
**Batch:** F24 (Fall 2024)
**Stage:** Early (2 founders)
**Location:** San Francisco, CA
**Tagline:** Turn the web into structured data
**Website:** https://www.riveterhq.com/

---

## 1. Industry Reality and Underlying Pain

Structured data is the lifeblood of modern business intelligence, competitive strategy, and AI systems -- but the internet is overwhelmingly unstructured. Web pages, PDFs, product listings, financial filings, job postings, and pricing tables all contain valuable information locked in formats that require significant engineering effort to extract reliably at scale.

The cost of this friction is enormous. Enterprise data and engineering teams spend months building bespoke web scrapers that break every time a target site updates its layout. Operations teams hire offshore contractors through platforms like Upwork to manually copy data into spreadsheets. Sales and GTM teams rely on stale, incomplete enrichment from point solutions that aggregate limited sources. AI teams training or fine-tuning models need large, continuously updated structured datasets that they cannot easily source.

The web is the world's largest database -- but most organizations can only access a tiny fraction of it, inconsistently, at high cost. This gap has not closed despite decades of scraping tools, data broker services, and ETL pipelines.

---

## 2. Why This Problem Deserves a Company Now

Web data extraction is not a new problem. What has changed is that large language models now make it feasible to build AI agents that can navigate the web with genuine understanding -- reading and interpreting HTML structure, PDFs, images, and paginated content in a way that earlier rule-based scrapers could not. An LLM-powered agent can understand that "the price" on a product page might be in a span, a table cell, or embedded in an image with OCR -- and extract it correctly regardless of the site's implementation.

The second change is the viability of agentic infrastructure. Running thousands of browser-use agents in parallel was not economically practical before 2024. The convergence of improved browser automation, cheaper LLM inference, and cloud scalability has made it possible to offer a single API that replaces entire scraper engineering teams.

The third change is demand: the AI boom has created a massive new class of customer -- AI companies that need to enrich training datasets, ground AI outputs with live web data, or build knowledge bases from web content. Riveter's named customer list (Snapchat, OpenAI) reflects this new demand vector.

---

## 3. What Customers Did Before

Before Riveter, organizations managed web data extraction through several painful alternatives: (1) in-house engineering: data teams spend months building scrapers in Playwright, Puppeteer, or Selenium, then maintain them as sites change -- a constant, expensive, low-leverage use of engineering time; (2) offshore manual labor: for smaller datasets or when scrapers fail, teams hire through Upwork or Fiverr for manual data entry, a slow and error-prone process; (3) specialized data vendors: ZoomInfo, Clearbit, SimilarWeb sell access to pre-aggregated datasets, but coverage is limited to what they have already decided to collect; (4) existing scraping APIs: ScrapingBee, Apify, and Bright Data provide infrastructure but require the customer to write the extraction logic -- they abstract the infrastructure problem but not the intelligence problem.

---

## 4. Product Mechanics

Riveter exposes a single API that accepts natural-language descriptions of desired data and returns structured output. Internally, AI agents handle the full pipeline: search (identifying which pages to visit), navigation (browser-use to interact with dynamic pages), extraction (parsing relevant information), and structuring (outputting consistent, typed JSON).

The system handles complexity that rule-based scrapers cannot: reading PDFs and images, navigating paginated results, filling search forms, and reasoning about which content on a page is relevant to the query. Thousands of agents run in parallel, enabling dataset enrichment at scale rather than single-query resolution.

Riveter also offers a custom data API feature for repeated queries -- a configured endpoint that stays live and returns fresh data on demand, suitable for applications that need continuously updated information (competitive pricing monitors, KYC/KYB data feeds, market intelligence dashboards). Pricing is credit-based, with different credit costs for different action types (agent search, web scrape, contact/profile data, list building).

---

## 5. Key Wedge and Differentiation

The key wedge is the API's intelligence layer: Riveter is not a managed scraping infrastructure service (those exist) but an AI extraction reasoning service that can handle novel extraction tasks without custom code. The "describe what you want, get structured data" interface is fundamentally different from "here is a selector pattern, extract this field."

This matters most for the long tail of extraction use cases -- the KYB data point in a county courthouse filing as a PDF, the competitor pricing buried in a JavaScript-rendered table, the executive contact in a LinkedIn page requiring login context. These cases break rule-based scrapers but are tractable for an LLM agent with browser control.

The named customer traction -- Snapchat and OpenAI -- is a significant signal at this stage. Both have cleared sophisticated procurement and technical evaluation bars, reducing the concern that AI-powered extraction is still primarily a demo rather than production-grade.

The founding team's background is directly relevant: Abby Grills (CEO) from Gusto and Middesk (KYC/KYB), Cody Watters (CTO) from Gusto and Retool -- combining operational product discipline with technical depth at exactly the right institutions.

---

## 6. Customer Profile

Riveter targets three primary segments. First, data and engineering teams at enterprises and growth-stage companies that currently maintain scrapers or use offshore data entry. Second, sales and GTM teams building contact enrichment, lead generation, and account intelligence workflows -- Riveter competes with ZoomInfo and Apollo on custom extraction capability rather than prebuilt datasets. Third, AI teams training models, grounding AI outputs with live data, or building knowledge bases from web content.

Use cases explicitly called out: product specs enrichment, competitor pricing monitoring, KYB/KYC data extraction, financial filing analysis, and custom data API creation for live applications.

---

## 7. Business Model and Pricing

Credit-based pricing with transparent per-action costs. Customers buy credits and spend them across actions (agent search, web scrape, contact/profile lookups, list building). This aligns cost with value -- customers pay for data received, not for platform access.

Tiers: free tier for initial evaluation, self-serve for independent usage, enterprise for volume pricing and dedicated support. The enterprise tier likely includes SLAs, dedicated account management, and custom configurations for high-volume or sensitive use cases (KYC/KYB, financial data).

The unit economics are favorable in structure: AI inference costs decline over time while the value of extracted data is stable or increasing. As AI inference costs fall, Riveter's margins should improve without requiring price reductions.

---

## 8. Competitive Landscape

**Scraping infrastructure:** Apify, ScrapingBee, Bright Data, Oxylabs. These abstract infrastructure but leave extraction logic to the customer. Riveter can position as the full-stack solution.

**Pre-aggregated data vendors:** ZoomInfo, Apollo, Clearbit, Crunchbase. These sell access to pre-built datasets rather than arbitrary extraction capability. Complementary in some cases, competitive in contact/company enrichment.

**AI web search tools:** Perplexity, ChatGPT with web access. Good for single-question lookups, not for large-scale structured dataset generation. Riveter's positioning against these tools is accurate -- the architectural difference (thousands of parallel agents vs. single context window, structured output vs. conversational response) is meaningful.

**Newer AI-native competitors:** Firecrawl, Exa, and similar startups are attacking adjacent parts of the web data problem. The space is active and competitive at the early stage.

---

## 9. Expansion Path

The immediate expansion opportunity is depth within current customer segments: from one-time extraction jobs to continuous monitoring pipelines, from single use cases to multiple data workflows across the same organization.

The custom data API feature (repeated queries returning live data) is the stickiest product surface -- it embeds Riveter into production applications rather than treating it as an on-demand tool. Growing the proportion of revenue from persistent API integrations versus ad-hoc jobs should improve retention and predictability.

The AI training data market is a large and growing opportunity. As more companies develop proprietary models needing continuously updated domain-specific training corpora, Riveter's ability to extract at scale from arbitrary web sources could become a primary value driver. Vertical depth -- specialized extraction for legal filings, real estate, healthcare procurement -- could create high-value niches with defensible expertise.

---

## 10. What Is Missing from Public Data

Critical unknowns: (1) retention and expansion revenue -- early customers like Snapchat and OpenAI are impressive, but what does the revenue cohort look like over time?; (2) extraction accuracy at scale -- quality of AI-powered extraction degrades with site complexity, dynamic rendering challenges, and anti-scraping measures; (3) competitive differentiation depth -- whether Riveter's capability is meaningfully superior to an engineering team using Playwright plus GPT-4 with a well-designed prompt; (4) credit pricing specifics are not listed publicly; (5) team composition beyond the two named founders.

---

## 11. Founder Interview Questions

1. You cite Snapchat and OpenAI as customers. Can you describe those relationships in detail -- what specific use case do they use Riveter for, what is their monthly spend, and have they expanded usage since the initial contract?

2. What is the accuracy rate of your AI extraction agents on a representative sample of production extraction tasks -- and how do you measure and report accuracy to customers when the ground truth may itself require human verification?

3. Anti-scraping technologies (Cloudflare, DataDome, reCAPTCHA) are increasingly sophisticated. How does Riveter's system handle sites with aggressive bot detection, and how much of your engineering effort goes into staying ahead of those defenses?

4. The "describe what you want, get data" interface is powerful in demos but may be fragile in production when queries are ambiguous. How do you handle extraction failures, partial results, and customer expectations around reliability?

5. You operate in a space where large players (Bright Data, Apify) have significant scale advantages in proxy infrastructure. What specifically does Riveter's AI reasoning layer add that a customer could not get by using those platforms plus a well-prompted GPT-4 call?

6. Your founding team backgrounds are in product management and engineering, not data infrastructure sales. How are you approaching the enterprise sales motion, and what does your current sales cycle and ACV look like?

7. The credit-based pricing model aligns cost with usage, but high-volume customers may be sensitive to unpredictable credit consumption. How do customers manage budget uncertainty in the current model, and are you seeing any friction around pricing at scale?

8. What is your current monthly revenue run rate, and what does the cohort retention curve look like -- specifically, what percentage of customers are still active and expanding after six months?

9. Legal and compliance exposure is significant in web scraping -- sites change their terms of service, and the landscape around AI training data has become litigious. How do you advise customers on acceptable use, and what is your own legal exposure?

10. You mention the ability to read PDFs and images in addition to standard web pages. How does that capability work technically, and what is the accuracy profile on unstructured documents compared to standard HTML pages?
