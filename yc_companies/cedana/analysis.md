# Cedana - VC Analyst Investment Memo

**YC Batch:** S23 | **Location:** New York City, NY | **Category:** Infrastructure / Cloud Computing / AI / Developer Tools
**Team:** 5 | **Founded:** 2023 | **Website:** https://cedana.ai
**Data Confidence:** Medium - Company description is technically detailed and internally consistent. Website is sparse (single page accessible). No disclosed customers, revenue, or independent benchmark data. Technical claims are coherent with known CRIU/GPU checkpoint-restore research, but adoption scale is unknown.

---

## Industry Reality and Underlying Pain

Training and inference workloads running on GPUs are expensive, fragile, and inefficiently scheduled. A single H100 GPU costs $2-$4/hour on major cloud providers; a large distributed training job across 100+ GPUs costs thousands of dollars per hour. These jobs have three core problems:

**Cost inefficiency from preemption and spot pricing.** Cloud providers offer spot/preemptible instances at 60-80% discount but can reclaim them with little warning. Without checkpoint-restore, a preempted training job loses all progress since the last manual checkpoint - which researchers often set conservatively (every few hours) to minimize overhead, losing significant compute when the instance is reclaimed. The inability to safely use preemptible compute at scale forces teams onto on-demand instances and inflates training costs dramatically.

**Reliability fragility in distributed training.** Distributed training jobs running across dozens or hundreds of GPUs fail when any single GPU or node experiences a hardware fault. Without live migration, the entire job must restart from the last checkpoint. Large training runs at frontier labs experience GPU failure rates of 1-5% per day across large clusters, meaning a 100-GPU job running for a month is nearly certain to experience hardware failure.

**Cold-start latency in inference serving.** Loading large language model weights into GPU memory from scratch at inference startup takes seconds to minutes, depending on model size. For autoscaling inference deployments where new replicas must spin up rapidly to handle traffic bursts, this cold-start overhead translates directly to latency and user-facing degradation. Cached, migratable GPU state solves this.

These three problems share a root cause: the inability to save and restore GPU process state (memory, registers, interconnect state) as a live, portable snapshot. CPU-side checkpoint-restore has existed for decades (CRIU is the canonical Linux implementation). GPU-side checkpoint-restore is fundamentally harder because GPU memory state, driver state, and interconnect topology are not part of the standard POSIX process model.

## Why This Problem Deserves a Company Now

Three factors align. First, NVIDIA has been gradually opening GPU driver APIs that make user-space checkpoint-restore of GPU processes feasible - a capability that simply did not exist reliably before 2022-2023. Second, the scale of GPU spend has exploded: hyperscalers and frontier labs collectively spend tens of billions on GPU compute annually, making even marginal efficiency improvements worth hundreds of millions. Third, orchestration primitives (Kubernetes, Kueue, Slurm) have matured to the point where a live migration capability can be integrated as a scheduler extension rather than requiring a full infrastructure rewrite.

The insight "OpenAI, Meta, and Microsoft have this internally; we are bringing it to everyone" is the canonical YC play: productize what hyperscalers built for themselves.

## What Customers Did Before

Without live GPU migration, teams manage the problem with workarounds: (1) **manual checkpointing** - writing model state to disk at fixed intervals, accepting progress loss on failure; (2) **on-demand instance reliance** - avoiding preemptible instances entirely, paying the 3-5x premium for reliability; (3) **custom internal tooling** - frontier labs (OpenAI, Meta, Google) build proprietary checkpoint-restore infrastructure, requiring significant ML systems engineering investment not available to most organizations; (4) **over-provisioning** - running with spare GPU capacity to absorb node failures, wasting compute. Inference teams deal with cold-start via model caching strategies (keeping idle replicas warm) that waste GPU capacity or accepting high p99 latency.

## Product Mechanics

Cedana's core technology is live migration for CPU and GPU containers. "Live" is the key word - unlike snapshot-based checkpoint-restore (which requires stopping the process, saving state, and restarting), live migration allows a running workload to be transferred between hardware with minimal pause, similar to VMware vMotion for virtual machines but applied to GPU-backed container workloads.

The product integrates into existing orchestration layers: Kubernetes (with Kueue for job queuing), Slurm (standard HPC scheduler), and KServe (Kubernetes-native inference serving). Customers adopt Cedana as an extension to their existing infrastructure rather than replacing their scheduler.

The claimed outcomes are: up to 80% cost savings (via enabling safe use of spot instances for training), 2-10x faster time to first token (via pre-migrated inference state eliminating cold start), and stateful reliability through catastrophic GPU failures. The "revenue per MW" framing on the website positions Cedana not just as a cost tool but as a throughput and efficiency metric for GPU infrastructure operators - resonating with data center operators and cloud providers who think in those terms.

The vision of transforming cloud compute into a "real-time, arbitraged commodity" implies a longer-term platform play: if GPU workloads are live-migratable across providers, clusters, and availability zones, Cedana could eventually function as a compute broker - routing jobs to cheapest available capacity in real time.

## Key Wedge and Differentiation

The technical moat is GPU-side checkpoint-restore implementation, which requires deep understanding of CUDA driver internals, PCIe interconnect state, and distributed training collective communication libraries (NCCL, Gloo). This is not a product that a well-resourced team can replicate in six months by assembling off-the-shelf components - it requires kernel-level engineering expertise.

