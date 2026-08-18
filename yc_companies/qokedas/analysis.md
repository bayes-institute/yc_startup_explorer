# Qokedas — Investment Memo

**Batch:** F26 (Fall 2026) | **Stage:** Pre-seed | **Team:** 3 | **Location:** San Francisco, CA
**Tagline:** Teaching models to decode the physical world

---

## 1. Industry Reality and Underlying Pain

Every major leap in AI capability has been preceded by a leap in the quality and coverage of training data. Language models consumed the internet. Vision models consumed image repositories. But the physical world — the continuous stream of signals flowing through oscilloscopes, spectrometers, seismographs, industrial sensors, medical instruments, and scientific apparatus — has remained almost entirely outside the training corpus of any model. That is not because this data is unimportant; it is because it is hard to ingest, label, and structure for learning.

The gap is enormous. The Earth generates petabytes of instrument signal daily across weather stations, manufacturing lines, research labs, satellites, and clinical devices. This data is captured, acted on locally, and then discarded — or stored in formats so instrument-specific that they are effectively inaccessible. Models trained on text and images can describe a Fourier transform but cannot read one from a live spectrometer and take action based on what it says. They can discuss fluid dynamics but cannot interpret a pressure sensor reading and adjust a valve accordingly.

The underlying pain is that building AI agents for the physical world — robotics, scientific automation, autonomous industrial systems — currently requires enormous bespoke engineering effort at the data layer. Every team trying to deploy an AI in a lab or factory must build their own signal processing pipeline, their own simulator, and their own feedback environment. There is no shared infrastructure. The result is that physical-world AI is five to ten years behind software-world AI measured by deployment density, even though the economic value of physical-world automation is orders of magnitude larger.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge in 2026 to make this the right moment.

First, reinforcement learning from real-world feedback is emerging as the dominant paradigm for training agents that can generalize beyond their training distribution. DeepMind, OpenAI, and Anthropic have all published work suggesting that RL environments — not static datasets — will be the primary substrate for the next generation of capable models. The constraint is that RL environments for the physical world do not exist at scale.

Second, frontier labs are actively seeking new data modalities. The internet is effectively mined. Labs are competing for proprietary data sources that provide training signal unavailable to competitors. Physical instrument data is uncrowded, high-fidelity, and carries causal structure (the signal reflects a real measurement of the world) that text-based synthetic data cannot replicate.

Third, instrument connectivity is improving. The proliferation of IoT protocols, cloud-connected lab equipment, and industrial IoT platforms means that signal data that was formerly siloed in local storage is becoming accessible. The infrastructure to ingest this data at scale now exists in a way it did not five years ago.

Qokedas is positioning at the exact junction of all three trends: they are building RL environments from physical signal data, specifically designed to train models that can read instruments and operate them.

---

## 3. What Customers Did Before

Frontier AI labs building physical-world models have historically done one of three things:

- Built bespoke simulation environments internally, which requires domain-specific engineering that takes years and produces environments that are narrow in scope and brittle when confronted with real measurement noise.
- Partnered with specific instrument manufacturers to get access to proprietary signal data under restricted terms, resulting in training data that generalizes poorly across equipment vendors.
- Ignored physical-world inputs entirely and trained models purely on text descriptions of measurements, producing systems that are formally capable but practically useless for real instrument operation.

Research institutions running scientific automation projects — autonomous chemistry labs, autonomous microscopy — have faced the same problem and solved it even less elegantly, typically by writing thousands of lines of custom interfacing code per experiment type.

---

## 4. Product Mechanics

Qokedas is building RL Environments sourced from physical instrument signal data. The core product loop appears to be:

1. **Signal ingestion:** Capture raw output from physical instruments. The focus is signals that pass through instruments — suggesting analog sensors, scientific measurement devices, and industrial control equipment.
2. **Environment construction:** Transform captured signal streams into structured RL environments where an agent can observe state, take actions (instrument control commands), and receive reward signals tied to measurement outcomes.
3. **Lab delivery:** Provide these environments to AI research labs as training infrastructure, enabling labs to train models that can genuinely read and operate physical instruments — not simulate them from text descriptions.

The critical insight in the architecture is that measurement is the grader. In RL for language or code, reward signals are often noisy, gameable, or synthetic. A model rewarded by a physical measurement is learning from a signal that cannot be hallucinated away — either the instrument reads the expected value or it does not. This provides a cleaner learning signal than most alternatives.

---

## 5. Key Wedge and Differentiation

The wedge is proprietary data access and environment quality. Any team can purchase simulation software. Very few can build RL environments grounded in real physical measurement data with appropriate fidelity to noise characteristics, instrument-specific calibration drift, and multi-modal sensor fusion.

Qokedas's differentiation rests on three claims that, if true, are durable:

- **Data access:** They have or are building pipelines to real instrument data that competitors cannot easily replicate. The value of their environments grows with each new instrument type they integrate.
- **Domain expertise:** The founders appear to have prior exposure to technical communities (one was a YC Fellow), and the company framing — that reality is the one grader that cannot be fooled — reflects a genuine understanding of the RL feedback loop problem.
- **First-mover in a nascent market:** The market for physical-world RL environments essentially does not exist yet. Qokedas has the opportunity to define standards, build relationships with early labs, and compound the dataset advantage before competition emerges.

