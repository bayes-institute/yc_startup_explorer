# Click — VC Analyst Investment Memo

**YC Batch:** S26 | **Location:** San Francisco, CA | **Category:** AI Infrastructure / MCP Tools / Agent Data Connectors
**Team:** 1 | **Founded:** 2026 | **Website:** https://www.useclick.ai
**Data Confidence:** Low-Medium — website provides clear product description (MCP server providing data from LinkedIn, YouTube, Reddit, financial markets, maps, travel); YC profile describes the core use case. No customer data, revenue, or traction metrics available as a brand-new S26 company. NVIDIA Inception Program badge suggests early validation.

---

## Industry Reality and Underlying Pain

AI agents built on top of ChatGPT, Claude, and other frontier models have a fundamental context limitation: they can only work with the information they can see. Built-in web search provides general internet access, but web search results — SEO-optimized articles, marketing pages, aggregated data — are often not the right format or depth for professional research tasks. A marketing analyst asking their AI assistant to research a prospect company gets standard web search results: LinkedIn's public company page, generic press releases, and possibly a Crunchbase summary. What they actually need is: the LinkedIn posts that reveal company culture and executive priorities, the reaction patterns that signal which messages resonate with the audience, the YouTube videos the company has produced and what analysts said in the comments, and the company's recent financial indicators from market data sources.

This gap between "what web search provides" and "what professional research actually requires" is the problem Click is addressing. The Model Context Protocol (MCP) — announced by Anthropic in late 2024 as a standardized way to connect AI models to external data sources — provides the technical infrastructure for this solution. MCP servers are essentially data connectors that AI models can call when they need information from a specific source, returning structured, model-friendly data that goes deeper than a web search result.

The platform play implied by Click is significant: if AI agents become the primary interface through which knowledge workers do research (a trend that is clearly underway in 2026), then the connectors that bring specialized data into those agents become essential infrastructure. The company that aggregates the most useful connectors — social media, financial data, maps, travel, professional networks — becomes the Plaid of AI research data.

## Why This Problem Deserves a Company Now

The MCP ecosystem is nascent and growing rapidly. Anthropic released the MCP specification in late 2024 and it has been adopted by Claude, supported by OpenAI's tools infrastructure, and embraced by the developer community. The number of MCP servers being built is growing weekly, but the majority are built by individual developers for specific use cases — there is no aggregated, high-quality MCP server covering professional research data sources in the way that Click is positioning itself.

The timing is specific to the maturation of AI agents as the primary productivity interface. In 2024–2025, professionals used AI for question-answering. In 2026, they increasingly use AI agents to complete multi-step research and analysis tasks that involve querying multiple data sources. The demand for rich, source-specific context to power these agents is a new and growing need.

Click's position — an S26 company building MCP connectors for ChatGPT and Claude — is a direct bet that the AI agent infrastructure market is a greenfield opportunity. The NVIDIA Inception Program participation suggests early industry validation.

## What Customers Did Before

Before MCP-based context enrichment, AI power users cobbled together context from multiple sources: manually copying LinkedIn profile text into the chat, pasting YouTube transcript URLs for the model to read, and exporting data from financial platforms before importing it into conversations. This friction significantly limited the depth of AI-assisted research because each additional data source required manual effort to include in the conversation.

Professional researchers — investment analysts, salespeople doing prospect research, recruiters, journalists, PR professionals — had increasingly sophisticated workflows for feeding AI models with context, but these workflows were all manual and slow. An investment analyst researching a company before a partner meeting might spend 30 minutes collecting LinkedIn data, earnings call transcripts, press mentions, and market data before the AI could help with synthesis.

## Product Mechanics

Click builds an MCP server — a standardized connector — that gives AI models (ChatGPT, Claude) access to data from professional and social platforms, financial markets, maps, and travel sources. The specific capabilities described: LinkedIn reactions and professional data, YouTube transcripts, live flight fares (presumably from travel APIs), financial market data, Reddit data, and map data. When an AI agent is mid-conversation and needs to answer a question requiring data from one of these sources, it calls the Click MCP server, which fetches and formats the data and returns it to the model's context.

The "research service" framing — bringing "source-backed context" for research on "people & companies" — suggests the primary use case is B2B professional research: researching potential customers, candidates, investment targets, or partners using the real-time, source-specific data that LinkedIn, YouTube, and financial platforms have but that built-in web search doesn't surface in useful format.

The live data capability ("comparing live flight fares right inside the chat") is an interesting consumer-adjacent use case that could drive broad MCP adoption even among non-professional users who want agents that can do practical tasks.

## Key Wedge and Differentiation

