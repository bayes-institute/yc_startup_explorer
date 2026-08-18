# Shaped - Investment Memo

**YC Batch:** W22 | **Stage:** Post-Series A / Acquired | **Location:** New York City, NY | **Team:** 25 | **Founded:** 2021

---

## 1. Executive Summary

**Status note:** Shaped has been acquired by Whatnot, as disclosed on the company's primary website. This memo is written for portfolio reference and market intelligence purposes; Shaped is no longer available as an independent investment.

Shaped built a real-time retrieval engine that unified personalized search, recommendations, and AI agent memory into a single queryable platform with a behavioral feedback loop. The core innovation was making retrieval user-aware by default — incorporating behavioral signals (clicks, views, purchases) into ranking in real time, creating personalization that improved with every interaction. This differentiated Shaped from static vector databases (Pinecone, Weaviate) that return the same results for the same query regardless of who is asking. Founded in 2021, backed by YC W22 and a disclosed Series A (July 2024), Shaped achieved meaningful enterprise traction including a documented 2.5x engagement lift at New York Magazine (Vox Media). The Whatnot acquisition validates both the technical approach and commercial momentum.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Slug | shaped |
| Website | https://shaped.ai |
| YC Partner | Brad Flora |
| Status | Acquired by Whatnot |
| Industries | Search, AI, Recommendation Systems |

Shaped positioned itself as "the only vector database with a feedback loop" — a real-time relevance engine unifying retrieval, ranking, and personalization learning into a single queryable system accessed via ShapedQL, a SQL-like retrieval query language.

---

## 3. Problem & Opportunity

**The fragmented retrieval stack problem:**

Building personalized search and recommendations at scale traditionally required assembling 5+ separate systems: a vector database, a ranking model service, a behavioral event platform, a feature store, and an experimentation layer. This required 3-6 ML engineers and 6-12 months of infrastructure work before any results.

**The static vector store limitation:**

Vector databases are stateless — they return the same results for the same query regardless of who is asking, what they have clicked before, or what their preferences are. For consumer applications, this is fundamentally insufficient.

**The agent retrieval problem (emergent):**

AI agents that retrieve from noisy vector stores receive poor context, leading to hallucinations, retries, and high LLM token cost. Shaped claimed $0.03 per agent answer vs. $1.50 for naive RAG approaches — a 50x cost reduction through better retrieval precision. This use case expanded the addressable market substantially in 2023-2024.

---

## 4. Product & Technology

**ShapedQL — Core technical differentiator:**

ShapedQL is a SQL-like declarative language for retrieval allowing engineers to express complex ranking logic — combining semantic search, keyword search, user personalization, behavioral reranking, business rules, and diversity constraints — in a single auditable query. From the NYMag case study:

```sql
SELECT *
FROM retrieve(
  similarity(embedding_ref='headline_similarity',
             encoder='interaction_round_robin',
             input_user_id='$user_id', name='headline'),
  similarity(embedding_ref='category_similarity', name='category'),
  filter(where='published_at >= now() - INTERVAL 4 WEEK')
)
WHERE item NOT IN personal_filter(user_id=$user_id)
ORDER BY score(
  expression='(0.5 * headline + 0.25 * vertical + 0.1 * category
    + (0.3 * item.total_pv + item.last_12_pv))
    / pow((now_seconds() - item.article_created_at) / 3600) * 10000'
)
LIMIT 30
```

**Infrastructure specifications:**
- 5B+ document scale
- Under 50ms retrieval latency
- 1,000+ queries per second throughput
- 30+ native data connectors (warehouse batch and real-time streams)
- 99.95% uptime SLA
- SOC 2 Type 2, GDPR, CCPA, HIPAA compliant

**Intelligence layer:**
- ColBERT v2 for late-interaction reranking
- ModernBERT sentence transformers for embedding generation
- Hybrid search combining dense (semantic) and sparse (keyword) retrieval
- Behavioral signal integration: CTR models, conversion models, engagement models
- Feedback loop: every click, purchase, and engagement event refines future rankings automatically

