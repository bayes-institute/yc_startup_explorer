# Investment Memo: Webhound

**Batch:** S23 (Summer 2023)
**Stage:** Early-stage
**Location:** San Francisco, CA
**Team Size:** 2
**Founded:** 2023
**Category:** AI Research Agents / Generative AI / Search

---

## 1. Industry Reality and Underlying Pain

The canonical failure mode of AI agents is not faulty reasoning -- it is faulty context. An AI agent that lacks the specific facts, policies, benchmarks, or tradeoffs relevant to a decision will hallucinate plausible-sounding answers, settle for the first result that sounds confident, or simply stop researching too early. This is the research gap in agentic AI systems, and it is a structural problem with how current LLMs and agent frameworks handle information gathering.

Standard web search APIs (Google Search API, Bing API, Exa, Tavily) return the top-ranked pages for a query. For simple factual lookups, this is sufficient. For real research -- understanding why three competing implementations of the same architecture made different tradeoffs, identifying the buried clause in a regulatory PDF that changes the compliance answer, or building a sourced competitive landscape across dozens of price pages and customer reviews -- a single search returning five URLs is not research. It is the beginning of a research task.

Human researchers solve this by following leads: reading a source, identifying what that source references or contradicts, pulling those secondary sources, resolving conflicts, and iterating until the question is actually answered with appropriate confidence. This process is time-intensive, does not parallelize well for individuals, and is one of the highest-value activities in knowledge work -- which is precisely why it was never fully automated.

LLMs cannot do this independently. Their training data is static. Their context windows limit how much they can hold. And without a structured research loop, they cannot follow the chain of evidence that real research requires.

## 2. Why This Problem Deserves a Company Now

The agentic AI wave has arrived at the point where the limiting factor for many agent deployments is not reasoning quality but information quality. An agent tasked with evaluating whether to build on framework X or Y that returns an answer based on its training data from 18 months ago -- missing the major breaking change in X's latest release and the production postmortem that exposed Y's scaling failure -- will give a confident, wrong answer. The stakes of that answer can be very high.

Simultaneously, the buyer landscape has shifted. In 2023, AI agents were largely built by researchers and technical founders. In 2025 and 2026, enterprise software teams are building and deploying AI agents for legal research, competitive intelligence, due diligence, market analysis, and procurement support. These use cases have zero tolerance for hallucinated or uncited claims and high value for deep, sourced research. The enterprise-grade research tool for AI agents does not yet have an established market leader.

Webhound's multiple launch iterations (Remy for YouTube knowledge, Instaclass for course generation, AI dataset builder, and finally Webhound for research reports and agent-optimized research APIs) represent a progression toward the highest-value, least-crowded part of the AI information problem: not search, not simple Q and A, but genuine long-horizon research with full citation trails.

The pay-as-you-go model aligns pricing with the how-much-is-the-answer-worth-to-you framing on Webhound's own homepage -- a mature product insight for an early-stage company.

## 3. What Customers Did Before

For human researchers and analysts: manual deep-dives using browser bookmarks, research management tools like Notion or Confluence, and significant time investment. Senior consultants at McKinsey or Goldman Sachs charge $500 to $1,000 per hour for research work that Webhound could theoretically parallelize and automate at a fraction of the cost and time.

For AI agents and developers: shallow search APIs that return URLs requiring the agent to separately fetch, parse, and evaluate each page; vector search over preloaded document collections (which requires knowing what to load in advance); and LLM context stuffing with whatever top-result content the agent could retrieve in its allotted token budget. None of these approaches follow leads or resolve source conflicts the way Webhound does.

For competitive intelligence: manual monitoring of competitor websites, pricing pages, and changelogs; expensive subscriptions to analyst tools like PitchBook, Gartner, or similar services that aggregate but do not synthesize.

## 4. Product Mechanics

Webhound operates in two modes: as a standalone product with a rich interactive UI, and as an API-first tool designed to be called by other AI agents.

