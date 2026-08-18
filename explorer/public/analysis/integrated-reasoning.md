# Integrated Reasoning — Investment Memo

**Batch:** S22 | **Stage:** Active (Post-YC) | **Team:** 1 | **Location:** San Diego, CA
**Tagline:** Faster processors for solving NP-complete problems
**Website:** https://integrated-reasoning.com

---

## 1. Industry Reality and Underlying Pain

NP-complete problems are the hardest class of practical computational problems — they encompass scheduling, routing, packing, assignment, and satisfiability tasks that are ubiquitous in logistics, manufacturing, finance, and operations. Karp's 21 canonical NP-complete problems (including the traveling salesman problem, bin packing, job shop scheduling, and graph coloring) are not theoretical curiosities. They underpin:

- Airline crew and gate scheduling (billions of dollars of operational cost)
- Container packing and freight optimization
- Semiconductor chip design (layout and routing)
- Supply chain and warehouse slotting
- Financial portfolio construction under combinatorial constraints

The challenge is fundamental: no polynomial-time algorithm is known, and most complexity theorists believe none exists. The practical consequence is that organizations solve these problems with heuristics, approximation algorithms, or simulated annealing — accepting solutions that are good enough rather than optimal, within time budgets that often preclude real-time decision-making.

Hardware accelerators have addressed narrow bottlenecks (GPUs for matrix multiply, FPGAs for network processing) but no commercially available processor is specifically tailored to the memory access patterns and instruction sequences characteristic of combinatorial optimization workloads.

---

## 2. Why This Problem Deserves a Company Now

**The gap between heuristic and optimal solutions has economic consequences that are growing.** As supply chains become more complex, airline networks expand, and logistics density increases, the cost of suboptimal scheduling compounds. A 1% improvement in airline crew scheduling efficiency across a major carrier is worth hundreds of millions of dollars annually.

**Domain-specific hardware has proven viability in adjacent markets.** Google's TPUs, Cerebras's wafer-scale chip, Groq's tensor streaming processor, and Tesla's FSD chip all validate the architectural thesis that general-purpose CPUs and GPUs leave meaningful performance on the table for structured workloads. The combinatorial optimization workload has distinct memory access patterns — irregular, graph-like traversal; frequent backtracking; branch-and-bound tree search — that general processors handle inefficiently.

**D-Wave's quantum annealing approach has had mixed commercial results, creating a window.** Quantum annealers were positioned as a solution to NP-complete problems but face coherence limitations and qubit counts that restrict practical problem sizes. A classical, deterministic hardware approach without quantum fragility could address the same market with better reliability and programmability guarantees.

**The IRX-HONU product name suggests a shipped or near-shipping product.** The website references a specific processor model, implying the company has moved beyond architectural concept into silicon or FPGA implementation.

---

## 3. What Customers Did Before

Enterprises solving NP-complete problems today rely on:
- **Commercial optimization solvers:** Gurobi, CPLEX, FICO Xpress — excellent software, running on standard server hardware. Performance is CPU-bound for large instances.
- **Cloud-based optimization services:** AWS, Google, Azure optimization APIs — still software-bound, with the same hardware bottleneck.
- **Custom heuristics:** In-house engineering teams building problem-specific approximation algorithms — expensive to develop and maintain, and still CPU-bound.
- **Quantum annealing:** D-Wave for select problem classes — limited problem size, specialized programming model, requires cryogenic infrastructure.
- **FPGA-based acceleration:** Some large enterprises run custom FPGA implementations — expensive to develop, inflexible across problem types.

The universal limitation is that no available hardware is designed around the memory access patterns that make NP-complete solving slow on conventional processors. The cache miss patterns, irregular memory traversals, and branch-heavy instruction streams of branch-and-bound search are architectural misfits on CPUs and GPUs optimized for streaming or matrix workloads.

---

## 4. Product Mechanics

The IRX-HONU processor is Integrated Reasoning's core product. Based on available information:

