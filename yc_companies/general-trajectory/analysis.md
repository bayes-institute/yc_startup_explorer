# Investment Memo: General Trajectory

**Batch:** W25 | **Stage:** Pre-Seed | **Location:** San Francisco, CA | **Team:** 1

---

## 1. Industry Reality and Underlying Pain

Humanoid robotics has reached a phase transition. Hardware that was once science fiction -- bipedal robots capable of navigating unstructured environments -- is now in early commercial deployment (Boston Dynamics, Figure, Agility Robotics, Tesla Optimus, 1X Technologies). The constraint preventing broad deployment is not hardware; it is the intelligence layer. Current robot control systems are brittle: they require explicit programming for each task, fail when the environment deviates from training conditions, and cannot generalize to new situations without significant human engineering effort.

The underlying problem is the absence of a general-purpose foundation model for robotics -- the equivalent of what GPT-4 or Claude represents for language. Language models were trained on essentially unlimited internet text. Robotics lacks an analogous data corpus: physical interaction data (proprioception, force feedback, camera images, joint states) is expensive to collect, heterogeneous across robot platforms, and not available at internet scale.

Humanoid robots present an additional reasoning challenge: they must operate in human-built environments designed for human bodies, making real-time decisions that require understanding of physical constraints, object permanence, task sequencing, and human intent. Current approaches rely on behavior cloning from human demonstration data or reinforcement learning in simulation -- both producing narrow, fragile policies that do not transfer well to new contexts.

---

## 2. Why This Problem Deserves a Company Now

Several developments in 2023-2025 have created a genuine research and commercial opening. First, foundation models have demonstrated emergent reasoning capability increasingly applicable to physical tasks. Large language models have been shown to decompose task instructions into executable sub-goals, reason about physical constraints, and integrate with robotic action spaces through vision-language-action (VLA) models. The research community (Google DeepMind, Stanford, MIT, Berkeley, CMU) has produced a wave of results -- RT-2, Gato, SayCan, Open X-Embodiment, Pi-zero -- demonstrating that large pre-trained models adapt to robotic control with meaningful generalization.

Second, the humanoid hardware pipeline is filling up rapidly. Multiple well-funded companies (Figure at 75M+, Physical Intelligence, 1X, Agility, Apptronik) are building or deploying humanoid platforms. Each needs intelligence -- the software that makes hardware useful. A robotics foundation model company able to supply intelligence to multiple hardware platforms has a platform advantage analogous to the OS layer in personal computing.

Third, reasoning models -- LLM variants optimized for multi-step logical inference -- represent a capability specifically valuable for robotic task planning, which requires extended reasoning chains over physical state and action sequences. General Trajectory's YC launch titles ("Foundation Model for Humanoid Robots" and "Reasoning Models for Robotics") indicate a focus on applying reasoning model architectures to the robotics domain.

---

## 3. What Customers Did Before

Robotics companies and research labs currently use approaches with significant limitations: (1) Behavior cloning from human demonstration -- policies trained on human teleoperation data. Scales poorly (requires thousands of demonstrations per task); does not generalize beyond the demonstrated distribution. (2) Reinforcement learning in simulation -- policies trained in simulated environments and transferred to real robots. The sim-to-real gap causes significant performance degradation in unstructured real-world conditions. (3) Model-based control (MPC, trajectory optimization) -- high engineering overhead per task, requires explicit physical models, does not handle novel objects or environments without remodeling. (4) Large model fine-tuning (RT-2, Octo, OpenVLA) -- research-grade VLA models requiring significant compute and data infrastructure most robotics companies lack. (5) Manual software engineering -- for constrained commercial deployments, tasks are explicitly programmed, a non-generalizing approach.

The gap General Trajectory addresses is the absence of a readily deployable reasoning model that a humanoid robot manufacturer or customer can integrate without building fundamental ML infrastructure from scratch.

---

## 4. Product Mechanics

Public information on General Trajectory's specific product is limited. Based on YC launch descriptions:

**Foundation Model for Humanoid Robots:** A pre-trained model that can be adapted (fine-tuned) to specific robot platforms and task domains. The "foundation model" framing implies the model captures broad physical reasoning capability from diverse training data that can be specialized for specific hardware and use cases -- analogous to how a language model can be fine-tuned for coding, customer service, or medical applications.

**Reasoning Models for Robotics:** The emphasis on "reasoning" rather than "behavior cloning" suggests multi-step inference over physical state -- using extended chain-of-thought style reasoning to plan and execute tasks rather than mapping observations directly to actions in a single forward pass. Reasoning models trade latency for generalization, which may be the right tradeoff for tasks requiring deliberate planning over reactive response.

**AI for Autonomous Defense and Scientific R&D:** The company description mentions applications beyond humanoid robots -- autonomous defense systems and scientific R&D automation. This breadth of claimed application scope from a single-person team suggests the founder is at a research/pre-product stage.

At the time of writing, the product is likely a research prototype or early proof-of-concept. The W25 batch timing and single-person team indicate this is at the thesis-validation stage.

---

## 5. Key Wedge and Differentiation

The differentiation General Trajectory is pursuing is architectural: applying reasoning model approaches (chain-of-thought, extended inference compute) to robotic control. This is a genuine research direction -- most current robotics ML approaches use discriminative models that map observations to actions without explicit intermediate reasoning steps.

If reasoning model architectures generalize better to novel physical situations than pure behavior cloning (which the language model analogy supports), this represents a meaningful technical direction. The question is whether a single-person pre-seed company can establish a durable advantage against Google DeepMind, Stanford, MIT, and CMU, all actively researching in this space with significantly more resources.

The founder's background -- "recent graduate focusing on AI for the physical world. Background is in academic ML research" -- suggests academic ML research experience. The specific prior work, publications, or institutions are not named in the public bio, which limits assessment of domain depth.

---

## 6. Customer Profile

At this stage, the customer profile question is premature -- the company needs to establish whether the technology works before identifying a repeatable customer segment. However, the natural early-customer profile would be: (1) Humanoid robot manufacturers seeking a software intelligence layer they do not want to build internally -- Figure, Agility, 1X, Apptronik, or Chinese manufacturers (Unitree, Fourier Intelligence). (2) Research labs and universities doing embodied AI research wanting a strong pre-trained foundation to fine-tune. (3) Defense programs (DARPA, ONR, Army Research Lab) funding autonomous systems research where the "autonomous defense" application is relevant. (4) Industrial automation companies deploying flexible manipulation robots in warehouse or manufacturing contexts.

The business model question (API access, licensing, fine-tuning services, co-development partnerships) is entirely open at this stage.

---

## 7. Business Model and Pricing

No pricing or business model has been established or disclosed. Possible models at maturity: (1) Model API / inference service -- customers query the foundation model to generate robot policies. Revenue scales with usage. (2) License + fine-tuning -- hardware manufacturers license the foundation model and pay for customization to their specific robot platform. (3) Research partnership / co-development -- early revenue through funded research partnerships with hardware companies or defense programs. (4) Vertical integration -- build both the model and a hardware platform, as Physical Intelligence (Pi) did with its 00M+ raise.

Given the single-founder, early-stage context, realistic near-term revenue sources are a YC-funded build-to-discovery phase followed by a raise, or early research partnership revenue from a hardware company or defense program.

---

## 8. Competitive Landscape

The robotics foundation model space has seen substantial capital concentration in 2024-2025. Physical Intelligence (Pi): 00M+ raised, founded by former DeepMind/Stanford/Google researchers, building a general-purpose robot AI system -- best-funded and most credentialed competitor. Figure AI + OpenAI: Figure partnered with OpenAI for robot intelligence and raised 75M, has hardware and AI partnership. 1X Technologies: has a commercial humanoid (Neo) and is building internal AI capability, backed by OpenAI. Covariant and Intrinsic (Google spinout): focused on manipulation and industrial robotics intelligence, well-resourced. Open-source models (Hugging Face LeRobot, Octo, OpenVLA) reduce the barrier to entry for researchers but may commoditize the foundation model layer.

