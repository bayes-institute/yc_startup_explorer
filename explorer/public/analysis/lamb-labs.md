# Lamb Labs — VC Investment Memo

**Batch:** S26 (Summer 2026) | **Location:** London, UK | **Status:** Active
**Tagline:** World's fastest AI models
**Website:** http://lamb-labs.com

---

## 1. Industry Reality and Underlying Pain

AI inference is approaching a structural bottleneck that is not a software problem. Frontier models are growing in capability, but the hardware running them — predominantly NVIDIA GPUs — was designed for a different computational workload than LLM inference demands. The mismatch between how modern autoregressive language models generate tokens and how GPUs are architected creates a fundamental efficiency ceiling.

The specific problem: autoregressive decoding generates one token at a time. Each token generation step requires loading the full model weights from GPU memory, performing a matrix operation, then loading again for the next token. The memory bandwidth becomes the bottleneck, not raw compute. NVIDIA GPUs are compute-rich and memory-bandwidth-constrained — a design tradeoff that works well for training (which is compute-bound) but is poorly matched to autoregressive inference (which is memory-bound). The result is that during inference, a large fraction of the GPU's compute units sit idle while the memory subsystem fetches weights for the next token.

The downstream consequences are visible across every AI deployment category:

In cloud inference, the cost-per-token has fallen dramatically but is approaching a floor constrained by GPU memory bandwidth efficiency. Model providers and neoclouds are in a perpetual hardware acquisition race to serve growing demand — a race that is becoming physically constrained by data center power budgets.

At the edge, the bottleneck is even harder: robots, AI cameras, wearables, autonomous vehicles, and smart home devices need to run meaningful models under severe power constraints (single-digit watts). Current GPU architectures are orders of magnitude too power-hungry for these deployments. The gap between what the most capable edge AI chips can run and what frontier models require is not closing fast enough with current approaches.

---

## 2. Why This Problem Deserves a Company Now

Four convergent factors make this the right moment for a hardware-software co-design approach to AI inference:

First, diffusion language models — which generate tokens in parallel rather than sequentially — have recently become technically viable for text generation. Prior to 2024, diffusion approaches for language were significantly lower quality than autoregressive models. The gap has narrowed to the point where a post-training conversion approach can produce a diffusion model with quality comparable to its autoregressive progenitor.

Second, FPGA programmability and EDA tooling have reached the point where a small team can prototype and validate a custom accelerator design without a large chip team. The FPGA prototype Lamb Labs has running on a Kria KV260 board at under 10W for an 8B-parameter model is proof of this — it would not have been feasible for a two-person founding team five years ago.

Third, the gap between what hyperscalers are building (custom TPUs, Trainium, Gaudi) and what the rest of the market can access is creating demand for alternative silicon. Neoclouds, enterprises, and edge device manufacturers cannot access Google TPUs or AWS Trainium. NVIDIA occupies this gap by default, but its architecture is not optimized for inference.

Fourth, both founders have the rare combination of academic depth in the relevant domains. A PhD in AI from Imperial (Niki Kotecha) and a Master's in Mathematical and Theoretical Physics from Oxford combined with ML/particle physics crossover work (Thomas Lanning) is an unusual pedigree for hardware. The hardware-software co-design approach Lamb Labs is pursuing requires both ML architecture insight and hardware architecture insight. This team has both.

---

## 3. What Customers Did Before

The current status quo across the three target customer segments:

**Neoclouds and cloud inference providers:** Run NVIDIA H100/H200 or A100 clusters. Optimize inference efficiency through batching strategies, quantization (INT8, INT4), and continuous batching frameworks (vLLM, TensorRT-LLM). These software optimizations have extracted meaningful efficiency gains but are approaching diminishing returns against the fundamental memory-bandwidth constraint. Some are experimenting with Groq, Cerebras, and AMD MI300X as alternatives — none of which addresses the autoregressive decoding architecture problem at its root.

**Trading firms and latency-sensitive inference buyers:** Pay premium prices for the lowest-latency inference available. Currently use high-end NVIDIA hardware running small, quantized models. For these buyers, 2x faster inference on existing hardware — Lamb's claimed result from the diffusion conversion alone — is immediately commercially valuable before any custom silicon is involved.

**Edge device manufacturers:** Currently face a hard architectural choice: run small models on power-constrained silicon (Qualcomm AI Hub, Apple Neural Engine, Intel Movidius) or accept that the device cannot run meaningful AI locally. The power-performance frontier for edge AI has not moved fast enough to enable the use cases the industry is betting on (autonomous robotics, AI cameras, wearables). Lamb's 63x intelligence-per-watt claim, if achieved at ASIC, would be a transformative improvement for every edge AI deployment.

---

## 4. Product Mechanics

Lamb Labs is building a two-layer system: a model architecture transformation and custom silicon designed for that architecture. The two layers are designed together, not independently — this is the co-design insight that differentiates their approach from companies that optimize either the model or the chip in isolation.

