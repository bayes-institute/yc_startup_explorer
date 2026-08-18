# Amulet -- VC Analyst Investment Memo

**YC Batch:** S26 (Summer 2026) | **Location:** San Francisco, CA | **Category:** Developer Tools, AI Infrastructure, Storage
**Team:** 2 founders (Nithik Bala, Varun Puru) | **Founded:** 2026 | **Website:** amulet.so
**Data Confidence:** Medium -- website fully crawled with product detail, in private beta; no revenue data public

---

## Industry Reality and Underlying Pain

AI agent workloads -- automated research, multi-agent coding pipelines, parallel model evaluation, large-scale data processing -- have fundamentally different storage access patterns than traditional software. A conventional web application reads and writes small amounts of data frequently; an AI research agent might need to access a 4TB dataset of academic papers, fork that workspace for ten parallel experiments, merge the results that are useful, and roll back the ones that failed -- all within a single overnight run. The filesystem layer that underlies almost all computing was designed for sequential, single-process access patterns, not for the branching, forking, parallel-write access patterns that characterize agentic AI work.

The specific pain is threefold. First, spinning up a new agent workspace currently means either (a) copying data from cloud storage (S3, GCS) to local disk before the agent can use it -- which takes minutes or hours for large datasets -- or (b) streaming data from cloud storage on-demand, which is slow and expensive for random access patterns. Second, running parallel agents on the same dataset requires either duplicating the dataset (expensive) or complex locking and coordination (fragile). Third, preserving work across disposable compute -- when a container or VM terminates, work is lost unless explicitly persisted, which requires application-level logic to handle.

The quote from the website captures the positioning precisely: "Mounts complete in under 100 ms regardless of workspace size, because nothing is scanned or copied up front. Forking a workspace takes milliseconds and copies zero bytes -- data is shared until a fork writes changes of its own." This is describing copy-on-write semantics implemented at the filesystem level -- a technically elegant approach to the parallelism problem.

## Why This Problem Deserves a Company Now

Two conditions create the right timing. First, AI agent workloads are scaling rapidly: agentic automated-research labs, cloud agent providers, and multi-agent coding pipelines are all generating demand for storage infrastructure that did not exist 12 months ago. The Y Combinator ecosystem itself is producing dozens of agent infrastructure companies in S26, which means the potential customer base is growing within the YC network. Second, the problem is technically hard enough that ad-hoc solutions (S3 with aggressive caching, NFS mounts, shared Docker volumes) are breaking under the scale and parallelism requirements of production agent workloads. The market is ready for a purpose-built solution.

The founding team backgrounds are directly relevant: Nithik Bala (Georgia Tech CS, SWE at Meta Core Ads Growth and Web Infra, intern at Rockset which was acquired by OpenAI) brings both high-scale distributed systems experience and direct exposure to AI infrastructure (Rockset is a real-time analytics database). Varun Puru (Michigan CS, SWE at Meta on Facebook product, internships at Amazon and J.P. Morgan cloud infrastructure) brings cloud infrastructure expertise.

## What Customers Did Before

Before Amulet, AI teams running parallel agent workloads used combinations of: S3/GCS object storage (cheap but high latency for random access, no versioning at the file level), NFS mounts (shared filesystem access but low performance and complex to manage at scale), FUSE-based file systems like Mountpoint-S3 or similar (better latency than object storage access but still slow for large datasets), and custom per-project scripts to handle data copying, checkpoint management, and result aggregation. Research labs at large AI companies have built proprietary internal solutions to these problems, but these are not available to the broader ecosystem.

## Product Mechanics

Based on the crawled website, Amulet provides: a high-performance filesystem that mounts as an ordinary Linux filesystem in under 100ms regardless of workspace size; copy-on-write forking that takes milliseconds and copies zero bytes (data is shared across forks until a fork writes changes); immutable, content-addressed commits that record the full state of the workspace (which agent, which session, which run produced it); conflict-checked publishing that prevents parallel writers from silently overwriting each other; and bearer-token-based access for agents (no cloud credentials required in the agent container -- just a short-lived token and a pinned CA).

The product is described as a "high-performance file system for parallel AI workloads" -- it is not a database or an object store but a filesystem layer that sits between the compute and the storage, providing the semantics that AI workloads need (fast mount, cheap fork, versioned history, parallel write safety) without requiring application changes.

The product is currently in private beta with a waitlist. Customers are described as "agentic automated-research labs, cloud agent providers, and other data-intensive AI teams."

## Key Wedge and Differentiation