The core research loop is budget-governed: the user specifies a question and a budget (time or cost), and Webhound's agent follows leads autonomously until the budget is exhausted. Unlike standard search, each result opens new paths -- referenced sources are retrieved, conflicting claims are flagged, and the depth of coverage increases with budget. This is the key behavioral distinction from search tools.

Output types include research reports (fully cited long-form analysis, with every claim linked to its source page, supporting quote, confidence level, and the specific tool call that produced it, exportable to Word or HTML), structured datasets (tables where every cell is sourced, user-defined columns returned as CSV, JSON, or Excel), and JSON claims with evidence (structured for agent consumption -- each fact carries source URL, confidence level, supporting quote, and provenance of the tool call chain).

The agent-optimized API is a deliberate architectural choice: Webhound is positioned as infrastructure for other agents rather than competing with consumer research tools head-on. An AI coding agent, a due diligence agent, or an operations agent can call Webhound as a research subroutine and receive cited facts without babysitting the research process.

The source traces feature -- every claim carrying its derivation chain -- addresses a specific enterprise requirement: auditability. For legal, compliance, and financial use cases, an uncited claim from an AI system is not usable. A claim with a source URL, supporting quote, and confidence score is.

## 5. Key Wedge and Differentiation

Three differentiation layers work together.

Budget-scaled depth: competitors (Perplexity, OpenAI Deep Research, Gemini Deep Research) have fixed computational budgets per query. Webhound's explicit budget-scaling means users who need deeper research can simply pay for it rather than hitting a ceiling. This is especially valuable for high-stakes research where marginal information value exceeds marginal cost.

Agent-to-agent optimization: the JSON claims output format with embedded evidence is designed specifically for agent consumption, not human reading. A human researcher can parse a cited PDF; an AI agent needs structured JSON with confidence scores and source metadata to filter and act on results reliably. No consumer-facing research tool has made this architectural investment.

Citation completeness: every claim has a source, a supporting quote, a confidence level, and the tool-call chain that produced it. This is a stronger auditability guarantee than competitors that cite sources at the paragraph level without specifying which specific claim maps to which source.

The product's homepage makes an important architectural claim: most agent failures are missing context, not missing reasoning. If Webhound's founder has validated this through customer deployments, it is a compelling foundation for the research tool positioning.

## 6. Customer Profile

Primary: AI developers and engineers building agents who need a reliable research tool they can call programmatically. The developer is the initial adopter; the enterprise contract follows adoption. Companies building AI agents for legal research, competitive intelligence, market analysis, financial diligence, and compliance monitoring are the near-term enterprise buyers.

Secondary: Enterprise knowledge workers and analysts who use the interactive UI for deep research tasks -- consultants, due diligence analysts, market researchers, strategy teams. These users currently spend significant manual time on tasks Webhound can automate.

Tertiary: Companies that need structured competitive data at scale -- sales intelligence, competitive monitoring, market mapping -- where the structured dataset output (sourced rows with traceable cells) solves a procurement or operations problem.

The pay-as-you-go pricing is specifically positioned to attract developer and startup adoption without requiring a subscription commitment, then converting high-volume users to larger arrangements.

## 7. Business Model and Pricing

Pay-as-you-go, no subscription required. Pricing is based on research budget (time or token spend per research task). This is a smart early-stage choice: it eliminates the objection to a subscription commitment, allows immediate experimentation, and naturally generates usage data to inform pricing optimization.

The enterprise research market has high willingness to pay. Research that takes a senior consultant 8 hours at $500/hour ($4,000) and produces a 20-page cited report has a clear reference price. If Webhound can produce a comparable output in 30 minutes for $50 to $200 in compute costs, the ROI argument requires no elaboration.

For the agent API use case, pricing likely correlates to API calls (research requests) and depth (budget per request). Volume discounts for agentic pipelines that run hundreds of research jobs daily are a natural enterprise contract structure.

## 8. Competitive Landscape

Consumer-facing deep research: Perplexity Deep Research, OpenAI Deep Research, Gemini Deep Research -- these are well-funded, high-profile products with consumer brand recognition. They are not API-first, not optimized for agent-to-agent calling, and do not produce the structured JSON claims format. Their citations are typically document-level rather than claim-level.

