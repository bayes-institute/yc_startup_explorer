# Ecliptor — VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** Artificial Intelligence, B2B, Sales
**Team:** Andre Fu (CEO), Nanki Grewal (Co-founder) | **Founded:** 2023 | **Website:** ecliptor.ai
**Data Confidence:** Very Low — website is a coming-soon placeholder; no live product, no public description, no launches, no press; all signal from YC metadata and founder bios.

---

## Industry Reality and Underlying Pain (3-4 paragraphs)

The embedding layer of enterprise AI stacks has become one of the most contested and least understood areas of the modern ML infrastructure market. Businesses adopting large language models for sales and GTM workflows routinely encounter a fundamental mismatch: general-purpose embeddings trained on internet-scale corpora do not capture the semantic nuance of industry-specific sales language, product taxonomy, or buyer intent signals. The result is retrieval-augmented generation systems that surface irrelevant context, chatbots that misclassify intent, and lead-scoring models that misrank prospects. The pain is real but diffuse, showing up as poor conversion rates and engineering cycles spent on prompt hacks rather than root-cause fixes.

The B2B sales technology market, estimated at over $10 billion in annual software spend, has seen a wave of AI feature additions bolted onto legacy CRMs, SEPs, and data enrichment tools. These bolted-on AI features share a common weakness: they rely on commodity embeddings from OpenAI, Cohere, or open-source models that were never tuned for the transactional, relational, and organizational language that defines enterprise selling. A sales team querying whether a prospect is actively evaluating alternatives needs an embedding model that understands competitive displacement language, not one optimized for Wikipedia-style factual recall.

The timing pressure on this problem is accelerating. As RAG-based pipelines become standard enterprise architecture, the quality ceiling imposed by upstream embeddings becomes increasingly visible. Enterprises that invested early in vector databases (Pinecone, Weaviate, Qdrant) are now discovering that the database is the least of their problems; the representation quality of what gets stored is the binding constraint on downstream accuracy. This creates a wedge for a specialized embeddings provider that can offer domain-tuned models or a fine-tuning platform aimed at specific verticals, starting with sales.

Ecliptor's positioning at the intersection of embeddings and B2B sales suggests the founders identified this wedge specifically: an enterprise AI infrastructure play disguised as a sales tool. If the product is an embeddings fine-tuning or retrieval platform purpose-built for GTM workflows, it addresses a problem that existing AI infrastructure players (who compete on breadth) and CRM-native AI vendors (who compete on workflow integration) both neglect.

## Why This Problem Deserves a Company Now

The commoditization of base LLMs has redirected enterprise AI competition to the data and representation layer. In 2023-2024, the winning question shifted from which LLM to use to how to make that LLM work reliably on proprietary data. Embeddings are the first conversion step between raw enterprise data and usable AI signal. A company that solves domain-specific embedding quality for a high-value vertical like B2B sales captures leverage at the root of the AI value chain — every downstream AI application (search, scoring, forecasting, outreach personalization) improves if the embeddings improve. The window for a purpose-built embeddings company is open specifically because hyperscalers offer generic models, while customers who need specialization lack the ML resources to build their own.

## What Customers Did Before

Enterprise sales teams working to improve AI-powered workflows either (a) used off-the-shelf embeddings from OpenAI or Cohere and accepted degraded performance, (b) employed dedicated ML engineers to manually curate training data and fine-tune models — a process taking months and requiring specialized expertise most sales organizations do not have — or (c) purchased AI features bundled into CRM or SEP vendors where the embedding quality was a black box beyond customer control. None of these alternatives was satisfactory for mid-market or enterprise buyers who wanted reliable AI without a large ML headcount.

## Product Mechanics

Based solely on the YC category (AI and Embeddings, B2B, Sales) and the founders' ML backgrounds (recommender systems, deep learning research), the probable product architecture is one of: (1) a fine-tuning platform that allows sales-tech buyers to customize embedding models on their proprietary CRM, call recording, and email data; (2) pre-trained domain-specific embedding models for sales and GTM use cases distributed via API; or (3) an embedding-powered semantic search and retrieval layer that plugs into existing sales workflows. The website offers no confirmation of which direction the product has taken. The founders' Twitch ML background in recommendations suggests the product likely has a retrieval or ranking component built on learned representations rather than a pure fine-tuning tooling play.

