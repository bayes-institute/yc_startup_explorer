# Shofo -- Investment Memo

**Batch:** W26 | **Stage:** Pre-seed/Seed | **Location:** San Francisco, CA | **Team Size:** 4

---

## 1. Executive Summary

Shofo is building the world's largest searchable video library for AI training data. The company
aggregates billions of videos, then deploys AI agents to find, label, and deliver custom datasets
to AI labs on demand -- turning a process that took months into a matter of days. With frontier
AI labs and robotics companies facing a severe shortage of high-quality, domain-specific video
training data, Shofo is positioned at a critical chokepoint in the AI value chain. The founding
team brings complementary backgrounds in economics, NLP/statistics, and software engineering
from AWS and MIT. The core risk is execution speed against well-funded incumbents; the core
opportunity is that video data demand is outpacing supply by an order of magnitude.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Shofo |
| Founded | 2025 |
| Website | https://shofo.ai |
| YC Batch | W26 (Winter 2026) |
| Tagline | The World's Largest Video Library |
| Industry | AI / Data Labeling / Infrastructure |
| Group Partner | Jared Friedman |

Shofo's core product is a video data marketplace powered by agentic search and automated
labeling pipelines. A customer specifies a dataset requirement -- e.g., 100K hours of cooking
videos where someone holds a pan, with chain-of-thought reasoning annotations -- and Shofo's
agents search the indexed library, extract the matching subset, route it through the labeling
pipeline, and deliver a training-ready dataset.

---

## 3. Problem & Market Opportunity

**The Problem:** AI labs training video-understanding models, multimodal LLMs, robotics systems,
and autonomous agents need massive quantities of high-quality, domain-specific labeled video data.
The current process is fragmented: labs either scrape the internet without reliable quality
control, contract with manual labeling houses (slow, expensive), or do it entirely in-house
(resource-intensive). Timelines of three to six months for a single dataset are common.

**The Market:**
- The global AI training data market was estimated at $2-3B in 2024 and is projected to exceed
  $10B by 2028, with video data as the fastest-growing segment.
- Video constitutes ~80% of global internet traffic. Video generation models (Sora, Runway,
  Kling) and embodied AI (robotics, autonomous vehicles) have created an acute demand inflection.
- Robotics companies alone are spending tens of millions annually on video training data.
- Adjacent buyers: multimodal LLM labs, video search/recommendation AI teams, surveillance AI,
  sports analytics firms, and content moderation platforms.

**TAM/SAM:** The total addressable market for AI video data infrastructure is plausibly $5-15B
over five years. Shofo's serviceable market is frontier AI labs and well-funded generative AI
startups -- a concentrated group with large per-deal contract sizes.

---

## 4. Solution & Product

Shofo operates a three-layer stack:

1. **Index:** An aggregated, queryable library of billions of videos sourced from the internet
   and proprietary channels. The scale of the index is the primary defensible asset.

2. **Agentic Search:** AI agents take a plain-language dataset specification and query the index
   using semantic search, metadata filtering, and visual understanding.

3. **Labeling Pipeline:** Extracted video subsets are routed through annotation workflows
   producing semantic labels, bounding boxes, captions, or reasoning annotations at scale
   with human QA oversight.

The end-to-end value proposition: a lab describes what it needs, Shofo delivers a training-ready
dataset in days rather than months, at a fraction of the cost of manual collection and labeling.

---

## 5. Business Model

Shofo pursues an enterprise data contract model, with pricing driven by:
- Volume of video hours
- Annotation complexity (raw clips vs. dense labels vs. reasoning traces)
- Turnaround time (expedited delivery premium)
- Exclusivity or licensing terms

Average contract values likely range from $100K to $2M+ for frontier lab customers.
Recurring demand grows as labs iterate on models.

---

## 6. Competitive Landscape

| Competitor | Approach | Weakness vs. Shofo |
|---|---|---|
| Scale AI | Full-service data labeling, broad modalities | Less specialized video index; expensive |
| Sieve (YC W22) | Video data lab for frontier AI | More established; direct competitor |
| AWS Data Exchange | Marketplace model | No labeling; limited AI-native search |
| Appen / Lionbridge | Human annotation bureaus | Slow, manual, no proprietary index |
| In-house lab teams | Custom scraping and labeling | Resource-intensive; labs prefer to outsource |

Shofo's differentiation lies in the combination of an indexed video library (proprietary asset),
agentic search (speed), and an integrated labeling pipeline (end-to-end). The key question is
whether the video index is meaningfully larger and more curated than what competitors can build.

---

## 7. Traction & Milestones

Based on publicly available information (W26 batch, early 2026):
- YC W26 acceptance is a meaningful signal of team and idea quality
- Group partner Jared Friedman brings deep AI/infrastructure domain expertise
- No public revenue figures or customer announcements; company is pre-public-launch
- YC launch post confirms the product and the "world's largest video library" positioning

