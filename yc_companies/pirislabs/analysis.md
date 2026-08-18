# Piris Labs - VC Investment Memo

**Batch:** W26 | **Stage:** Early | **Team Size:** 8 | **Location:** San Francisco, CA
**Tagline:** The Networking Layer of AI

---

## 1. Industry Reality and Underlying Pain

AI model training and inference at scale is fundamentally a distributed computing problem. As models grow larger and inference demands become more intense, the bottleneck has shifted from raw compute to data movement -- how quickly processors can exchange activations, gradients, and attention states between GPUs within and across nodes. Current electrical interconnects (InfiniBand, Ethernet, NVLink) impose hard physical limits on bandwidth, latency, and power consumption that constrain what is achievable with even the most powerful GPU clusters.

Piris Labs identifies a striking statistic: up to 80% of advanced AI compute chips sit idle because of slow networking. This is not an exaggeration for specific workload types. In large-scale transformer inference and training with massive batch sizes, all-to-all communication and attention head synchronization create synchronization barriers where GPUs stall waiting for data. The networking fabric is the critical path, not the compute itself. This problem compounds as model sizes scale -- a 405B parameter model distributed across 64 GPUs has fundamentally different networking demands than a 7B model on a single machine.

The energy dimension adds further urgency. Data centers now consume several percent of global electricity, and AI workloads are among the fastest-growing contributors. Electrical interconnects generate substantial heat and require significant power overhead for signal conditioning and error correction at high data rates. Photonic interconnects offer a physically different approach: light-based data transmission that can achieve vastly higher bandwidth at significantly lower power and heat dissipation.

---

## 2. Why This Problem Deserves a Company Now

Several converging forces make this the right moment for photonic networking in AI infrastructure:

The model scaling era has revealed networking as the primary bottleneck. Five years ago, single-node GPU training was sufficient for most tasks. Today, frontier model training requires clusters of thousands of GPUs with communication patterns that saturate electrical interconnects. Inference for large MoE (mixture-of-experts) models like GPT-4, DeepSeek, and Mixtral has similar characteristics.

The photonics manufacturing ecosystem has matured. Silicon photonics -- co-packaging optical components with conventional silicon logic -- has become commercially viable at scale, with players like Broadcom, Intel, and Marvell producing silicon photonic components for hyperscaler deployments. This lowers the barrier to entry for a startup building on top of this ecosystem.

Hyperscalers are signaling urgency. Google has deployed optical circuit switching internally, Microsoft is investing in photonic interconnects, and Meta has published research on optical backplanes. The market is moving; the question is who captures it commercially.

Piris Labs academic credibility (MIT PhD, NASA, Stanford) positions them to advance the state-of-the-art in a field where fundamental physics knowledge creates genuine barriers to entry.

---

## 3. What Customers Did Before

Data center operators and AI infrastructure providers have historically relied on:

**InfiniBand:** NVIDIA preferred interconnect for GPU clusters, offering high bandwidth but substantial cost, power overhead, and a proprietary supply chain dominated by NVIDIA/Mellanox.

**High-speed Ethernet (400G/800G):** Commodity networking using RDMA over Converged Ethernet (RoCE). More flexible than InfiniBand but with higher latency and protocol overhead for all-to-all AI communication patterns.

**NVLink/NVSwitch:** NVIDIA proprietary within-node and between-node interconnect for H100/B100 clusters. Extremely high bandwidth but limited to NVIDIA hardware and specific rack topologies.

**Optical transport at the DC spine level:** Long-haul optical fibers at the data center level already use photonics, but this has not historically extended to the chip-level or rack-level interconnects where AI compute bottlenecks actually occur.

None of these approaches fundamentally resolves the bandwidth-power-latency trilemma at the scale that frontier AI workloads demand. Customers have coped by over-provisioning compute, accepting lower GPU utilization, or redesigning model architectures to minimize inter-GPU communication.

---

## 4. Product Mechanics

