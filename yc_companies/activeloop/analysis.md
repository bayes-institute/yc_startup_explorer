# Activeloop -- VC Analyst Investment Memo

**YC Batch:** S18 (Summer 2018) | **Location:** San Francisco, CA | **Category:** Computational Storage / Deep Learning / Generative AI / Open Source
**Team:** 15 employees | **Founded:** 2018 | **Website:** https://activeloop.ai
**Data Confidence:** High -- website extensively crawled with product details, use cases, customer logos;
$11M funding round confirmed (March 2024, SiliconANGLE); Gartner Cool Vendor 2024 confirmed;
customers including Bayer Radiology, Google, Waymo, and Intel mentioned in public sources

---

## Industry Reality and Underlying Pain

The data problem in AI has two distinct phases. The first phase (pre-2023) was about getting clean,
labeled training data into models: enterprises spent enormous resources curating datasets,
managing versions, and streaming data to GPU clusters during training.
The second phase (2024-2026) is about what happens after the model is trained and deployed:
AI systems generate traces, logs, outcomes, and feedback that need to be captured,
remembered, and used to improve the next generation of model behavior.
Neither phase has been well-served by traditional data infrastructure.

For the training data problem: databases like PostgreSQL, cloud data warehouses like Snowflake,
and object stores like S3 were designed for structured business data, not tensors.
A medical imaging dataset containing millions of DICOM files mixed with structured clinical records,
lab values, and genomic sequences cannot be efficiently stored, versioned, queried,
or streamed to a GPU training cluster using any of these tools.
At Bayer Radiology (a crawled customer case study), developers were spending approximately 50% of their time
making data AI-ready before they could do any model development.
This is not a niche problem: every company building multimodal AI systems faces it.

For the inference and agent feedback problem (the newer and larger opportunity):
AI agents running in production generate execution traces -- what they were asked to do,
what steps they took, what succeeded, and what failed.
These traces are currently treated as logs -- written to files, maybe indexed for search,
and then largely ignored or processed only for debugging.
The insight Activeloop is building toward is that these traces are training data for the next iteration:
if you can capture, store, structure, and replay execution trajectories,
you can build a compounding intelligence flywheel where every agent run makes the next run smarter and cheaper.

## Why This Problem Deserves a Company Now

The shift from batch ML model training to continuous agent improvement creates a new infrastructure layer.
The tensor database problem has existed since the early deep learning era (2016-2020),
but the explosion of multimodal AI workloads (vision-language models, video understanding, robotics)
from 2022 onward created a commercial scale that justifies dedicated infrastructure.
The emergence of AI agents in 2024-2025 created a second and potentially larger market:
agentic AI systems that learn from their own execution traces need infrastructure
that doesn't exist yet -- somewhere between a database, a version control system, and a training pipeline.
Activeloop is positioning itself at this junction.

The open-source strategy (Deep Lake is open-source on GitHub) has generated significant organic adoption:
the company is described as one of the fastest-growing libraries on GitHub,
with known users including Google, Waymo, Intel, and Bayer Radiology.
This bottom-up adoption is valuable both as a distribution channel and as a product signal --
when teams at Google and Waymo adopt an open-source data library, it validates the technical approach.

## What Customers Did Before

Data science teams building multimodal AI systems before Deep Lake used several painful workarounds.
For data storage: combinations of S3 (for raw files), PostgreSQL or DynamoDB (for metadata),
and custom Python scripts for versioning and streaming.
This approach required significant custom engineering for every new project,
had no native support for tensor data types, and made reproducibility extremely difficult
(recreating exactly what data was used to train model version 3.2 was often impossible months later).
For data streaming to GPU training jobs: custom data loaders, PyTorch DataLoader with manual configuration,
and significant engineering time managing the interface between storage and compute.
Bayer Radiology's case study explicitly states that 50% of developer time was spent making data AI-ready --
a common figure that aligns with broader industry surveys.

## Product Mechanics

Activeloop offers three products on a shared infrastructure:
Deep Lake (the core tensor/vector database), Hivemind (agent trace capture and skill sharing),
and Refinery (continuous learning and model optimization).
Deep Lake stores multimodal data in AI-optimized format with automatic versioning,
GPU-native streaming, and a natural language query engine.
The serverless architecture means users store data in their own cloud accounts (S3, GCS, Azure)
without vendor lock-in, while Activeloop provides the query and streaming layer.
Bayer Radiology deployed Deep Lake on Google Cloud and went from a GitHub issue to a working prototype
in under 3 weeks, reducing data prep time from 50% of developer effort to a fraction.
Hivemind captures agent execution trajectories and distributes successful patterns as reusable skills across teams.
Refinery uses execution feedback to optimize model behavior for specific tasks.