The integration wedge is the K8s/Kueue/Slurm connector layer, which puts Cedana on the critical path of the customer's scheduling infrastructure. Once integrated, replacement is disruptive. The Slurm integration is particularly strategic: Slurm dominates HPC and on-premise AI clusters, a segment underserved by cloud-native orchestration tooling.

## Customer Profile

Primary ICP: AI research labs, enterprise ML platform teams, and cloud AI infrastructure operators running large-scale GPU training or high-traffic inference. Companies with $500K+/month in GPU spend see immediate ROI at even 20% cost savings. Secondary ICP: HPC centers and national labs running distributed scientific computing on GPU clusters using Slurm. These are technical buyers (ML platform engineers, infrastructure architects) with procurement cycles of weeks to months. The 2 active job postings suggest some customer traction requiring additional engineering capacity.

## Business Model and Pricing

Not publicly disclosed. The most natural models are: (1) percentage of compute cost savings delivered (aligned incentives, captures value directly); (2) SaaS subscription per cluster node or GPU managed (predictable revenue); (3) usage-based per migration event. For infrastructure software at this level, enterprise contracts likely range from $50K-$500K+ annually depending on GPU fleet size. A hyperscaler or frontier lab with 10,000+ GPUs in scope would represent multi-million dollar contract potential.

## Competitive Landscape

The direct competitive landscape is thin - this is primarily a build-vs-buy decision for potential customers.

**Internal builds:** OpenAI, Meta, Google, and Microsoft have proprietary checkpoint-restore. These are not commercial alternatives for others but define the capability benchmark. **NVIDIA** is the existential risk: if NVIDIA builds live migration into CUDA or their Kubernetes device plugin natively, it eliminates the technical moat. NVIDIA's NIM (inference microservices) and NeMo framework are steps in that direction but do not yet offer live GPU migration.

**Partial competitors:** Run:ai (GPU orchestration, acquired by NVIDIA) handles scheduling and resource management but not GPU checkpoint-restore. Modal and Replicate offer managed GPU environments with fast cold-start but via stateless function models rather than live migration. SkyPilot enables multi-cloud GPU job management and spot instance optimization but without live migration.

The competitive risk is less from startups and more from NVIDIA internalizing the capability - making Cedana's timing relative to NVIDIA's roadmap a critical investor diligence question.

## Expansion Path

(1) **Horizontal workflow coverage:** Extend from training (Kueue/Slurm) and inference (KServe) to the full MLOps lifecycle - fine-tuning jobs, evaluation runs, data preprocessing on GPU. (2) **Multi-cloud arbitrage:** Use live migration as the enabler for real-time workload routing across AWS, GCP, Azure, and CoreWeave based on spot pricing - realizing the "arbitraged commodity" vision. (3) **Managed service:** Offer Cedana-as-a-service where customers point their training runs at Cedana endpoints and infrastructure optimization is fully managed. (4) **Inference optimization platform:** Expand time-to-first-token improvements into a broader inference efficiency product. (5) **Strategic acquisition target:** The live GPU migration capability is likely of significant interest to NVIDIA, AWS, or a hyperscaler building differentiated GPU cloud services.

## What Is Missing from Public Data

- Named paying customers or reference accounts
- Actual performance benchmarks from production deployments (the 80% savings and 2-10x TTFT claims need customer validation)
- Whether the GPU live migration is fully generalized (any CUDA workload) or restricted to specific frameworks (PyTorch, JAX)
- Support for AMD GPUs (ROCm) given growing AMD GPU adoption in hyperscalers
- The current training run scale where Cedana has been validated (single-node, multi-node, 100+ nodes?)
- Revenue, ARR, or customer count
- Fundraising history beyond YC

## Founder Interview Questions

1. Walk us through the technical implementation of GPU live migration - specifically, how do you handle NCCL/GLOO collective state in distributed training across multiple nodes, and what is the pause duration during a live migration event?
2. What is your current largest production deployment - what GPU count, what framework, and what training or inference workload is running on Cedana at scale today?
3. The NVIDIA risk is top of mind: Run:ai was acquired by NVIDIA, and NVIDIA is building NIM and NeMo natively. What is your assessment of the probability that NVIDIA builds checkpoint-restore natively into the CUDA driver stack within 24 months, and how does that change your positioning?
4. You claim 80% cost savings via spot instance enablement. What is the actual checkpoint frequency overhead introduced by Cedana - does it consume meaningful GPU memory or add measurable training time?
5. How do you handle the distributed training case where a checkpoint is initiated mid-collective-operation (e.g., mid-AllReduce) - is there any risk of state corruption that would cause a training run to silently diverge after restore?
6. Neel, you previously ran Engooden through a Series B and scaled Petra Systems to $70M ARR. How are you thinking about the sales motion here - is this a bottoms-up developer adoption or a top-down enterprise infrastructure sale, and what does the sales cycle look like in practice?
7. What is your current ARR and growth trajectory, and how many distinct enterprise customers are running Cedana in production today?
8. The "real-time arbitraged commodity" vision implies a marketplace or brokerage layer on top of migration. Is that a current product roadmap item or a future vision, and what market structure would need to exist for that to be viable?
9. How does Cedana handle model IP and security concerns from enterprise customers who are uncomfortable with the idea of their training checkpoint being transported across infrastructure boundaries?
10. Your team is 5 people. What are the critical hires you need in the next 12 months, and what is the biggest technical challenge you have not yet solved that is currently blocking enterprise customer acquisition?
