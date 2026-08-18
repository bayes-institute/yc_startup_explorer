# Investment Memo: Onyx

**Batch:** W24 | **Status:** Active | **Founded:** 2023 | **Team:** 20 | **Location:** San Francisco, CA
**Funding:** $10M seed (March 2025)

---

## 1. Industry Reality and Underlying Pain

Knowledge retrieval is one of the most pervasive productivity failures in modern organizations. The average knowledge worker spends an estimated 20% of their working week searching for information -- digging through Slack threads, reopening Confluence pages, querying colleagues for context that already exists somewhere in the company's systems. This is not a new problem, but it has become dramatically more acute as the number of distinct SaaS tools a typical company uses has grown into the dozens. Information is fragmented across Google Drive, Notion, GitHub, Confluence, Salesforce, Jira, email, and Slack, and no single interface can query across all of them coherently.

Enterprise search has been attempted many times: Google Search Appliance, Elasticsearch-based internal tools, and more recently AI-powered search vendors. The consistent failure mode is partial coverage. Most tools index one or two sources well and degrade badly on others. Cross-system contextual reasoning -- understanding that a Slack conversation and a GitHub PR and a Confluence design doc are all about the same feature -- remains largely unsolved in production deployments.

The LLM generation has created a new expectation: workers now expect conversational, contextual answers, not a list of links. They want to ask what was decided about the pricing model in Q3 and get a direct answer synthesized from multiple sources, not ten document links they have to read manually.

---

## 2. Why This Problem Deserves a Company Now

The timing argument for Onyx is strong. The combination of mature transformer-based retrieval (hybrid dense/sparse search), production-grade LLMs, and widespread enterprise adoption of the underlying tools (Slack, Google Workspace, GitHub, Confluence) means the technical components for a genuinely useful enterprise AI assistant are available for the first time.

The enterprise AI budget has also crystallized. Organizations that were uncertain about AI ROI in 2022 are now actively purchasing AI productivity tools with defined line items. Knowledge retrieval is one of the most universally applicable AI use cases -- it works for engineering, sales, HR, and operations teams equally, which makes it easier to justify than narrow vertical tools.

The open-source distribution model creates a powerful go-to-market that bypasses the traditional enterprise procurement bottleneck. Engineers can deploy Onyx in their own infrastructure before any formal purchase decision, creating bottom-up adoption that converts to paid contracts.

---

## 3. What Customers Did Before

Before tools like Onyx, teams managed knowledge fragmentation through several inadequate approaches:

- **Manual search and tribal knowledge**: Asking colleagues directly, using Slack search (notoriously poor), and maintaining personal bookmark libraries of important documents.
- **Internal wikis (Confluence, Notion)**: Useful when maintained, but rapidly become outdated and are only as good as the team's discipline in updating them. Most organizations have abandoned wikis multiple times.
- **Enterprise search products**: Microsoft Search, Elastic Workplace Search, and similar tools provide keyword search across connected systems but lack the conversational, contextual query interface that makes modern AI assistants useful.
- **ChatGPT / Claude with manual context**: Power users copy-paste relevant documents into LLM contexts to get answers. This is time-consuming, requires knowing which documents are relevant, and does not scale.

The fundamental gap all these approaches share is the inability to synthesize an answer from multiple sources in real time, across the full breadth of a company's information systems.

---

## 4. Product Mechanics

Onyx is an open-source AI search and chat platform that connects to a company's full suite of data sources and provides a unified conversational interface for querying across all of them.

**Ingestion and sync**: Onyx connects to 40+ enterprise data sources (Google Drive, Slack, GitHub, Confluence, Salesforce, Jira, Notion, and many more) and continuously indexes content. The system handles authentication, incremental sync, and permission propagation -- a critical detail for enterprise deployments where data access controls must be preserved.

**Retrieval**: Onyx uses hybrid search -- combining dense vector search (semantic similarity) with sparse keyword search -- to retrieve the most relevant document chunks for a given query. The retrieval layer is tuned for enterprise document types, which differ substantially from general web content.

**Generation**: Retrieved context is passed to an LLM (the customer can configure which model) to generate a synthesized, cited answer. Citations are a critical trust and verification feature for enterprise users who need to validate AI-generated answers.

**Deployment**: Onyx can be self-hosted (the open-source path) or run as a managed cloud service. Self-hosting allows enterprise customers to keep data entirely within their own infrastructure, addressing the data residency and security requirements that block AI adoption in regulated industries.

---

## 5. Key Wedge and Differentiation

The open-source wedge is Onyx primary moat. With 13,000+ GitHub stars (at the time of the seed raise) and an active community, Onyx has achieved a distribution advantage that paid sales teams cannot easily replicate. Engineers at potential enterprise customers can evaluate the product, deploy it in a test environment, and validate it against their actual data before any commercial conversation begins.

The self-hosting option is a genuine differentiator against cloud-only competitors like Glean. Regulated industries (financial services, healthcare, government contractors) have data residency requirements that make cloud-hosted AI tools difficult or impossible to deploy. Onyx can serve these customers while Glean cannot.

The connector breadth (40+ sources) is a meaningful switching cost. Once a company has configured Onyx against all of their data sources, the integration work creates friction against moving to a competitor.

---

## 6. Customer Profile

**Primary buyer**: Technology companies with 50-2,000 employees where engineering and product teams face acute knowledge retrieval problems. These are organizations with heterogeneous toolstacks, fast-moving product development, and a culture comfortable with self-hosted open-source software.

**Secondary buyer**: Regulated enterprises (financial services, healthcare, defense contractors) where cloud-hosted AI tools are not viable due to data residency requirements. These customers have higher ACV potential but longer sales cycles.

