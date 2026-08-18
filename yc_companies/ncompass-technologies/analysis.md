# Investment Memo: nCompass Technologies

**Batch:** W24 | **Stage:** Pre-seed/Seed | **Team:** 3 | **Location:** New York City, NY | **Founded:** 2024

---

## 1. Industry Reality and Underlying Pain

GPU performance optimization is one of the highest-leverage and most poorly tooled disciplines in modern software engineering. As AI inference and training workloads scale, the cost of suboptimal GPU utilization compounds dramatically -- a 2x throughput improvement on an inference cluster running at $1M/month of compute is worth $500K/month in direct savings. Yet identifying where GPU performance is being lost is extraordinarily difficult.

The problem operates at multiple levels simultaneously: CPU-to-GPU memory transfer patterns, kernel launch overhead, CUDA kernel-level inefficiencies (register pressure, occupancy, memory access patterns), and operator fusion opportunities are all separate diagnostic layers, each requiring different profiling tools (nsys for system-level traces, ncu for kernel-level metrics) and different expertise to interpret. An expert who can read a 450MB nsys trace with 13.5 million kernels, identify which 0.1% of kernels are causing 30% of latency, and then reason about the fix is extraordinarily rare and commands $200K-$400K+ total compensation.

Current coding agents (Claude Code, Cursor, GitHub Copilot) are blind to runtime behavior. They can read and write GPU code but have no access to profiling data -- they optimize based on static code inspection and general knowledge, which frequently produces suggestions that are incorrect for the specific workload and hardware configuration. The result: performance engineers spend weeks doing diagnosis work that could theoretically be automated, and AI coding tools are nearly useless for the performance optimization use case despite being useful for feature development.

---

## 2. Why This Problem Deserves a Company Now

- **The LLM coding agent boom creates a gap.** The rise of Claude Code, Cursor, and Codex has automated a large fraction of feature development work but has explicitly not solved GPU performance optimization -- a gap that grows more painful as teams lean harder on these tools.
- **AI inference cost pressure is acute.** Companies running LLM inference at scale are under enormous pressure to reduce cost per token. GPU performance optimization is the primary lever. The willingness to pay for a 10x speedup in optimization cycles is high and quantifiable.
- **Profiler output is now LLM-parseable.** nsys and ncu produce structured trace files; modern LLMs with large context windows can ingest and reason about these files in ways that were not practical 2 years ago.
- **Open-source AI models demand optimization.** Teams deploying Llama, Mistral, and Mixtral variants cannot rely on managed inference APIs and must optimize their own inference stacks -- creating a large new population of teams who need GPU performance expertise but lack it in-house.

---

## 3. What Customers Did Before

- **Senior performance engineers working manually.** A specialist loads a trace in Nsight Systems, filters by timeline, identifies candidate kernels, cross-references Nsight Compute metrics, forms a hypothesis, writes code, recompiles, re-profiles, and iterates. This cycle takes hours to days per hypothesis, and weeks to months per major optimization project.
- **Generic LLM coding agents.** Engineers have tried using Claude or Copilot for GPU optimization. The agents can write syntactically correct CUDA but have no grounding in actual runtime behavior -- they hallucinate performance improvements that do not materialize.
- **Specialized GPU consultants.** Some companies hire boutique firms or individual contractors. Expensive, not integrated into the development workflow, and knowledge does not compound.
- **Vendor tooling.** NVIDIA provides Nsight Compute and Nsight Systems but no automated interpretation layer. The tools produce data; deriving insight from that data is entirely on the engineer.

---

## 4. Product Mechanics

nCompass delivers a GPU performance optimization agent that operates as a plugin inside existing coding agent environments. The current integration is with OpenCode; Claude Code and GitHub Copilot plugins are in development.

Core workflow:

1. **Profiler orchestration:** The agent selects and runs the appropriate profiler (nsys for system-level, ncu for kernel-level, torch.profile for PyTorch ops, pyspy for Python overhead) without requiring the engineer to configure profiling runs manually.
2. **Trace ingestion and analysis:** The agent reads the resulting trace files -- which can be hundreds of megabytes and contain millions of kernel entries -- and analyzes them at multiple levels: system-wide timelines, kernel-level metrics, and SASS assembly-level behavior where relevant.
3. **Knowledge base grounding:** Analysis is cross-referenced against a curated knowledge base of GPU optimization patterns, ensuring suggestions reflect expert practice rather than LLM intuition.
4. **Optimization planning and implementation:** Depending on mode (Nc-Ask for queries, Nc-Plan for planning, Nc-Build for autonomous implementation), the agent proposes, implements, and verifies optimizations against the actual codebase.
5. **Verification loop:** After implementing changes, the agent re-profiles to confirm the performance improvement is real -- grounding the output in measured data rather than predictions.

Companion tooling: NCProf Analyzer (VSCode/Cursor extension for manual trace inspection and collaboration), trace storage and sharing CLI.

---

## 5. Key Wedge and Differentiation

The core wedge is closing the runtime-awareness gap in AI coding tools. No existing coding agent has access to profiling data; nCompass makes that the default.

Key differentiators:

- **Profiler integration as a moat.** The ability to run, parse, and reason about nsys and ncu traces is a non-trivial technical capability. Correctly interpreting SASS assembly output or sub-metric rollups in ncu requires domain-specific knowledge that is poorly represented in general training data.
- **Multi-level analysis.** The agent reasons across the full stack from system-level CPU-GPU interactions down to individual kernel block sizes -- a depth of analysis that mirrors what a human expert does but in minutes rather than weeks.
- **Plugin architecture.** By integrating into OpenCode (and soon Claude Code and Copilot), nCompass rides existing adoption rather than requiring engineers to adopt a new tool.
- **Verification loop.** Re-profiling after optimization is a key trust mechanism -- the agent proves its improvements rather than asserting them.
- **Founder domain depth.** Both founders have PhD-level expertise in ML compilers and hardware architectures (Imperial College London), with production experience at Qualcomm and Huawei compiler teams.

---

## 6. Customer Profile

**Primary:** AI engineers and ML infrastructure teams at companies running significant GPU compute workloads -- inference startups, AI labs, enterprise ML platforms, companies self-hosting open-source models.

**Secondary:** Independent researchers and developers working on GPU-accelerated applications who need to optimize performance but lack access to expert guidance.

**Ideal early customer profile:**
- Team running vLLM, TensorRT-LLM, or custom CUDA inference stacks
- Monthly GPU compute spend of $50K+
- Has at least one engineer who understands GPU concepts but is not a full-time performance specialist
- Currently spending weeks per optimization cycle

The demo case -- analyzing a 450MB vLLM trace with 13.5M kernels and identifying that MoE Marlin kernels run with a block size that wastes 70% of compute -- is a perfect illustration of the target customer: a team running a sophisticated open-source inference stack who cannot afford a dedicated kernel optimization engineer but is leaving significant performance on the table.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The most likely model:

- **API key / subscription for agent access**, gated at platform.ncompass.tech. The agent uses the engineer's own LLM API keys, so nCompass's cost structure is primarily infrastructure rather than LLM inference costs.
- **Tiered pricing by usage** -- number of trace analyses per month, number of concurrent optimization sessions, or team seat count.
- **Potential enterprise tier** with private trace storage, SSO, and audit logging for larger organizations.

The trace storage and sharing CLI suggests a potential data/collaboration layer that could be a separate revenue stream or enterprise upsell.

---

## 8. Competitive Landscape

- **Generic LLM coding agents (Claude Code, Cursor, Copilot):** The most common alternative. Their weakness -- no runtime awareness -- is exactly nCompass's wedge. These are more likely distribution partners than competitors.
- **NVIDIA Nsight Systems / Nsight Compute:** The incumbent profiling tools. Raw data sources with no interpretation or optimization layer. nCompass builds on top of these.
- **Roofline model tools / manual analysis:** Ad hoc approaches used by expert engineers. Not a product.
- **Potential entrants:** NVIDIA could theoretically add an AI interpretation layer to Nsight, but their developer tools business has historically been under-invested and slow-moving.
- **Hardware vendor performance libraries (cuBLAS, cuDNN, FlashAttention):** Pre-optimized operator implementations that reduce the need for custom kernel optimization. A partial substitute but does not address the diagnostic and custom optimization use case.

---

## 9. Expansion Path

**Near-term (0-18 months):** Deepen the inference optimization use case. Build out the Claude Code and Copilot plugins to expand distribution beyond the OpenCode ecosystem.

**Medium-term (18-36 months):** Expand to training optimization (distributed training, gradient checkpointing, mixed precision). Add support for AMD ROCm and other GPU vendors as the market diversifies beyond NVIDIA.

**Long-term:** Become the performance intelligence layer for all GPU workloads. The knowledge base of optimization patterns accumulated through customer usage becomes a proprietary asset that improves every analysis.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count.** No public disclosure. Team size of 3 suggests very early stage -- likely pre-revenue or early pilot revenue.
- **Quantified speedup results across customer deployments.** The 10x headline claim is compelling but there are no third-party case studies or benchmarks published.
- **Integration timeline for Claude Code and Copilot plugins.** Distribution scale is currently limited to OpenCode users, which is a small population.
- **Data privacy and security posture.** GPU traces from production inference systems may contain sensitive information about model architectures. How nCompass handles trace data storage and privacy is not publicly described.
- **Pricing.** No public pricing; unable to assess unit economics or sales cycle length.
- **Competitive moat depth.** The core technical capability is not impossible to replicate. The question is whether the knowledge base and agent tuning create a durable advantage.

---

## 11. Founder Interview Questions

1. Walk me through your current customer base -- how many active paying customers do you have, what is the typical monthly spend, and what has been the primary acquisition channel?

2. The 10x speedup claim is central to your value proposition -- can you share specific before/after data from 2-3 customer engagements, including what the optimization cycle previously took and what it now takes?

3. You mention the Claude Code and Copilot plugins are "coming soon" -- what is the technical status and expected timeline, and how much of your current usage is through OpenCode?

4. When an engineer shares a production GPU trace with nCompass, what is your data handling policy -- is trace data stored, used for model training, or ephemeral?

5. Your curated knowledge base of GPU optimization patterns is a key differentiator -- how was it built, how large is it, and what is your process for keeping it current as hardware and software stacks evolve?

6. NVIDIA could theoretically build an AI interpretation layer directly into Nsight -- how do you think about that risk, and what would make nCompass defensible if they did?

7. The agent uses the customer's own LLM API keys -- what is the cost structure on your side (infrastructure, hosting, knowledge base retrieval), and what does the unit economics look like per trace analysis?

8. You currently focus on AI inference workloads -- what would expanding to training optimization require technically, and is it on your roadmap in the next 12 months?

9. What is the typical onboarding experience -- from installation to first meaningful performance finding -- in terms of time and technical barrier?

10. Given a team of 3 and pre-seed stage, what are the 2-3 things you need to prove in the next 12 months to be fundable at the Series A level, and what is your current runway?