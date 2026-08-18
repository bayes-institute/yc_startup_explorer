# SID -- Investment Memo

**Batch:** S23 | **Stage:** Seed/Series A | **Location:** San Francisco & Zurich | **Team Size:** 7

---

## 1. Executive Summary

SID is an AI research lab building retrieval models that can search, find, and reason over any
data source with greater accuracy and lower cost than existing embedding-only or frontier LLM
approaches. The company's first model, SID-1, is an agentic search model that reportedly
doubles embedding-only accuracy and outperforms frontier models on complex search tasks. SID
is backed by YC, Canaan, Rebel, and General Catalyst, with angels from Anthropic, DeepMind,
OpenAI, MIT, Cognition, Cursor, and Jeff Dean. This is a deeply technical team from ETH
Zurich with a credible research thesis: retrieval is the binding constraint on how well AI
systems can leverage real-world context, and today's RAG systems are fundamentally limited
by poor retrieval quality. The investment thesis is a bet on (1) the correctness of the
retrieval-as-foundational-capability thesis and (2) the team's ability to commercialize
research before well-funded incumbents catch up.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | SID |
| Founded | 2023 |
| Website | https://www.sid.ai |
| GitHub | https://github.com/sidhq |
| YC Batch | S23 (Summer 2023) |
| Tagline | AI research lab for retrieval |
| Industry | Artificial Intelligence / Infrastructure / AI |
| Investors | YC, Canaan, Rebel, General Catalyst + Anthropic/DeepMind/OpenAI angels |

SID positions itself as a research lab first, product company second -- a positioning that
attracts elite technical talent and investor confidence in the long-term vision. The framing
of "context imposes the upper bound" on AI capability is intellectually compelling and
resonates with practitioners building RAG systems and agent pipelines.

---

## 3. Problem & Market Opportunity

**The Problem:** Every AI application using external data depends on retrieval to surface the
right context. Today's retrieval systems are inadequate:

- **Embedding-only search (RAG):** Fast but semantically shallow; misses complex multi-hop
  queries, temporal reasoning, and abstract concepts.
- **Frontier LLM search:** Accurate but slow, expensive, and not optimized for structured
  retrieval tasks at scale.
- **Keyword search (BM25, Elasticsearch):** Fast but lexically brittle; fails on paraphrasing
  and semantic variation.

The result: AI applications consistently underperform because the retrieval layer fails to
surface the right context. This affects every enterprise AI deployment, every RAG pipeline,
every AI agent that needs to act on real-world information.

**The Market:**
- The vector database and retrieval infrastructure market is estimated at $1-2B in 2024,
  growing to $10B+ by 2028.
- Enterprise AI application spending (where retrieval is a core component) is projected to
  exceed $50B by 2027.
- SID's total addressable market is any organization deploying AI with proprietary data --
  essentially every enterprise AI buyer.

---

## 4. Solution & Product

SID's core product is SID-1, described as an "agentic search model" that:

- **Doubles embedding-only accuracy:** On standard retrieval benchmarks, SID-1 achieves 2x
  the accuracy of pure embedding approaches (e.g., OpenAI ada-002, Cohere Embed, Voyage).
- **Outperforms frontier models on complex search:** On tasks requiring multi-hop reasoning,
  temporal filtering, and abstract concept retrieval, SID-1 beats GPT-4 class models.
- **Agentic architecture:** Unlike passive embedding lookup, SID-1 can decompose queries,
  issue sub-queries, and synthesize results -- behaving more like a research analyst than
  a keyword matcher.

The positioning as a "model" rather than a "platform" or "tool" is intentional: SID is
building a foundational AI capability, not just a product feature. This implies (1) API-based
distribution, (2) potential for model licensing or OEM agreements with enterprise software
vendors, and (3) a research moat that compounds over time.

---

## 5. Business Model

SID's most likely monetization model is API-based pricing:

| Revenue Stream | Description |
|---|---|
| API usage (query-based) | Per-search or per-token pricing for retrieval queries |
| Enterprise contracts | Annual contracts for dedicated retrieval infrastructure |
| Model licensing | OEM agreements with software vendors embedding SID-1 |
| Research partnerships | Collaborative agreements with AI labs or enterprises |

Given the research lab positioning, SID may pursue a hybrid model: open-source community
building (GitHub presence confirms this is active) paired with a commercial API for production
workloads -- similar to Hugging Face, Cohere, or Voyage AI.

---

## 6. Competitive Landscape

| Competitor | Approach | Weakness vs. SID |
|---|---|---|
| OpenAI Embeddings | Embedding-only retrieval | SID-1 claims 2x accuracy; limited agentic capability |
| Cohere Rerank/Embed | Retrieval-focused models | SID claims superiority on complex multi-hop queries |
| Voyage AI | Embedding models | Similar positioning; less agentic; smaller team |
| Pinecone/Weaviate/Qdrant | Vector databases | Infrastructure layer, not model layer; complementary |
| LlamaIndex/LangChain | RAG orchestration frameworks | Orchestration, not retrieval models; SID plugs in |
| Perplexity AI | Consumer search with AI | Consumer-focused; SID targets enterprise/developer |

SID's differentiation is the "agentic search model" framing -- combining retrieval with
reasoning rather than treating them as separate steps. If SID-1's benchmark claims hold up,
this is a meaningful quality advantage in an increasingly crowded embedding model market.

---

## 7. Traction & Milestones

