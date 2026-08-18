# Investment Memo: Interface (TheInterface / OneStop)

**YC Batch:** S25 | **Stage:** Pre-seed | **Location:** New York City, NY | **Team:** 2
**Website:** theinterface.com | **Product:** onestop.sh
**YC Partner:** Jared Friedman

---

## 1. Industry Reality and Underlying Pain

The AI ecosystem in 2025 is fragmented to the point of dysfunction. Thousands of AI models, APIs, data providers, and agent toolkits exist across dozens of registries, marketplaces, and vendor portals. Enterprises and developers building AI-native applications must navigate a labyrinth: sourcing models from different providers (Anthropic, OpenAI, Google, Mistral), integrating vector databases from yet another set of vendors, buying data from separate data brokers, and stitching together agent frameworks with no unified interface, no standardized pricing, and no common authentication or billing layer.

The problem compounds as organizations move from AI experimentation to production. At scale, the management overhead of maintaining dozens of vendor relationships, monitoring API drift, and reconciling disparate billing systems becomes enormous. A serious enterprise AI stack may include 15-30 distinct vendors, none of which communicate coherently.

AI agents themselves face a different but equally severe version of the same problem: they must transact with the world -- querying APIs, accessing data, invoking tools -- through an inconsistent patchwork of interfaces designed for human developers, not autonomous systems. Current agent architectures require extensive bespoke integration work rebuilt for each new capability or data source.

## 2. Why This Problem Deserves a Company Now

Three forces converge to make this a 2025 problem rather than a 2020 or 2030 problem:

**AI agent proliferation.** The shift from AI-as-chatbot to AI-as-agent is underway. Agents do not just generate text -- they execute workflows, call APIs, and make decisions. This requires a fundamentally different interface layer than what exists today. Current developer tooling was built for human developers; it is poorly suited to autonomous systems.

**Market fragmentation at peak pain.** The number of foundation models, fine-tuned variants, and AI service providers roughly tripled between 2023 and 2025. Choosing which model for which task is now a genuine engineering problem, and switching costs are high because integrations are bespoke. The market is ripe for an aggregation layer.

**Standardization attempts are insufficient alone.** Emerging protocols like Model Context Protocol address point-to-point connectivity but do not address discovery, pricing, compliance, billing, or vendor management at the ecosystem level. A marketplace layer is the natural complement.

## 3. What Customers Did Before

Before a solution like OneStop, developers and enterprises managing multi-model AI workloads:
- Maintained individual API keys and vendor accounts across each provider separately
- Used homegrown internal model routers built by platform engineering teams
- Relied on ad-hoc aggregators like LiteLLM or BerriAI for model routing, without marketplace or data-sourcing functionality
- Hired vendor management staff or AI procurement consultants to navigate supplier relationships
- Accepted high switching costs and lock-in as a cost of doing business
- Accessed data for AI training or RAG through separate data broker relationships with no integration to the model layer

## 4. Product Mechanics

Interface describes itself as a multimodal AI research lab that makes the world machine-usable. Its commercial product, OneStop (onestop.sh), is positioned as a unified market for AI. The core product mechanics appear to be:

**Unified API layer:** A single endpoint or SDK through which developers can access multiple AI models, tools, and data sources, with routing, authentication, and billing abstracted behind a consistent interface.

**Market/registry function:** A curated catalog of AI capabilities (models, data, tools) that agents and developers can discover, evaluate, and transact with through standardized pricing and contractual terms.

**Agent-native interface design:** The research and interface design is explicitly oriented toward how AI agents transact with the world -- suggesting the product is designed to be called programmatically by autonomous systems, not just by human developers navigating a portal.

The company framing -- "we research how the world gets encoded for agents" -- suggests the underlying IP is in representation and interface standardization, not just API aggregation. This is a higher-order bet: that the way information and capabilities are structured for machine consumption is a fundamental layer that needs to be rebuilt from scratch.

## 5. Key Wedge and Differentiation

**Agent-first interface design:** Most aggregators (e.g., LiteLLM) were built for developers who choose models; Interface is building for agents that autonomously select and transact with capabilities. This requires different abstractions around capability description, trust, and transactional semantics.

**Research orientation:** Positioning as a research lab signals intent to build durable IP around how AI systems interface with the world -- a defensible position if the research produces insights that inform product design.

**Founder background advantage:** McKinsey global AI transformation (CEO) provides enterprise customer network and understanding of AI adoption pain; Citadel quant developer building real-time risk infrastructure (CTO) brings the systems engineering depth needed for a reliable, low-latency transaction layer. Both MIT-trained. This combination is uncommon at the pre-seed stage.

**YC S25 + Jared Friedman:** Being backed in the most recent batch with a partner known for backing infrastructure bets signals conviction about market timing.

