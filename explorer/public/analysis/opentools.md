# OpenTools — VC Investment Memo

**Batch:** S23 | **Status:** Active | **Team Size:** 3 | **Location:** New York City, NY
**Founder:** Andy Qin (formerly Stripe, Modern Treasury YC S18)
**Tagline:** The API for LLM tool use

---

## 1. Industry Reality and Underlying Pain

Developers building LLM-powered applications face a deeply fragmented external tool ecosystem. To augment an LLM with real-world capabilities — web search, geolocation, code execution, database queries, web scraping — developers must independently source each capability, negotiate separate API credentials, manage multiple billing accounts, write custom integration code for each provider, and re-implement all of this for every LLM they want to support. The Model Context Protocol (MCP), introduced by Anthropic in late 2024, created a standard interface for how LLMs use external tools — analogous to what REST did for web APIs. But MCP solved the interface standardization problem without solving the distribution, access, or billing problems. The ecosystem had a protocol but no infrastructure layer sitting on top of it.

## 2. Why This Problem Deserves a Company Now

MCP's emergence as a cross-vendor industry standard — endorsed by Anthropic, adopted by OpenAI and Google within months — created a greenfield infrastructure opportunity. Historical pattern: when a new protocol becomes a standard, someone builds the aggregation and monetization layer on top of it (Stripe for payments, Twilio for SMS, Plaid for banking data). OpenTools is making that bet on MCP. Andreessen Horowitz's deep-dive feature on MCP (March 2025) confirms that mainstream venture and engineering communities view this as the durable interface for LLM tool use. OpenTools is positioned at exactly the moment when MCP moves from early-adopter experimentation to broad developer adoption — the critical window for capturing the aggregation layer before platform players consolidate it.

## 3. What Customers Did Before

Developers either built each tool integration manually — writing adapter code for every external API their application needed — or used LangChain and LlamaIndex tool definitions, which still required managing credentials for each provider separately. Larger teams maintained internal tool registries with significant ongoing engineering overhead. Most early AI applications simply skipped complex tool integrations and operated with limitations, accepting restricted capability rather than incurring integration cost. The inefficiency was largely invisible because it was distributed: every team rebuilt the same integrations independently.

## 4. Product Mechanics

OpenTools provides an OpenAI-compatible completions API that handles tool discovery, execution, and billing in a single integration point. Developers access a curated registry of MCP servers — covering web search, real-time geolocation, web scraping, and an expanding set of capabilities — without needing personal API keys for any underlying service. Three design decisions define the product: (1) no per-provider API key management — OpenTools aggregates credential management behind a single integration; (2) tokens are passed through at cost with margin earned only on tool execution, creating transparent pricing alignment with developers; (3) OpenAI compatibility means zero migration cost for teams already using standard function calling or tool use patterns. LLM switching is natively supported, giving applications resilience against single-provider outages or model deprecations.

## 5. Key Wedge and Differentiation

The wedge is unified credential and billing management. A developer who integrates OpenTools eliminates not only the upfront engineering cost of building each tool integration but also the ongoing operational burden of credential rotation, billing reconciliation across multiple providers, and API key management. The zero-switching-cost entry (OpenAI-compatible API) removes the single biggest friction point in developer tool adoption. The MCP registry is the network-effect asset: as more MCP servers are added, OpenTools becomes more valuable to developers; as more developers use the platform, MCP server authors have stronger incentives to list there, creating a classic marketplace flywheel. This is the same mechanic that made npm, PyPI, and Stripe's partner ecosystem defensible over time.

## 6. Customer Profile

Primary customers are developers and engineering teams building LLM-powered applications — AI-native startups, product teams at established companies integrating AI features, and enterprise AI/ML teams building internal tools. Secondary customers are MCP server authors seeking distribution for their tool capabilities. The developer-first go-to-market is a deliberate match with founder Andy Qin's background: Stripe's API developer experience and Modern Treasury's Ledgers product scaled from zero to 7-figure ARR with a similar technical buyer profile. Teams that benefit most from OpenTools are those building multi-capability AI applications that would otherwise need 5-10 separate tool integrations.

## 7. Business Model and Pricing

Usage-based model: LLM inference tokens are passed through at cost, with margin earned on tool execution. This transparent pricing structure appeals to cost-conscious developer teams who distrust opaque markups. The aggregation model generates revenue on every tool call routed through the API — high-volume, relatively modest per-call margin, scaling with developer adoption. At scale, the economic profile resembles Stripe's: small percentage on large volume creates a durable, high-margin infrastructure business. The unified billing value proposition also creates meaningful switching cost once a team has consolidated billing: migrating away means rebuilding the credential management and multi-provider billing infrastructure they gave up.

## 8. Competitive Landscape

Direct: Toolhouse and Composio (tool orchestration layers for LLM applications with similar aggregation positioning). Indirect: LangChain and LlamaIndex tool integrations (developer-built, no managed credential layer), Zapier's AI automation layer, Make.com. The most significant strategic risk is disintermediation from LLM providers themselves: Anthropic already operates an MCP server directory; OpenAI may build a native tool marketplace. If the LLM provider becomes the default place to discover and access MCP tools, independent aggregators face a distribution problem. The counterstrategy must be multi-LLM support (which platform-native solutions cannot offer) and deep relationships with MCP server providers that create supply-side lock-in before platform consolidation.

## 9. Expansion Path

Near-term: expand the MCP registry to increase tool supply, add enterprise features (SSO, audit logs, rate limiting, SLA guarantees) to unlock enterprise contracts. Medium-term: tool composition capabilities — chaining multiple MCP tools in a single orchestrated call — and usage analytics that give developer teams insight into which tools drive value. Long-term: become the default infrastructure layer for AI application tool use, analogous to how Stripe became the default payment infrastructure and Twilio became the default communication infrastructure — winning enterprise contracts and generating compounding usage-based revenue as AI applications proliferate.

## 10. What Is Missing from Public Data

No revenue metrics, API call volume, or customer count. No published pricing rates (tokens at-cost is stated but no specific figures). No clarity on the economic relationship with MCP server providers — whether they pay for listing, receive payment for traffic, or operate on a pure traffic-sharing model. No information on the total size of the current registry or which tools are highest-demand. Only one of the three founders is publicly identified (Andy Qin); the others' backgrounds and roles are not documented. No information on competitive dynamics with Toolhouse or Composio specifically.

## 11. Founder Interview Questions

1. How large is the current MCP tool registry, which tools are most used by volume, and what is your process for deciding what to add next?
2. What is your current API call volume and monthly revenue — and what does month-over-month growth look like?
3. Anthropic hosts its own MCP server directory and OpenAI could build a native tool marketplace — how do you position and defend against platform-native tool discovery from the LLM providers themselves?
4. How do you handle tool execution reliability — what happens when an upstream MCP server goes down, and what SLA do you offer developers?
5. What is the economic model for MCP server providers — do they pay to list, receive payment per call, or is it a free listing with pure traffic benefit?
6. Given your background building Stripe's API developer experience, what specific lessons are you applying to OpenTools' developer go-to-market?
7. Who are your top customers by usage volume, and what are they building with OpenTools?
8. How do you think about the build-vs-buy question for enterprise customers — at what scale does it make more sense to build direct MCP integrations rather than use OpenTools?
9. What is the cost structure of running OpenTools at scale, particularly around credential management, rate limiting, reliability guarantees, and tool execution infrastructure?
10. What is your current runway, and what specific milestones — in revenue, registry size, or enterprise contracts — are you targeting to raise your next round?