Click's primary wedge is being a high-quality, maintained, multi-source MCP server for data types that are important for professional research. The value of an MCP connector scales with its reliability, data freshness, and the depth of its data. Individual developer-built MCP servers are often unreliable and quickly outdated when source APIs change. Click, as a company, can maintain and improve these connectors reliably — investing in API relationship management, format optimization for AI consumption, and new source additions.

The aggregation strategy — covering multiple important data sources in a single MCP server rather than building separate connectors for each — reduces the integration friction for users who want rich research capabilities. An analyst who installs one MCP server and gets access to LinkedIn + YouTube + financial data + Reddit simultaneously gets more immediate value than one who has to configure four separate connectors.

## Customer Profile

Click's customers are AI power users who conduct professional research as a core job function: investment analysts (researching companies and sectors), sales professionals (researching prospects and accounts), talent professionals (researching candidates), marketing professionals (competitive intelligence and audience research), and journalists/researchers. In the near term, the distribution channel is through the MCP marketplaces that Claude and ChatGPT are building — users who search for tools to enhance their AI assistant's research capabilities.

The single-person team suggests Click is currently focused entirely on product development and early user adoption rather than enterprise sales. The YC batch and NVIDIA Inception Program provide early market validation.

## Business Model and Pricing

Click's likely monetization path is usage-based pricing for API access — charging per request to the MCP server or per month of unlimited access. (Inference — no pricing publicly available.) MCP server monetization is an emerging category with no established pricing norms. Freemium access with paid tiers for higher volume or premium data sources (enterprise LinkedIn data, real-time financial feeds that have their own API costs) is the most likely structure.

Enterprise pricing for sales intelligence and research tools (Clearbit, ZoomInfo, Bombora) suggests professional data services can command $10,000–$100,000+/year for enterprise buyers, though MCP-based delivery may target a different price point.

## Competitive Landscape

The MCP connector space is very early. Direct competitors are other MCP server builders for similar data categories: Composio (multi-service connector aggregator), individual LinkedIn/Twitter/Reddit MCP servers built by the developer community, and potentially the source platforms themselves building their own MCP connectors. Indirect competition comes from built-in web search capabilities in ChatGPT and Claude that will continue to improve, reducing the gap that Click fills.

The competitive moat in MCP connectors is data quality and reliability — maintained APIs that return consistently formatted, AI-optimized data. This is operationally intensive but not technically sophisticated; Click's first-mover advantage in establishing quality connectors for important professional data sources could compound as it builds a reputation and user base.

## Expansion Path

The natural expansion is additional data sources: more professional networks, more financial data providers, more niche research databases relevant to specific professional audiences (patent databases for IP research, SEC filings for investment analysis, academic databases for research professionals). The aggregation strategy becomes more valuable as more sources are included — Click can position as the "everything you need for professional research, in one MCP connector."

An alternative expansion path is enterprise-specific data connectors — building MCP servers that connect to internal company data sources (Salesforce, Notion, Jira) to provide AI agents with organizational context alongside external research data. This would shift Click from a public data aggregator toward a private data integration company.

## What Is Missing from Public Data

As an S26 company with a 1-person team, essentially no operational data is available. The technical implementation details — which APIs are used, what data is returned, what the latency and reliability look like — are not published. User count and any revenue are not disclosed. The specific LinkedIn data access (which raises legal questions about scraping vs. official API access) is not addressed publicly.

## Founder Interview Questions

1. You're a 1-person team — what is your background, and what specific experience informed your decision to build MCP connectors for professional research?

2. LinkedIn data is particularly sensitive from a legal standpoint (their ToS prohibits scraping, and their official API is expensive and limited) — how do you access LinkedIn data for your MCP server?

3. What is your current user count and monthly active usage, and what data source or use case is driving the most engagement?

4. The MCP ecosystem is growing rapidly — how do you differentiate a company-backed MCP server from the many individual developer-built MCP servers appearing on GitHub?

5. As ChatGPT and Claude improve their built-in web search to include more structured data, what happens to Click's value proposition?

6. What is your pricing model, and have any users converted to paid?

7. The YC S26 cohort is your primary network right now — are other YC companies your first target customers, and what is the workflow use case that generates the most demand from other founders?

8. The "chat-native work services" framing suggests you're thinking beyond MCP — is there a broader vision for what Click becomes, or is MCP connector aggregation the end state?

9. NVIDIA Inception Program participation — how did that come about, and what benefits does it provide beyond marketing validation?

10. Building a 1-person MCP connector company is capital-light — what does your runway look like from the YC investment, and what milestone do you need to reach to raise a seed round?