- YC S23 batch (Summer 2023)
- Raised from Canaan, Rebel, and General Catalyst -- top-tier institutional investors
- Angel investors from Anthropic, DeepMind, OpenAI, MIT, Cognition, Cursor, Applied Compute,
  Prime Intellect, Standard Intelligence, and Jeff Dean (former Google Brain lead)
- SID-1 model launched and described on company website with performance claims
- GitHub presence (sidhq) confirms active development
- 2 open job postings -- targeted hiring for a lean research team
- Featured in Chicago Booth Review coverage of AI startup funding (July 2023)
- Team maintains presence in both San Francisco and Zurich

---

## 8. Team

| Name | Role | Background |
|---|---|---|
| Maximilian-David Rumpf | CEO & Co-Founder | ETH Zurich researcher in AI accelerator design; worked with the professor who developed Google's TPU architecture; German national excellence scholarship (top 0.5% of students) |
| Lotte Seifert | Co-Founder | CS from ETH Zurich; Economics from University of St. Gallen; focus on personal data utility |

**Assessment:** This is an unusually strong technical founding team for a seed-stage company.
ETH Zurich is Europe's premier technical university (consistently ranked alongside MIT and
Caltech in CS and engineering). Rumpf's work on AI accelerator design gives him a systems-
level understanding of AI that few founders possess. Seifert's dual CS/Economics background
positions her well for enterprise product and BD. The angel network from Anthropic, DeepMind,
OpenAI, and Jeff Dean suggests the team has earned the field's elite researchers' respect
through demonstrated capability, not just credentials.

---

## 9. Financials & Use of Funds

YC S23 standard funding ($500K) plus institutional seed round from Canaan, Rebel, and General
Catalyst. Exact raise amount not public; institutional participation at this stage typically
implies $2-8M raised.

**Expected use of funds:**
- Model research and training compute (likely the largest cost: training frontier retrieval
  models requires substantial GPU hours)
- Engineering and research team expansion (2 open roles)
- API infrastructure and developer tooling
- Enterprise sales and partnerships

**Burn profile:** Research labs burn more than typical SaaS startups due to compute costs.
The institutional backing suggests sufficient runway for a 12-24 month R&D cycle.

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Benchmark claims not validated independently | High | Request independent evaluation on customer data; validate SID-1 on real enterprise queries |
| OpenAI/Anthropic/Google building better native retrieval | High | Research moat requires continuous publication and model iteration; API lock-in through integrations |
| Commercialization gap (research lab vs. enterprise sales) | High | Must build enterprise GTM alongside research; Seifert's economics background helps |
| Small team (7) competing with well-resourced labs | Medium-High | Specialization advantage; lean team moves faster on a narrow problem |
| Compute costs for training frontier retrieval models | Medium | Institutional funding provides runway; model efficiency research reduces marginal cost |
| Developer adoption vs. enterprise sales tension | Medium | Must choose a GTM motion; developer-led growth vs. enterprise direct are different motions |
| IP and data ownership for models trained on enterprise data | Medium | Must build appropriate data governance before enterprise deployments |

---

## 11. Investment Recommendation

**Rating: High Conviction -- Prioritize Investment Decision**

SID is one of the most technically credible seed-stage AI research labs in the YC portfolio.
The founding team's credentials (ETH Zurich + AI accelerator research + German national
excellence scholarship) combined with the angel investor roster (Anthropic, DeepMind, OpenAI,
Jeff Dean) represent genuine signal, not just pedigree marketing. The retrieval problem is
real, unsolved at the quality level AI applications require, and commercially important to
every enterprise AI deployment.

The investment risks are primarily execution risks: can the team translate research excellence
into commercial traction before better-resourced incumbents close the quality gap? The
institutional backing from Canaan and General Catalyst suggests sophisticated investors have
already made this bet.

**Recommended next steps:** Evaluate SID-1 on a representative sample of portfolio companies'
retrieval use cases; speak with Jeff Dean and one Anthropic angel for technical validation;
request revenue or pilot customer data.

---

## 10 Questions for the Founders

1. SID-1 claims to double embedding-only accuracy and outperform frontier models on complex
   search tasks -- can you share the specific benchmarks used, and how do results compare
   when tested on enterprise customer data rather than public benchmark datasets?

2. What is the revenue or commercial traction today -- paying customers, pilot agreements,
   API usage volume -- and what is the primary go-to-market motion?

3. How do you maintain a research advantage as OpenAI, Cohere, and Google continuously
   improve their own embedding and retrieval capabilities? What is the roadmap for SID-2?

4. The angel investor network from Anthropic, DeepMind, and OpenAI is exceptional. How
   active are these advisors -- technical feedback, customer introductions, or primarily
   signal value?

5. Jeff Dean's involvement is notable. What is the nature of that relationship -- advisor,
   angel investor -- and how specifically does it influence your research direction or
   commercial strategy?

6. Training frontier retrieval models is compute-intensive. What is your current monthly
   compute spend, and how does unit economics of model training scale as you improve SID-1?

7. How do you think about the open-source vs. proprietary model trade-off? A fully open
   model builds developer trust but forfeits commercial leverage; fully proprietary limits
   adoption. What is your strategy?

8. Enterprise retrieval requires connecting to proprietary data in secure environments. What
   is your data residency, security, and compliance posture -- do you support on-premise
   or VPC deployment?

9. The dual geography (San Francisco + Zurich) is unusual for an early-stage startup. How
   are you managing team coordination, and what specific advantage does the Zurich presence
   provide beyond access to ETH talent?

10. What does success look like in three years -- standalone retrieval API at scale,
    acquisition by a major AI lab, or foundational model company that expands beyond
    retrieval? And which outcome do the founders personally want to pursue?