---

## 6. Customer Profile

Primary customers at this stage are AI research labs — both frontier labs (OpenAI, Anthropic, DeepMind, xAI, Mistral) and well-funded research divisions within hardware and industrial companies (NVIDIA, Google DeepMind, defense contractors, pharmaceutical AI groups). Secondary customers are scientific automation companies building autonomous laboratory systems.

The buyer in a lab context is typically a research lead or VP of Research, with budget authority concentrated in a small team. Deal sizes in data licensing and training environment provision at frontier labs routinely reach six figures annually per environment type, scaling to seven figures as dependency deepens.

---

## 7. Business Model and Pricing

No public pricing information is available. The most likely model is a licensing or API-access structure where labs pay for access to specific RL environment types by instrument category or domain, combined with a data-as-a-service component. Potential models include:

- **Per-environment license:** A fixed fee per RL environment type made available for training runs.
- **Training compute partnership:** Revenue share or access fee tied to compute consumed training against Qokedas environments.
- **Custom environment development:** Project-based fees for building bespoke environments around a lab's specific instrument stack.

Given the F26 stage, the business model is likely still being validated. The defensibility of the business ultimately depends on whether Qokedas can establish itself as an environment provider before labs decide to build in-house.

---

## 8. Competitive Landscape

The competitive landscape is sparse because the category is nascent:

- **Simulation platforms (IsaacSim, MuJoCo, PyBullet):** These provide physics-based simulation for robotics but do not specialize in instrument signal environments and lack real-measurement grounding.
- **Scientific data repositories (Zenodo, Figshare, NIST datasets):** Static data, not RL environments, and not curated for agent training.
- **Internal lab efforts:** Most frontier labs have some internal capacity here, but building and maintaining physical-world RL environments is not a core competency for software-focused research organizations.
- **Specialized robotics environment providers:** Companies like Skild AI or Physical Intelligence are focused on embodied manipulation, not instrument measurement and operation.

The most serious competitive risk is a frontier lab deciding to build this infrastructure internally and refusing to license it — effectively vertically integrating the training data supply chain. The second risk is another startup recognizing the same gap and moving faster given Qokedas's tiny team.

---

## 9. Expansion Path

The natural expansion trajectory runs from narrow instrument categories to broad physical-world coverage:

- **Phase 1:** Own one instrument category deeply — spectroscopy, microscopy, or industrial process control. Build a reputation for environment quality with one or two anchor lab customers.
- **Phase 2:** Expand horizontally across instrument types, building a library of RL environments that collectively cover the major domains of physical-world measurement.
- **Phase 3:** Extend from training environments to inference infrastructure — deploying trained models back into real instrument workflows as AI agents that can operate equipment autonomously.

Long-term, if Qokedas builds the standard RL environment layer for physical AI, they could become critical infrastructure analogous to what AWS is for cloud compute — the substrate on which physical-world AI is built.

---

## 10. What Is Missing from Public Data

Several important questions remain unanswered by available public sources:

- What specific instrument categories is Qokedas starting with, and do they have live data partnerships or just a theoretical pipeline?
- Have any frontier labs agreed to test or pay for an environment? Customer validation at this stage is the most important signal.
- The founders are 19 years old — what is the actual source of their domain expertise in physical measurement science? The YC Fellow credential for Wilhelm Hedenskog raises the question of prior technical accomplishments.
- What is the relationship between the product and actual instrument hardware — do they need physical instrument access, simulated signal generation, or real-world deployment partnerships?
- How does Qokedas handle IP and data provenance when signal data originates from instruments operated by third parties?

---

## 11. Founder Interview Questions

1. What is the first instrument category you are targeting, and why did you choose it over alternatives — do you have existing data access there, or are you building that pipeline from scratch?

2. Have you had a substantive conversation with a frontier lab research team about your RL environments? What was their reaction, and what would need to be true for them to write a check?

3. Does your product include any inference-time deployment capability, or is the current scope purely training data and environments?

4. You are three 19-year-olds building infrastructure for world-class AI labs. What have you built or shipped that gives you confidence you can meet the technical bar those customers will require?

5. What does one of your RL environments actually look like — walk me through the state space, action space, and reward structure for a concrete instrument type you have already built or prototyped?

6. How do you think about the risk that a frontier lab decides to build this internally rather than purchase from you — and what is your strategy for making the environment library deep enough that internal replication is not economically attractive?

7. Are your environments grounded in real measured data, physics-based simulation, or some combination? How does fidelity to real measurement noise and instrument-specific artifacts factor into the environment design?

8. What is your theory on why no one else has built this yet — is it a visibility problem, a data access problem, a technical problem, or a case of the market not yet demanding it?

9. How do you plan to expand the team, and what roles are the most critical hires in the next six months?

10. If a frontier lab came to you today and offered to pay for an environment for their physical-world model training program, what would you be able to deliver in 30 days, and what would still be missing?