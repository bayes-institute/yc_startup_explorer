# Investment Memo: Feyn

**Prepared by:** VC Analyst
**Date:** August 2026
**Batch:** YC P25 (Spring 2025)
**Stage:** Pre-Seed / Seed

---

## 1. Executive Summary

Feyn is a three-person San Francisco team offering an end-to-end service for building custom ML models trained on client proprietary data, with continuous learning loops that keep models improving in production. Unlike API wrappers or no-code ML tools, Feyn provides white-glove engineer-led delivery: reviewing the client workflow, agreeing on quality definitions, refining existing infrastructure, training a domain-specific model, and then running ongoing retraining as new production data accumulates. The open-source portfolio -- Chonkie (data ingestion library, official LlamaIndex integration), FeyNoBg (SOTA background removal model, benchmark-leading on 4 of 8 datasets) -- demonstrates genuine ML research depth and a community-building instinct. Core risk: how does Feyn productize its methodology to achieve venture-scale outcomes without linear headcount growth?

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Feyn |
| Founded | 2025 |
| Batch | YC P25 |
| HQ | San Francisco, CA |
| Team Size | 3 |
| Website | usefeyn.com |
| GitHub | github.com/feyninc |
| Sectors | AI/ML, Developer Tools, B2B Services |

Feyn's core offering is a managed model-training service. Clients bring a workflow with quality problems; Feyn engineers diagnose it, define success metrics jointly, build a specialist model fine-tuned on client data. Post-deployment, Feyn maintains a training loop where new production cases continuously improve the model. Open-source libraries (Chonkie, Memchunk, Catsu, MTCB) serve as community assets and top-of-funnel tools.

---

## 3. Problem & Market Opportunity

General-purpose foundation models (GPT-4, Claude, Gemini) are impressive but generic. For production AI workflows -- where reliability, latency, cost, and domain specificity matter -- off-the-shelf models consistently underperform. Companies patch general models repeatedly when edge cases fail and never achieve the quality bar required for full automation. The problem is acute for: (1) high-stakes rare cases costly to get wrong, (2) domain-specific data formats that general models struggle with, (3) latency/cost-sensitive pipelines where frontier-model inference is prohibitive.

**Market opportunity:** Enterprise AI spending is growing rapidly. The shift from AI pilot to AI in production drives demand for specialized models that meet quality thresholds general models cannot. Feyn targets the layer between raw foundation models and end-user applications -- currently fragmented across internal ML teams, boutique consultancies, and ad hoc fine-tuning. The open-source work (Chonkie/LlamaIndex integration) provides distribution into the developer community building RAG and agentic AI products.

---

## 4. Solution & Product

**Service Methodology (four phases):**

1. **Discover:** Review client AI setup, co-define quality metrics. Nothing changes until there is mutual agreement -- disciplined intake that reduces scope creep.
2. **Refine:** Sharpen the existing stack with better context engineering and plumbing fixes. Quick win in days; cleaner training samples.
3. **Specialize:** Train a custom model on client data, optimizing for the happy path and rare costly edge cases. Client owns the weights.
4. **Compound:** New production cases feed back into a training loop. Model keeps improving automatically without repeated client engagements.

**Open-Source Portfolio:**
- **Chonkie:** Data ingestion/chunking library for RAG pipelines. Official LlamaIndex integration (llama-index-node-parser-chonkie on PyPI). 9 chunking strategies including recursive, semantic, neural, code.
- **Memchunk:** Memory-efficient chunking.
- **MTCB (Massive Text Chunking Benchmark):** Benchmarking framework for text chunking approaches.
- **FeyNoBg:** 263M-parameter background removal model. Leads on 4 of 8 benchmarks: UHRSD-TE (0.981 vs. BiRefNet 0.957), HRSOD-TE (0.983 vs. S3ODNet 0.961), DIS5K (0.961 vs. FlowDIS 0.951), DAVIS-S (0.977 vs. BiRefNet 0.975). Published July 2026.
- **NoBg Library:** Python library for running and training background removal models. Higher throughput and lower GPU memory than original BiRefNet.

---

## 5. Business Model & Unit Economics

**Revenue Model (inferred):**
- Project-based fees for Discover/Refine/Specialize phases (estimated $25K-$150K+ depending on scope)
- Ongoing retainer/subscription for Compound phase (model retraining, monitoring, support)
- Potential future: managed inference hosting for client-owned weights

**Unit Economics:** At 3 people, Feyn can support 2-4 concurrent clients. The key scaling question: can the Compound phase be productized (automated training pipelines, self-serve dashboards) to reduce engineering hours per client? Moving toward a platform model -- where clients self-serve the retraining loop -- dramatically improves economics. Open-source tooling could become a freemium entry point into paid services.

---

## 6. Traction & Metrics

Feyn is early-stage (founded 2025, YC P25). Observable signals:
- **Research credibility:** FeyNoBg (July 2026) beats BiRefNet/S3ODNet across 8 benchmarks. Methodology reflects genuine ML research rigor.
- **Open-source adoption:** Chonkie is an official LlamaIndex integration, implying meaningful community adoption and ecosystem endorsement.
- **Developer community:** Blog posts, GitHub presence, Hugging Face model releases, and LlamaIndex integration indicate active usage.
- **YC P25 acceptance:** YC conviction in team and approach.

**Key gaps:** ARR, number of paying clients, average contract value, client retention, pipeline.

---

## 7. Team

**Shreyash Nigam -- CEO & Co-Founder:** Previously on-device AI, Ads personalization, and VM memory at Google. On-device AI experience reflects deep expertise in model compression and production deployment. Co-author of the FeyNoBg paper.

