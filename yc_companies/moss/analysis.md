# Moss -- VC Investment Memo

**Batch:** YC F25 | **Founded:** 2024 | **Team:** 5 | **Location:** San Francisco, CA
**Website:** moss.dev | **GitHub:** github.com/usemoss

---

## 1. Industry Reality and Underlying Pain

Conversational AI -- voice agents, copilots, chat interfaces -- is approaching a $50B+ market as enterprises embed AI into customer service, sales assistance, coding, and knowledge work. The dominant architectural pattern for these systems is retrieval-augmented generation (RAG): instead of loading everything into a context window, the agent retrieves only the relevant information at query time and passes it to the language model. RAG is how you make an AI that knows your company documentation, product catalog, or patient records without retraining the model.

The problem is retrieval speed. Traditional RAG pipelines query remote vector databases -- Pinecone, Weaviate, Qdrant, Chroma -- over a network. Each hop adds 100-500ms of latency per turn, often more under load. For a customer service chatbot, this is a minor inconvenience. For a voice agent or real-time copilot, it is a product-breaking defect. The human brain perceives silence on a phone call as socially uncomfortable after approximately 200ms. A 400ms retrieval delay destroys the conversational illusion. Voice AI teams building on top of ElevenLabs, Hume, Vapi, or their own stacks all hit this ceiling. The latency bottleneck is the primary architectural challenge for anyone building real-time conversational AI in 2024-2026.

Beyond latency, the standard workaround -- using large context windows to pre-load everything the agent might need -- is expensive. At current LLM pricing, stuffing 100K tokens of context into every turn costs orders of magnitude more than targeted retrieval. Developers are forced to choose between fast-but-expensive (large context) or cheap-but-slow (remote vector DB).

---

## 2. Why This Problem Deserves a Company Now

The timing argument for Moss rests on three converging factors.

First, WebAssembly (WASM) has matured to the point where near-native performance is achievable in browsers and edge environments. This was not reliably true three years ago. WASM enables Moss Rust-compiled vector index to run inside a browser tab or on an edge function with performance characteristics that match server-side execution -- eliminating the network hop without sacrificing compute location.

Second, voice AI has entered a rapid adoption curve. Companies like ElevenLabs, Hume AI, Vapi, Retell AI, and dozens of enterprise deployments are scaling voice agents from pilots to production. The latency problem, theoretical at small scale, becomes critical at thousands of concurrent voice calls. The market is large enough and the pain is acute enough that infrastructure investment is now justified.

Third, the density of retrieval-dependent workloads is accelerating. The shift from static AI demos to production AI systems -- with dynamic knowledge bases, user-specific context, and real-time data -- means every serious AI product eventually needs fast retrieval. Building the infrastructure layer now, before the market fully articulates the need, is a classic infrastructure wedge play.

---

## 3. What Customers Did Before

Before Moss, teams building real-time conversational AI had three options, all unsatisfying.

**Remote vector databases:** Pinecone, Weaviate, Qdrant, Chroma. Each query traverses the public internet or a VPC boundary, adding 50-500ms depending on geography, load, and query complexity. Fine for offline analysis; damaging for real-time conversation.

**Large context windows:** Pass everything the agent might need in the system prompt. Gemini 1.5 Pro 1M token context, Claude 200K, GPT-4 128K. Works, but the cost is prohibitive at scale, latency still increases with context size, and context stuffing generates attention dilution (models attend less precisely to relevant content buried in a large context).

**Custom caching layers:** Engineering-intensive solutions where teams build their own in-process embedding caches or pre-compute and store vectors locally. No off-the-shelf tooling, high maintenance, not portable.

The gap Moss fills -- embedded, native, sub-10ms retrieval that runs wherever the agent runs -- has no clean prior-art solution. Teams either accepted the latency, paid the context cost, or built it themselves.

---

## 4. Product Mechanics

Moss is a vector index compiled in Rust and distributed as a WebAssembly module, enabling it to run natively in browsers, on mobile devices, on edge functions (Cloudflare Workers, Vercel Edge), or in traditional server environments. The developer workflow: connect your data source, Moss indexes and distributes the vector index to wherever the agent runs, and retrieval happens in-process at sub-10ms.

Key technical claims:
- Sub-10ms semantic search at production scale
- 70-90% token savings compared to traditional RAG pipelines (achieved through targeted retrieval rather than context stuffing)
- No external vector database required -- the index travels with the agent
- Runs across browser, mobile, edge, and cloud within the same API surface

The product is positioned as infrastructure (a library/runtime), not a managed service -- meaning it competes in the developer tools space, not the database-as-a-service space. Distribution likely flows through developer adoption, open-source or freemium, and expansion to enterprise licensing.

---

## 5. Key Wedge and Differentiation

The architectural wedge is colocation of retrieval with compute. Every incumbent in the vector database market is cloud-first and network-dependent. Moss design is runtime-first and network-free. This is not a marginal performance improvement -- it is a different deployment model.

The secondary differentiator is the WASM/Rust implementation strategy. By targeting WebAssembly, Moss runs in environments that are categorically inaccessible to traditional vector databases: browser tabs (for client-side AI), edge functions (for ultra-low-latency global deployment), and mobile apps (for on-device intelligence). These deployment targets are growing faster than traditional server deployments and are currently underserved by the vector DB market.

The 70-90% token savings claim, if substantiated, is a strong secondary value proposition: Moss is not just faster, it is meaningfully cheaper for teams that currently pay large context window costs.

---

## 6. Customer Profile

