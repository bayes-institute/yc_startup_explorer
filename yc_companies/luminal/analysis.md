# Luminal -- VC Investment Memo

**Batch:** S25 | **Stage:** Pre-Seed / Seed | **Raised:** $5.3M | **Team:** 5 | **Location:** San Francisco
**Tagline:** Making AI run fast on any hardware.
**Group Partner:** Jared Friedman

---

## 1. Industry Reality and Underlying Pain

AI inference is now a production-critical cost center for every company running large language models. The economics are stark: API inference from providers like OpenAI and Anthropic can run $20,000-$50,000 per month at moderate scale, while on-premise GPU infrastructure offers the same compute at 40-55% lower cost -- but only if the software stack is optimized to actually extract that performance.

The core problem: existing inference frameworks were built for research, not production. PyTorch is the de facto standard but is not compiled or hardware-optimized for deployment. vLLM improved throughput substantially but is CUDA-centric and requires significant engineering effort to tune per model. TensorRT-LLM offers strong performance but is NVIDIA-proprietary, complex to configure, and not portable to AMD or emerging AI ASICs. The result: most production AI systems run on suboptimal code paths that waste 40-70% of available GPU compute, paying the penalty in either raw cost or in latency that degrades user experience.

The second dimension of the pain is hardware fragmentation. The inference compute landscape is no longer just NVIDIA H100s. H200s are in production, AMD MI300X is gaining enterprise adoption, AWS Trainium and Google TPU v5 are live, and dozens of AI chip startups are shipping silicon. Each hardware variant needs a custom kernel implementation for peak performance. Writing and maintaining those kernels manually requires extremely rare expertise and is essentially impossible at the pace the model and chip ecosystems are moving.

The third dimension is model architecture churn. Mixture-of-Experts (MoE) models -- DeepSeek-R1, Kimi-K2, MiniMax-M2.5, Qwen3 -- now dominate the frontier. MoE architectures require fundamentally different kernel strategies (sparse activation, expert routing) that off-the-shelf frameworks handle inefficiently. New frontier models are released monthly, each requiring re-implementation of hand-tuned kernel logic.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this the right moment.

**The cost pressure is now quantified and urgent.** Enterprise AI spend has matured enough that CFOs and ML platform teams can see the GPU bill clearly. At 100K requests/day, Luminal's own calculator shows $14,600/month versus $19,200/month on GPT-5 and $32,300/month on Claude Sonnet -- a 24-55% savings. That math is repeatable and defensible in a procurement conversation.

**MLIR and compiler infrastructure has matured.** The tooling to build production-grade ML compilers -- MLIR, Triton, XLA -- has stabilized enough that a small expert team can build a competitive system without rebuilding every abstraction layer. This was not commercially viable three years ago.

**Model churn is the moat enabler.** An automated compiler that re-optimizes for new architectures without human intervention has a structural advantage over frameworks requiring manual kernel engineering per model. The faster the model ecosystem moves, the more valuable automation becomes. Hand-tuned kernel teams will perpetually lag.

**The API-to-on-prem migration is beginning.** The first wave of enterprises defaulted to managed APIs for simplicity. The second wave -- underway now -- is evaluating on-prem and hybrid deployments for cost control and data sovereignty. Luminal lands exactly in that migration decision.

---

## 3. What Customers Did Before

- **Paid API providers** (OpenAI, Anthropic, Groq) at full margin, accepting vendor lock-in and data-sharing constraints, because self-hosting operational complexity outweighed cost savings at early scale.
- **Deployed vLLM** -- open source and broadly adopted, but CUDA-centric, requiring significant manual tuning for each model version with no hardware portability.
- **Used TensorRT-LLM** -- NVIDIA official production framework with excellent performance on NVIDIA hardware, but complex to configure, slow to support new model architectures, and entirely non-portable.
- **Wrote custom CUDA kernels** -- the performance gold standard, requiring hardware-level ML engineering talent that is extremely scarce and must be rewritten for every new model or chip generation.
- **Accepted performance shortfalls** -- many teams ran suboptimal PyTorch code in production, leaving 40-70% of GPU performance unrealized because optimization costs exceeded perceived value at early scale.

---

## 4. Product Mechanics

