# Investment Memo: OpenRelay (YC S26)

Tagline: Distributed, hardware-agnostic AI inference
Batch: Summer 2026 | Status: Active | Team: 2 | Location: Seattle, WA
Founded: 2026 | YC Partner: Brad Flora
Website: openrelay.inc

---

## 1. Industry Reality and Underlying Pain

AI inference is the fastest-growing compute cost in the enterprise technology budget. As companies move from experimentation to production deployment of large language models, image generation, video generation, and voice AI, the GPU bills from AWS, Azure, and Google Cloud are becoming material line items. A single production LLM deployment running 24/7 on AWS costs hundreds to thousands of dollars per GPU per month. Companies running dozens of inference workloads face GPU infrastructure bills in the millions annually.

The existing GPU compute market has a structural inefficiency: it bifurcates between expensive, reliable hyperscaler options and cheap-but-fragile alternatives. AWS, Azure, and GCP offer managed inference with excellent reliability but charge 4 to 10 times the underlying hardware cost. Alternatives like RunPod, Vast.ai, and Lambda Labs offer cheaper raw GPU rental but lack production-grade reliability -- when a host node fails, your workload dies and you restart from scratch. There is no middle ground that delivers consumer GPU economics with production-grade fault tolerance.

This gap is the founding insight of OpenRelay.

---

## 2. Why This Problem Deserves a Company Now

The GPU cloud market is at an inflection point driven by three concurrent forces. First, the proliferation of capable open-source models (Llama 3, Mistral, DeepSeek, Qwen) has dramatically lowered the barrier to self-hosted AI inference. A year ago, most companies defaulted to OpenAI or Anthropic APIs because no open-source model was competitive. Today, 7B to 13B parameter models are production-viable for many use cases, and companies are actively evaluating whether to self-host to reduce cost and maintain data privacy.

Second, the cost pressure is real and growing. As AI inference moves from prototype to production, engineering teams that accepted high API costs during experimentation are now facing budget conversations. A 60 to 87 percent cost reduction versus hyperscalers -- OpenRelay claimed range -- is the kind of number that gets immediate attention in a budget review. Third, the fault tolerance problem that has prevented companies from adopting cheaper GPU providers is now technically solvable. The control plane architecture that OpenRelay describes -- continuous node health monitoring, automatic workload migration in under 30 seconds, pre-warmed standby capacity -- represents a meaningful engineering advance over marketplace-style GPU providers.

---

## 3. What Customers Did Before

AI teams deploying production inference workloads had three main choices, each with meaningful drawbacks. Hyperscalers (AWS Bedrock, Azure OpenAI, Google Vertex) offered high reliability but prohibitive cost -- AWS A10G at 1.21 USD/hour versus OpenRelay RTX 4090 at 0.29 USD/hour is a 4x premium that compounds to tens of thousands per GPU per year in excess cost. Consumer GPU marketplaces (RunPod, Vast.ai, Lambda Labs) were significantly cheaper but fragile -- hosts are individual GPU owners or small operators; when a node goes offline, there is no automatic failover. These platforms are acceptable for batch jobs and experimentation but not for production serving where uptime matters. Self-managed on-premise or colocation offers maximum cost control and data privacy but requires significant DevOps investment -- managing Kubernetes, GPU device plugins, networking, and hardware failures. Viable only for very large organizations with dedicated ML infrastructure teams.

The gap between cheap-but-unreliable and reliable-but-expensive has been the defining constraint in GPU compute for production AI workloads.

---

## 4. Product Mechanics

OpenRelay operates as an Inference Delivery Network -- a term deliberately evoking CDNs (which solved the same distributed-reliability-at-lower-cost problem for web content) but applied to GPU compute.

Core infrastructure: A global mesh of GPUs spanning both owned hardware and a distributed network of partner GPU capacity. This hybrid model allows OpenRelay to offer coverage and scale beyond what a purely owned infrastructure company could afford at this stage.

Automatic failover: The control plane continuously monitors node health. When a node fails, workloads are automatically migrated to a healthy node, typically in under 30 seconds. This is the core reliability differentiation over marketplace competitors.

Three compute modalities: (1) Serverless inference -- hosted models behind a single endpoint; capacity scales automatically with traffic; customers pay per token generated; zero idle cost. (2) Dedicated GPU VMs -- named GPUs (RTX 4090, RTX 5090, A100, H100) with SSH access and persistent storage volumes; billed per minute; full runtime control. (3) Batch jobs -- queue-based processing for non-time-sensitive workloads at lower prices than interactive inference.

