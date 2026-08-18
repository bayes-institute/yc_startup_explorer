# Investment Memo: Context.dev

**YC Batch:** S26 | **Stage:** Pre-seed | **Founded:** 2025 | **Team:** 1 | **Location:** San Francisco, CA

---

## 1. Executive Summary

Context.dev is a web data API platform that converts any website or URL into structured, LLM-ready data for AI agents and developer products. The single API surfaces live web content as clean markdown, structured data extracts, brand intelligence (logos, colors, fonts, firmographics), and sitemap crawls -- replacing the need for teams to build and maintain their own web scraping infrastructure. The company reports 400+ customers including named accounts at Mintlify, Super.com, Chatwoot, Similarweb, DocsBot, Klarna, and Vizzy. This is a developer infrastructure play riding two durable tailwinds: the explosive growth of AI agent development and the persistent need for fresh, structured web data. The competitive landscape is crowded (Firecrawl, Apify, Bright Data), but Context.dev differentiates on the brand intelligence layer -- a unique data product with clear enterprise use cases in onboarding automation and financial data enrichment.

---

## 2. Problem

AI agents and developer products that depend on web data face three fundamental infrastructure problems:

- **Stale training data:** LLMs have knowledge cutoffs. Any product requiring current information -- company data, pricing, news, documentation -- cannot rely on model weights and must fetch live web data at runtime.
- **Build vs. buy scraping infrastructure:** Web scraping is deceptively complex. Handling JavaScript rendering, anti-bot detection, CAPTCHA solving, proxy rotation, rate limiting, and structured data extraction requires sustained engineering investment that distracts from product development.
- **Vendor fragmentation:** Teams often combine multiple vendors -- a scraper for raw HTML, a proxy service for anti-bot, a data enrichment provider for company information -- creating cost, reliability, and integration overhead.

The consequence is that teams either ship products with frozen data (leading to hallucinations and user trust erosion) or spend weeks building and maintaining infrastructure before shipping any user-facing feature.

---

## 3. Solution

Context.dev provides a unified REST API with several distinct data products under one key:

- **Web scraping to markdown:** Converts any URL to clean, GitHub-flavored markdown optimized for LLM context windows. Handles JavaScript rendering, bot detection, and content cleaning automatically.
- **Site crawler:** Crawls entire websites following internal links, converting each page to markdown -- suitable for RAG pipeline ingestion and documentation indexing.
- **Structured data extraction:** AI-powered field extraction from any page, turning unstructured web content into typed JSON objects.
- **Brand intelligence:** Given a domain, email, stock ticker, or merchant descriptor, returns a typed company profile with logos, brand colors, fonts, industry classification, social links, and firmographics.
- **Logo API:** Single image tag that resolves any domain to its current logo -- no SDK, no API call, no backend required, logos served from a global CDN at approximately 20ms.
- **Supporting primitives:** Sitemap crawler, screenshot API, and image scraper for multimodal AI and content discovery use cases.

The product framing is notable: Context.dev positions itself as the web context API -- the data infrastructure layer that teams use to replace multiple vendors simultaneously.

---

## 4. Market Opportunity

The market is defined by the intersection of web data demand and AI agent adoption:

- **Web scraping and data extraction market:** Estimated at $2-4B globally (2024), growing at approximately 15% CAGR, driven by AI adoption. Bright Data alone reportedly generates $150M+ ARR.
- **AI agent infrastructure:** The agentic AI application market is nascent but growing rapidly. Every AI agent that needs to reason about the current state of the web is a potential API customer.
- **Data enrichment and firmographics:** Clearbit (acquired by HubSpot for approximately $150M) and Apollo.io (reportedly $100M+ ARR) demonstrate enterprise willingness to pay for company data enrichment at scale.
- **Transaction enrichment and merchant identification:** Fintech and expense management companies pay for merchant intelligence. The logo API and brand intelligence product address this segment.

If the brand intelligence product becomes a standard primitive for SaaS onboarding comparable to how Plaid became standard for bank account linking, the TAM is significant. A single percentage of the data enrichment market represents hundreds of millions in annual revenue.

---

## 5. Business Model

Web data APIs are typically monetized on a credit/request consumption model with monthly subscription tiers. Context.dev uses a credit-based system. Structural economics:

