# Investment Memo: Parasma
**YC Batch:** S26 | **Stage:** Pre-Seed | **Location:** San Francisco, CA | **Team Size:** 1
**Sector:** Biological Computing / Neurotechnology | **Founder:** Sean Cole

---

## 1. Industry Reality and Underlying Pain

Modern AI is in an energy and hardware crisis. Training a frontier language model consumes megawatt-hours of electricity and requires hundreds to thousands of Nvidia GPUs running for months. Inference at scale is a persistent electricity cost that compounds with adoption. Hyperscalers are now the largest electricity consumers in many markets, and the constraint is not primarily cost but physical capacity: there are not enough power substations, cooling infrastructure, or chip fabs to support the compute demand that AI growth projects demand over the next decade.

The semiconductor roadmap faces its own limitations. Silicon transistors are approaching physical limits in miniaturization. Post-2nm progress requires architectural innovations that are expensive and slow. The GPU supply chain is a strategic chokepoint. This creates a genuine opening for entirely different compute substrates, of which biological compute is the most provocative and potentially the most energy-efficient.

Neurons in the human brain perform computation at roughly 20 watts for the entire organ -- a capability far exceeding any silicon system at comparable energy consumption. If biological neural tissue can be trained and controlled to perform useful computational tasks, it represents a path to orders-of-magnitude improvements in energy efficiency for AI inference workloads.

---

## 2. Why This Problem Deserves a Company Now

**Organoid technology maturation.** The ability to grow and maintain cultured neural tissue outside the body has advanced substantially over the last five years. Laboratories can now culture neurons for months, stimulate them with electrical signals, and record their responses -- the basic input/output loop required for computation.

**Reinforcement learning frameworks for biological systems.** The Parasma approach applies reinforcement learning concepts to biological neurons -- encoding stimuli, observing responses, and providing feedback -- mirroring the paradigm that made modern AI capable. The proof of concept they cite (training neurons to play Doom) is notable because Doom was also the canonical proof-of-concept environment for early deep reinforcement learning.

**Foundation model economics creating pressure for alternatives.** The economic pressure for a cheaper compute substrate is not a future problem -- it is a present one that hyperscalers are actively investing in addressing via custom silicon, optical computing, etc. Biological compute, if it works, would be a step-change improvement rather than an incremental one.

**YC backing.** Parasma is in YC S26, which signals that at least one credible accelerator believes the technical and market thesis is plausible in a commercially relevant timeframe.

---

## 3. What Customers Did Before

Framing prior behavior for Parasma requires acknowledging that it does not yet have customers in the conventional sense -- it is a research-stage company developing a new compute substrate. The relevant framing is: what will AI infrastructure buyers do in the absence of biological compute?

1. **Continue buying Nvidia GPUs.** The dominant paradigm. Enormously capital-intensive, constrained by fab capacity and geopolitical risk (TSMC dependency), and hitting energy walls in many markets.

2. **Invest in custom silicon (ASICs).** Google (TPUs), Amazon (Trainium/Inferentia), Microsoft (Maia), Meta (MTIA) -- all are building custom AI chips to reduce GPU dependency and improve inference efficiency. This is the primary alternative path but requires billions in R&D and years of development.

3. **Explore optical, quantum, or neuromorphic computing.** Intel Loihi (neuromorphic) and various quantum computing startups are pursuing alternative substrates. None has achieved commercial viability at meaningful scale for AI workloads as of 2026.

The prior alternatives all stay within the silicon/photonic paradigm. Parasma bet is that biological neural tissue represents a genuinely different branch of the compute tree.

---

## 4. Product Mechanics

Parasma product is, at this stage, a research and algorithm platform for biological compute. The key mechanics based on public information:

**Stimulation encoding:** Input data (such as a sentence or a game frame) is converted into an electrical stimulation pattern applied to cultured neurons. This is analogous to encoding input in a neural network forward pass.

**Neural response decoding:** The biological neurons process the stimulation and produce measurable electrical responses. Parasma algorithms decode these responses into usable outputs -- predicted tokens, action selections, etc.