Developer interface: OpenAI-compatible API (drop-in replacement for existing OpenAI SDK code -- the most important developer UX decision they made; zero migration cost), Compute API (programmatic VM provisioning), and CLI (shell-based fleet management wiring directly into CI/CD pipelines).

Pricing: Per-minute billing with no egress fees, no storage surcharges, no load balancer costs. RTX 4090 at 0.29 USD/hr, RTX 3090 at 0.18 USD/hr, H100/A100 priced on request. Supported workloads: LLM inference (Llama 3, Mistral, DeepSeek, Qwen, Phi-4), AI image generation (Stable Diffusion, FLUX, ComfyUI), video generation (AnimateDiff, CogVideo), voice AI (Whisper, Bark, XTTS).

---

## 5. Key Wedge and Differentiation

Primary wedge: fault tolerance at consumer GPU economics. This is a genuine product gap. No one else in the market today delivers both. RunPod is cheap but unreliable. AWS is reliable but expensive. OpenRelay architecture -- automated failover, load balancing, pre-warmed standby -- delivers the reliability of a managed cloud at the economics of consumer GPU rental.

OpenAI API compatibility: The drop-in SDK compatibility dramatically lowers switching friction. Any team running OpenAI or an OpenAI-compatible LLM can switch to OpenRelay for hosted models by changing a single endpoint URL. This is the right developer experience decision and drives fast conversion.

Founder credentials: Both founders have deep, directly relevant infrastructure experience. Prashant Patel: Staff Engineer at Voltagepark (managed inference and orchestration for 10,000-plus GPU clusters; serverless compute scaling to 10M-plus executions/month); founding member of Amazon Bedrock (led Custom Model Import from 0 to multi-million ARR; scaled inference infrastructure for trillion-parameter models). Jaden Wang: Engineering at Voltage Park (HPC), TensorDock, founder of Heaviside Compute -- multiple iterations of GPU infrastructure, UW dropout signaling full commitment. This is a two-person team that has collectively built or operated infrastructure at orders of magnitude larger scale than their current product.

---

## 6. Customer Profile

Primary buyer today: AI developers and ML engineers at growth-stage startups who are self-hosting open-source models and have outgrown API-only solutions. These are technically sophisticated users who understand the tradeoff between cost and control, and who are comfortable managing inference infrastructure if the tooling is good enough.

Secondary buyer: Independent AI developers, researchers, and content creators running image/video/voice AI workloads who are cost-sensitive and currently on RunPod or Lambda Labs.

Emerging enterprise buyer: Engineering teams at companies with active AI cost reduction initiatives -- where the AI infrastructure budget line item is now large enough to attract finance attention and procurement review. The uptime SLA offering targets this segment.

Anti-customer (near term): Compliance-heavy enterprises requiring FedRAMP, SOC 2, or specific data residency guarantees. OpenRelay is too early for these requirements.

---

## 7. Business Model and Pricing

Pure consumption-based pricing -- metered per minute for dedicated compute, per token for serverless inference. No upfront commitments, no egress fees. Very low barrier to entry (5 USD deposit) enables fast self-serve acquisition. Revenue scales directly with compute consumption -- aligned with customer success. No idle cost charges mean customers can trust the pricing is fair. Uptime SLA on dedicated capacity is likely a premium tier with committed pricing -- the enterprise entry point.

Unit economics challenge: Consumer GPU pricing (0.18 to 0.29 USD/hr) leaves limited margin versus infrastructure cost unless OpenRelay achieves high utilization across the distributed network. The business model requires either high utilization rates or access to GPU capacity at below-retail cost (likely through the owned-hardware component of the hybrid network). OpenRelay claims 50 to 87 percent savings versus hyperscalers and 50 percent savings versus RunPod (which charges 0.74 USD/hr for RTX 4090 versus OpenRelay 0.29 USD/hr). If these numbers hold at volume, the value proposition is compelling.

---

## 8. Competitive Landscape

Marketplace GPU providers: RunPod is the largest consumer GPU marketplace with no automatic failover and significantly higher prices than OpenRelay claims. Vast.ai offers lower cost with community-hosted GPUs but is the least reliable with no managed reliability layer. Lambda Labs is a managed GPU cloud -- more expensive but more established with enterprise customers.