**Architecture:** Custom processor tailored to the memory access patterns and instruction sequences of Karp's 21 NP-complete problems. The key insight is that NP-complete solvers share structural characteristics — tree search, constraint propagation, backtracking — that allow hardware specialization across problem types, rather than requiring a separate chip per problem class.

**Performance claim:** 7,000–14,000x faster than conventional solvers for targeted problem classes. If valid at production scale, this is not an incremental improvement but a category-redefining capability — enabling real-time solutions to problems currently solved in minutes or hours.

**Deployment model:** Unclear from public information whether the processor is sold as a PCIe accelerator card for on-premise servers, a cloud-accessible hardware instance, a chip design licensed to system integrators, or an API-over-cloud service running on proprietary hardware.

**SmallerTalk:** The company's news section references a project called SmallerTalk — described as "a unique approach to collaboration and creative exploration between AI models and humans." The relationship to the core hardware thesis is not immediately clear.

---

## 5. Key Wedge and Differentiation

**Hardware specialization is a deep moat if the architecture is correct.** Once a processor is designed, manufactured, and validated for a specific workload, the combination of specialized memory controllers, custom instruction sets, and on-chip topology creates a performance profile that software-based competitors cannot match on general hardware. The moat deepens with every benchmark that validates the performance claims.

**Problem breadth across Karp's 21** is strategically important. By targeting a class rather than a single problem, Integrated Reasoning avoids the single-application chip trap that has killed previous vertical hardware startups. An airline can use the same chip for crew scheduling and gate assignment; a logistics company can use it for routing and bin packing simultaneously.

**10-year window before quantum becomes practical** for this workload class. Fault-tolerant quantum computers capable of outperforming classical solvers on large NP-complete instances remain many years away by most estimates. Integrated Reasoning has a long runway to build market share before quantum becomes a genuine competitive threat.

---

## 6. Customer Profile

**Target enterprise buyers:**
- **Airlines and transportation:** Crew scheduling, fleet routing, gate assignment. Even a 1–2% improvement over current heuristics has multi-million dollar annual value at a major carrier.
- **Logistics and e-commerce:** Warehouse slotting, vehicle routing, packing optimization. Amazon, FedEx, UPS, and DHL all operate at scales where optimization speed and quality directly affect cost.
- **Manufacturing and semiconductors:** Job shop scheduling, chip layout (a literal NP-complete problem), supply chain optimization.
- **Financial services:** Portfolio construction under combinatorial constraints, market making optimization, risk allocation.

**Buyer persona:** Head of Operations Research, CTO, or VP Engineering at a large enterprise with a dedicated OR team that already uses commercial solvers and understands the performance gap.

---

## 7. Business Model and Pricing

No pricing is disclosed. Likely models:

- **Hardware sale:** One-time ASP of $50K–$500K per unit depending on performance tier, similar to high-end FPGA accelerator cards or specialized computing appliances.
- **Cloud access pricing:** Per-instance-hour or per-solve pricing model (analogous to AWS EC2 pricing for specialized GPU instances) if deployed as a cloud service.
- **License plus support:** Chip license fee plus annual maintenance and solver library subscription.
- **Performance-based pricing:** A per-solve fee priced at a fraction of the value recovered by optimization improvement — alignment with customer outcomes.

The critical financial question is capital efficiency: custom silicon development requires tens of millions in NRE (non-recurring engineering) costs for tape-out. Whether Integrated Reasoning has shipped real silicon or is running on FPGAs determines the capital pathway.

---

## 8. Competitive Landscape

**Software solvers:** Gurobi, CPLEX, FICO Xpress — dominant in the enterprise market; highly optimized software but hardware-agnostic. They may port to Integrated Reasoning's hardware as an ecosystem play rather than a competitive threat.

**Quantum annealing:** D-Wave — the only other hardware company targeting NP-complete problems directly. D-Wave has struggled commercially and faces fundamental limitations in problem size and coherence. Integrated Reasoning's classical approach avoids these constraints.