Luminal is an ML inference compiler that takes model graphs as input and automatically generates optimized GPU kernels. The core innovation is automated kernel generation: rather than requiring engineers to write CUDA code by hand, Luminal analyzes model architecture and hardware target and emits optimized low-level code automatically.

Key capabilities visible from public information:

- **Hardware-agnostic compilation:** Benchmarks cover H100 PCIe and H200 (8x configurations), indicating a hardware abstraction layer that separates compilation logic from hardware specifics.
- **MoE-native optimization:** Published benchmarks cover exclusively MoE models (DeepSeek-R1 at 671B/37B active, Kimi-K2.5 at 1T/32B active, MiniMax-M2.5 at 456B/45.9B active, Qwen3 series), demonstrating specific optimization logic for sparse expert routing -- a non-trivial engineering achievement.
- **Published throughput benchmarks:** Peak decode speeds of 2,961 tok/s on Qwen3-Coder-30B on a single H100 PCIe and 2,824 tok/s on MiniMax-M2.5 on 8xH200 are published publicly, staking credibility on reproducible numbers.
- **ROI calculator:** Interactive cost calculator positions Luminal as a cost arbitrage play versus API providers, targeting teams where on-prem economics make sense.
- **YC launch as PyTorch for Production:** Signals a developer-friendly API surface targeting teams with PyTorch in production who need a performance upgrade without a full stack rewrite.

The business model appears to be enterprise software for on-prem inference infrastructure, with a talk-to-an-engineer sales CTA indicating an enterprise-assisted motion.

---

## 5. Key Wedge and Differentiation

**Automated kernel generation vs. manual optimization.** This is the central thesis. If Luminal generates kernels competitive with hand-written CUDA, the value proposition scales with hardware fragmentation and model diversity -- both growing faster than kernel engineering supply can keep up with.

**MoE-first positioning.** The frontier model landscape has converged on MoE architectures for performance-per-FLOP reasons. Optimizing for MoE specifically positions Luminal where the highest-value inference workloads are concentrated today and in the near future.

**Hardware portability as strategic differentiation.** All major competitors are NVIDIA-centric. A compiler that targets multiple hardware backends becomes strategically critical as enterprises diversify away from pure NVIDIA dependency, driven by cost and supply chain concerns. AMD MI300X and AWS Trainium represent large and growing compute installed bases.

**Benchmark transparency as competitive credibility.** Publishing detailed performance numbers for named, reproducible model/hardware configurations creates public accountability and raises the cost of competitive counterclaims.

**Founder-market fit.** Joe Fioti's background in CPU microcode and ML accelerators at Intel is exactly the depth needed to write production kernel code. Jake Stevens (Ex-Apple) brings compiler experience. Matthew Gunton (Ex-Amazon) contributes systems-scale engineering. The team composition matches the technical requirements precisely.

---

## 6. Customer Profile

**Primary buyer:** ML platform team leads and infrastructure engineers at companies running $20K+/month in inference API costs who are evaluating the on-prem transition and need a framework that makes the switch operationally tractable without large compiler engineering teams.

**Secondary buyer:** AI startups building inference-intensive products (coding assistants, document processing, autonomous agents) managing cost structures as they scale toward Series A/B.

**Tertiary buyer:** Enterprises with hardware diversity requirements -- running AMD or custom silicon -- who are locked out of NVIDIA-centric frameworks.

**Decision process:** The interactive ROI calculator targets a technical buyer (ML engineer) who has already done the cost math. The talk-to-an-engineer CTA suggests a sales-assisted close once the business case is established.

---

## 7. Business Model and Pricing

Luminal's pricing model is not publicly disclosed. The product architecture and go-to-market signals point to an enterprise software licensing structure for on-prem inference deployments. Likely models include per-GPU monthly licensing (natural expansion as customers scale their infrastructure), savings-share pricing (percentage of documented cost savings versus API alternative), or fixed enterprise annual contracts with tiered pricing by deployment scale.

The $5.3M seed round (announced November 2025) provides approximately 18-24 months of runway for a 5-person technical team, suggesting early customer and revenue development phase.

---

## 8. Competitive Landscape

**vLLM (Berkeley, open source):** Dominant open-source inference framework with massive community adoption. Core weakness: CUDA-only, requires manual kernel tuning per model, no automated compilation. vLLM's distribution advantage is Luminal's biggest go-to-market challenge.

