# RunLocal AI — Investment Memo

**Batch:** S24 | **Stage:** Early | **Location:** London, United Kingdom | **Team:** 3
**Tagline:** AI agent that optimizes inference for embedded compute like Jetson
**Website:** https://runlocal.ai

---

## 1. Industry Reality and Underlying Pain

Physical AI, meaning the deployment of machine learning models in autonomous vehicles, robotics, smart cameras, and drones, runs on constrained embedded hardware. Unlike cloud inference, where you can throw more GPUs at a latency problem, embedded systems must fit within a fixed power envelope, a fixed thermal budget, and a fixed BOM cost. NVIDIA Jetson Orin and Thor, Qualcomm's automotive and robotics SoCs, and similar platforms are the workhorses of this category, and the physics of those chips do not flex based on software ambition.

The result is a grinding optimization problem that sits at the intersection of ML engineering, compiler knowledge, and hardware-specific tuning. Getting a perception stack to meet latency and memory targets on an NVIDIA Jetson Orin involves iterative work across quantization strategies, TensorRT compilation parameters, model architecture tradeoffs, and benchmark validation on real hardware, not in simulation. This work is simultaneously critical to product viability (if the model misses its latency target, the autonomy stack fails), technically opaque (the performance behavior of these chips is poorly documented and highly nonlinear), and expensive to staff (inference optimization specialists command $200-300K+ in total compensation and are genuinely rare).

The bottleneck is not intelligence: ML teams understand what they want the model to do. The bottleneck is the translation layer between a trained model and a deployed, performant model on specific embedded hardware. That gap currently requires either expensive specialists, or months of trial-and-error by engineers who are learning while burning runway.

## 2. Why This Problem Deserves a Company Now

Three forces converged to make RunLocal's approach viable in 2024.

First, the physical AI market is scaling fast. Autonomous vehicles, humanoid robots, industrial automation, and smart infrastructure are collectively moving from research to production deployment. The number of ML teams facing the embedded inference optimization problem is growing rapidly and will continue to grow for a decade.

Second, coding agents (Codex, Claude Code, Gemini) became capable enough in 2023-2024 to execute multi-step engineering tasks autonomously, but their capability on embedded inference optimization is severely limited by the absence of specialized infrastructure. A generic coding agent lacks reliable on-device benchmarking, has no model of what drives performance on specific embedded targets, and has no memory of prior experiments to avoid rediscovering the same dead ends. RunLocal is purpose-built to close those gaps.

Third, the inference optimization tooling market has not kept up with the hardware market. NVIDIA's own tooling requires deep expertise to use well. Open-source alternatives are inconsistently maintained. No company had built an agentic environment specifically designed to specialize a coding agent for this task.

RunLocal's timing is correct: they are entering a growing market, deploying an AI-native approach that was not possible two years ago, and filling a gap that existing tooling explicitly leaves open.

## 3. What Customers Did Before

ML teams at autonomous vehicle, robotics, and smart camera companies have historically approached embedded inference optimization through one of three paths:

- **Hire inference optimization specialists:** Rare, expensive at $200-300K+ fully loaded, and typically hired from NVIDIA or academic microarchitecture programs. At small teams this is often not possible; at large companies, specialists are scarce relative to demand.
- **Internal trial-and-error by generalist ML engineers:** Engineers strong at model training iterate through optimization approaches without deep hardware knowledge. This is slow, wasteful on cloud compute costs for experimentation, and frequently misses performance gains that are non-obvious from documentation.
- **NVIDIA and Qualcomm professional services:** Available for enterprise-scale customers but expensive, slow, and creates dependency on the hardware vendor.
- **Open-source community and documentation:** Inconsistently maintained, assumes deep background knowledge, and provides no experiment tracking or performance modeling infrastructure.

The common thread is that every existing path either requires scarce human expertise, consumes enormous engineering time, or both.

## 4. Product Mechanics

RunLocal is an environment, not a standalone agent and not a standalone model optimization tool. The architecture is:

**RunLocal Engine (the core infrastructure):**
- **On-Device Benchmark Orchestration:** Manages benchmarking on real target hardware (Jetson Orin/Thor, Qualcomm), not simulation. Ensures trustworthy, reproducible measurement that cannot be gamed or faked by a coding agent.
- **Compute Performance Modeling:** A model of what drives performance on specific embedded targets. This is the accumulated knowledge of how quantization strategy, compilation parameters, memory allocation, and operator fusion interact on these specific chips.
- **Experiment Ledger:** Tracks every experiment the agent runs, refines that data into actionable insights for future experiments, and prevents the agent from re-exploring already-failed approaches. This is the memory and learning layer.

**RunLocal CLI:** The interface through which a coding agent (Codex, Claude Code, Gemini; customer brings their own API keys) interacts with the RunLocal Engine.

