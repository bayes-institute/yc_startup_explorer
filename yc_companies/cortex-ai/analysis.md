# Cortex AI â VC Investment Memo

**Batch:** F25 | **Status:** Active | **Location:** San Francisco, CA | **Team:** 3 | **Founded:** 2025
**YC Partner:** Garry Tan | **Website:** cortexrobot.ai

---

## 1. Industry Reality and Underlying Pain

The promise of general-purpose robotics is bottlenecked by a fundamental data problem. Foundation model training for language and vision benefited from the internet as a massive, diverse, freely available dataset. No equivalent exists for embodied AI. Robot manipulation, navigation, and task-completion require data from the physical world: how a human hand grasps an object, how a robot arm recovers from an unexpected obstacle, what failure modes arise when a trained policy encounters a surface type it has never seen. This data does not exist at internet scale, and generating it is slow, expensive, and logistically complex.

The egocentric data problem is particularly acute. Embodied AI models need to understand the world from a first-person perspective â what the robot's sensors see, what the hands are doing relative to the visual field, how subtasks chain together in a complete workflow. Synthetic data generated in simulation helps with some aspects (physics, geometry) but systematically fails to capture the texture variation, lighting complexity, occlusion patterns, and task diversity of real workplaces. Sim-to-real transfer gaps remain a dominant failure mode for deployed robots in unstructured environments.

Frontier labs building robotics foundation models face a common constraint: they can build excellent models but cannot collect real-world data at the scale and diversity needed to generalize beyond narrow task-environment combinations. This is the core bottleneck Cortex AI is attempting to address.

---

## 2. Why This Problem Deserves a Company Now

2024-2026 represents a critical inflection point for embodied AI commercialization. Physical Intelligence has raised $400M+. Figure AI raised $675M from Microsoft, OpenAI, and others. Agility Robotics is deploying in Amazon warehouses. Unitree humanoid robots are shipping at sub-$20K price points. Each of these bets requires foundation model quality to improve substantially â and foundation model quality in robotics is currently limited by data diversity and volume, not model architecture.

The parallel to what Scale AI did for perception models in autonomous driving is instructive: Scale built the data infrastructure layer that enabled the autonomous driving industry to scale training data generation without building these capabilities in-house. Cortex AI's thesis is that the same wedge exists for embodied AI â robot labs need real-world data at scale, and a marketplace model connecting labs with real-world environments and human operators creates a network effect that individual labs cannot replicate internally.

Additionally, the hardware and instrumentation required to collect high-quality egocentric data (head-mounted cameras with IMU, depth sensors, hand and body pose capture) has become dramatically cheaper and more accessible, reducing the capital cost of running a data-collection operation at startup scale.

---

## 3. What Customers Did Before