## 6. Customer Profile

**Primary buyers (near-term):**
- Developer platform teams at mid-market and enterprise companies building AI-native products who manage 5+ AI vendor relationships
- AI-first startups building agent-based products that need to route across multiple models and data sources without rebuilding infrastructure repeatedly
- Internal AI platform teams at large enterprises rationalizing a proliferating AI vendor portfolio

**Potential future customers:**
- AI agents themselves, acting as autonomous buyers of capabilities within automated workflows
- AI-native software companies building on top of OneStop as a foundational infrastructure layer

**Decision-makers:** VP Engineering, Head of AI/ML Platform, CTO at startups; Head of AI Infrastructure or AI Center of Excellence at enterprises.

## 7. Business Model and Pricing

Not disclosed publicly. Given the unified market for AI positioning, the most natural business model constructs are:

- **Transaction/usage fees:** Take-rate on AI API calls routed through the platform, analogous to how Stripe takes a percentage of payment volume
- **Subscription:** Monthly or annual seat/workspace fees for access to the catalog and management tooling
- **Enterprise SLA tiers:** Premium tiers for guaranteed uptime, compliance features, dedicated support

The marketplace model is inherently high-margin at scale because the marginal cost of routing an additional transaction is near-zero. The key risk is the bootstrapping problem: a marketplace needs supply (AI providers willing to list) and demand (developers/enterprises using it) simultaneously.

## 8. Competitive Landscape

| Competitor | Positioning | Key Weakness |
|---|---|---|
| LiteLLM / BerriAI | Open-source model routing | No marketplace/discovery, not agent-native |
| AWS Bedrock | Cloud-native multi-model access | Single cloud, no cross-cloud, no data marketplace |
| Azure AI Foundry | Microsoft ecosystem | Lock-in to Azure, limited third-party models |
| Portkey.ai | Developer LLM gateway | Observability/routing focus, not marketplace |
| Vertex AI | Google ecosystem | Google-centric |
| RapidAPI | API marketplace (non-AI) | Not AI-native, no agent-first design |

The risk is that major cloud providers have structural advantages in distribution and will build competing aggregation layers. The defensible moat must come from the quality of the interface standard itself and ecosystem lock-in from early partners.

## 9. Expansion Path

**Phase 1 (Current):** Launch OneStop as a unified market for AI capabilities, acquire early developer adopters, prove transaction volume and routing reliability.

**Phase 2:** Expand the catalog (more models, data providers, tool providers), add compliance and governance features for enterprise customers, introduce analytics on AI spend across the portfolio.

**Phase 3:** Build the agent transaction layer -- where autonomous AI agents are themselves the buyers and sellers on the platform, creating a market that operates at machine speed without human intermediaries.

**Phase 4:** Become the canonical interface standard for AI agent-to-world interactions, functioning as infrastructure analogous to what Stripe is to payments or Twilio was to communications.

## 10. What Is Missing from Public Data

- **Revenue or ARR:** No public data on any paying customer traction (S25 = very early)
- **OneStop product maturity:** Appears to be in early or beta stage; unclear what is live vs. roadmap
- **Supply side of the marketplace:** Which AI providers have signed on to list on OneStop?
- **Business model specifics:** No pricing page or published take-rate
- **Research output:** What has the research produced? Any published work on AI interface standards?
- **Go-to-market motion:** Developer community, direct sales, or ecosystem partnerships?
- **Competitive moat evidence:** Any IP or defensible standard preventing a well-resourced incumbent from replicating the core routing function?

## 11. Founder Interview Questions

1. What specific insight from the McKinsey AI transformation work convinced you this is a company-sized opportunity rather than an internal tooling problem that enterprises will solve themselves?
2. How does OneStop differ architecturally from LiteLLM or BerriAI -- what does agent-native interface design mean in concrete engineering terms?
3. Which AI providers are currently live on OneStop, and what was their motivation for participating in a marketplace they could bypass?
4. What is your business model -- do you take a transaction fee, subscription, or something else, and what is your target take-rate or ARPU?
5. What does "research" mean at Interface -- are you publishing papers, filing patents, or is this primarily an applied R&D function informing product design?
6. Who are your first paying customers, and what specific workflow did they adopt OneStop for?
7. What is the bootstrapping strategy for the marketplace -- are you starting supply-first or demand-first, and why?
8. How do you think about competition from AWS Bedrock or Azure AI Foundry as they expand their model catalogs and add multi-provider support?
9. What would winning look like in 5 years -- is the goal to be a routing layer, a marketplace platform, or the owner of the interface standard itself?
10. Given that you are a 2-person team in S25, what is the first $1M ARR milestone and which customer segment gets you there fastest?