**Decision-maker**: Engineering leadership (VP Engineering, CTO) for initial deployment; expanded to IT/Security and executive leadership for enterprise contracts.

**Budget**: Falls under AI productivity, developer tools, or IT/enterprise software budgets.

---

## 7. Business Model and Pricing

Onyx operates on a classic open-core model: the core product is MIT-licensed and free to self-host, with a managed cloud offering and enterprise features (SSO, advanced permissions, audit logs, dedicated support) available on paid plans.

The pricing page is sparse on specific figures, positioning around flexible pricing for large organizations. Based on comparable open-core enterprise search tools, the likely range is $10-50 per user per month for managed cloud, with enterprise contracts negotiated separately for large deployments.

The open-core model has a well-established monetization path: self-hosters convert to paid when they want managed hosting, enterprise security features, or dedicated support. The challenge is conversion rate -- if self-hosting is genuinely sufficient for most organizations, conversion to paid may be low.

The $10M seed raise provides 18-24 months of runway for a 20-person team, suggesting the company is in active revenue generation but not yet at the scale to be default alive.

---

## 8. Competitive Landscape

**Glean**: The best-funded competitor ($1.3B+ raised, $4.6B valuation). Cloud-only, enterprise-focused, extremely well-resourced. Glean is the incumbent to beat in enterprise AI search. Onyx win case against Glean is open-source flexibility, self-hosting capability, and price.

**Microsoft Copilot**: For organizations standardized on Microsoft 365, Copilot offers deep integration with Teams, SharePoint, and Outlook. The strategic risk for Onyx is Microsoft using its suite bundling power to make Copilot the default for M365 shops.

**Notion AI, Confluence AI**: Embedded AI features in existing wikis. Narrower scope (single-system) but zero switching cost for users already in those tools.

**Guru, Tettra**: Knowledge management tools with AI features. Less focused on broad cross-system retrieval.

**Perplexity for Enterprise, You.com for Enterprise**: AI search tools expanding into enterprise use cases. Different primary positioning (web search first) but converging.

The primary risk is not a single competitor but the commoditization of the retrieval layer as LLM API providers build enterprise connectors into their platforms.

---

## 9. Expansion Path

**Near-term**: Scale the managed cloud offering by converting the existing self-hosted user base. A large open-source install base represents a defined TAM of warm leads; the challenge is identifying which organizations are large enough and have sufficient pain to convert.

**Medium-term**: Build the enterprise sales motion for regulated industries. The self-hosting capability is a genuine wedge that opens large, high-ACV enterprise accounts that cloud-only competitors cannot serve.

**AI agents**: The knowledge retrieval layer is a natural foundation for AI agents that do not just answer questions but take actions -- drafting documents, updating Jira tickets, synthesizing weekly reports. Onyx has signaled movement in this direction and it represents a significant expansion of the product surface area and revenue potential.

**International**: Knowledge fragmentation is a universal problem; European enterprises with GDPR constraints are particularly well-suited to the self-hosted model.

---

## 10. What Is Missing from Public Data

- Revenue and customer count: No public ARR figures or enterprise customer count. The seed round press materials reference strong community adoption but are vague on commercial traction.
- Conversion rates: What percentage of self-hosted installs convert to paid? This is the critical metric for the open-core model and is not publicly disclosed.
- Connector quality depth: Breadth of connectors is documented; quality of each connector (freshness, fidelity, permission propagation correctness) is not.
- LLM provider strategy: Onyx is model-agnostic; the degree to which they have proprietary retrieval IP versus using commodity components determines their long-term moat.
- Founder backgrounds: Public profiles on both founders are sparse; understanding role division and domain depth is relevant.

---

## 11. Founder Interview Questions

1. Glean has raised $1.3B and has a large enterprise sales force. What is your specific win rate against Glean in competitive evaluations, and what are the one or two deal characteristics that most predict whether you win?

2. The open-source distribution model is your primary go-to-market. What is your actual conversion rate from self-hosted to paid, and how does that vary by company size? What are the most common reasons self-hosters do not convert?

3. Microsoft Copilot is deeply integrated into the M365 suite and is being pushed aggressively at the enterprise level. For companies that are heavily standardized on Microsoft tools, what is your pitch, and how do you think about the risk of Microsoft using bundling to crowd out third-party AI search?

4. Your product is model-agnostic, allowing customers to bring their own LLM. Is that a strategic moat (flexibility) or a moat-undermining feature (commoditizes your retrieval layer)? Where do you see proprietary IP accumulating over time?

5. Regulated industries (financial services, healthcare, government) represent a high-ACV market where self-hosting is a genuine advantage. What does the sales motion look like in those verticals, and what compliance certifications (SOC 2, FedRAMP, HIPAA) are you pursuing?

6. You have 40+ connectors. What is the real cost of maintaining connector quality as upstream APIs change, and how are you thinking about prioritization as the long tail of integrations creates maintenance overhead?

7. The agentic AI direction -- agents that take actions, not just answer questions -- is a significant product expansion. What is your current thinking on where Onyx ends and an AI agent platform begins, and how do you think about the risk of being outflanked by agent-native companies?

8. Your team is 20 people post-seed. How are you allocating headcount across engineering, sales, and customer success, and what is the single most constrained function right now?

9. Open-source projects can attract contributors who improve the product, but they can also attract forks that create competitors. How are you thinking about the license strategy and the risk of a well-funded company forking Onyx and competing with superior distribution?

10. What would need to be true in 3 years for you to believe you are on a path to being the default enterprise knowledge layer -- and what is the metric you watch most closely as a leading indicator of whether you are on that path?