Early customers are teams building voice AI products and real-time AI developer platforms. The company references production pilots across voice AI and developer platforms without naming specific customers. The ideal buyer is a technical team -- typically a developer or ML engineer -- building a conversational AI product where retrieval latency directly impacts user engagement or conversion.

Near-term expansion targets include:
- Voice AI companies (ElevenLabs ecosystem, Vapi, Retell AI, LOVO, and similar)
- Real-time copilot builders (coding assistants, sales copilots, customer service AI)
- Edge AI applications (IoT devices, mobile AI, on-device intelligence)

The developer-led adoption model implies bottom-up growth: individual engineers try Moss, it works, it deploys in production, and it eventually gets procured at the team or company level.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The most likely model for a developer infrastructure product is:

- **Open-source core + enterprise licensing:** Free/open-source for self-hosted use, paid for managed distribution, enterprise SLAs, advanced features, or high-volume usage.
- **Usage-based:** Billing per query, per gigabyte of indexed data, or per compute unit consumed.
- **Seat-based:** Less likely for an infrastructure product; more likely if Moss adds a managed dashboard or hosted service layer.

The company has two open job postings, suggesting active team growth. With a team of 5 and YC F25 backing, the company is pre-revenue or early-revenue. Developer tools companies often see short time-to-initial-revenue (freemium conversions) but longer time-to-meaningful-ARR (requiring enterprise contracts).

---

## 8. Competitive Landscape

The vector database market is well-funded but concentrated in the remote-hosted paradigm.

- **Pinecone** -- Market leader in managed vector search. Raised $138M+. Network-dependent.
- **Weaviate** -- Open-source + managed cloud. Raised $68M. Network-dependent.
- **Qdrant** -- Open-source vector DB with cloud offering. Growing rapidly. Network-dependent.
- **Chroma** -- Open-source, popular for prototyping. Primarily local dev, not optimized for browser/edge.
- **Milvus / Zilliz** -- Enterprise-grade vector search. Large deployments, network-dependent.

For the embedded/edge category specifically:
- **sqlite-vec** -- SQLite extension for vector search. Extremely lightweight but limited to SQLite constraints.
- **DuckDB with vector extensions** -- In-process, but server/desktop focused, not browser/edge native.
- **Turbopuffer** -- High-performance vector search, cloud-hosted.

Moss WASM + Rust + browser/edge deployment is not currently matched by any of these alternatives. The primary competitive risk is that a well-funded cloud vector DB company adds WASM support -- but architectural pivots of this nature are difficult for companies with large cloud-dependent customer bases.

---

## 9. Expansion Path

The natural product expansion follows the underlying data question.

1. **Current:** Embedded vector index for real-time retrieval in voice AI and copilot products.
2. **Near-term:** Expand to all conversational AI workloads (chat, document Q&A, agentic pipelines). Add synchronization mechanisms for dynamic knowledge bases.
3. **Medium-term:** Managed distribution service -- Moss as a CDN for AI knowledge bases, auto-distributing the right index to the right edge node globally.
4. **Longer-term:** Become the SQLite of AI memory -- the embedded data layer that every AI application uses by default, regardless of deployment environment.

The SQLite analogy is instructive: SQLite succeeded by being the embedded database that needed no infrastructure, worked everywhere, and was free to use. Moss potential follows the same logic applied to the AI retrieval problem.

---

## 10. What Is Missing from Public Data

- Pricing model and any disclosed revenue
- Customer names and production usage metrics
- Validated benchmarks comparing Moss performance to Pinecone/Weaviate at equivalent scale (the sub-10ms claim needs third-party validation)
- Token savings methodology -- how the 70-90% figure was calculated and under what conditions
- Index size limits and scalability ceiling (WASM memory constraints may limit how large a knowledge base can be held in-process)
- Update latency -- how quickly index changes propagate when the underlying knowledge base changes
- Founder technical backgrounds (Rust/WASM expertise, prior systems programming experience)
- Open-source vs. proprietary strategy decision

---

## 11. Founder Interview Questions

1. The sub-10ms retrieval claim is the cornerstone of the value proposition -- what is the methodology for that benchmark, and what is the p99 latency at what index size and query concurrency?

2. WebAssembly has memory constraints that can limit how much data you can hold in-process. What is the practical upper bound on knowledge base size for an in-browser deployment, and how do you handle knowledge bases that exceed that limit?

3. When a knowledge base is updated -- new documents added, existing ones modified -- how does Moss propagate index updates to agents that are already running in production?

4. The 70-90% token savings claim is compelling. Walk me through the methodology: what baseline pipeline are you comparing to, and what retrieval precision do you achieve relative to that baseline?

5. Your current customers are described as production pilots across voice AI and developer platforms. Which voice AI platforms are you deployed in, and what does a typical production deployment look like in calls per day and knowledge base size?

6. The WASM approach is novel but carries real risks -- browser sandboxing, WASM module size limits, cold start latency. What are the hardest technical problems you have already solved, and what is the next unsolved problem?

7. How are you thinking about open-source vs. proprietary positioning? Developer infrastructure companies that go fully closed-source tend to struggle with adoption, but open-source creates competitive exposure. What is your current stance?

8. Sri and Harsha -- what were you building before Moss, and what led you to this specific problem rather than the many other bottlenecks in the LLM inference stack?

9. Your primary target buyers are developers building voice AI products. This is a technically sophisticated buyer who will evaluate you on benchmarks. What does your typical sales cycle look like, and where do deals stall?

10. If Pinecone or Weaviate announced WASM-native local execution tomorrow, how long would it take them to reach feature parity with you, and what would remain as your durable advantage?
