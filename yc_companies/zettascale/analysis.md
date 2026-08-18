# Investment Memo: Zettascale

**Batch:** S24 | **Stage:** Pre-commercial / R&D | **Sector:** AI Semiconductors / Custom Silicon
**HQ:** San Francisco, CA | **Team Size:** 2 | **Founded:** 2024 | **YC Group Partner:** Tom Blomfield

---

## 1. Industry Reality and Underlying Pain

The dominant energy cost in modern AI is not computation -- it is data movement. Moving data between memory and compute elements consumes roughly 10-100x more energy than performing the arithmetic operations on that data. GPUs, which power the vast majority of AI training and inference today, were designed for graphics workloads with regular, dense matrix operations. For AI workloads -- particularly inference with sparse activations, variable-precision arithmetic, and irregular memory access patterns -- GPUs are architecturally mismatched, and the majority of chip area and energy is consumed by general-purpose capabilities the AI workload never uses. Industry reports suggest a significant percentage of GPU users operate below 20% hardware utilization.

As AI workloads evolve from LLM inference (predictable, large-batch matrix multiplication) toward agentic and reinforcement learning applications (sparse, bursty, variable-length, multiple simultaneous active models), the mismatch deepens. Experience generation -- running many agent rollouts simultaneously, scoring them, and using the results to update model weights -- is a fundamentally different compute pattern than serving a chatbot. The GPU's strength (high throughput, large batch, regular operation) is exactly what this workload does not look like.

The datacenter energy constraint is now a physical ceiling on AI progress. Power availability, cooling infrastructure, and energy costs are limiting how fast large AI labs can scale compute. A chip that performs the same work at a fraction of the energy does not just reduce operating costs -- it enables capability that is otherwise physically impossible within existing power envelopes.

## 2. Why This Problem Deserves a Company Now

The semiconductor industry has historically concentrated around a small number of dominant architectures because customers rationally prefer a large software ecosystem and supply chain reliability over theoretical performance gains on novel hardware. NVIDIA's CUDA ecosystem represents 15+ years of software investment that creates enormous switching costs. The historical window for custom AI silicon has repeatedly failed to materialize: Google's TPUs are internal, Cerebras faces adoption friction, Graphcore was acquired, and many well-funded custom silicon startups have struggled to convert architectural advantages into commercial traction.

Two things are different now. First, the AI workload is genuinely diverging from the workload GPUs were optimized for. The shift from LLM pretraining (where GPUs are well-matched) to RL-based experience generation (where they are not) creates a window for architecturally different silicon. Second, the energy constraint is becoming a hard ceiling rather than a cost optimization -- meaning customers are now motivated to accept higher integration risk for the energy efficiency gains that a purpose-built architecture can provide.

Zettascale's framing -- "AI silicon for recursive self-improvement" -- positions around the next-generation workload rather than trying to compete head-to-head with NVIDIA on current LLM training benchmarks. This is a smarter competitive strategy than most custom silicon entrants have pursued.

## 3. What Customers Did Before

Large AI labs (OpenAI, Anthropic, Google DeepMind, Meta AI, xAI) run on NVIDIA H100/H200 and A100 clusters at enormous scale. They have invested heavily in CUDA-optimized software stacks and have accepted the energy inefficiency as a cost of operating on a reliable, well-understood platform. Some labs supplement with Google TPU pods or AWS Trainium/Inferentia for cost optimization on specific workloads.

For emerging experience generation and RL workloads, no purpose-built hardware exists at commercial scale. Labs have adapted GPU clusters using techniques like pipeline parallelism, micro-batching, and custom CUDA kernels -- all of which mitigate but do not solve the architectural mismatch. The energy cost of running large-scale RL rollouts is a significant operating expense that every frontier lab is managing, and none are satisfied with.

## 4. Product Mechanics

Zettascale is developing an XPU (Extended Processing Unit) architecture that minimizes data movement by keeping data close to compute elements. The core architectural insight -- that moving data costs more energy than computing on it -- leads to a design that prioritizes data locality: dense math, sparse model support, and variable-precision arithmetic (the precisions AI workloads actually use) in a single architecture.

**Grasshopper (G0):** The first XPU, currently prototyped on an FPGA. FPGA prototyping is standard practice for custom chip development, allowing hardware architects to validate the architecture at reduced performance before committing to an ASIC tape-out. The FPGA prototype enables software development, benchmarking, and customer validation in parallel with ASIC development.