## Key Wedge and Differentiation

The technical moat is the combination of vector storage, tensor storage, and GPU-native streaming in one system.
Most vector databases (Pinecone, Weaviate, Qdrant) store embeddings but not the original data,
meaning re-embedding is required when embedding models change.
Deep Lake stores both the embeddings and the original data with automatic versioning,
eliminating re-embedding costs and enabling time-travel queries across data versions.
The open-source distribution strategy (GitHub) creates grassroots adoption that is difficult for proprietary competitors.
The pivot to the continual learning and agent infrastructure narrative is well-timed:
as the vector database market saturates, Activeloop is repositioning as infrastructure
for agent systems that learn from their own execution history.

## Customer Profile

Deep Lake serves two distinct customer profiles.
The first is the ML research team at a large enterprise (Bayer Radiology, Waymo, Google)
that needs to manage large multimodal datasets for model training and inference.
These teams are data engineers and ML engineers who discovered Deep Lake through GitHub.
The second customer profile is the AI engineering team building production agent systems,
where the buyer is the Head of AI or CTO.
The open-source adoption creates a land-and-expand motion:
a developer at Google finds Deep Lake on GitHub, uses it for their project,
and eventually the company becomes an enterprise customer with SLAs and support contracts.

## Business Model and Pricing

Activeloop operates an open-core model: Deep Lake is open-source under MIT License,
while enterprise features (managed cloud, SLAs, compliance, advanced analytics) require paid licenses.
Pricing specifics are not disclosed on the website.
The $11M raise in March 2024 (confirmed via SiliconANGLE) suggests early commercial scale.
Revenue is likely a combination of cloud hosting fees for managed Deep Lake deployments,
enterprise license fees for self-hosted installations with support,
and usage-based pricing for cloud inference and query services.

## Competitive Landscape

The vector database market is extremely crowded:
Pinecone (over $100M raised), Weaviate, Qdrant, Chroma, and Milvus are all active.
Activeloop's differentiation from these is the combination of vector storage
with original tensor data, versioning, and GPU-native streaming.
In the broader ML data infrastructure space, DVC (Data Version Control),
Hugging Face Datasets, and Weights and Biases overlap with parts of Deep Lake.
For the agent trajectory capture use case, competitors include LangSmith (LangChain),
Braintrust, and proprietary solutions from foundation model providers.
The open-source strategy positions Activeloop closer to Hugging Face (community-driven adoption)
than to Pinecone (proprietary with enterprise sales).

## Expansion Path

The most immediate expansion is deepening the agent infrastructure narrative:
Hivemind and Refinery address the growing market of companies building production AI agent systems.
As agent deployments scale, the need for shared memory and trajectory capture becomes a bottleneck.
The scientific research use case (Scientific Discovery product mentioned in YC launches)
represents a distinct vertical with high willingness to pay.
Physical AI (robotics) is mentioned as a use case for Refinery policy optimization --
a market that is nascent but potentially very large.

## What Is Missing from Public Data

ARR and customer count are not publicly disclosed.
Specific pricing tiers for Deep Lake cloud and enterprise versions are not available.
Hivemind and Refinery appear new and their customer traction is not documented.
How the pivoted narrative is resonating with existing enterprise customers is not clear from public data.

## Founder Interview Questions

1. How much current revenue comes from the original ML training data use case
versus the newer agent trajectory and continual learning use cases?

2. What is the average deal size for enterprise customers, and what is the typical sales cycle length?

3. Google, Waymo, and Intel are mentioned as users -- are these paying enterprise customers
or open-source users who have not converted to paid plans?

4. What is the specific technical evidence that Hivemind and Refinery are creating value
for customers using them in production today?

5. Why would a new team choose Deep Lake over Pinecone, Weaviate, or Qdrant,
and what is the most common customer objection you encounter?

6. What is the conversion rate from open-source user to paying enterprise customer,
and what is the trigger for conversion?

7. Bayer Radiology is a well-documented customer -- what are they paying annually
and have they expanded their usage since the initial deployment?

8. What is the specific problem you are solving for physical AI and robotics,
and do you have any production robotics deployments?

9. The serverless architecture means storage cost savings go to cloud providers, not Activeloop.
How do you build sufficient revenue from the compute and query layer alone?

10. With 15 employees and three product lines (Deep Lake, Hivemind, Refinery),
how are you allocating engineering resources, and which product is getting the most investment?
