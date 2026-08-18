# Wafer — Investment Memo

**Batch:** S25 | **Stage:** Early | **Category:** AI Infrastructure / Inference Optimization
**Founders:** Emilio Andere, Steven Arellano | **Team:** 7 | **HQ:** San Francisco

---

## 1. Industry Reality and Underlying Pain

The AI inference market is at a critical inflection point. As organizations deploy large language models at scale, the cost and latency of inference have become existential constraints. GPU compute is expensive, scarce, and difficult to optimize. Most inference deployments leave 60-80% of GPU capacity underutilized because kernel-level, serving-engine, and hardware-layer optimization requires expertise that barely exists outside hyperscalers. A typical ML engineer can swap serving engines or tune model weights but cannot write custom CUDA kernels, profile GEMM paths, or navigate the tradeoffs for a specific traffic shape. That expertise historically lived only at Google, Meta, and NVIDIA's own teams and took months of specialized work per deployment.

The problem compounds with heterogeneous silicon. Optimal kernels for NVIDIA H100s are wrong for AMD MI350X, which differ again from AWS Trainium. Every new accelerator generation requires a full re-derivation of the performance stack. The result: enterprise AI teams either overpay for shared-pool inference (accepting latency variance) or hire rare CUDA engineers at over $300K per year and wait months for custom optimization work.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge to create the Wafer moment. First, open-weight models (DeepSeek, Llama, Mistral, Qwen) have crossed competitive parity with closed-source APIs on many benchmarks. The gap between a naively deployed open model and a truly optimized one can reach 2-5x in throughput and latency, making optimization economically decisive. Second, AI-native products (voice agents, coding copilots, agentic pipelines) impose hard latency budgets that commodity inference providers cannot guarantee at scale. Voice agents face an approximately 800ms wall before conversation feels unnatural. Shared-pool providers routinely run 4x slower during business hours than at midnight. Third, autonomous AI agents can now sweep optimization configurations faster than any human team. The search space is too large and too hardware-specific to explore manually.

---

## 3. What Customers Did Before

The Neon Health case study is a canonical illustration of the market alternatives. They started on closed-source frontier APIs: model intelligence met the bar, latency did not. They hit rate limits on the highest provider tiers, and shared-pool variance meant a system benchmarking at 800ms at midnight ran 4x slower during business hours. They moved to a managed hyperscaler deployment — adequate but no guaranteed TTFT or dedicated capacity. They then moved to a dedicated deployment with another inference provider, reaching approximately 800ms p50 / 1,300ms p90 client-observed TTFT at roughly 400 requests per minute — technically in production but consuming their entire conversational-turn budget for the LLM alone. Before Wafer, the options were: accept closed API latency variance, hire a full CUDA engineering team internally, or accept suboptimal performance from commodity dedicated inference.

---

## 4. Product Mechanics

Wafer operates on two simultaneous vectors.

**Serverless inference:** Access to top open-source LLMs via API, no infrastructure management, competitive token pricing. This is the acquisition funnel — developers discover Wafer through serverless before needing dedicated endpoints.

**Dedicated endpoints:** Customer-specific deployments with SLA-backed TTFT guarantees, deployed in under 24 hours. This is the core business. The serving stack is optimized end-to-end for each customer's workload.

The technology is the differentiation. Wafer's autonomous performance engineering agent profiles a customer's specific traffic shape — prompt lengths, output lengths, cache-hit patterns, business-hours burst profiles — then sweeps across the full optimization surface: kernel configurations, serving engine settings (vLLM, SGLang), quantization formats (FP8, FP4), batching strategies, speculative decoding alternatives, hardware targets (NVIDIA B200/B300, AMD MI350X/MI355X, AWS Trainium). For Neon Health, the winning configuration included cache-aware routing achieving 95%+ cache hit rate, chunked prefill with custom GEMM and MoE kernels, stepped decode in place of speculative decoding (which caused TTFT instability under burst), and per-stream decode speed tuned below hardware maximum to hold TTFT variance down. Result: client-observed p50 TTFT cut from 800ms to 550ms at 25% higher peak load, with that target written into the SLA.

The forward-deployed model closes the loop: Wafer operates in a shared Slack channel with each customer's engineering team, proactively flagging capacity constraints and proposing scaling paths. Benchmark kickoff to production traffic in under two weeks.

---

## 5. Key Wedge and Differentiation

The wedge is latency-sensitive enterprise AI workloads, particularly voice agents where the approximately 800ms human perception threshold is a hard engineering constraint. The differentiation stacks three layers:

**Automation depth:** The optimization agent sweeps configurations that would take human engineers weeks — kernel variants, engine configs, decode strategies — per silicon target, per traffic shape. Human teams cannot match this search breadth.

**Heterogeneous silicon:** Wafer re-derives optimal configurations per accelerator family rather than porting assumptions across chip generations. AMD MI350X and NVIDIA B200 require fundamentally different kernel strategies — this is not a flag flip.

**Forward-deployed partnership model:** White-glove inference engineering, a dedicated Slack channel with the entire Wafer team, proactive capacity management, and a benchmark-to-production SLA measured in days. Commodity providers offer tickets. Wafer offers co-ownership of the performance problem.

---

## 6. Customer Profile

**Primary:** AI-native companies building latency-sensitive products — voice agents (healthcare, sales, customer service automation), interactive coding copilots, real-time multi-agent pipelines. The Neon Health archetype: HIPAA-compliant, sub-600ms TTFT SLA required, bursty auto-dialer traffic, strong preference for a vendor who behaves like a partner.