The copy-on-write forking implementation at the filesystem level is the core technical differentiator. This is the same semantic that makes Git so powerful for code (branching is cheap, merging captures useful work, history is preserved) applied to arbitrary data files. For AI agent workloads, this means: ten agents can each explore different approaches starting from the same dataset without any data duplication; the ones that produce useful results can be merged; the failures can be rolled back; and the full history of what each agent did is preserved for debugging and reproducibility.

The sub-100ms mount time is also critical: current alternatives require agent compute to wait minutes or longer to access data. In a world where agent compute time is expensive, reducing startup latency directly reduces cost.

## Customer Profile

The buyer is the engineering lead or ML infrastructure lead at an AI research lab, cloud agent provider, or AI product company running data-intensive agent workloads. The user is the engineer or researcher who sets up and monitors agent pipelines. The initial customer profile -- "agentic automated-research labs, cloud agent providers" -- suggests the product is starting with the most technically sophisticated AI teams, which is the right wedge: if the product works for them, it works for anyone.

## Business Model and Pricing

Pricing is not disclosed publicly. The product is in private beta with approved accounts signing in at app.amulet.so. Storage infrastructure products typically charge on a combination of: storage capacity used, data transfer volume, and compute for metadata operations. Given the target customer profile (AI research labs and cloud agent providers), enterprise annual contracts or consumption-based pricing are the likely model (inferred). No confirmed pricing data is available.

## Competitive Landscape

The direct competitors are: Mountpoint-S3 (AWS open-source FUSE filesystem for S3, free but limited functionality), Alluxio (open-source data orchestration for analytics, not purpose-built for AI agents), JuiceFS (open-source distributed filesystem), and the custom internal solutions that large AI labs have built. Emerging competitors include: Weka (high-performance parallel filesystem for AI/ML), VAST Data (flash-based storage for AI workloads), and potentially new YC S26 companies in adjacent spaces. The specific combination of copy-on-write forking, sub-100ms mount, and agent-specific security model (bearer tokens without cloud credentials) is not offered by any current product.

## Expansion Path

The natural expansion path is from the data storage layer to the compute orchestration layer: once Amulet controls the data that agent workloads access, it can offer scheduling and orchestration services (which agent gets which workspace, when, for how long), billing and cost attribution (which experiment consumed which resources), and monitoring and observability (what each agent did with the data it accessed). The merger/rollback semantics also suggest a natural expansion into workflow management for multi-agent pipelines.

## What Is Missing from Public Data

The product is in private beta with no revenue data available. The specific performance benchmarks under real workloads (not just the sub-100ms mount claim, but actual throughput and IOPS for typical AI agent workloads) are not publicly validated. The consistency and durability guarantees -- specifically, what happens to data in-flight if the Amulet infrastructure fails -- are not detailed in public documentation. The cost model (how much does an Amulet workspace cost compared to running the same workload with S3 + FUSE) is not available.

## Founder Interview Questions

1. You describe sub-100ms mounts regardless of workspace size -- what is the actual benchmark for a 4TB workspace, and how does this compare to Mountpoint-S3 or a direct S3 transfer for the same dataset?

2. Copy-on-write forking that copies zero bytes is a strong claim -- what is the actual storage overhead when 10 agents fork from a common 1TB workspace and each makes significant writes?

3. You mention "agentic automated-research labs, cloud agent providers" as target customers -- can you name or describe the earliest customers you have in private beta, and what specific workloads they are running on Amulet?

4. The bearer token + pinned CA security model means agents never see cloud credentials -- how does this interact with data that needs to be read from or written to customer-owned S3 buckets or GCS buckets?

5. Nithik interned at Rockset, which was acquired by OpenAI -- does OpenAI have any relationship with Amulet (as a customer, investor, or partner), and does the Rockset internship experience directly inform the technical architecture?

6. The conflict-checked publishing model prevents parallel writers from silently overwriting each other -- what happens when two agents do conflict on the same file? Does Amulet provide merge tooling, or does it require application-level conflict resolution?

7. VAST Data and Weka are well-funded parallel filesystem companies with enterprise sales teams -- how do you compete for customers who are evaluating enterprise storage platforms alongside Amulet?

8. You describe "every workspace can be snapshotted, reproduced, merged, or rolled back" -- what is the storage cost of maintaining this full version history, and how does it scale with the number of agent runs per day?

9. What is the pricing model -- storage capacity, data transfer, operations, or some combination -- and what is the expected monthly cost for a typical AI research lab running 100 parallel agent workloads daily?

10. The waitlist is approved in "small batches" with companies using work email -- what is the criterion for approval, and do you have paying customers yet or is everyone in private beta on a free basis?