**Layer 1 — Diffusion post-training conversion:**
The technique takes any existing autoregressive transformer model and converts it into a diffusion-based architecture that decodes multiple tokens in parallel. This is a post-training operation — it does not require retraining from scratch. The claimed performance on existing GPUs is 2x faster inference with no quality loss, applicable to both LLMs and vision-language models (VLMs). This layer is characterized as "shipped" and is planned for release on Hugging Face.

The technical mechanism: diffusion language models operate by iteratively denoising a masked or noised token sequence, rather than predicting the next token conditioned on all prior tokens. The parallel decoding property means the bottleneck shifts from sequential memory fetches (autoregressive) to parallel compute operations — which is what GPUs are actually good at.

**Layer 2 — Custom silicon:**
The chip design hardcodes the parallel decoding architecture into the compute and memory layout. Rather than building a general-purpose accelerator and running the diffusion model on it (as a GPU does), Lamb designs the silicon for exactly how the diffusion model computes. The memory hierarchy, data flow paths, and compute units are all optimized for parallel token decoding rather than general matrix multiplication.

Development stages:
- Stage 1: Diffusion post-training — shipped
- Stage 2: FPGA accelerator on Kria KV260 (8B model, under 10W) — shipped
- Stage 3: Merino board (FPGA + extended memory for large models) — in production
- Stage 4: Custom ASIC targeting 20,000+ tokens/second, 63x intelligence per watt vs. RTX 6000 Ada — design phase

---

## 5. Key Wedge and Differentiation

The immediate wedge is the model conversion technique: a software-only improvement that delivers 2x faster inference on hardware the customer already owns. This is a compelling customer acquisition mechanism — the customer risks nothing (no new hardware purchase) to see a meaningful performance improvement. If the technique works as claimed, it creates immediate commercial relationships with neoclouds and inference providers before any custom hardware is ready.

The durable differentiation is the co-design principle. Building the model architecture and the silicon together, rather than building silicon for whatever model happens to be prevalent, means the hardware can be purpose-built for the specific computation the model performs. This is a fundamentally different design philosophy than NVIDIA's and should yield better performance at lower power for inference-specific workloads.

The edge market differentiation is potentially the largest opportunity: if Lamb can reach 63x intelligence per watt at ASIC, it enables an entirely new category of autonomous device that current silicon cannot support. The robotics, wearables, and edge vision markets are constrained by the inability to run sufficient models under power budgets. Solving that unlocks markets that currently do not exist.

---

## 6. Customer Profile

Three distinct segments with different purchase dynamics:

**Neoclouds and inference API providers (CoreWeave, Together AI, Fireworks AI, Replicate):** Running large GPU clusters to serve inference demand. They care about cost per token at scale. The diffusion model conversion technique is immediately deployable on their existing infrastructure — this is the likely first commercial relationship.

**Latency-sensitive enterprises and trading firms:** Run their own inference infrastructure and optimize for lowest latency. For these buyers, 2x throughput on existing hardware translates directly to 2x lower latency at equivalent batch size — or the ability to run larger models at equivalent latency. These customers have high willingness to pay for measurable latency reduction.

**Edge hardware manufacturers and system integrators:** Companies building autonomous robots, AI cameras, industrial vision systems, wearables. These are the long-cycle, high-value customers for the ASIC product. They require chip qualification, extensive testing, and integration support — but the power-performance gap they need to close is so large that a 63x improvement represents a capability unlock, not just a cost reduction.

---

## 7. Business Model and Pricing

Lamb Labs' business model maps to four potential revenue streams that correspond to the four development stages:

**Stage 1 — Software licensing (diffusion conversion):** License the post-training conversion technique to inference providers and enterprises. Pricing could be per model converted (one-time fee) or per-token royalty on inference traffic that runs on converted models.

**Stage 2-3 — FPGA and Merino board sales:** Sell the accelerator boards to early adopters who need the power-performance improvement before ASIC is available. These are likely small-volume, high-margin sales to sophisticated customers willing to do integration work.

**Stage 4 — ASIC sales and licensing:** The primary long-term revenue model. Custom ASIC either sold directly or licensed to hardware manufacturers who integrate the chip into their products. ASIC margin at scale is excellent — design cost is fixed, per-unit cost is low, and pricing is set by value delivered.

**Potential — Inference-as-a-Service:** Run the converted models on Lamb hardware and offer inference-as-a-service with a performance and cost guarantee superior to GPU-based alternatives. This is the highest-margin model but requires significant infrastructure capital.

---

## 8. Competitive Landscape

**NVIDIA (H100, H200, Blackwell):** The dominant incumbent. Not optimized for inference — designed for training and general-purpose GPU compute. Continues to improve with software stack (TensorRT, Triton, Flash Attention) but cannot escape the fundamental memory-bandwidth constraint of the autoregressive decoding architecture. Customer loyalty and the CUDA ecosystem create switching friction.