Hyperscalers: AWS (EC2 GPU instances plus Bedrock) is 4 to 8 times more expensive but with full enterprise compliance and managed ML services ecosystem. Azure and Google Cloud have similar dynamics.

Managed inference APIs: Together AI, Replicate, and Groq offer managed inference for specific models at per-token pricing. They compete with OpenRelay serverless inference tier but do not offer dedicated compute. Modal Labs offers serverless GPU compute with strong developer experience; it is a competitor for batch and serverless workloads.

OpenRelay clearest competitive gap: No one else at their price point offers automatic failover. This is the claim that needs to be stress-tested -- if real and reliable, it is a durable differentiator. If overstated, it is a liability.

---

## 9. Expansion Path

Near-term: Build out the distributed GPU network -- more owned capacity reduces margin compression and improves reliability. Expand to more GPU SKUs (RTX 5090, B200) as they become available. Managed inference expansion: Grow the model hub (hosted inference for specific models) -- higher-margin than raw compute because model serving is a value-added service.

Enterprise tier: SOC 2 certification and formal SLA contracts unlock enterprise buyers with procurement requirements. This tier can command significantly higher margins than self-serve. Geographic expansion: Deploy GPU capacity in EU and APAC data centers to serve latency-sensitive use cases and satisfy data residency requirements for European customers.

Vertical solutions: Inference-as-a-service packages for specific use cases -- deploy your own Whisper for voice AI, run Stable Diffusion for image generation pipelines -- with pre-configured templates that reduce friction for non-infrastructure-specialist buyers.

Agent infrastructure: As agentic AI requires persistent compute with specific latency and memory requirements, OpenRelay could become the preferred infrastructure layer for agentic workloads -- distinct from both training infrastructure and simple API inference.

---

## 10. What Is Missing from Public Data

Freshly launched (S26), so no meaningful traction data is available publicly. The critical metric to track is monthly revenue run rate and growth velocity in the first 6 months. The 30-second failover claim and automatic workload migration are the core product differentiator -- but there is no public data on actual reliability incidents or SLA performance; this needs independent verification. How much of the global GPU network is owned versus partner capacity is unknown; the margin profile and reliability characteristics are completely different across these two sources. Current utilization rate is unknown -- at 0.29 USD/hr consumer pricing, the business model only works with high utilization. If OpenRelay is aggregating partner GPU capacity like a GPU CDN, the quality and terms of those partnerships are critical to understanding reliability and economics.

---

## 11. Founder Interview Questions

1. Prashant, you built Custom Model Import on Amazon Bedrock and scaled inference for trillion-parameter models. What specific insights from that experience directly informed OpenRelay architecture -- particularly the failover mechanism?

2. Walk me through an actual node failure event on OpenRelay today. What triggers it, what happens in the 30 seconds before the workload is restored, and what does the customer experience? Have you had real production failures and how did they resolve?

3. What is the composition of your GPU network today -- how much is hardware you own or have long-term lease agreements on versus capacity you are aggregating from third-party GPU operators? How does this affect your margin and reliability guarantees?

4. Your pricing at 0.29 USD/hr for RTX 4090 is significantly below RunPod at 0.74 USD/hr. What is your gross margin at that price point, and what does the utilization rate need to be for the unit economics to work at current scale?

5. You are an S26 company -- what does your MRR or revenue look like right now, and what is the growth velocity since launch? What is the primary acquisition channel driving new customers?

6. The OpenAI-compatible API is the right developer UX decision. Have you seen any friction from teams whose LLM workloads require specific features (structured outputs, function calling, vision) that your hosted models do not yet support?

7. Jaden, you have built or worked at multiple GPU infrastructure companies (TensorDock, Heaviside Compute, Voltage Park). What specifically have those experiences taught you about where the business models fail and where customers churn?

8. Modal Labs has strong developer traction in serverless GPU compute. How do you differentiate from them -- is it price, model support, dedicated compute, or something else?

9. What does the path to enterprise SOC 2 certification and formal SLA contracts look like -- timeline, cost, and what types of customers are waiting behind that gate?

10. If the GPU compute market commoditizes further -- hyperscalers drop prices significantly or new entrants undercut your pricing -- where is the durable business? Is it the reliability layer, the managed model serving, the network effects of the aggregated GPU pool, or something else?