Piris Labs builds photonic-based networking solutions that operate at the chip-to-chip or rack-to-rack level for AI data center infrastructure. While the exact product architecture is not fully disclosed publicly, the company positioning suggests:

**High-bandwidth photonic interconnects:** Replacing or augmenting electrical SerDes channels with optical waveguides that can transmit data at rates that electrical connections cannot sustain at reasonable power envelopes. Photons travel faster, generate less heat, and can be multiplexed (WDM -- wavelength division multiplexing) to carry multiple data streams on a single fiber.

**Low-latency, full vertical optimization:** The company claims a fully vertically integrated optimization approach -- not just the physical layer, but potentially the protocol stack and scheduling layer -- to eliminate software overhead that electric interconnect protocols accumulate.

**Inference service layer:** Alongside the hardware, Piris Labs offers a managed inference product, providing immediate revenue without requiring customers to deploy hardware. The YC launch claiming "fastest reported GLM-5.2 inference speed" demonstrates this layer and validates the performance advantage.

---

## 5. Key Wedge and Differentiation

Piris Labs differentiation is primarily technical and founder-profile-based:

**Deep photonics expertise:** The CEO (Ali Khalatpour) holds a PhD in electrical engineering from MIT with experience at NASA and Stanford -- a pedigree directly relevant to the physics of photonic systems. This is not a software team learning hardware.

**Vertical integration claim:** Full vertical optimization is a strong positioning statement. If they control from the photonic layer up to the inference orchestration layer, they can optimize across layers in ways that component vendors cannot.

**Benchmark-led market entry:** Claiming the fastest published GLM-5.2 inference speed as a launch headline is an aggressive, credible differentiation strategy for technical buyers who validate claims empirically.

**Inference service as commercial wedge:** Rather than requiring customers to purchase and install hardware, offering an inference API powered by their photonic infrastructure lets them demonstrate performance advantages and capture recurring revenue while the hardware business matures.

The key differentiation risk is that large companies (Broadcom, Intel, Ayar Labs, Lightelligence) are also building silicon photonics for data center applications.

---

## 6. Customer Profile

Piris Labs natural customer universe is narrow but high-value:

**Primary targets:**
- Hyperscale AI cloud providers looking to reduce the cost and improve the performance of their inference clusters
- AI model companies with dedicated training and inference infrastructure at scale
- Sovereign AI cloud initiatives (government-backed, national AI computing efforts) requiring both performance and energy efficiency

**Secondary targets via inference service:**
- AI product companies running large-scale inference (100M+ daily tokens) who access the photonic advantage through the managed inference API without needing to own or operate hardware
- Research institutions with frontier model training needs

The investor in this company is effectively betting on a small number of very large customers (hyperscalers) or a large number of enterprise inference customers accessing the technology through the inference service layer.

---

## 7. Business Model and Pricing

Piris Labs likely has or is targeting two revenue streams:

**Hardware/systems business:** Selling photonic interconnect hardware to data center operators and AI cloud providers. This is a capital-intensive, long-sales-cycle business with high ASP ($1M+ per rack solution) but lumpy revenue and significant manufacturing scale challenges.

**Inference-as-a-service:** The managed inference product provides immediate, recurring revenue without requiring hardware deployment at the customer site. This is the near-term revenue engine while the hardware business develops.

The inference service monetization is standard -- per-token or per-second compute pricing -- but differentiated by the performance guarantee (fastest inference). Hardware margins in this space can be excellent at scale (50-70% gross margin for networking ASICs) but require substantial upfront capital for design, tape-out, and manufacturing.

---

## 8. Competitive Landscape

The photonic AI networking space has active competition across multiple layers:

**Ayar Labs:** Silicon photonics startup focused on in-package optical I/O -- co-packaging optical transceivers directly with compute chips. Backed by Intel Capital, NVIDIA, and others. Probably the most direct startup competitor.

**Lightmatter:** Photonic AI accelerator company (photonic compute, not just interconnect) -- a different but related positioning with substantial funding.

**Broadcom / Intel / Marvell:** Incumbents building silicon photonics for hyperscaler data centers. Have manufacturing scale but lack AI-specific optimization.