**Groq (LPU architecture):** Purpose-built inference accelerator. Extremely fast at autoregressive inference for supported models, but requires models to be compiled for the Groq architecture. Does not address the edge market.

**Cerebras (wafer-scale):** Addresses memory bandwidth by integrating memory directly on the wafer. Very fast for large models. Extremely capital-intensive to manufacture. Not applicable to edge deployments.

**Google TPU / AWS Trainium:** Hyperscaler-specific. Not available to third parties.

**Tenstorrent, SambaNova:** Alternative AI accelerator startups. Generally targeting training as well as inference, with less focus on the autoregressive-to-diffusion conversion insight.

**Qualcomm AI Hub, Apple Neural Engine:** Dominant edge AI silicon. Not designed for LLM inference — optimized for smaller on-device ML models. The gap they cannot bridge is exactly what Lamb targets.

The diffusion conversion insight is Lamb's unique positioning: no other inference accelerator company has publicly staked out the "change the model architecture, then build hardware to match" thesis.

---

## 9. Expansion Path

**Phase 1 — Software distribution:** Release the diffusion conversion technique on Hugging Face. Establish usage metrics, identify the highest-value use cases, and build commercial relationships with early inference provider adopters. This phase validates the core technical claim at low cost.

**Phase 2 — Merino board market:** Ship the Merino accelerator board to a small set of high-value customers (likely edge robotics or latency-sensitive inference) who need the power-performance improvement before ASIC is available.

**Phase 3 — ASIC tape-out and qualification:** The critical inflection point. First-silicon success at the targeted spec (20,000+ tokens/second, 63x intelligence/watt) establishes Lamb as a credible ASIC provider.

**Phase 4 — Platform expansion:** Expand the chip design RL environment to support new model architectures as they emerge. The ASIC design pipeline becomes a competitive advantage if it can generate new chip variants for new architectures faster than competitors can.

---

## 10. What Is Missing from Public Data

- The diffusion conversion quality claim — "no loss in quality" — is stated without a benchmark. Which benchmarks, which model families, and what evaluation methodology? This is the most critical technical claim to validate independently.
- The 63x intelligence-per-watt figure is compared to RTX 6000 Ada. This is a workstation GPU, not an H100 datacenter GPU. The comparison basis matters significantly — if the comparison is against H100 at datacenter workloads, the claim is more impressive; if it is against a workstation card running edge inference, the comparison is less meaningful.
- ASIC tape-out timeline and capital requirements are not disclosed. First-generation custom silicon typically costs $5-20M for a competitive node (5nm or 7nm). How Lamb plans to fund tape-out is a key open question.
- Team size beyond the two named founders is unknown. Hardware development at this stage requires chip design engineers, verification engineers, FPGA engineers, and software engineers with model architecture expertise.
- Customer or partner relationships — any named partnerships with inference providers, robotics companies, or semiconductor foundries — would significantly de-risk the commercial thesis.

---

## 11. Founder Interview Questions

1. The core technical claim is that diffusion post-training conversion produces comparable quality to the source autoregressive model. On which benchmarks, for which model families, and using which evaluation methodology — and what is the quality degradation in the worst case you have observed?

2. The 63x intelligence-per-watt figure is compared to an RTX 6000 Ada. Help me understand the basis: is that a theoretical projection from the FPGA prototype, or measured silicon data? And why is the RTX 6000 Ada the comparison point rather than an H100 or an edge-specific chip like a Qualcomm AI 100?

3. ASIC tape-out at a competitive process node is a significant capital event. What is your planned tape-out node (7nm? 5nm?), what is the estimated cost, and what is your funding plan to reach first silicon?

4. The diffusion conversion is described as architecture-agnostic — it works on LLMs and VLMs. Are there transformer architectures or model size regimes where it does not work, and have you tested it on the architectures that matter most commercially (Llama, Qwen, Gemma families)?

5. Groq has been in market longer with a purpose-built inference chip. What does a customer who is choosing between Groq today and Lamb in 18-24 months see as the key performance or capability difference?

6. The Kria KV260 FPGA demo runs an 8B model under 10W. What is the latency and throughput on that board — tokens per second — and how does that compare to running the same model on a CPU or a consumer GPU?

7. What is the team composition beyond the two founders, and what are your critical next hires to get from FPGA prototype to Merino board to ASIC?

8. The edge robotics market is one of your stated target segments. Have you engaged with any robotics companies about their inference requirements, and what did you learn about their specific latency and power constraints?

9. You are building both the model conversion software and the custom hardware. Which of these is the primary product in the 18-month horizon, and how do you think about the resource allocation between the two workstreams?

10. If the ASIC timeline runs long or first-silicon fails, what is the business model for the company running on the FPGA Merino board and software-only diffusion conversion? Is that a sustainable standalone business, or does the company's value depend on the ASIC succeeding?