**RunLocal Web UI:** Real-time audit interface for the human engineer to monitor the agent's experimentation, verify outputs, and understand what decisions were made and why.

**Integration:** Connects to the customer's model repos (code, weights, validation data) and to their real target hardware. Self-hosting is available to address IP and security concerns, a critical feature for AV and defense-adjacent customers.

The workflow: customer connects their model and hardware, prompts the agent normally, and the RunLocal infrastructure handles benchmarking, performance modeling, and experiment tracking under the hood. The agent learns from each round and continuously refines its hypotheses until performance targets are met.

## 5. Key Wedge and Differentiation

The wedge is the combination of three capabilities that no existing tool provides simultaneously: reliable on-device benchmarking, specialized performance modeling for embedded hardware, and an experiment ledger that compounds knowledge across sessions.

Generic coding agents fail at this task for specific, structural reasons that RunLocal addresses:

- **Unreliable benchmarking:** Without precise, tamper-resistant on-device measurement, the agent cannot know whether an optimization actually helped or just produced noise. RunLocal's benchmarking infrastructure provides that ground truth.
- **Shallow optimization hypotheses:** Without a model of how this specific chip behaves, the agent explores the optimization space randomly rather than intelligently. RunLocal's compute performance model gives the agent a map.
- **No memory:** Without an experiment ledger, each session starts from scratch. RunLocal's ledger means the agent accumulates knowledge across experiments rather than rediscovering the same failures.

The self-hosting option is a significant enterprise differentiator. Autonomous vehicle companies have proprietary perception models that represent billions of dollars in training investment; they will not send weights to a third-party cloud. RunLocal's ability to run entirely within a customer's infrastructure removes the primary enterprise objection.

Founders Ismail Salim (edge AI video codec at Deep Render, AR/VR at Meta) and Ivan Chan (AI platform at Marshall Wace, low-latency streaming systems) have directly relevant backgrounds: embedded AI optimization and performance-critical systems engineering, respectively.

## 6. Customer Profile

**Primary buyer:** ML Engineering Lead or Head of AI at an autonomous vehicle, robotics, or industrial camera company with active embedded deployment requirements.

**Characteristics:**
- Team of 5-50 ML engineers working on a perception or autonomy stack
- Deploying on NVIDIA Jetson Orin/Thor, Qualcomm, or equivalent embedded compute
- Has trained models that need to be optimized for production hardware
- Facing latency, memory, or power targets not being met by baseline deployment
- Cannot easily hire inference optimization specialists at their scale or location
- Has significant IP sensitivity around model weights and architecture

The company is actively working with leaders in autonomous vehicles and robotics, suggesting at least two enterprise relationships in the highest-scrutiny embedded AI applications.

**Secondary buyers:** Smart camera OEMs, drone companies, industrial automation teams deploying on resource-constrained compute.

## 7. Business Model and Pricing

No public pricing is disclosed. Based on the product architecture and customer profile, likely models include:

- **Seat or team-based SaaS:** Annual contract with per-engineer or per-team pricing, common for developer tooling at this stage.
- **Usage-based (compute or experiment runs):** Pricing tied to the number of optimization runs or hardware hours consumed, which aligns cost with value delivered.
- **Enterprise contracts:** Annual or multi-year agreements with self-hosting deployment, SLA, and integration support for AV and robotics customers with extended procurement cycles.

The value proposition supports premium pricing: if RunLocal helps a team hit a performance target in days rather than weeks, and avoids the need to hire a $250K optimization specialist, the willingness to pay is high. AV and robotics companies typically have significant engineering budgets.

Investor support from YC and 468 Capital (a Berlin-based technology and deep tech venture fund) provides the capital runway to pursue enterprise sales cycles, which are typically 3-9 months in this customer segment.

## 8. Competitive Landscape

- **NVIDIA TensorRT and TensorRT-LLM:** The incumbent optimization stack for Jetson and data center GPUs. Powerful but requires deep expertise; does not provide an agentic layer or experiment tracking. RunLocal is built to work with TensorRT as a compilation backend, not to replace it.
- **Qualcomm AI Hub:** Provides model optimization tools for Qualcomm SoCs. RunLocal can integrate with Qualcomm tooling while providing the agentic and experiment-tracking layer above it.
- **MLflow, Weights and Biases:** General-purpose ML experiment tracking tools. Not embedded-hardware-aware, not connected to on-device benchmarking, not designed for inference optimization workflows.
- **Large consulting firms and NVIDIA/Qualcomm professional services:** Human-delivered optimization with high cost and long timelines. RunLocal automates what these engagements do.

The most direct competition is internal engineering effort: the alternative to RunLocal is hiring and paying human specialists. That comparison drives willingness to pay.

