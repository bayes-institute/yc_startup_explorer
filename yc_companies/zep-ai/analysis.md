# Investment Memo: Zep AI

**Batch:** W24 | **Stage:** Early | **Sector:** AI Infrastructure / Developer Tools
**HQ:** San Francisco, CA | **Team Size:** 5 | **Founded:** 2023

---

## 1. Industry Reality and Underlying Pain

AI agents fail in production not because the underlying language models are inadequate, but because agents have no reliable way to remember what happened before. Every new conversation starts from scratch. Every agent call burns through the full context window re-establishing facts that were already known. When agents rely on naive approaches such as shoving entire conversation histories into prompts or crude vector-similarity retrieval, they surface stale or contradictory facts without knowing which is current.

The deeper problem is structural: enterprise AI deployments need agents that know the difference between what is true now and what was true six months ago. A customer support agent that remembers a user changed their plan last week is meaningfully more useful than one that does not. A sales agent that tracks relationship dynamics across months of interaction is a fundamentally different product from one that cannot. Traditional approaches including session buffers, naive RAG, and simple key-value stores cannot represent the temporal dimension of facts or handle the governance requirements (access control, retention, audit) that enterprises require.

As agents proliferate from chatbots into multi-step workflow automation, the memory problem compounds. Agents hand off tasks to each other, spawn sub-agents, and run asynchronously across hours or days. Without a proper context substrate, each handoff loses state and correctness degrades with every hop.

## 2. Why This Problem Deserves a Company Now

Three forces have converged simultaneously. First, LLM capability has crossed the threshold where enterprises are deploying production agents at scale -- the demand for robust memory is no longer theoretical. Second, context windows have grown large enough that developers initially believed the problem was solved by stuffing everything in, but real-world token costs and latency have proven that naive approaches do not scale economically. Third, the enterprise AI wave is hitting regulated industries (healthcare, financial services, legal) where governance, provenance, and audit are not optional -- they are table stakes, and no LLM provider or simple vector database addresses them natively.

The timing also aligns with the broader agentic infrastructure buildout: tool calling, agent frameworks (LangChain, LlamaIndex, AutoGen), and orchestration layers are now widespread, but none include a purpose-built memory substrate. Zep is building the missing piece at exactly the moment the ecosystem needs it.

## 3. What Customers Did Before

Before Zep, engineering teams had several inadequate options. The simplest approach was truncating conversation history and accepting that agents would forget context beyond a few turns. More sophisticated teams built custom implementations using vector databases (Pinecone, Weaviate, Chroma) with hand-rolled chunking and retrieval logic -- expensive to build and brittle in production, since these systems treat all facts as static and cannot handle contradiction or temporal change. Some teams used structured databases (Postgres, Redis) to store extracted facts manually, requiring significant data engineering effort per use case. Others attempted to use the LLM itself as memory by asking it to summarize prior conversations, which introduces hallucination risk and loses precision. Enterprises in regulated industries often simply avoided deploying agents in contexts requiring persistent memory, accepting a worse product to avoid compliance exposure.

## 4. Product Mechanics

Zep's core product is a hosted Context Lake built on Graphiti, its open-source temporal knowledge graph framework. When an agent interaction occurs, Zep ingests episodes (conversations, documents, API responses, behavioral events) and runs an extraction pipeline that identifies entities, relationships, and facts. These are stored as edges in a graph where every edge carries four timestamps: when the fact became valid, when it stopped being valid, when Graphiti learned about it, and when it learned the fact was no longer true.

At retrieval time, Zep assembles context for the agent in under 200ms by running a hybrid search across vector similarity, BM25 full-text, and graph traversal simultaneously -- ranking results into a single answer without a separate orchestration layer. The system automatically invalidates stale facts when newer information contradicts them, so agents always receive current state rather than a raw dump of everything ever recorded.

The architecture is three-tier: hot graphs live in RAM for microsecond access, warm graphs evict to NVMe, and cold graphs land in object storage rehydrating in milliseconds. Governance is native to the substrate: attribute-based access control, multi-tenant isolation, customer key encryption, retention policies, and audit logs are enforced at write and read time, not bolted on afterward.

Deployment options span managed cloud, cloud with customer-managed encryption keys, and bring-your-own-cloud (VPC deployment) -- each tier offering SOC 2 Type II and HIPAA BAA coverage.

## 5. Key Wedge and Differentiation

The technical wedge is the temporal knowledge graph. Competing approaches treat facts as static. Graphiti models facts as edges with validity windows, enabling point-in-time queries, automatic contradiction resolution, and provenance tracing from any retrieved fact back to its source episode. This is qualitatively different from anything a developer can assemble from off-the-shelf components in a reasonable timeframe.

The open-source flywheel via Graphiti (20,000 GitHub stars in under 12 months) creates developer distribution that converts into enterprise pipeline. Developers build on Graphiti, hit the limits of self-hosting, and upgrade to the managed Context Lake. S&P Global Market Intelligence independently validated Zep's approach in April 2026, providing credibility with enterprise buyers skeptical of AI infrastructure claims.

The governance layer is a secondary differentiator that becomes the primary buying criterion in regulated industries -- HIPAA BAA coverage, ABAC, retention policies, and legal hold are features competitors have not yet built.

## 6. Customer Profile

**Primary:** Engineering teams at mid-market and enterprise companies building production AI agents. Typical buyers are VP Engineering, Head of AI/ML, or Principal Engineers who have shipped at least one agent to production and hit the memory limitation. They are comfortable evaluating API-based infrastructure and have budget authority for developer tooling.

**By vertical:** Financial services firms building AI-assisted workflows (compliance, client interaction, research), healthcare organizations deploying clinical AI assistants (requiring HIPAA), SaaS companies adding AI copilots to existing products, and enterprise software vendors embedding agents into their platforms.