## Key Wedge and Differentiation

The founders carry genuine research credibility — four papers across CVPR, ICCV, and NeurIPS is an unusual pedigree for a sales-tech company and signals the team is approaching the embedding problem from first principles rather than wrapper engineering. The Twitch recommender systems background is directly relevant: large-scale item-to-item and user-to-item recommendation at streaming scale requires exactly the kind of high-quality embedding pipeline that sales AI currently lacks. If they are bringing recommender system methodology to B2B sales signal, the differentiation is real and hard to replicate with off-the-shelf tooling.

## Customer Profile

Ideal early customers would be revenue operations leaders, sales engineering teams, or AI/ML teams at mid-market SaaS companies (500-5,000 employees) who have already deployed a CRM, a sales engagement platform, and a vector database, but are frustrated by the accuracy ceiling of their AI features. Secondary buyers could be AI vendors building vertical sales products who need a better embeddings foundation than commodity providers offer.

## Business Model and Pricing

No pricing is publicly disclosed. Given the B2B category and the infrastructure nature of the product, the most likely model is API consumption-based pricing (per embedding or per token), potentially combined with a platform fee for fine-tuning compute. Comparables in the embeddings-as-a-service space (Cohere, VoyageAI) charge between $0.0001 and $0.001 per 1,000 tokens. A differentiated vertical offering for enterprise sales could command a 3-5x premium over commodity rates if accuracy gains can be demonstrated in controlled trials.

## Competitive Landscape

Direct competitors in domain-specific embeddings include VoyageAI (domain-tuned retrieval models, acquired by Anthropic), Cohere (enterprise embeddings), and open-source alternatives (BGE, E5, GTE). Indirect competition comes from AI-native sales platforms (Gong, Clari, Outreach) that bundle embeddings inside closed products and from hyperscalers (OpenAI Ada-002, Google textembedding-gecko) offering commodity models. The competitive moat depends on whether Ecliptor's embeddings demonstrably outperform on sales-specific benchmarks and whether sales-specific training data is proprietary enough to be difficult to replicate.

## Expansion Path

A beachhead in B2B sales embeddings could expand in two directions: (1) horizontal — apply the same domain-tuning methodology to adjacent verticals (legal, healthcare, financial services) where general embeddings also underperform; (2) vertical — move up the stack from infrastructure (embeddings API) to application layer (sales intelligence features, lead scoring, deal prediction) where margins are higher and switching costs accumulate through workflow integration. The research background positions the team to publish benchmarks that establish credibility and drive inbound demand from technical buyers.

## What Is Missing from Public Data

The most critical unknowns are: (1) whether there is a live product and any paying customers; (2) the specific product form (fine-tuning platform, API, or application); (3) revenue and ARR, if any; (4) the full founding team composition; (5) why the website has been in coming-soon state well into 2026; and (6) whether the founders pivoted or narrowed the original concept. The absence of any YC launch post and no product description is a significant yellow flag at this stage of the company's age.

## Founder Interview Questions

1. What is the current state of the product — do you have paying customers, and if so, what are they paying for specifically?
2. Why has the website been in coming-soon mode for so long, and what delayed the public launch?
3. What is the precise technical definition of embeddings as Ecliptor applies it — domain fine-tuning, contrastive training, retrieval augmentation, or something else?
4. What benchmark did you use to validate that your embeddings outperform commodity alternatives for B2B sales tasks, and what is the measured performance delta?
5. How are you acquiring proprietary sales training data, and what are the data licensing agreements or consent frameworks you have in place?
6. What is the go-to-market motion — PLG through a developer API, or direct enterprise sales — and why?
7. How does the recommender systems work you did at Twitch translate directly into the problem Ecliptor is solving?
8. What does your typical sales cycle look like, and who is the economic buyer — the CRO, the VP of RevOps, or the ML engineering team?
9. What is your narrative for why a specialized embeddings company survives if OpenAI or Cohere launches a sales-vertical fine-tuning offering?
10. What does the fundraising situation look like — have you raised beyond the YC standard deal, and what is your runway?