## 9. Expansion Path

**Near-term:** Prove the thesis with AV and robotics leaders. Generate quantifiable case studies showing latency improvement, engineering time saved, and cost per optimization run versus alternative approaches. This evidence is the sales accelerant for the next 10 customers.

**Medium-term:** Expand hardware target coverage beyond Jetson Orin/Thor and Qualcomm to additional embedded platforms (Hailo, Horizon, Texas Instruments, custom ASICs). Each new hardware target expands the total addressable market without changing the core product architecture.

**Long-term:** The Experiment Ledger compounds into an increasingly valuable dataset of what optimization approaches work on what hardware targets. This creates a proprietary knowledge base that is difficult to replicate and becomes more valuable as the physical AI industry grows. Potential paths include:
- A hardware performance prediction service that tells customers how their model will perform on a target before committing to that silicon
- Partnership or integration with hardware vendors (NVIDIA, Qualcomm) who benefit from making their platforms easier to optimize
- Expansion into cloud inference optimization for cost-sensitive teams once the embedded motion is proven

The London-based founding team also positions RunLocal to access European deep tech and defense-adjacent robotics companies that prefer UK/EU-domiciled vendors.

## 10. What Is Missing from Public Data

- **Customer names and contract values:** The reference to leaders in autonomous vehicles and robotics is deliberately vague. Knowing which companies are using RunLocal and at what contract value is critical to assessing traction.
- **Measured outcomes:** What is the documented latency improvement percentage for a representative engagement? What is the actual time-to-target-performance with versus without RunLocal?
- **Hardware coverage depth:** Which specific Jetson Orin configurations, Qualcomm SoCs, and other targets are currently supported? Coverage gaps matter for enterprise procurement decisions.
- **Agent capability ceiling:** RunLocal makes generic agents better at embedded optimization, but what class of optimization problems is the system currently capable of solving, and where does it fail?
- **Pricing and revenue:** No ARR or pricing disclosed. The team of 3 with early enterprise relationships suggests pre-revenue or very early revenue.
- **Regulatory and export control considerations:** AV and defense-adjacent robotics companies operate under export control regimes. Whether RunLocal has evaluated its positioning under these regimes matters for enterprise sales.
- **Ivan Chan bio discrepancy:** Ivan Chan's bio references "CTO of Neuralize," which may be an alternate or former company name. Clarifying the relationship between RunLocal AI and Neuralize matters for IP ownership and team history.

## 11. Founder Interview Questions

1. The Experiment Ledger is the core of your knowledge-compounding thesis. How does it actually work in practice? Is it storing raw experiment results, or does it build a structured model of what optimization techniques work on specific chip configurations, and what does querying it look like for the agent?

2. On-device benchmarking on real hardware sounds simple, but Jetson benchmarks are notoriously variable depending on thermal state, memory allocation, and concurrent processes. How do you achieve the trustworthy, reproducible measurement you claim, and how do you detect and handle benchmark noise?

3. The self-hosting option is a strong enterprise differentiator, but it also increases deployment complexity. What does a self-hosted RunLocal deployment look like from an infrastructure perspective, and how long does it take from purchase decision to the first optimization run?

4. Your description mentions Ivan Chan as "CTO of Neuralize." Is Neuralize a prior company, an alternative name for RunLocal AI, or a separate venture? Clarify the relationship and ensure there are no IP entanglement issues.

5. You say you are working with leaders in autonomous vehicles and robotics. Who are they, what were their specific performance targets, and what did RunLocal actually deliver versus what they would have achieved on their own?

6. Generic coding agents like Codex and Claude Code are improving rapidly. As their native reasoning about hardware optimization improves, how does the RunLocal infrastructure remain valuable rather than being absorbed by agents that eventually do not need specialized scaffolding?

7. Inference optimization on embedded compute is not just quantization and TensorRT parameter tuning; it involves custom CUDA kernels, memory allocation strategies, operator fusion decisions, and sometimes architectural changes. What is the actual scope of optimizations the RunLocal agent can execute today, and what requires human intervention?

8. What does your sales cycle look like with an AV or robotics company: who is the champion, who signs the contract, and how long from first conversation to signed agreement? And is self-hosting a requirement for most enterprise customers or an option only a subset needs?

9. 468 Capital is a Berlin-based fund with a European deep tech focus. What is their thesis on RunLocal, and how does the European investor relationship affect your go-to-market? Are you seeing stronger initial traction in European robotics and AV companies than US-based ones?

10. The physical AI compute landscape is evolving fast: NVIDIA is releasing new Jetson generations, custom silicon from robotics companies may grow in importance, and Qualcomm is aggressively pushing into automotive. How does RunLocal stay current with hardware targets, and what is the engineering investment required each time a new SoC becomes relevant?