- **Usage-based:** Revenue scales directly with customer adoption and data volume -- aligns with developer-buyer preferences.
- **Freemium to paid:** Developer-friendly free tier drives exploration; paid tiers activate as usage grows.
- **Land and expand:** Initial use for a single workflow (e.g., onboarding brand data) expands as teams discover additional endpoints.
- **Gross margins:** Infrastructure costs include proxy networks, compute for rendering, and CDN for logo delivery -- gross margins likely 60-75%, lower than pure-software SaaS but acceptable for infrastructure APIs.

Named customers (Mintlify, Klarna, Similarweb) suggest the company is serving both developer-scale and enterprise-scale buyers, indicating ACV expansion potential beyond the self-serve tier.


---

## 6. Competitive Landscape

| Competitor | Strength | Gap Context.dev Addresses |
|---|---|---|
| Firecrawl | Strong dev mindshare; markdown conversion | No brand intelligence layer; primarily scraping-only |
| Apify | Mature platform with actor marketplace | Complex; not optimized for LLM-ready output |
| Bright Data | Scale, reliability, proxy network | Enterprise-only pricing; complex for developers |
| Diffbot | Structured data extraction from web | Older product; higher price; less AI-native |
| Clearbit / HubSpot Enrichment | Company data enrichment | API-only; not combined with live scraping |
| Jina.ai Reader | URL-to-markdown conversion | Single-purpose; no brand intelligence or enrichment |

Context.dev defensible differentiation is the brand intelligence product -- typed company profiles, logos on a CDN, merchant descriptor resolution -- which none of the scraping-focused competitors offer. This creates a second product line with a different buyer (growth/product teams) beyond the core developer/infrastructure buyer.

---

## 7. Team

**Yahia Bakour (Sole Founder):** Principal SWE and Engineering Manager at Sunrun, where he led teams in a large-scale energy company. Previously SDE2 at Amazon on a tier-1 retail checkout platform -- high-scale, high-reliability infrastructure experience directly relevant to building a reliable API business. Co-founded StockAlarm.io (acquired), scaling it to 225K+ users and 100K+ daily notifications -- demonstrates consumer product growth and eventual exit, establishing commercial instincts beyond pure engineering.

The StockAlarm exit and the 225K user scale are strong signals: the founder has shipped product, grown a user base, and closed a transaction. The Amazon checkout platform experience is a meaningful technical credential for infrastructure reliability. The challenge is that Context.dev is a solo-founder company in a capital-intensive and competitively intense category.

---

## 8. Traction and Validation

Context.dev reports strong early traction for a pre-seed company:

- **400+ companies** using the API, including named enterprise accounts: Mintlify, Super.com, Chatwoot, Similarweb, DocsBot, Vizzy, Comp AI, ION Design, Klarna.
- **Klarna and Similarweb** are enterprise-scale logos that indicate paid contracts with real procurement processes.
- Active case studies on the website for Mintlify, daily.dev, Propane, Architect, and DocsBot -- customer success stories with named founders and specific integration details.
- Active content marketing: blog posts on web scraping tools, anti-detect browsers, proxy rotation, and MCP servers -- driving SEO-based developer acquisition.
- The Mintlify case study (integrating in under 10 minutes) validates the minimal integration friction value proposition.

The 400+ customer claim at a YC S26 company (founded 2025) is significant if accurate. This is the strongest traction signal among the five companies in this analysis. The named enterprise accounts provide independent validation.


---

## 9. Go-to-Market Strategy

Context.dev is executing a classic developer-led growth playbook:

- **API-first, self-serve:** Developers sign up, get an API key, and start calling endpoints. Zero sales friction for initial adoption.
- **Free tier / credit-based onboarding:** Low barrier to start; usage converts to paid as products scale.
- **Content marketing:** The blog is active with high-SEO-value posts targeting developers who are actively searching for scraping solutions.
- **MCP server ecosystem:** Blog content on MCP servers for web scraping suggests Context.dev is positioning within the Model Context Protocol ecosystem, which routes AI agent tool use -- a high-value distribution channel.
- **Customer case studies:** Named customer stories lower the activation barrier for similar buyers (a developer at a SaaS company sees the Mintlify case study and recognizes the use case immediately).