**Reinforcement learning loop:** For the game-playing demonstration, each frame became a stimulation, the neurons selected an action, the environment produced an outcome, and feedback was provided to reinforce or discourage the response. This mirrors the RL training loop used for modern AI agents.

**Infrastructure layer:** Beyond the algorithms, Parasma must build or partner for the physical infrastructure: multi-electrode arrays to stimulate and record from neurons, bioreactor-like environments to maintain cell viability, and the software stack to interface between digital inputs and biological outputs in real time.

---

## 5. Key Wedge and Differentiation

Parasma differentiation is the core scientific insight: biological neurons trained through reinforcement learning can perform useful computation with radically lower energy consumption than silicon. This is not a product differentiation in the conventional sense but a substrate differentiation -- a bet that they can build a fundamentally more efficient computational unit using biology.

The Doom demonstration is important as a differentiation anchor because Doom is a well-understood RL benchmark and no prior biological compute research had demonstrated end-to-end RL training on biological tissue with a recognizable AI task. This positions Parasma as the technical leader in an extremely early field.

The ethical framework they have articulated around consciousness and suffering is also strategically important. This field will attract regulatory scrutiny and public concern about the moral status of neural tissue. A company that has thought carefully about these questions and published its reasoning is better positioned for that scrutiny than one that treats the biology as simply a material.

---

## 6. Customer Profile

At this stage, there are no customers in the traditional sense. The eventual customer profile breaks into scenarios:

**Scenario A -- Cloud compute provider:** Parasma licenses its biological compute infrastructure to hyperscalers (AWS, Google, Microsoft) who integrate it as a compute option for inference workloads. The value proposition is lower energy cost per inference token relative to GPU-based inference.

**Scenario B -- AI inference service:** Parasma operates its own biological compute cloud and sells inference compute directly to AI application developers, competing with GPU cloud providers on energy efficiency and cost.

**Scenario C -- Research partner/government:** Defense research agencies (DARPA, European equivalents), national labs, and frontier AI companies may pay for research access to the biological compute platform before commercial viability is established.

In the near term, the most realistic customer is a research grant, a strategic partnership with an AI lab, or a government defense agency interested in energy-efficient compute for edge deployment.

---

## 7. Business Model and Pricing

No commercial business model exists yet. The theoretical models for a biological compute company:

- **Compute-as-a-service:** Sell inference compute measured in tokens or task completions. Price below GPU cloud rates to drive adoption, with structural cost advantage of biological energy efficiency as the margin engine.
- **Technology licensing:** License the stimulation/decoding algorithms and hardware interface standards to established compute infrastructure companies who manufacture the biological compute hardware at scale.
- **Vertical integration:** Build and operate biological compute data centers, selling compute capacity directly. Requires massive capital for bioreactor infrastructure at scale.

Given the company is at team size 1 and S26 batch, none of these are near-term realities. The current stage is proving the core technical thesis and securing sufficient funding to expand the research team and infrastructure.

---

## 8. Competitive Landscape

**Cortical Labs:** The most direct public competitor. An Australian company that has published peer-reviewed research on their DishBrain system -- cortical neurons playing Pong in a dish. They raised approximately $10M and have published in Nature. Their existence validates the field but also confirms the technology is at least 5-7 years from commercial relevance.

**FinalSpark:** A Swiss startup focused on a neuroplatform -- providing biological neural network compute via cloud interface for research customers. Early-stage, research-focused, no clear commercial revenue. The most direct analog to what Parasma appears to be building.

**Koniku:** An earlier-generation biological compute company that raised notable funding but has not shipped a commercial product. Focused on biosensors and chemical detection rather than general computation.

**Neuromorphic silicon:** Intel Loihi, IBM TrueNorth -- neuromorphic chips that mimic biological neural dynamics using silicon. These are more mature technically but have not achieved mainstream adoption and do not offer the radical energy efficiency of actual biology.

---

## 9. Expansion Path