Frontier robotics labs have historically collected their own training data through one of three approaches. First, in-house collection: deploying researchers and operators in lab environments or partner facilities. This is expensive, slow (difficult to scale beyond the lab's physical footprint), and environmentally biased (lab environments are cleaner, more controlled, and less diverse than real workplaces). Second, simulation: building physics simulators (PyBullet, Isaac Sim, MuJoCo) and generating synthetic training data at scale. Simulation is efficient for some task types but fails to capture the distribution of real-world visual and physical variation. Third, opportunistic partnerships: negotiating with specific warehouse operators or manufacturers to collect data in their facilities, requiring significant business development effort and producing data from a narrow set of environments.

None of these approaches provides the diversity, scale, and continuous collection pipeline that training competitive foundation models requires.

---

## 4. Product Mechanics

Cortex AI operates three interconnected data offerings built on a marketplace that connects workplaces (supply) with AI labs (demand).

Egocentric Data: Cortex deploys data collection crews into real workplaces â manufacturing floors, warehouses, logistics facilities, commercial kitchens â capturing first-person video with synchronized hand and body pose estimation, depth maps, and subtask-level annotations. The output is richly labeled egocentric video directly suitable for training robotics world models.

Robot Data: Cortex collects manipulation and navigation trajectories from physical robots deployed in partner facilities â both manipulator arms and humanoid robots. This robot-in-the-wild data is used to fine-tune foundation models on top of pre-trained base layers, improving task performance in realistic deployment conditions.

Human-in-the-Loop Rollouts and Evals: Cortex deploys remote human operators who monitor real-world robot deployments and intervene when robots fail or encounter edge cases. Each intervention generates recovery trajectory data â the exact failure modes and correction actions most valuable for improving robustness. This creates a continuous data flywheel: every deployment generates new training data from real failure modes, feeding back into model improvement.

The Operator Network is the supply side of the marketplace: workplaces register their environments, workforce capabilities, and scheduling availability. Workplaces get paid for hosting data collection sessions.

---

## 5. Key Wedge and Differentiation

The founder's background is the primary differentiation. Lucas Ngoo co-founded Carousell, a C2C marketplace that scaled to $1B+ valuation across Southeast Asia. Building a two-sided marketplace â connecting supply-side workplaces with demand-side AI labs â is a fundamentally different challenge from building a dataset annotation service or a robot deployment company. The operational, incentive-design, and liquidity-building expertise from scaling a physical-goods marketplace maps directly to the challenge of building a sustainable robot data marketplace.

The three-data-layer structure (egocentric human data, robot data, and human-in-the-loop recovery data) is differentiated from competitors who typically focus on one modality. The combination creates a more complete training pipeline: pretrain on human egocentric data for world modeling, fine-tune on robot trajectory data for specific embodiments, and continuously improve through real-world rollout data with human recovery.

The marketplace structure â paying workplaces to host data collection â addresses the supply-side coordination problem that has historically prevented at-scale real-world data collection. Rather than negotiating individual enterprise partnerships (which a 3-person team cannot do at scale), the marketplace mechanism creates repeatable, scalable supply acquisition.

---

## 6. Customer Profile

Demand side (labs buying data): Frontier AI labs with active embodied AI research programs â Physical Intelligence, Covariant, Figure, Apptronik, Boston Dynamics, and the robotics research divisions of major tech companies (Google DeepMind, Meta, Amazon). These organizations have significant training compute budgets, demonstrated need for real-world data diversity, and existing precedent for purchasing third-party datasets.

Supply side (workplaces hosting data collection): Light manufacturing, logistics, warehousing, food processing, and commercial kitchen operators who have consistent operational workflows, adequate safety environments for data collection, and interest in monetizing idle capacity. The supply side benefits from payment per session without requiring capital investment in robotics.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The likely model is a combination of per-dataset pricing (labs purchase specific data packages at price points commensurate with annotation density and collection complexity), subscription or retainer for ongoing data supply, and revenue share with operators (workplaces receive a portion of the data collection fee). The economic model has characteristics of both a services business (data collection is labor and equipment intensive) and a marketplace (Cortex earns a take rate on the transaction between lab and workplace). As the marketplace matures and collection is increasingly systematized, the margin profile should improve.

---

## 8. Competitive Landscape

Scale AI is the most directly comparable company by business model â it built its business on annotation services for ML training data and has expanded into synthetic data and model evaluation. Scale has robotics data products but is not focused specifically on marketplace-based real-world embodied AI data collection. Scale's size ($13.8B valuation) and government and enterprise relationships are formidable, but its marketplace model is less developed for robotics specifically.

Open-source datasets (Open X-Embodiment, DROID) provide free alternatives but with limited diversity and no continuous data pipeline. Labs using open datasets still need proprietary data for competitive models. Specialist data collection firms like Sama, Appen, and iMerit provide annotation services but are not marketplace-based and do not specialize in robotics or egocentric video. The default competitor is always in-house collection by labs themselves.

---

## 9. Expansion Path

Near-term: scale the Operator Network to cover a broader range of environment types (cold storage, pharmaceutical, automotive, healthcare settings) to increase data diversity and make the dataset more attractive to general-purpose robot foundation models.

Medium-term: expand the Human-in-the-Loop Rollout product as robot deployments scale commercially. As more humanoids and manipulators deploy in real workplaces, Cortex is positioned to offer the remote human oversight infrastructure that keeps robots operating safely while simultaneously collecting edge-case data â a recurring revenue stream tied to the scale of the broader robotics industry.

Long-term: the marketplace position creates data network effects â each new environment type added to the Operator Network increases the value of the dataset for every lab customer. If Cortex achieves sufficient coverage, it may become the de facto standard for real-world robot training data, analogous to how ImageNet defined the benchmark for computer vision. Geographic expansion into manufacturing-heavy regions (Germany, Japan, South Korea, China) is a natural growth path.

---

## 10. What Is Missing from Public Data

The public data does not reveal any current lab customers â whether Cortex has signed paying contracts with frontier robotics labs or is in the pre-revenue stage. The data quality and annotation methodology are not described in enough detail to assess how Cortex's datasets compare to what labs could collect internally. The operator economics (how much workplaces are paid per session, what the utilization rate of enrolled operators is) are unknown. With a 3-person team, it is unclear how data collection sessions are operationally managed at scale. No funding beyond YC F25 is mentioned, meaning runway and growth capital availability are unknown.

---

## 11. Founder Interview Questions

1. What is the current state of the Operator Network â how many workplaces have registered, how many have completed at least one paid data collection session, and what is the geographic distribution? Is the supply side constrained today, or is lab demand the primary bottleneck?

2. Do you have paying lab customers today, and if so, can you describe the order size, data type, and use case? If not, what is the expected timeline to first paid contract?

3. Lucas, your Carousell experience is in a C2C goods marketplace â what has been the hardest part of translating that marketplace expertise into a B2B data services context, and where has the Carousell playbook failed to apply?

4. Annotation quality and methodology are critical for training data value â what does your labeling pipeline look like? Are hand and body pose estimates generated computationally (e.g., MediaPipe, OpenPose) or through human annotation, and how do you QA for errors before delivering to a lab?

5. The Human-in-the-Loop Rollout product requires Cortex operators to have real-time control over deployed robots â what are the latency, safety, and liability requirements that need to be met to deploy this in a real industrial environment, and how are you navigating them?

6. Scale AI has a robotics data offering and $500M+ in annual revenue. Physical Intelligence and others may choose to build internal data collection rather than use a marketplace. What is your argument for why a frontier lab would buy data from Cortex rather than building the collection capability in-house or purchasing from Scale?

7. How do you handle IP ownership of the collected data? Do workplaces that host data collection retain any rights to the data, and do labs purchasing datasets get exclusive or non-exclusive rights? How does this affect pricing?

8. The open-source robotics datasets (Open X-Embodiment, etc.) provide diverse data for free â how do labs that are buyers of Cortex data think about the build/buy decision when open-source alternatives exist?

9. What is your pricing model for labs, and what is the blended cost per hour of collected egocentric data including collection, annotation, and QA?

10. The business is inherently capital-intensive â equipment, operator payments, travel to workplace sites. What do the unit economics look like per data collection session, and at what collection volume does the marketplace reach breakeven contribution margin?