**Secondary:** Enterprises running open-weight models at scale who want inference cost optimization without building or maintaining an internal CUDA engineering team. This customer cares less about TTFT and more about throughput cost reduction.

Both profiles share a common attribute: they have tried the alternatives and found them insufficient. Wafer is rarely a first-mover sale; it is a replacement for a failing status quo.

---

## 7. Business Model and Pricing

Public information reveals two tiers. Serverless inference is likely priced per token, competitively with market rates from Groq and Together.ai. Dedicated endpoints with SLA carry a meaningful premium — the optimization investment, hardware dedication, BAA for healthcare customers, and TTFT-based SLA are all value drivers justifying contract pricing.

Wafer Pass introduced flat-rate subscription pricing for serverless access, suggesting exploration of predictable recurring revenue on the developer acquisition side. The long-run economics almost certainly concentrate on dedicated endpoints, where deal sizes are larger, switching costs are higher, and the ongoing optimization work creates continuous value.

---

## 8. Competitive Landscape

**Commodity inference APIs** (Groq, Together.ai, Fireworks): Fast per-token, shared pool. No SLA guarantees, no workload-specific optimization, no dedicated capacity.

**Hyperscaler managed inference** (AWS Bedrock, GCP Vertex AI): Dedicated capacity available but without kernel-level optimization or forward-deployed engineering partnership.

**Modal, Replicate:** Developer-focused serverless infrastructure. No optimization layer. Require customers to bring their own serving config.

**Internal CUDA teams:** The alternative Wafer displaces. Rare expertise, 3-6 month lead times for custom optimization, over $300K fully loaded cost per engineer, and re-derivation required for each new silicon generation.

**NVIDIA NIM:** NVIDIA's own optimized inference containers. Limited to NVIDIA silicon, requires self-deployment, no ongoing optimization iteration.

Wafer's competitive position is structurally distinct: they combine the optimization depth of an internal team with the economics and speed of a managed service, across silicon that extends beyond NVIDIA.

---

## 9. Expansion Path

**Near-term:** Expand from voice agent use case into coding agents and batch workloads. The optimization primitives differ — TTFT for voice, throughput for batch — and Wafer must demonstrate it can tune for throughput workloads as convincingly as it tunes for latency.

**Medium-term:** Productize the optimization agent as a tool customers can run against their own infrastructure — the Cursor for CUDA framing from their early launch. This expands TAM from inference customers to the broader enterprise AI engineering market.

**Longer-term:** As the optimization agent accumulates training signal from thousands of workloads across heterogeneous silicon, it becomes the primary moat. Hardware partnerships with AMD and AWS Trainium give preferential access to non-NVIDIA silicon. At scale, the optimization layer could be licensed to hyperscalers or large enterprises running their own inference fleets.

---

## 10. What Is Missing from Public Data

- ARR and MoM growth rate are not disclosed. The S25 batch timing means they are very early.
- Dedicated endpoint pricing and deal structures are not public. Unit economics depend heavily on GPU procurement cost vs. contract value.
- Ratio of automated optimization to human-in-the-loop engineering. The Neon case study mentions both the agent and forward-deployed engineers — the balance of labor per deployment is unclear.
- Customer count across dedicated vs. serverless. Dedicated is the business; serverless is the funnel.
- Churn and switching cost data. Once a customer is on a Wafer dedicated endpoint with a TTFT SLA, how often do they leave?
- How the optimization agent performs on throughput-optimized workloads versus the voice-agent TTFT use case that is its demonstrated strength.

---

## 11. Founder Interview Questions

1. Walk me through exactly how much of the optimization process is automated by the agent versus requiring a Wafer engineer to make judgment calls. What is the human-hour cost per dedicated deployment today, and what is the target as the agent matures?

2. You support AMD MI350X, AWS Trainium, and NVIDIA B200. What percentage of your current GPU fleet is non-NVIDIA hardware, and how does your cost basis on AMD and Trainium compare to NVIDIA at equivalent performance?

3. The Neon Health case study is compelling. What is your median customer TTFT improvement across all dedicated deployments, and are there cases where you could not hit the customer's SLA target? What caused the failure?

4. How do you think about the risk that NVIDIA NIM matures into a genuine competitive threat, shipping optimized containers for every new chip at launch before Wafer can re-derive configurations for that silicon?

5. What is your current ARR and MoM growth rate? What does a typical dedicated endpoint contract look like in terms of ACV and initial term length?

6. Describe your customer acquisition motion from serverless to dedicated. What is the conversion rate, and what is the median time from a developer first trying serverless to signing a dedicated contract?

7. The optimization moat depends on the agent accumulating signal across workloads. How much of that signal is transferable across customers, and how do you handle IP and confidentiality expectations of enterprise customers whose traffic shapes you are learning from?

8. Wafer Pass (flat-rate subscription) and dedicated endpoints are structurally different business models. Which do you see as the long-run revenue concentration and why?

9. You are 7 people. What are the next 5 hires, and are they primarily inference engineers deepening the optimization stack or go-to-market to scale the dedicated endpoint business?

10. Your manifesto targets intelligence too cheap to meter. Historical inference costs have dropped roughly 10x per year since 2020. If that rate continues, does Wafer's optimization value proposition strengthen (more workloads become economically viable) or weaken (the baseline is already fast enough that further optimization is marginal)?