**Use cases from a single platform:** personalized content feeds, hybrid search, product recommendations (home, PDP, cart, email), AI agent context retrieval, similar items, cold start handling.

---

## 5. Business Model

Shaped operated a usage-based SaaS model:
- **Free tier:** $100 in credits, no credit card required — developer evaluation with no friction
- **Paid tiers:** Usage-based pricing scaling with query volume and data volume
- **Enterprise:** Custom contracts with SLA guarantees and dedicated support

The economics scaled naturally with customer success: as a customer's platform grew, Shaped's revenue grew proportionally.

---

## 6. Market Size & Competitive Landscape

**TAM:** AI infrastructure for search and recommendations sits at the intersection of the $30B+ vector database/search market and the $5-10B+ recommendation systems market.

| Competitor | Key Limitation | Shaped Advantage |
|---|---|---|
| Pinecone | Static vector store, no feedback loop | Shaped learns from behavior |
| Weaviate | Open-source, no behavioral signals | No self-hosting required |
| Recombee | Older architecture, limited hybrid search | Shaped outperforms on precision/recall |
| AWS Personalize | Slow iteration cycles | Shaped delivers 7-day time-to-first-experiment |
| Elasticsearch | Keyword search only, no ML ranking | Shaped adds semantic and behavioral ranking |
| Building in-house | 3-6 ML engineers, 6-12 months | Shaped deploys in days |

Shaped published benchmark data showing outperformance vs. AWS Personalize and Recombee on Hit Rate, MRR (Mean Reciprocal Rank), and Precision at K=10.

The Whatnot acquisition itself is a competitive signal: Whatnot operates a live-streaming marketplace with real-time inventory, auction dynamics, and social discovery — one of the most complex personalization environments imaginable. Choosing to acquire rather than build confirms the technical quality.

---

## 7. Traction & Customers

**Documented quantified outcomes (A/B tested):**

| Metric | Lift | Customer |
|---|---|---|
| Page views per session | +2.5x | New York Magazine / Vox Media |
| D6 Retention | +79% | Undisclosed |
| Bookings | +4.9% | Undisclosed |
| Purchases | +9% | Undisclosed |
| Watch Time | +10% and +131% | Undisclosed |
| CTR | +8% | Undisclosed |
| Engagement | +13% | Undisclosed |
| Email CTR | +10% | Undisclosed |
| Item Diversity | +382% | Undisclosed |
| Average Order Value | +16% | Undisclosed |
| Conversion | +2.2x | Undisclosed |

**New York Magazine / Vox Media case study (detailed):**
Vox Media deployed Shaped to power personalized article feeds on New York Magazine. The A/B test vs. the legacy trending feed produced a 2.5x increase in page views per session, alongside subscription conversion rate improvements. The approach combined a multi-embedding model (headline, short description, editorial desk, category), LLM enrichment to standardize raw editorial tags, and a ShapedQL query balancing personalization with a 4-week recency constraint. Post-success, Vox Media is expanding Shaped to additional publications for geo-located restaurant search and keyword article search.

**Team scale as revenue proxy:** A 25-person team in NYC requires significant revenue to sustain. Given team size and Series A, Shaped was likely in the $3-10M ARR range pre-acquisition.

---

## 8. Team

**Tullie Murrell - Founder & CEO**
- AI Researcher at Facebook AI Research (FAIR): one of the most selective AI research environments globally
- Creator of PyTorchVideo: widely adopted computer vision library demonstrating ability to build developer-facing infrastructure that achieves community adoption at scale
- Original core contributor to PyTorch Lightning: evidence of open-source community building — a meaningful distribution moat for developer-facing infrastructure companies

The PyTorch ecosystem background is uniquely suited to building Shaped: creating PyTorchVideo and Lightning required exactly the API design thinking, developer empathy, and infrastructure abstraction skill needed to build ShapedQL. Open-source credibility also drove enterprise inbound that traditional B2B marketing cannot replicate.

---

## 9. Financials & Funding

| Event | Date | Details |
|---|---|---|
| YC W22 | Early 2022 | Standard YC terms |
| Series A | July 2024 | Announced; amount not disclosed |
| Acquired by Whatnot | ~2025-2026 | Terms not disclosed |