The competitive landscape is daunting for a single-person pre-seed company. The founders of Physical Intelligence have 50+ combined years of robotics AI research experience and 00M in capital. General Trajectory needs a genuinely differentiated technical insight or a non-obvious market angle that the well-funded competition is not optimizing for.

---

## 9. Expansion Path

The expansion path depends entirely on whether the foundational technical thesis is validated: (1) Research validation -- demonstrate that reasoning model architectures produce measurably better generalization than behavior cloning on standard robotics benchmarks. Publish results. Attract co-founders and a research team. (2) First hardware partner -- establish a funded partnership with a humanoid hardware company, either a license arrangement or co-development agreement that provides data, compute, and revenue while the general model develops. (3) Defense contract -- apply the autonomous defense application to a DARPA or ONR funded program. Defense contracts provide non-dilutive funding and validate the technology in a demanding, well-resourced environment. (4) Foundation model platform -- if the model is genuinely general, build a platform that multiple hardware manufacturers fine-tune -- the "Android of robotics" positioning. (5) Scientific R&D automation -- robotics in laboratory settings (liquid handling, sample manipulation, experimental automation) is a growing market with different buyers (biotech, pharma, academic labs) and different hardware requirements.

---

## 10. What Is Missing from Public Data

Almost everything is missing at this stage. No technical approach specifics: what architecture, what training data, what benchmarks. No research paper, technical blog post, or demo video in public view. Founder background detail is minimal: which institution, which lab, which advisor, which publications -- the single most important missing piece for evaluating whether the technical thesis is credible. No revenue, customers, or partnerships. The "autonomous defense" angle is mentioned but not elaborated. No explanation of why General Trajectory's reasoning model approach will produce better outcomes than what teams with 100x the resources are building.

---

## 11. Founder Interview Questions

1. What specifically is your technical approach to the "reasoning model for robotics" thesis -- can you describe the architecture, the training data strategy, and the specific robotics tasks or benchmarks on which you have run experiments and what results those experiments produced?

2. Your academic ML research background is the primary credential for this company -- what institution did you come from, whose lab did you work in, and do you have publications or pre-prints in robotics or physically-grounded AI that demonstrate prior work in this domain?

3. Physical Intelligence has 00M and a team of former DeepMind and Stanford researchers working on essentially the same problem -- what is the specific technical insight or market angle that gives General Trajectory an advantage that money and headcount cannot simply overcome?

4. The company description mentions "autonomous defense" as an application alongside humanoid robots -- is this a primary or secondary focus, do you have any existing relationships with defense programs (DARPA, ONR, AFRL), and have you received or applied for any defense-funded research grants?

5. What does your current model do -- can it be demonstrated on a physical robot or in simulation today, and if not, what is the specific milestone that would constitute proof that the technical approach is working?

6. You are a single-founder company -- what is your co-founder and team-building plan, and specifically what technical roles (robotics engineer, ML systems engineer, simulation engineer) are you prioritizing first?

7. What is the data strategy? Robotics foundation models require physical interaction data at scale -- where will General Trajectory get the training data needed to build a general model, given that internet-scale robotics data does not exist the way text or image data does?

8. What hardware partnerships are you currently in conversations with, and is there any existing relationship with a humanoid robot manufacturer that would provide hardware access, robot time, and co-development resources?

9. Google DeepMind, Stanford, MIT, Berkeley, and CMU are all publishing heavily in this space and making models open-source (OpenVLA, Octo, LeRobot) -- if the research layer gets commoditized by open-source, where does General Trajectory's commercial moat come from?

10. What does success look like in 18 months -- specifically, what technical milestone, customer relationship, or funding milestone would validate that General Trajectory is on a path to building a significant company rather than a research project that gets acquired or winds down?
