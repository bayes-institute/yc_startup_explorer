# Shaped | The only vector database with a feedback loop

**URL:** https://shaped.ai
**Description:** The only vector database with a feedback loop, powering personalised search and recommendations. Shaped has been acquired by Whatnot.

---

## The only vector database with a feedback loop

Connect your data. Shaped handles the embeddings, models & data freshness. Retrieve relevant results in milliseconds.

$100 free credits. No credit card required.

### One query. Any use case.

Retrieve by text, user ID, or item ID — whatever context you have.

### Agent context

01
02
03
04
SELECT doc_id, title, content
FROM
  semantic_search("How do I authenticate the API?"),
  keyword_search("How do I authenticate the API?")

05
WHERE verified = true

06
07
08
ORDER BY
  colbert_v2(item, "How do I authenticate the API?") +
  recency_score(item)

09
10
REORDER BY
  diversity(strength=0.3)

Unlike a vector store, Shaped knows who's asking. Results are personalised per user and get better with every interaction.

### Personalized hybrid search

01
02
03
04
SELECT title, description
FROM
  semantic_search("wireless headphones"),
  keyword_search("wireless headphones")

05
06
07
ORDER BY
  colbert_v2(item, "wireless headphones") +
  click_through_rate_model(user, item)

Blend semantic and keyword search, reranked by what this user actually clicks.

### Built for decisions, not documents

Legacy RAG stacks require endless duct tape. Shaped unifies retrieval, ranking, and learning in one query.

Traditional agent stacks
$1.50 per answer
Retries from bad context add up fast.
$0.03 per answer
50x cheaper. No retries. No surprises.
Retry loops
Hallucinate, retry, repeat.
No retry loops
Right results first time, every time.
Sliced data
5 systems. 5 calls. Bad context.
Unified context
One call. Every data source. Instant.
Static embeddings
Never learn. Never improve.
Feedback loop
Every interaction makes results better.
5 services
Pinecone + Cohere + Redis + pipelines + glue.
One query
Replace your entire retrieval stack.
Text only
Can't retrieve by user or item.
Any context
Text, user ID or item ID.
Similarity matching
No business logic. No personalisation.
Ranks for decisions
Behavioural signals + business rules.
Build everything yourself
Pipelines, connectors, maintenance.
30+ native connectors
Plug in. Stream. Done.

### A unified, queryable relevance engine

Shaped is an end-to-end relevance engine designed for real-time personalization and agent memory.

### Query layer

### Intelligence layer

### Data layer

### Trusted by leading teams

Product and engineering teams use Shaped to drive engagement and revenue

#### 2.5x engagement

#### +79% D6 Retention

#### +4.9% Bookings

#### +9% Purchases

#### +10% Watch Time

#### +8% CTR

#### +13% Engagement

#### +10% Email CTR

#### +382% Diversity

#### +16% AOV

#### 2.2X Conversion

#### +131% Watch Time

### 10x

#### Increase in experimentation velocity

Ship and test new ranking models in days, not months

### ~7 days

#### Time to first experiment

From data connection to production in under a week

### Connect your stack. Unify your data.

Combine batch and real-time data in a single schema

### Built for every use case

One engine to power recommendations, search, and agent retrieval across your entire application

#### For you feeds

Personalized content feeds that adapt in real-time to user behavior.

#### Search & discovery

Hybrid search combining keyword and semantic relevance.

#### Agent retrieval

Power AI agents with contextual memory and retrieval.

#### Similar items

Content-based and behavioral similarity at scale.

#### Personalized email

Dynamic email content personalized per recipient

#### AI assistants

Context-aware recommendations for conversational AI

### 30+ Native Connectors

Ingest raw event logs directly from your warehouse or real-time streams. No ETL required.

### Enterprise-grade security

SOC 2 Type II certified, GDPR/HIPAA compliant, and backed by a 99.95% uptime SLA.

Secure + Compliant
SOC 2 Type 2, GDPR,  CCPA,  HIPAA
Enterprise scale
5B+ documents
Reliable
99.95% Uptime

### Enterprise ready

Secure
                SOC 2 Type 2
              
            
            
              
                
                Compliant
                GDPR,  CCPA, HIPAA
              
            
            
              
                
                Fast
                <50ms Latency
              
            
            
              
                
                Reliable
                99.95% Uptime
              
            
            
              
                
                Scalable
                1,000+ QPS

---
## Images

![image](images/01_Shaped_Logo_Horizontal_White.svg)
![image](images/02_Shaped_Logo_Horizontal_White.svg)
![+79% D6 Retention](images/04_69262abc72ad6e74aa527e80_690b86a61c9.png)
![+4.9% Bookings](images/05_69261e0c84a1762b84f0f3f1_690cc9b86f6.png)
![+9% Purchases](images/06_68f85e3794f751ac049a1c99_TIPSY_FEB-3.png)
![+10% Watch Time](images/07_68f85e7da5eeb2603685ad4e_image_202.png)
![+8% CTR](images/08_68f85ebedd879d8a97fe8671_image_203.png)