**Named customers visible in public data:** Samsung, AGI Inc, Zscaler, Quorum -- a mix of enterprise technology firms and regulated-industry buyers.

## 7. Business Model and Pricing

Zep operates on a usage-based SaaS model. The managed cloud tier is the primary revenue driver, with pricing likely indexed to graph operations, episodes ingested, or retrieval calls -- consistent with the infrastructure-as-a-service pattern. The Cloud + Your Own Keys and Bring Your Own Cloud tiers command premium pricing given the additional compliance and deployment complexity they address.

Enterprise contracts likely include annual commitments with base consumption plus overage, following the pattern of Pinecone, Weaviate, and similar infrastructure players. The open-source Graphiti project functions as a free tier that generates inbound enterprise pipeline without direct cost.

The unit economics are favorable for infrastructure: once enterprises are ingesting agent interactions at scale, switching costs are high since re-extracting and re-embedding all historical context into a new system is non-trivial, and consumption grows proportionally with agent deployment breadth.

## 8. Competitive Landscape

**Direct:** Mem0 (YC S23) is the most direct competitor, also building agent memory-as-a-service. Mem0 uses a simpler key-value and vector approach without the temporal graph layer. Letta (formerly MemGPT) provides in-process memory management but requires running open-source infrastructure and lacks enterprise governance features.

**Adjacent:** Vector database providers (Pinecone, Weaviate, Chroma, Qdrant) are commonly misused for agent memory but were not designed for it -- they lack temporal modeling, contradiction resolution, and agent-specific context assembly. Graph database providers (Neo4j, Amazon Neptune) offer the graph primitive but not the agent-specific retrieval logic, governance layer, or managed service pricing.

**LLM providers:** OpenAI has begun adding memory to ChatGPT products but has not productized a memory API for enterprise developers. Anthropic, Google, and others are in similar positions -- general-purpose memory features for consumer products, not enterprise infrastructure.

**Moat:** Graphiti's 20k GitHub star community creates compounding distribution advantages. Enterprise governance features (ABAC, HIPAA, retention) create a compliance moat that takes competitors 12-18 months to replicate.

## 9. Expansion Path

**Near-term:** Expand enterprise ACV by adding more Bring Your Own Cloud deployments (higher ASP, stronger retention), deepen integrations with agent frameworks (LangChain, LlamaIndex, CrewAI, AutoGen), and build vertical-specific extractors that reduce time-to-value for healthcare and financial services buyers.

**Medium-term:** As agentic AI extends from single-user workflows to multi-agent systems, Zep becomes the cross-agent memory fabric -- the substrate through which agents share context, hand off tasks, and maintain organizational memory. This is a fundamentally larger product surface than single-agent memory.

**Longer-term:** Enterprise AI observability is a natural adjacency. Because Zep holds provenance traces from every retrieved fact back to its source, it is positioned to offer audit and compliance reporting as a standalone product line. Organizational memory analytics (what the AI knows about which customers, what has changed, where knowledge gaps exist) is a natural adjacent product.

**Geographic:** International expansion is straightforward given cloud-native delivery, though GDPR and data residency requirements in Europe will require EU-region deployments.

## 10. What Is Missing from Public Data

- Revenue figures, ARR, and growth rate are not disclosed. Given W24 vintage and team size of 5, the company is likely pre-Series A.
- Specific contract values and customer count are unknown. Named customers suggest enterprise traction but deal size and expansion velocity are unclear.
- Pricing structure for enterprise tiers is not published. Whether Zep prices on episodes, retrievals, or seats matters significantly for predicting unit economics.
- Competitive win rate against Mem0 and self-built solutions is unknown.
- Graphiti open-source to paid conversion rate is not quantified.
- Whether Daniel Chalef has raised a seed or seed extension round post-YC is not publicly confirmed.

## 11. Founder Interview Questions

1. What is the distribution of use cases across your current customer base -- what percentage are in regulated industries (healthcare, financial services) versus general-purpose agent deployments, and how does that shape your product roadmap priorities?

2. Graphiti hit 20,000 GitHub stars in 12 months -- what percentage of paying enterprise customers came through the open-source funnel versus outbound sales, and what does the typical conversion journey look like?

3. The temporal knowledge graph is a defensible technical approach, but building and maintaining graph infrastructure is expensive engineering work. How do you think about the build vs. buy decision for the storage and indexing layers, and where are you investing your own engineering effort versus relying on upstream projects?

4. Mem0 is the most visible direct competitor. Where do you win head-to-head, where do you lose, and what are the top two reasons a prospect chooses Mem0 over Zep?

5. Enterprise governance features (ABAC, HIPAA, retention, audit) appear to be a major differentiator -- how frequently do regulated-industry prospects require these before even starting a pilot, and how long does a typical enterprise sales cycle take from first contact to contract?

6. The Bring Your Own Cloud deployment tier implies VPC deployment. What is the operational burden of supporting customer-hosted deployments at scale, and how do you prevent it from consuming disproportionate engineering resources?

7. As LLM providers (OpenAI, Anthropic, Google) begin shipping their own memory APIs for enterprise customers, how does Zep's positioning evolve -- do you see them as future distribution partners, future competitors, or both?

8. With a team of 5, what are the two or three roles you would prioritize most with a seed extension or Series A, and what function is most constrained right now?

9. The context window for frontier models is now 200k-1M tokens. How do you respond to the objection that developers should simply put everything in context, and at what usage patterns do the economics clearly favor your approach over raw context stuffing?

10. What does your ideal enterprise customer look like two years from now -- what industry, what agent deployment scale, what annual contract value -- and what is the single most important thing you need to prove in the next 18 months to reach that customer profile?