Search APIs: Exa, Tavily, Firecrawl, SerpAPI -- these are search infrastructure, not research infrastructure. They return search results; they do not follow leads, resolve conflicts, or produce synthesized cited reports. Webhound can use these as underlying tools.

Web scraping and data aggregation: Diffbot, Bright Data, Apify -- these extract structured data from websites but do not synthesize or research across sources in response to a question.

The clearest competitive risk is frontier model providers (OpenAI, Anthropic, Google) improving their tool-use and web search capabilities to the point that their models can conduct adequate research independently. However, the argument against this is that research quality scales with the investment in the research loop -- Webhound's budget-scaled approach is an architectural commitment that a generalist model's search tool cannot replicate cheaply.

## 9. Expansion Path

Near-term: Establish the agent API as the standard research tool layer for the leading AI agent frameworks (LangGraph, CrewAI, AutoGen, etc.). A native integration into these frameworks creates a distribution channel that grows with agent adoption broadly.

Medium-term: Vertical-specific research products. Financial filings research (SEC EDGAR, earnings transcripts), clinical trial and regulatory research (FDA submissions, PubMed), legal precedent research (case law and filings) -- each of these verticals has domain-specific source sets, citation requirements, and buyer budgets that support premium pricing.

Longer-term: Research intelligence platform -- not just on-demand research but continuous monitoring and alerting. An agent that monitors a competitor's pricing page, changelog, job postings, and customer reviews, generating a weekly sourced brief, is a recurring revenue product with high retention.

The team of two is the most immediate constraint on this expansion. Fundraising to add research engineering, sales, and customer success capacity is the near-term priority.

## 10. What Is Missing from Public Data

Revenue and usage volume are not disclosed. The pivot history (Remy, Instaclass, AI dataset builder, Webhound) raises questions about whether the current positioning reflects genuine product-market fit or continued iteration. The specific accuracy rate of Webhound's claims -- what proportion of cited claims are accurate when independently verified -- is unknown and is the most important quality metric for an enterprise buyer. Team size of two for a product with this scope and potential suggests significant execution risk. Pricing specifics are not public. Whether the product has paying enterprise customers beyond developer experimenters is unclear. The technical implementation of following leads -- specifically how the agent decides which paths to follow when budget is limited -- is not disclosed.

## 11. Founder Interview Questions

1. Walk me through the full pivot history from Remy (YouTube chatbot) to Instaclass to dataset builder to Webhound research reports. At what point did you have a customer conversation or usage signal that made you confident the current positioning was the right one?

2. What is the claim accuracy rate? Of all the claims with cited sources that Webhound produces, what percentage are accurate when independently verified, and how do you measure this internally?

3. You have iterated through four distinct products with a two-person team. What specifically does each previous product share architecturally with Webhound, and what did you carry forward versus rebuild?

4. The budget-scales-research-depth framing is compelling -- who is your current median paying customer, what budget level are they setting per research task, and what is their stated use case?

5. Your JSON claims output format is designed for agent-to-agent calling. Which AI agent frameworks or enterprise customers are currently integrating Webhound programmatically via API, and what is the volume of API calls per month?

6. OpenAI, Anthropic, and Google are all improving their tool-use and web search capabilities. What is your specific technical moat that prevents a frontier model with web search from replicating the core Webhound research loop in 12 to 24 months?

7. The claim on your site that most agent failures are missing context, not missing reasoning -- what is the empirical basis for that statement? Do you have data from customer deployments that validates it?

8. What does your customer acquisition look like today -- is it primarily word of mouth, developer communities (HN, Reddit, Discord), direct sales, or YC network? And what is the average revenue per customer today?

9. With a team of two, how are you thinking about the next hires -- technical, sales, or customer success -- and what is the fundraising plan and timeline?

10. The most credible enterprise buyers for cited research are legal, financial, and compliance teams. Have you sold to any regulated-industry enterprise customers, and if so, what was their specific buying criteria and how long was the sales cycle?