Series A followed by acquisition within approximately 12-18 months is a compressed timeline, likely reflecting Whatnot's urgency to internalize personalization capability. Acquisition price is undisclosed; for a 25-person team with Series A funding, documented enterprise traction, and a proprietary retrieval query language, a $50-150M range would not be unreasonable speculation.

---

## 10. Risks (Pre-Acquisition Context)

1. **Query language adoption friction:** ShapedQL required engineers to learn a new language, creating adoption friction in organizations with established retrieval stacks.
2. **Vector database incumbents expanding:** Pinecone, Weaviate, and Qdrant were actively adding ranking and personalization features.
3. **LLM provider competition:** As OpenAI, Anthropic, and Google added memory and retrieval capabilities, the agent retrieval use case faced commoditization pressure.
4. **Revenue concentration:** Heavy exposure to media/publisher and e-commerce customers created correlated risk.
5. **Build vs. buy:** Large platform companies with mature ML infrastructure rarely adopted managed retrieval layers; the sweet spot was mid-market and growth-stage companies.

---

## 11. Investment Recommendation

**Rating: N/A — Company Acquired by Whatnot**

Shaped is no longer independently investable. The Whatnot acquisition represents a successful exit for YC, Brad Flora, and Series A investors.

**Portfolio and market intelligence takeaways:**

- **Developer-led distribution from open source:** Tullie's PyTorch ecosystem work generated enterprise inbound worth multiples of traditional B2B marketing spend. Founders with open-source community standing should be evaluated with a distribution premium.
- **Infrastructure beats vertical applications:** Shaped built a horizontal retrieval platform rather than a vertical recommendation tool, enabling a wider use case surface and making the acquisition more strategic.
- **Feedback loop as durable moat:** The core differentiator — behavioral signal integration into retrieval — created a compounding advantage that static vector stores could not replicate without rearchitecting. The moat was in the data flywheel and query language abstraction, not ML models which commoditize.
- **Agent tailwind timing:** Shaped's pivot to emphasize agent retrieval use cases in 2023-2024 timed perfectly with the agentic AI wave, expanding TAM and creating urgency for enterprise buyers.
- **Acquisition as validation:** Whatnot acquiring Shaped rather than building confirms the technical approach was genuinely differentiated from what the market could assemble from off-the-shelf components.

---

## 10 Founder Questions (Reference - Pre-Acquisition Context)

1. **Feedback loop mechanics:** How exactly does the behavioral feedback loop update the retrieval layer — are you updating embedding weights, training new ranking models, or adjusting query parameters, and on what latency cadence?

2. **ShapedQL developer experience:** What was the median time from first API call to production deployment? Where in the onboarding flow did developers most often require support?

3. **Agent retrieval vs. recommendations:** These serve different buyer personas (AI engineers vs. product/engineering leads). How did you balance go-to-market resources between the two use cases?

4. **Benchmark methodology:** Your outperformance vs. AWS Personalize and Recombee on Hit Rate, MRR, and Precision at K=10 — what datasets, evaluation protocol, and baseline configurations did you use?

5. **Pricing at production scale:** For a customer running 1B+ monthly queries, what did Shaped cost vs. the equivalent self-built stack with Pinecone plus Cohere plus Redis plus custom ranking pipelines?

6. **Whatnot acquisition rationale:** What made Whatnot the right outcome vs. raising a Series B and remaining independent? Was this driven by their strategic urgency, investor preferences, or your assessment of the competitive landscape?

7. **Cold start in new verticals:** Your documented case studies are media-heavy. How did you handle cold-start problems for e-commerce or marketplace customers with different interaction density?

8. **Churn analysis:** What caused any customer churn you experienced, and what was the typical expansion path from a customer first deployment to 12 months in?

9. **Open core consideration:** Given your open-source background (PyTorchVideo, Lightning), did you seriously consider an open-core model? What drove the decision to go fully managed SaaS?

10. **Post-acquisition roadmap:** Will Shaped's retrieval platform continue to serve external customers under Whatnot, or will it be internalized as exclusive infrastructure?