**Bhavnick Minhas -- CTO & Co-Founder:** Primary author of Chonkie. Feyn Labs affiliation across the Chonkie LlamaIndex integration. Squarely in the RAG/data pipeline engineering domain.

**Assessment:** Highly technical founding team with demonstrated research output, open-source adoption, and relevant industry experience. Three-person team is lean but appropriate for services-first early stage. Risk: bandwidth -- a client services business with three engineers has very limited capacity. Needs either clear productization path or a high-value selective client model.

**YC Partner:** Pete Koomen (Co-Founder of Optimizely, former YC Group Partner) -- strong signal given Koomen's experience scaling B2B SaaS from zero.

---

## 8. Competitive Landscape

| Competitor | Model | Weakness vs. Feyn |
|---|---|---|
| Scale AI / Turing | Data labeling + fine-tuning | Commodity data ops; less end-to-end model ownership |
| Weights & Biases / MLflow | ML tooling/tracking | Tooling, not services; client needs internal ML team |
| Hugging Face | Model hub + AutoTrain | Self-serve; no white-glove engineering partnership |
| Boutique ML consultancies | Custom ML projects | Typically project-based with no ongoing Compound loop |
| Internal ML teams | DIY | High cost, slow, no specialization depth |
| OpenAI fine-tuning API | Hosted fine-tuning | Locked to one model family; no weight ownership |

Feyn's differentiation: (1) end-to-end ownership from diagnosis to deployment, (2) client owns the weights, (3) continuous training loop built into the engagement model, (4) open-source research reputation that signals credibility before any sales call.

---

## 9. Investment Thesis

Feyn bets that the next wave of enterprise AI value will be captured at the specialization layer -- domain-specific models trained on proprietary data dramatically outperforming generic APIs for targeted workflows. This is a credible thesis with strong tailwinds: as foundation model capabilities plateau on generic tasks, differentiation shifts to data and specialization.

The open-source strategy (Chonkie, FeyNoBg, NoBg, MTCB) is smart go-to-market: it builds community trust, generates inbound developer interest, and creates a natural funnel into paid services. The LlamaIndex integration places Feyn's tools inside hundreds of production RAG pipelines -- a distribution moat that compounds over time.

The FeyNoBg result is an important signal: this team is doing genuine ML research (novel architecture expansion from 222M to 263M parameters, diverse 26.1K training dataset across 10 sources, rigorous benchmarking) competitive with full-time academic and industrial research labs. That caliber of technical output is rare at seed stage.

The primary uncertainty is the services-to-product transition. If Feyn can productize the Compound loop into a scalable, low-touch platform, the unit economics become compelling.

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Services business does not scale to venture returns | High | Must articulate and execute a productization roadmap; open-source tools are a potential SaaS funnel |
| Foundation models improve rapidly, commoditizing fine-tuning | High | Value is methodology + data flywheel + compound loop, not one-time fine-tuning |
| Team bandwidth limits client capacity at 3 people | High | Must hire quickly post-funding; define concurrent client limits |
| Client churn if Compound loop does not show improvement | Medium | Build metric dashboards showing model drift and retraining gains |
| Open-source reputation does not convert to commercial pipeline | Medium | Must instrument community engagement to sales funnel conversion |
| Competition from well-resourced incumbents | Medium | White-glove approach and weight-ownership model are difficult for platforms to replicate |
| Single-project dependency with small client base | Low-Medium | Diversify across industries early |

---

## 11. Recommendation

**High Interest -- Lean In for Seed Round**

Feyn has the rarest combination in early-stage AI: technical credibility backed by published research, open-source community traction, and a service model that addresses a real enterprise pain point. The FeyNoBg SOTA result and Chonkie/LlamaIndex integration are not typical seed-stage achievements -- they reflect a team operating at research-lab caliber while simultaneously building commercial relationships.

The thesis is valid: specialized models will outperform generic APIs for domain-specific production workflows, and most enterprises lack the internal ML expertise to build and maintain these models themselves. Feyn's end-to-end, weight-ownership model is differentiated from both DIY tooling and data-labeling-only services.

The diligence requirement is a clear answer to the scale question: how does Feyn go from 2-4 concurrent clients to 20-40 without hiring 15 engineers? The productization roadmap is the make-or-break factor.

**Suggested next step:** Meet with both founders, review client contracts/LOIs, and understand the Compound phase automation roadmap.

---

## 12. Founder Questions

1. How many paying clients do you currently have, and what are the average contract sizes for the Specialize phase vs. the ongoing Compound phase?
2. What percentage of your engineering time is consumed per client on average? What does a full client roster look like at your current team size?
3. What is your specific productization roadmap for the Compound phase -- can clients eventually self-serve the retraining loop, and what is the timeline to build that?
4. Chonkie has meaningful LlamaIndex adoption -- are you converting any of those open-source users into commercial Feyn clients? What does that funnel look like?
5. What verticals or use cases have you seen the strongest demand for custom models? Are you staying horizontal or considering a vertical-specific focus?
6. FeyNoBg is impressive -- is Feyn planning to productize background removal as a standalone commercial product, or is this purely a research and community signal?
7. How do you think about competition from OpenAI fine-tuning API, AWS Bedrock fine-tuning, and Google Vertex AI fine-tuning? What do you offer that they cannot?
8. Your model: clients own the weights. How does that affect your ongoing leverage -- if a client owns the weights, what is their reason to keep paying Feyn after the Specialize phase?
9. What is the typical sales cycle from first contact to signed contract? Who is the buyer persona -- CTO, VP of Engineering, Head of Data Science?
10. What is your 18-month plan for team growth, and what are the first 3 hires?