**FPGA/custom silicon startups:** Lightmatter (photonic), Groq (tensor), Cerebras (wafer-scale) — adjacent hardware startups focused on neural network inference, not combinatorial optimization. Not direct competitors.

**General GPU acceleration:** NVIDIA's cuOpt (GPU-accelerated routing optimization) is a real competitive product for narrow problem types. If NVIDIA expands this to broader NP-complete coverage, it presents a risk from the largest player in accelerated computing.

**In-house FPGA implementations:** The most sophisticated buyers (large hedge funds, major airlines' OR teams) have internal hardware engineering capability. They are simultaneously potential customers and potential build-vs-buy competitors.

---

## 9. Expansion Path

**Phase 1:** Validate IRX-HONU performance claims with 2–3 design partner enterprises (airline, logistics, semiconductor) who have measurable, high-value optimization problems. Publish benchmarks.

**Phase 2:** Build solver library ecosystem — port or develop interfaces with Gurobi, CPLEX, Python (PuLP, OR-Tools), and common modeling languages so existing OR teams can adopt without rewriting models.

**Phase 3:** Cloud deployment — make the processor accessible via API or cloud instance to lower the adoption barrier for organizations without on-premise hardware infrastructure.

**Phase 4:** Vertical-specific optimization services — move from hardware/infrastructure into optimization-as-a-service for specific verticals (airline scheduling, last-mile routing, semiconductor EDA). This mirrors the GPU-to-cloud-to-AI-services trajectory that NVIDIA has followed.

---

## 10. What Is Missing from Public Data

- **SmallerTalk pivot or parallel track:** The website highlights a project that appears to be unrelated to NP-complete hardware. Whether this represents a pivot, a side project, or an early indication of a broader AI-human interface vision is unclear and potentially concerning for focus.
- **Silicon vs. FPGA:** Whether IRX-HONU is tape-out silicon or an FPGA prototype is not disclosed. The economics and timeline differ by an order of magnitude.
- **Team size of 1:** David Cox is the sole founder and the company lists a team size of 1, which is remarkable for a hardware startup. Who is doing chip design, fab relationships, systems integration, and sales?
- **Customer validation:** No named customers, case studies, or performance benchmarks with third-party validation are publicly available.
- **Funding status:** S22 batch implies a 2022 seed; what is the current funding situation, and has the company raised follow-on capital for silicon development?
- **Revenue:** For a 2021-founded company now in 2026, the question of whether the product has generated meaningful commercial revenue is critical.

---

## 11. Founder Interview Questions

1. Is IRX-HONU shipped silicon, an FPGA prototype, or at an earlier design stage — and if silicon, which foundry, what process node, and what was the NRE cost?

2. The 7,000–14,000x performance claim is extraordinary. Can you walk us through a specific benchmark — what problem, what problem size, what conventional solver baseline, and how was the comparison structured?

3. You list a team size of 1. Who is doing the chip design, the software toolchain, the customer development, and the business development simultaneously — or are there contractors and advisors not reflected in the public count?

4. What is SmallerTalk, and how does it relate to your NP-complete hardware thesis? Is this a pivot, a complementary product, or a distraction from the core hardware mission?

5. D-Wave has spent 20 years and raised over $1 billion trying to commercialize hardware for optimization problems, with mixed results. What specifically have they gotten wrong that your approach avoids?

6. Which of Karp's 21 problems does IRX-HONU handle best today, and which remain difficult? Where does the hardware struggle relative to the performance claims?

7. Who is your first paying customer (or pilot partner), what problem are they solving, and what is the measured improvement over their prior approach?

8. Gurobi and CPLEX are deeply embedded in enterprise OR workflows. What is your integration path — are they partners, do you offer compatible APIs, or do customers need to rewrite their models to use your hardware?

9. If NVIDIA decides to build a GPU-native combinatorial optimization product and markets it to their existing enterprise AI customers, how does your positioning hold up?

10. What is the minimum capital required to take IRX-HONU from its current state to 5 paying enterprise customers with validated ROI, and what is the realistic timeline?