**TensorRT-LLM (NVIDIA):** Best performance on NVIDIA hardware, backed by hardware vendor resources. Weakness: NVIDIA-only, complex setup, slow adoption of new model architectures. NVIDIA can improve TensorRT-LLM and bundle it with GPU sales -- the existential competitive risk for Luminal.

**SGLang (Stanford):** Strong for structured generation workloads, growing community adoption. Weakness: research origin, community-maintained, not optimized for production enterprise deployments.

**Modular / MAX:** Well-funded, unified development and inference story. Weakness: broader scope means less inference-specific optimization depth.

**Groq:** Purpose-built silicon for exceptional inference performance. Not a software framework -- potentially a customer or partner for Luminal rather than a competitor.

The realistic competitive scenario: vLLM improves hardware portability, NVIDIA improves TensorRT-LLM ease of use, and both close the performance gap. Luminal's defensibility depends on staying ahead in automated optimization quality and deeply embedding into customer infrastructure pipelines before alternatives catch up.

---

## 9. Expansion Path

**Near-term (0-12 months):** Validate AMD MI300X and AWS Trainium kernel generation to prove hardware-agnostic claims beyond NVIDIA benchmarks. Publish third-party validated performance numbers against vLLM on identical hardware configurations.

**Medium-term (12-36 months):** Expand from inference to training optimization. The compute budget for training is 10-100x inference -- the same compiler technology applied to training unlocks a dramatically larger addressable market and creates a unified optimization story.

**Platform play:** A compiler owning the optimization layer across training and inference, across multiple hardware backends, becomes the infrastructure layer for enterprise AI workloads -- analogous to what LLVM did for general-purpose compilers across CPU architectures.

**Ecosystem strategy:** Open-source a community version to drive adoption (GitHub presence already live), monetize the enterprise version with support, SLAs, and advanced hardware support. The Databricks/Apache Spark playbook applies directly.

**Integration strategy:** Partner with or embed into MLOps platforms (Ray Serve, BentoML, Weights and Biases) to become part of the standard production deployment pipeline rather than a standalone tool requiring a separate integration decision.

---

## 10. What Is Missing from Public Data

- **Revenue and customer names:** No ARR figures or customer logos disclosed. Normal for seed stage but limits commercial traction conviction.
- **Benchmark methodology details:** Published throughput numbers lack batch size, concurrency settings, and direct comparisons against vLLM on identical hardware. Without apples-to-apples comparisons, the competitive performance claim is incomplete.
- **Pricing model:** No public pricing makes ACV and LTV modeling difficult.
- **Quality preservation guarantees:** Inference optimization can introduce numerical precision changes. No public documentation on output quality parity validation with reference implementations.
- **AMD/ASIC hardware validation:** All published benchmarks are H100/H200. Hardware-agnosticism is a core claim but not yet publicly validated on non-NVIDIA targets.
- **Go-to-market clarity:** Whether customers come through open-source community adoption or direct enterprise sales is unclear from public materials.

---

## 11. Founder Interview Questions

1. Walk me through your kernel generation architecture -- is this MLIR-based, and how does your compiler compare to vLLM and FlashInfer on identical hardware and batch configurations?

2. What is your current ARR and how many enterprise customers are running Luminal in production today?

3. Your competitive moat depends on hardware-agnosticism -- do you have working AMD MI300X or ASIC kernel generation in production today, or is that roadmap?

4. When a new frontier model is released, what is the time from model release to optimized Luminal kernels -- and how much of that process is automated versus manual?

5. What does your current sales motion look like -- are customers coming through the GitHub repo, the cost calculator, or outbound enterprise sales?

6. NVIDIA has unlimited kernel engineering resources and controls the hardware stack. What is your theory on why TensorRT-LLM does not close the performance and ease-of-use gap on H100/H200 within 18 months?

7. Are there accuracy or output quality differences between Luminal-compiled models and the reference PyTorch implementation, and what validation process do you run before certifying a model for production?

8. What is your pricing model -- per GPU, per token, savings-share, or fixed enterprise license?

9. vLLM has enormous distribution and is the default open-source inference answer. What is your strategy for winning at accounts where the ML team has already standardized on it?

10. If a well-funded compiler project targets the same hardware-agnostic inference market with significantly more capital, what is your defensible differentiation that does not reduce to engineering headcount?