**NVIDIA NVLink/NVSwitch:** The default choice for high-performance GPU clusters; inertia-heavy but electrically bounded.

**Pipeshift / other inference clouds:** In the inference service market, these are indirect competitors offering similar performance claims through software optimization rather than photonic hardware.

Piris Labs path to market requires either a fundamental performance breakthrough that incumbents cannot replicate quickly, or a faster time-to-production than larger competitors in a market that is still forming its standards.

---

## 9. Expansion Path

**Near-term:** Grow the inference service customer base using the photonic performance advantage as the sales pitch. Use revenue to fund continued hardware development and establish relationships with hyperscaler engineering teams.

**Medium-term:** Transition lighthouse hyperscaler partners from inference API customers to hardware evaluation partnerships -- co-development agreements that lead to hardware procurement contracts.

**Long-term:** Become the standard photonic interconnect for AI data centers, analogous to how InfiniBand became the standard for HPC clusters. This could involve licensing their photonic design to ODMs, acquiring manufacturing partnerships, or building towards an acquisition by a hyperscaler or semiconductor company.

The company should also explore adjacent applications: photonic interconnects for training clusters (not just inference), edge AI hardware where power efficiency is paramount, and potentially photonic compute (not just interconnect) as the technology matures.

---

## 10. What Is Missing from Public Data

- Technical depth of the photonic solution: is this a novel photonic architecture, a silicon photonics implementation using existing foundry processes, or primarily software optimization of existing photonic hardware?
- Benchmarking methodology for the "fastest GLM-5.2 inference speed" claim -- what hardware configuration, batch size, and measurement methodology was used?
- Hardware manufacturing partner and supply chain status -- photonic hardware requires specialized foundry access.
- Revenue and customer count -- W26 is early, so ARR may be minimal, but understanding traction is critical.
- The competitive moat against Ayar Labs specifically, which has more funding, longer history, and deep hyperscaler relationships.
- Cap table and funding history beyond YC investment.
- How the inference service relates to the hardware product -- is the inference service running on third-party GPUs with software optimization, or on photonic hardware they have deployed?

---

## 11. Founder Interview Questions

1. Walk me through the technical architecture of your photonic interconnect -- specifically, are you building co-packaged optical I/O, free-space optical interconnects, or a different photonic architecture, and what is the current technology readiness level for your hardware?

2. Your fastest GLM-5.2 inference speed claim is compelling -- what hardware are you actually running today to achieve that result, and is it your proprietary photonic hardware or software-optimized inference on commercial GPU hardware?

3. Ayar Labs has significant funding and hyperscaler relationships in the in-package optical I/O space -- how does your photonic approach differ technically, and what is your competitive strategy against them specifically?

4. The photonic networking hardware business requires substantial capital for chip design and tape-out -- what is your current roadmap for getting a manufacturable silicon photonics design to production, and what capital do you need to reach that milestone?

5. What is your current ARR from the inference service, and what is the unit economics profile -- specifically, what are you paying for compute to serve the inference traffic versus what customers are paying?

6. Who are the hyperscaler or AI cloud engineering contacts you have engaged with for hardware evaluation, and what does the path from pilot to procurement look like in terms of timeline and capital required?

7. How do you think about the risk that NVIDIA continues to improve NVSwitch bandwidth and power efficiency, narrowing the photonic advantage -- at what point does the photonic performance delta become large enough that the switching cost justifies a customer risk?

8. The W26 batch is Winter 2026 -- what key milestones did you achieve in the 12 months before YC that convinced you this technology was ready to build a company around, and what does the next 18-month roadmap look like?

9. Your CEO has a PhD EE background from MIT/NASA/Stanford and your President has a decade in AI/ML product at Meta and X -- how does this specific combination of deep physics and commercial product experience map to your go-to-market strategy?

10. If photonic hardware at scale is 3+ years away from widespread deployment, how do you build a durable business in the interim through the inference service, and how does that service create competitive advantages for the hardware business rather than becoming a distraction from it?