**Monolith:** A cluster architecture in which multiple XPUs are connected to behave as a single larger chip. This addresses the scale-out problem for large model workloads where no single chip is sufficient -- the interconnect fabric becomes a key differentiator, and Zettascale's claim that "connecting XPUs creates a bigger XPU" implies a coherent memory space or near-coherent communication model that preserves the data-locality advantage at cluster scale.

At YC Demo Day (S24), Zettascale (then operating as "Exa Laboratories") claimed 27.6x greater efficiency than existing chips for AI -- a claim that is either referring to specific synthetic benchmarks or to projected ASIC performance against FPGA-estimated GPU equivalents. The methodology behind this number is critical context that is not publicly available.

## 5. Key Wedge and Differentiation

The wedge is energy efficiency on the specific workload class that will dominate frontier AI compute over the next 3-5 years: reinforcement learning and experience generation. If Zettascale's architecture genuinely reduces data movement energy by 10x or more on this workload class -- and can demonstrate this on silicon rather than FPGA simulation -- they address a problem that NVIDIA cannot solve without fundamentally redesigning their architecture.

The "Monolith" cluster concept -- where XPUs compose into a coherent larger system -- is architecturally elegant and addresses a real limitation of current AI clusters, where inter-node communication bandwidth is often the bottleneck. If this scales as described, it enables a different deployment model than current GPU clusters.

The framing around "recursive self-improvement" and "superintelligence substrate" is bold positioning that may resonate with frontier AI labs as a first-customer strategy, but will require extraordinary performance claims validation to translate into purchase decisions.

## 6. Customer Profile

**Target customers:** Frontier AI labs (Anthropic, OpenAI, Google DeepMind, xAI, Mistral, Cohere, and the emerging second tier of well-funded AI research organizations) that are running or planning to run large-scale RL and experience generation workloads. These buyers have multi-hundred-million-dollar compute budgets, sophisticated ML infrastructure teams, and genuine motivation to reduce energy costs and expand capability beyond current power envelopes.

**Secondary customers:** Hyperscalers (AWS, Azure, Google Cloud, Oracle Cloud) that procure custom silicon for AI workloads at scale. These relationships are typically longer-sales-cycle but offer enormous volume upside.

**Community and credibility channels:** TechCrunch coverage of YC Demo Day (Zettascale listed among 9 standout companies) and the thoughtful public writing on "The Final Frontier of Intelligence" suggest an effort to build credibility with the AI research community -- important for recruiting talent and attracting pilot customers who are sophisticated enough to evaluate architectural claims.

## 7. Business Model and Pricing

Custom silicon companies have three primary business model options: fabless chip design and sale (design the chip, outsource manufacturing to TSMC/Samsung, sell chips or chip-based boards), cloud service offering (build clusters and sell compute hours), or IP licensing (license the architecture to existing chip companies or foundries). At two-person team size and FPGA prototype stage, Zettascale is too early for revenue, and the eventual model will depend heavily on what they can demonstrate on actual silicon.

The most attractive commercial path for custom AI silicon at early scale is direct chip sales to hyperscalers and large AI labs through design partnerships -- effectively a co-development model where the customer co-funds final ASIC development in exchange for preferential pricing and first access. This is the model Groq used with financial services firms for LPU inference chips.

Per-chip economics for custom AI silicon can be exceptional at scale (TSMC-manufactured chips at reasonable quantities yield margins of 50-70%), but the capital requirements for ASIC tape-out ($10M-$100M depending on process node) create a significant funding requirement before any revenue.

## 8. Competitive Landscape

**NVIDIA (dominant incumbent):** H100/H200/B200 GPU ecosystem with CUDA software stack, massive installed base, and enormous R&D budget. NVIDIA's competitive response to custom AI silicon has historically been to accelerate their own roadmap and to improve CUDA support for new workload patterns. The moat is the software ecosystem, not the hardware alone.

**Google TPU:** Internal to Google and available via Google Cloud. Well-optimized for Google's workloads but not designed for RL experience generation specifically.

**Groq:** LPU (Language Processing Unit) optimized for LLM inference latency. Different use case (low-latency inference, not training or experience generation). Commercially available.

**Cerebras:** Wafer-scale engine with unique memory architecture. Has achieved commercial traction with specific customers but faces software ecosystem challenges and is capital-intensive to manufacture.

**Trainium/Inferentia (AWS):** Amazon's custom silicon for training and inference, primarily a cost-optimization play for AWS customers. Not publicly available as standalone chips.

