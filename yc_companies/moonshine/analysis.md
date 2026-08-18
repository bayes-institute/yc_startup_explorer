# Moonshine — VC Investment Memo

**Batch:** F24 (Fall 2024)
**Stage:** Pre-seed / YC
**Team:** 2 founders
**Location:** San Francisco, CA
**Website:** https://usemoonshine.com
**Category:** ML Infrastructure / Serverless GPU Inference

---

## 1. Industry Reality and Underlying Pain

Every team that trains or fine-tunes a custom AI model faces the same deployment wall: going from model weights to a production-callable API endpoint requires containerization, GPU hardware selection, autoscaling configuration, and API documentation generation. None of this is intellectually interesting, none of it compounds into a competitive moat, and none of it is what the team came together to build. Yet it routinely consumes weeks of senior engineering time per model.

The open-source model ecosystem has exploded — Hugging Face now hosts over 500,000 models — but deployment tooling has not kept pace. Researchers at universities, small AI labs, and startup engineering teams all confront the same undifferentiated DevOps problem every time they produce a new model artifact. The pain is structural: the people with the deepest model expertise are least likely to have production infrastructure backgrounds.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged in 2023-2024 to create the timing window. First, fine-tuning became accessible: LoRA and QLoRA lowered the barrier to producing custom model weights dramatically, meaning teams that previously consumed off-the-shelf APIs now produce custom models routinely. Second, serverless GPU compute matured: the emergence of RunPod, Lambda Labs, CoreWeave, and others created a liquid market for spot GPU capacity, enabling dynamic provisioning without data center commitments. Third, the number of models needing deployment is compounding faster than the number of engineers who can handle deployment — a gap that widens every month.

---

## 3. What Customers Did Before

The pre-Moonshine landscape for custom model deployment:

- **Modal / RunPod / Lambda Labs DIY:** Engineers rewrote model code with framework-specific decorators, built Docker containers by hand, configured scaling rules, and managed endpoints manually. One to three weeks of setup per model.
- **Hugging Face Inference Endpoints:** Easier but constrained to the HF ecosystem and HF-compatible model formats. Limited GPU options. Vendor lock-in.
- **Replicate:** Consumer and API-product oriented. Works well for public models; awkward for private enterprise fine-tunes.
- **BentoML / Ray Serve / TorchServe:** Open-source serving frameworks requiring dedicated ML infrastructure engineers to operate at scale.
- **AWS SageMaker / Google Vertex AI:** Enterprise-grade but heavyweight. Require weeks of configuration and significant cloud architecture expertise.

The founders origin story is instructive: they previously built video models and describe spending too much time on deployment. They are building for their own past selves.

---

## 4. Product Mechanics

Moonshine workflow is deliberately minimal:

1. Upload model code and weights to GitHub or Hugging Face
2. Provide the repository link and initiate deployment
3. Moonshine builds the container image, auto-selects appropriate GPU hardware from its provider network, and deploys as a serverless endpoint
4. User receives endpoint URL and auto-generated API documentation via email
5. Redeployment, hardware changes, and API updates handled through the platform UI

The framework constraint is purely about shape: the model must run on a GPU and operate as a single call (inputs in, outputs out). No framework-specific rewrites required. No persistent state or long-running processes are supported in the current offering. Hardware selection spans from RTX 3090 (24GB VRAM) to B300 (288GB VRAM). Compute is sourced from a network of providers; no data is stored on Moonshine infrastructure.

---

## 5. Key Wedge and Differentiation

The core wedge is framework agnosticism. Every major competitor imposes a constraint on how model code must be structured: Modal requires Python decorator patterns, HF Endpoints requires HF-compatible formats, Replicate has its own Cog abstraction. Moonshine's constraint is purely shape — GPU-executable, single-call — the lowest possible bar capturing the widest possible model universe.

Secondary differentiators: auto-hardware selection removes a decision that ML practitioners find genuinely difficult; auto-generated API documentation reduces a burden that almost no ML team actually completes; email notification when live aligns with researcher workflows better than dashboard-polling patterns; no data storage is a meaningful enterprise security pitch.

---

## 6. Customer Profile

**Primary:** ML researchers and small AI labs (2-10 person teams) with custom or fine-tuned model weights who lack dedicated DevOps capacity. Often in computer vision, NLP, robotics perception, or domain-specific language modeling.

**Secondary:** AI startups that need a production-ready endpoint for a validated model but lack infrastructure team capacity to self-host reliably.

**Tertiary:** Enterprise R&D teams prototyping models internally who need to expose results to internal stakeholders quickly without going through a multi-month infra procurement cycle.

The ICP is a data scientist or ML engineer who can train a model to state-of-the-art on a benchmark but would rather not become a Kubernetes expert. Time-to-first-call is the primary value metric.