The expansion path for Parasma is more milestone-driven than market-driven, given the technology stage:

**Technical milestones:** Move from simple RL tasks (game playing) to more complex, commercially relevant tasks (token prediction, inference tasks matching early GPT-class benchmarks). Demonstrate scaling -- show that more neurons produce more capable compute rather than diminishing returns.

**Infrastructure milestones:** Develop reproducible, reliable methods for growing and maintaining neural cultures at scale. The biology must be manufacturable, not artisanal. Automated bioreactor systems, quality control processes, and cell line standardization are prerequisites.

**Commercial milestones:** Land first research partnership or government grant. Establish credibility with an AI lab as a serious research collaboration. Publish peer-reviewed results to build scientific credibility.

**Long-term:** If the technology works at scale, the expansion path is to become a compute infrastructure company competing with GPU clouds on energy efficiency -- a market measured in hundreds of billions of dollars. The probability-adjusted expected value is very high if the technical risk resolves positively; the probability of that positive resolution is the dominant investment risk.

---

## 10. What Is Missing from Public Data

- **Specific performance metrics for the Doom demonstration:** What game scores did the neurons achieve? What was the training time? How does this compare to conventional RL baselines?
- **Cell viability and longevity data:** How long can the neural cultures be maintained reliably? What is the failure rate of individual biological compute units?
- **Scalability evidence:** Is there any data showing that performance scales with more neurons, more complex stimulation patterns, or more training iterations?
- **Energy efficiency measurements:** Actual watt-per-computation measurements comparing the biological system to equivalent GPU computations -- this is the core value proposition and needs quantitative support.
- **Funding status:** As a solo founder in YC S26, understanding the pre-YC investment and current runway is critical. Building biological compute infrastructure requires wet lab equipment, cell culture consumables, and specialized personnel that are expensive.
- **Team building plans:** A sole founder with an MS in AI is intellectually credible, but biological compute requires expertise across ML/AI, neuroscience, electrical engineering, and bioengineering simultaneously.
- **Regulatory considerations:** Use of human-derived neural tissue may trigger IRB requirements, FDA oversight, or other regulatory touchpoints that are not addressed in public materials.

---

## 11. Founder Interview Questions

1. Walk us through the Doom demonstration in quantitative terms -- what was the task difficulty setting, what scores did the neurons achieve, how does this compare to a conventional RL baseline, and what was the training duration in real time?

2. What is the current energy consumption per computation for your biological system, and how does this compare to the energy consumption of an equivalent GPU-based inference run on a standard benchmark?

3. How long can your neural cultures be maintained reliably, and what is your current failure rate for individual biological compute units? What is the path to achieving a commercially viable uptime and reliability standard?

4. You are currently a solo founder with an AI background -- how do you think about building the interdisciplinary team you need (neuroscience, electrical engineering, bioengineering) and what are your near-term hiring priorities with YC funding?

5. Cortical Labs published peer-reviewed research on DishBrain and has been working in this space for several years. What is specifically novel about Parasma approach relative to their published work, and where do you believe your technical lead is greatest?

6. The timeline from current proof of concept to commercially viable compute infrastructure seems likely to span at least a decade -- how do you think about the venture-relevant milestones that would justify continued funding rounds, and what does success look like at the Series A stage?

7. Your ethical framework around consciousness and suffering is thoughtful and published -- how do you think about the regulatory risk that governments or IRBs may restrict use of human-derived neural tissue for commercial computation?

8. What wet lab infrastructure do you currently have access to, and how much of your near-term capital will go toward building versus renting compute biology infrastructure?

9. If the core thesis is correct and biological neurons can perform commercially useful inference at 100x better energy efficiency than GPUs, who is the most likely acquirer or commercial partner -- an AI lab, a hyperscaler, a semiconductor company, or a defense contractor?

10. You skipped your undergraduate degree to pursue an MS in AI with distinction -- what was the specific research or personal experience that led you to biological compute specifically, and what convinced you that this was commercially viable rather than purely a scientific curiosity?