Key milestones to watch:
- First paying enterprise customer (frontier AI lab)
- Dataset delivery at scale (>1M hours indexed; >10K hours delivered per order)
- Annotation quality metrics vs. human baselines
- Revenue run rate at end of YC batch

---

## 8. Team

| Name | Role | Background |
|---|---|---|
| Braiden Dishman | CEO & Co-Founder | UCSB Economics; previously AWS |
| Andre Braga | Head of AI & Co-Founder | UCSB Statistics & Data Science; previously MIT research |
| Alexzendor Misra | CTO & Co-Founder | UCSB (dropout); previously CEO of Correkt (43K users) |

**Assessment:** The team is young and largely pre-experience at the scale they are targeting.
AWS experience (Dishman) is relevant for infrastructure buyers. MIT research (Braga) and prior
product CEO experience (Misra) add credibility. The team size of four is lean for the scope
of infrastructure being claimed. The UCSB connection suggests a tight-knit, trust-based group.

---

## 9. Financials & Use of Funds

At the W26 stage, Shofo has raised its YC standard deal ($500K SAFE) plus any pre-batch seed.
No additional raise has been publicly announced.

**Expected use of funds:**
- Infrastructure for video indexing and storage (likely the largest cost center)
- Model development for agentic search and labeling
- First enterprise customer acquisition (sales and BD)
- Team expansion (ML engineers, data engineers)

Capital intensity is a concern: building and maintaining a petabyte-scale video index requires
significant cloud and compute spend before revenue materializes.

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Competition from Sieve (YC W22, more mature) | High | Agent-first positioning; differentiation must be sharpened |
| Capital intensity of video storage at scale | High | Early customer contracts fund infrastructure; prioritize paid pilots |
| Data rights and licensing exposure | High | Complex legal landscape; build licensing framework early |
| Small team for claimed scope | Medium | Focus on a narrow vertical before expanding |
| AI lab customers building in-house | Medium | Speed and cost advantage must remain substantial |
| Index quality vs. quantity trade-off | Medium | Back the "world's largest" claim with curation quality |
| Enterprise sales cycle length | Low-Medium | YC network shortens initial sales cycles |

---

## 11. Investment Recommendation

**Rating: Cautious Interest / Watch**

Shofo is attacking a real and growing problem -- the video data bottleneck for frontier AI labs
-- with a technically coherent approach. The on-demand, agentic delivery model is differentiated
if executed well. However, several factors warrant caution at this stage:

1. **Competitive overlap with Sieve** is the most pressing concern. Both are YC-backed, SF-based
   video data companies targeting frontier AI labs. Shofo needs a clear differentiation answer.
2. **Team maturity** is below average for this level of infrastructure. Prior experience is
   promising but thin for an enterprise infrastructure business.
3. **Data rights risk** is non-trivial in the current legal environment around AI training data.

**Recommended next steps:** Request a product demo of the agentic search pipeline; validate the
index scale claim; understand current customer pipeline; assess legal framework for video
licensing. Re-evaluate at first revenue milestone.

---

## 10 Questions for the Founders

1. How do you define "world's largest video library" -- by raw hours, unique clips, or annotated
   clips -- and how do you verify this claim against Sieve, Scale AI, or what a large lab
   might build internally?

2. What are the licensing and rights arrangements for the videos in your index? Have you received
   any legal challenges or DMCA notices, and how are you building a defensible rights framework?

3. Who are your first paying customers, and what was the exact dataset specification they
   requested? What was the delivery time and their satisfaction with quality?

4. How does your agentic search layer work technically -- what models, what retrieval approach
   -- and how do you measure annotation accuracy relative to human ground truth?

5. Sieve is a W22 company with three additional years to build. Where specifically do you win
   against them in a head-to-head evaluation by a frontier AI lab?

6. What is the cost to index one hour of video end-to-end (storage plus compute), and what is
   the margin structure on a delivered, annotated dataset?

7. The company is four people targeting an infrastructure problem requiring petabyte-scale
   storage, agentic AI pipelines, and enterprise sales. Where do you hire next, and what is
   the critical path to first $1M ARR?

8. How are you sourcing video that is not publicly available on the internet -- proprietary
   collections, partnerships, simulated environments -- and how significant is that proprietary
   sourcing to your competitive moat?

9. Video generation (Sora, Runway, Kling) is advancing rapidly. How does synthetic video factor
   into your roadmap -- as a complement, a threat, or a new product line?

10. If a major cloud provider (AWS, Google, Azure) launched a competing managed video data
    service tomorrow, what is the 12-month survival strategy, and what do you have that they
    cannot easily replicate?