---

## 7. Business Model and Pricing

Usage-based pricing tied to compute consumption (GPU type multiplied by runtime duration, plus a platform margin layer). Public pricing is not published — the contact-us approach suggests active ACV discovery with a sales-assisted qualification motion rather than pure self-serve.

Economics: Moonshine buys GPU-hours from its provider network and resells with margin. Industry standard for managed GPU inference resale is 25-40% gross margin before operational costs. If Moonshine builds proprietary optimizations (batching, kernel tuning, caching) on top of commodity compute, margins improve. At scale, negotiated provider rates and infrastructure efficiency become the primary margin driver.

---

## 8. Competitive Landscape

| Competitor | Strength | Gap vs. Moonshine |
|---|---|---|
| Modal | Developer brand, Python-native DX | Requires code rewrite with decorators |
| Hugging Face Endpoints | Distribution, ecosystem | HF-format lock-in, limited GPU options |
| Replicate | Large model catalog | Consumer/API-product focus; awkward for private fine-tunes |
| RunPod | Cost competitive, large GPU selection | DIY; user handles containerization, scaling, endpoints |
| AWS SageMaker | Enterprise credibility | Heavyweight, weeks of configuration, cost opacity |
| BentoML | Open-source, flexible | Requires ML infrastructure team to operate |

The white space Moonshine occupies: a fully managed, framework-agnostic, zero-rewrite deployment path for private models. No direct analog exists at this combination of breadth and operational simplicity.

---

## 9. Expansion Path

**6-12 months:** Persistent state support (KV cache, conversation memory) to capture multi-turn agent and chatbot use cases currently excluded. Streaming output for generative models. Private model registry with version management.

**12-24 months:** Multi-GPU inference for very large models (70B+ parameters). A/B traffic splitting across model versions. Model performance monitoring (latency, error rate, output quality scoring). Batch inference endpoints for offline processing.

**24-36 months:** Two plausible expansion arcs: (1) Become the model ops layer — adding fine-tuning-as-a-service, evaluation pipelines, and model governance on top of the deployment primitive. (2) Aggregate compute across providers with intelligent routing optimizing for cost, latency, and availability — evolving into a compute brokerage with deployment as the wedge. The provider network is a strategic asset if Moonshine becomes the optimization layer, not just a reseller.

---

## 10. What Is Missing from Public Data

- Revenue and MRR growth trajectory
- Number of deployed models and active customers
- Whether the deploy-every-model claim holds for quantized models (GGUF, AWQ), multi-GPU tensor parallelism, and streaming generation scenarios
- Compute provider relationships: preferential pricing terms, exclusivity arrangements, or purely spot-market resale
- Churn rate and NRR — whether customers redeploy repeatedly or are one-shot deployers
- Go-to-market motion: inbound community-led (GitHub, Hugging Face ecosystem) vs. outbound sales
- Whether the founders have expanded credibility beyond the video model niche into broader ML infrastructure
- Technical moat depth: whether the build system and hardware selection logic is proprietary or thin wrapping of existing open-source tooling

---

## 11. Founder Interview Questions

1. You describe Moonshine as "deploy every model" — what are the actual constraints? Does it work for models requiring tensor parallelism across multiple GPUs, streaming token output, or persistent KV cache between calls, and if not, what is the roadmap to support those scenarios?

2. Walk me through the unit economics on a representative deployment: what does compute cost you from your provider network, what do you charge the customer, and what are the variable costs between those two numbers?

3. The framework-agnostic pitch is compelling, but Modal and others have large developer communities and strong brand recognition. How are you acquiring customers today, and what does the typical journey look like from first deployment to a meaningful recurring account?

4. You mention "your own compute" as a GPU option in the hardware table — what does that mean exactly, and how many customers are bringing their own hardware versus consuming from your provider network?

5. What happens when a customer model requires more VRAM than the auto-selection algorithm estimates? How do you handle mis-sizing failures in production, and what is the customer recovery experience?

6. Your GitHub organization is named "distillmoonshine" — is there a model distillation product or capability either built or planned, or is this purely historical naming?

7. Who are your first five paying customers, what do they build, and why did they choose Moonshine over Modal or Hugging Face Inference Endpoints specifically?

8. The current product explicitly does not support long-running processes or persistent data. Every meaningful agent workload requires both. When do you ship that capability, and what is the architectural approach?

9. How do you think about the relationship with Hugging Face — is it purely a distribution channel where customers upload there and link to Moonshine, a potential acquirer, or an eventual competitor?

10. Given that your provider network is the key to hardware breadth, what prevents a larger player (Modal, RunPod, CoreWeave) from copying the "upload any model, auto-select hardware, get endpoint" workflow and commoditizing your offering within 12 months?