**Zettascale's positioning:** Targeting the RL/experience generation workload specifically, and claiming recursive self-improvement positioning, differentiates from all of the above -- but this positioning is unvalidated without silicon performance data.

## 9. Expansion Path

**Near-term:** Complete the transition from FPGA prototype (Grasshopper G0) to ASIC tape-out at a commercial process node (likely TSMC N5 or N3 given cost/performance considerations for AI workloads). This requires $10M-$50M in additional funding. Achieve a pilot deployment with a frontier AI lab on an RL workload to generate performance benchmarks.

**Medium-term:** If performance benchmarks validate the efficiency claims, pursue design partnerships with hyperscalers and frontier labs. The Monolith cluster architecture needs to be demonstrated at meaningful scale (8-64 XPU configurations) to address the workloads frontier labs actually care about.

**Longer-term:** If Zettascale achieves even 10% of the market for AI silicon used in experience generation and recursive self-improvement workloads, it is a multi-billion-dollar revenue opportunity. The AI silicon market is projected to exceed $100B annually by 2030, and the workload mix shift toward RL and agent training is underway.

**Geographic:** Geopolitical considerations around advanced semiconductor manufacturing (TSMC access, export controls, U.S. CHIPS Act) favor domestic U.S.-aligned suppliers -- a tailwind for Zettascale given the founders' location and YC backing.

## 10. What Is Missing from Public Data

- The "27.6x efficiency" claim from YC Demo Day is unverified by public benchmarks. Whether this is FPGA simulation versus GPU on a specific synthetic task, or a more general claim, is critical to evaluate.
- Specific details of the XPU architecture -- memory hierarchy, interconnect topology, supported precision formats, and compiler/software stack -- are not publicly disclosed.
- Fundraising status post-YC is unclear. Building custom silicon requires substantially more capital than software startups; whether Zettascale has raised a seed or Series A is not confirmed in public data.
- The team of 2 is extremely small for a chip company. Custom silicon typically requires 15-30 engineers minimum for ASIC design, verification, physical design, and software stack development.
- Customer or design partner relationships beyond the public positioning are not disclosed.
- ASIC tape-out timeline and target process node are not disclosed.

## 11. Founder Interview Questions

1. The "27.6x more efficient" claim from YC Demo Day -- can you walk me through the exact benchmark: what workload, what comparison point, and what assumptions underlie the FPGA-to-projected-ASIC performance translation?

2. With a team of 2, you need to grow substantially to execute an ASIC tape-out -- what is your hiring plan for the next 12-24 months, where are you prioritizing (RTL design, verification, physical design, software stack, applications), and how are you competing for chip architects against NVIDIA and the hyperscalers?

3. The Monolith cluster architecture claims that "connecting XPUs creates a bigger XPU" -- what is the interconnect technology and topology, and how do you maintain the data-locality advantage across chip boundaries where data movement costs would otherwise dominate?

4. Custom silicon startups almost universally underestimate the software stack challenge -- CUDA's moat is not the hardware, it is 15 years of ML framework integration, debugging tools, and kernel libraries. What is your software stack strategy, and are you planning to build CUDA compatibility or pursue a clean-break approach?

5. What is your design partner or first customer strategy -- are you engaging with any frontier AI labs today, and if so, what would they need to see (performance data, software stack maturity, volume commitments) to make a design win decision?

6. The ASIC tape-out for a competitive AI chip at advanced nodes (N3/N4 at TSMC) costs $50M-$100M for the first spin. How are you planning to fund this, and what milestone do you need to demonstrate on FPGA to unlock that funding round?

7. You are positioning around RL and experience generation workloads -- what specific AI labs are you targeting as design partners, and is there any existing relationship or technical dialogue with a tier-1 lab that gives you confidence in the product-market fit?

8. Geopolitical risk around TSMC access is significant for any U.S. chip startup -- what is your manufacturing strategy if TSMC access becomes restricted, and have you explored relationships with Samsung Foundry, Intel Foundry, or domestic fabs?

9. The "recursive self-improvement" positioning is intellectually compelling but may not translate directly to a procurement conversation with an ML infrastructure team. What is the more prosaic version of your value proposition -- the one that makes an AI lab's infrastructure lead say yes to a pilot?

10. Elias has a background in computer science and aerospace, and Prithvi in generative modeling -- neither traditional chip design backgrounds. How did you develop the architectural insights underlying the XPU design, and what advisors or technical board members with deep silicon experience are supporting the architecture validation?