The primary GTM expansion opportunity is moving upmarket to enterprise procurement for the brand intelligence product, where ACV can be substantially higher and buyers are growth/marketing teams rather than individual developers.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Firecrawl or Apify aggressively adds brand intelligence to match Context.dev differentiator | High | Accelerate enterprise brand data partnerships; build proprietary logo/brand data assets not easily replicated |
| Anti-bot and CAPTCHA arms race increases infrastructure costs and reduces reliability | High | Partner with premium proxy providers; invest in fingerprinting evasion research |
| Solo founder cannot sustain sales, marketing, infrastructure engineering, and compliance simultaneously | High | Must hire; first priority is an engineering co-founder or senior infrastructure hire |
| OpenAI, Google, or Anthropic builds a first-party web browsing tool that reduces agent web data demand | Medium | First-party tools are general-purpose; Context.dev brand intelligence is specialized and enterprise-grade |
| Legal/ToS risk from scraping websites that prohibit automated access | Medium | Robots.txt compliance, rate limiting, and legal indemnification strategy; this is industry-standard risk |
| Developer community consolidates around a dominant web data platform | Medium | Move quickly on enterprise contracts and brand intelligence partnerships to create data moats |

---

## 11. Investment Thesis

Context.dev is the strongest near-term traction story among the five companies analyzed. The 400+ customer base including enterprise logos at an early stage demonstrates real product-market fit. The brand intelligence layer differentiates the product from pure scraping competitors in a way that is both technically meaningful and commercially distinct -- brand/company data enrichment is a proven category with established enterprise buyers.

The investment risk is competitive intensity: the web scraping market is crowded, and well-funded competitors (Bright Data, Apify, Firecrawl) are all moving toward AI-native positioning. The moat is execution speed, the brand intelligence data asset, and enterprise customer relationships. At the pre-seed stage, the traction is impressive; the question is whether a solo founder can execute the GTM expansion, product roadmap, and infrastructure scaling simultaneously.

**Recommended action:** Validate the 400+ customer claim and revenue metrics. Understand whether Klarna and Similarweb are paying customers and at what ACV. Discuss solo-founder risk and team expansion plan.

---

## Founder Questions

1. You report 400+ companies using Context.dev. What is the breakdown by tier -- free vs. paid -- and what is the current monthly recurring revenue and average revenue per paying customer?

2. The brand intelligence product (logos, colors, fonts, firmographics) is your most differentiated offering. What is the data sourcing strategy -- are you scraping this in real-time, maintaining a proprietary database, or combining both? What is the freshness and coverage rate for your logo CDN?

3. Klarna and Similarweb appear in your customer list. Are these paying enterprise accounts, and if so, what is the approximate ACV and use case? What did their procurement/security review process look like?

4. Firecrawl is the most direct competitor with strong developer mindshare. Where do developers choose Context.dev over Firecrawl, and where does Firecrawl win? What is the switching cost once a team has integrated?

5. You are a solo founder in a competitive, infrastructure-intensive category. What is your team-building plan for the next 12 months -- specifically, what roles are you hiring for first, and how are you funding those hires?

6. The MCP (Model Context Protocol) ecosystem is an emerging distribution channel for AI agent tool providers. Do you have an MCP server built or in progress, and how are you thinking about distribution through AI agent frameworks like Claude Code, Cursor, or LangChain?

7. Web scraping has inherent legal risk from Terms of Service violations and anti-bot provisions. How do you handle legal risk for enterprise customers -- do you have an indemnification policy, and have you had any cease-and-desist or legal challenges from websites?

8. Your blog targets SEO with posts on best scraping tools, anti-detect browsers, etc. What percentage of your customer acquisition is inbound from search, and what is the CAC and payback period for that channel vs. direct outreach?

9. The transaction enrichment use case (resolving merchant descriptors like SQ BLUE BOTTLE into branded company profiles) sounds adjacent to fintech infrastructure. Are there fintech customers using Context.dev for this, and have you explored dedicated fintech or banking partnerships?

10. StockAlarm.io was acquired. What did that process teach you about building for exit vs. building a standalone business, and how does that inform your long-term vision for Context.dev -- is this a product you intend to build independently to scale, or would a strategic acquisition be the right outcome?
