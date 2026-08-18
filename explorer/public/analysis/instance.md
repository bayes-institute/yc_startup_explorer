# Instance -- VC Investment Memo

**Batch:** S26 | **Founded:** 2026 | **Location:** San Francisco, CA | **Team:** 2 | **Stage:** Pre-Seed
**Website:** https://www.instancelabs.ai | **YC Profile:** https://www.ycombinator.com/companies/instance

---

## 1. Industry Reality and Underlying Pain

The robotics industry is experiencing its most significant inflection in decades. Foundation models for robot policies -- trained on large datasets of human demonstrations or through simulation -- are moving from academic research into commercial deployment. Companies building humanoid robots (Figure, Physical Intelligence, Apptronik, 1X), manipulation systems, and autonomous mobile robots are all running the same fundamental training loop: train a policy, deploy it in the real world or a simulator, observe whether the robot successfully completed its task, reset the environment, and repeat -- potentially millions of times.

This loop has a critical bottleneck that is rarely discussed outside the robotics engineering community: the evaluation step. After each rollout -- each attempt by the robot to complete a task -- someone or something has to judge whether the robot actually succeeded. Did it fold the towel correctly? Did it pick and place the object to the right location? Did it complete all the subtasks in the right order?

Currently, this evaluation is predominantly done by human annotators watching video footage of robot attempts and labeling each one as success or failure. This is expensive ($15-$50 per hour for annotators), slow (a human watching a 2-minute video clip takes at least 2 minutes plus context loading and decision time), inconsistent (inter-annotator agreement on ambiguous outcomes is often 70-80%), and a bottleneck on iteration speed. For a robotics company running 10,000 rollouts per day, manual evaluation is both economically prohibitive and a structural constraint on how fast the team can iterate.

The eval bottleneck is arguably the single biggest constraint on the speed of robot policy improvement. If you cannot rapidly and accurately evaluate whether your robot succeeded, you cannot rapidly improve it.

---

## 2. Why This Problem Deserves a Company Now

Three developments in 2024-2026 make this the right moment.

**The robotics investment wave:** Capital is flooding into embodied AI companies. Physical Intelligence (pi) raised $400M. Figure raised $675M. Humanoid robot companies, manipulation startups, and agricultural robotics companies are all burning capital on policy training. The labor cost of evaluation is a problem they are all living with right now.

**Vision-language models can now judge task completion:** The core technical capability underlying Instance -- using a fine-tuned vision model to evaluate video of robot task attempts -- is newly viable. Large multimodal models can understand the semantic content of what a robot is doing, recognize task completion criteria, and provide grounded subtask breakdowns. Instance's benchmarks show their fine-tuned model outperforms Claude Opus 4.8 (a frontier general-purpose model) on 8 of 8 evaluation datasets, demonstrating that domain-specific fine-tuning provides meaningful advantage over zero-shot frontier models.

**Robotics iteration speed is the competitive differentiator:** Robot policy development is fundamentally an empirical science -- the team that can run the most high-quality experiments fastest will build the best policies. Faster evaluation directly translates to faster iteration, which translates to better robots.

---

## 3. What Customers Did Before

Before Instance, robotics teams evaluated rollouts through:

- **Manual human annotation:** The dominant approach. Annotators watch videos and label success/failure. Expensive, slow, inconsistent, and does not scale with rollout volume.
- **Scripted rule-based evaluators:** Custom code checking sensor readings or object position sensors against predefined success criteria. Brittle -- requires a new script per task, fails on edge cases, and cannot generalize to novel task variations.
- **Simulation-based evaluation with privileged state access:** In simulation, success can be computed from ground truth object positions without video. But sim-to-real transfer remains imperfect, and real-world deployment still requires real-world evaluation.
- **Internal ML classifiers:** Larger robotics companies (Google DeepMind, Meta FAIR, Physical Intelligence) train bespoke success detectors for specific task families. Requires significant ML engineering time, does not generalize across tasks, and is not cost-effective for smaller companies.
- **Researcher self-labeling:** In academic robotics labs, graduate students label their own rollouts -- a massive time sink competing with research time.

None of these approaches offers the combination of generalization across tasks, speed, accuracy, and low operational overhead that a purpose-built LMM-based evaluator provides.

---

## 4. Product Mechanics

Instance offers a fine-tuned video-based robot evaluation model accessible via REST API and web interface. The product workflow:

**1. Task description + video input:** The user provides a natural language description of the task ("Fold the towel") and a video of the robot's attempt.

**2. Model inference:** Instance's model samples 8-32 frames from the video, analyzes the frames against the task description, and returns:
- A binary verdict: "success", "failure", or null (no parseable answer)
- Grounded subtask breakdown with captions for each phase of the attempt
- Latency: 2.0 seconds per rollout on a local GPU (vs. 5.2 seconds for Claude Opus 4.8 via API)

**3. Output modes:**
- Single clip verification (POST /v1/verify)
- Async batch processing for multiple clips
- Auto-splitting of long session videos into individual rollout attempts (mode=multi)
- Client-side frame sampling for bandwidth optimization (/v1/verify_frames -- uploads ~200KB of frames rather than the full video)

**4. Integration:** Plain HTTP REST API, no SDK required. Compatible with Python and curl. Designed for direct integration into robot training pipelines.

**Benchmark claim:** Beats Claude Opus 4.8 on 8/8 evaluation datasets (RRB, RoboMeter, RoboArena, Cosmos3, ur5fail, bdv2fail, rlbench, RoboMIND) at macro F1 of 0.76 vs. 0.53. Runs 2.6x faster than Opus 4.8 API at zero per-call cost on a local GPU.

---

## 5. Key Wedge and Differentiation

**Fine-tuned accuracy advantage:** The 0.76 vs. 0.53 macro F1 delta over a frontier model is the most important single data point in the entire product. It demonstrates that domain-specific fine-tuning on robot evaluation data provides substantial accuracy gains over zero-shot general-purpose models -- which means a customer using Claude or GPT-4o for eval is leaving significant accuracy on the table. This is the core sales argument.

**Speed and cost:** 2.0 seconds per rollout at zero per-call cost (running on the customer's local GPU) vs. 5.2 seconds and API costs for Opus 4.8. For a team running 10,000 rollouts per day, the latency and cost differences are practically significant.

**Generalization:** The natural language task description input enables the same model to evaluate arbitrary tasks without task-specific scripting. This is the key limitation of rule-based evaluators -- they do not generalize. Instance evaluates any task described in plain English.

**Subtask decomposition:** The grounded subtask breakdown provides diagnostic value beyond binary pass/fail -- researchers can see which phase of the task failed, enabling more targeted policy improvement.

**Founder technical credibility:** MIT CS and AI backgrounds, with research experience at MIT LIS Lab (robotics), NASA JPL, SpaceX, and AWS. Claire Mao (CEO) brings both technical depth (MIT Math + CS, JPL, BCG, MIT Media Lab) and business formation experience. Lucy Cai (CTO) brings robotics research (MIT LIS Lab), systems engineering (SpaceX), and infrastructure (AWS). This team has direct experience building and deploying systems in the exact domains their customers work in.

---

## 6. Customer Profile

**Tier 1 -- Humanoid/embodied AI companies:** Figure, Physical Intelligence, 1X, Apptronik, Agility Robotics, and the dozens of well-funded humanoid startups. These companies run millions of rollouts and have acute eval bottlenecks. They are the highest-revenue potential customers but will be sophisticated buyers who may want on-premise deployment and SLA guarantees.

**Tier 2 -- Manipulation and pick-and-place robotics:** Covariant (warehouse robotics), Vention, Path Robotics, RightHand Robotics. Running large-scale training loops in specific task domains. Would benefit from accurate eval but may have more task-specific structure that enables hybrid rule-based + LLM approaches.

**Tier 3 -- Academic robotics labs:** Stanford RAIL, Berkeley BAIR, MIT CSAIL, CMU RI, and equivalent global labs. Price-sensitive but high volume of rollouts; potential for academic licensing and research partnership that generates training data and benchmarking credibility.

**Tier 4 -- Robot simulation platforms:** Isaac Sim, ManiSkill, Robosuite -- platforms where human policy researchers run experiments. Integrating Instance as an evaluation backend for simulation platforms could create distribution leverage.

---

## 7. Business Model and Pricing

Instance's business model is not yet publicly defined, but the likely structure based on the product design:

**API pricing (usage-based):** Per-verification or per-batch pricing for API calls. At 2.0 seconds per rollout with local GPU inference, pricing of $0.01-$0.05 per rollout would be competitive with human annotation ($0.50-$2.00 per labeled clip) while generating revenue at scale.

**Local deployment licensing:** For tier 1 customers (large robotics companies with on-prem data requirements), a model license for self-hosted deployment. Avoids data egress issues and API dependency concerns. Higher ACV, lower margin.

**Data flywheel consideration:** Every evaluation the model runs is potential training data. If customers consent to feedback loops, accuracy compounds over time and the moat deepens.

The business model thesis is straightforward: replace $0.50-$2.00 per human annotation with $0.01-$0.10 per automated evaluation at equal or higher accuracy, and capture a fraction of the cost savings as margin. The market size is the robotics training data annotation market, currently estimated at hundreds of millions of dollars annually and growing rapidly with the robotics investment wave.

---

## 8. Competitive Landscape

**Human annotation platforms (Scale AI, Labelbox, Appen):** The incumbent. Scale AI values annotation contracts in the robotics space highly. However, human annotation is fundamentally slow and expensive -- Instance is not competing on the annotation platform dimension but on replacing the human judgment layer.

**General-purpose multimodal models (GPT-4o Vision, Claude Sonnet/Opus, Gemini):** The most immediate competitive comparison. Robotics teams are already experimenting with using frontier models for eval. Instance's advantage is accuracy (fine-tuned advantage demonstrated) and cost/latency (no per-API-token charges, faster inference). The risk is that frontier model capability improves faster than fine-tuned advantage, though domain adaptation typically maintains an edge in specialized tasks.

**Robot evaluation frameworks (open source):** Academic groups release evaluation harnesses (RoboSuite eval scripts, LIBERO eval) that use rule-based success detection. Limited generalization, no video understanding, no natural language task specification. These represent the zero-cost alternative that Instance must be clearly better than.

**Internal ML classifiers at large robotics companies:** Physical Intelligence, Google DeepMind Robotics, and Tesla Bot almost certainly build internal success detectors. These companies are unlikely to be customers; they are potential acquirers. The addressable market is the broader ecosystem of robotics companies that lack the ML infrastructure to build their own.

---

## 9. Expansion Path

1. **Task type expansion:** Starting with manipulation and tabletop tasks, then expanding to mobile robot navigation tasks, humanoid whole-body motion evaluation, and multi-robot coordination assessment.
2. **Simulation integration:** Partnering with robot simulation platforms (NVIDIA Isaac Sim, Mujoco, Genesis) to provide evaluation as a native capability within simulation environments.
3. **Data labeling infrastructure:** Expand from evaluation (pass/fail) to annotation (labeling specific trajectory segments, identifying failure modes, generating improvement labels for RLHF-style policy improvement).
4. **Benchmark-as-a-service:** Offering standardized evaluation benchmarks that allow robotics companies to compare their policies against each other and against prior-generation baselines. This network-effect product creates a defensible industry-standard role.
5. **Physical deployment integration:** Hardware partnerships with robot platform vendors to provide onboard evaluation capability for autonomous deployment assessment.
6. **Reinforcement learning reward signal:** Using Instance's task evaluation as the reward function in RL training loops -- the most ambitious expansion, positioning Instance as infrastructure for RLHF applied to robotics.

---

## 10. What Is Missing from Public Data

- **Customer validation:** No named customers publicly disclosed. For a S26 company, this is expected, but the critical early question is whether any tier 1 robotics company is paying and running Instance in production.
- **Benchmark reproducibility:** The 8/8 dataset benchmark claim is notable. Are these evaluations done on held-out test sets? Were the Claude Opus 4.8 baselines evaluated under identical conditions?
- **Task generalization specifics:** What task families is the current model fine-tuned on? Does the fine-tuned model maintain its advantage on tasks outside the training distribution, or does it overfit to specific manipulation scenarios?
- **False negative rate:** A false negative (judging a successful rollout as failed) is costly in a training pipeline -- it corrupts the reward signal. What is the per-task false negative rate?
- **Revenue and first customers:** Any indication of early commercial traction, even informal pilots, would be valuable. The product demo (publicly accessible at demo.instancelabs.ai) suggests an API-first, developer-first go-to-market.
- **Local GPU requirements:** The benchmark notes performance on "one local GPU with no per-call cost." What GPU spec is required for inference at competitive latency? Does this create a barrier for smaller customers?
- **Data ownership and privacy:** Robotics companies generating proprietary rollout data will be extremely sensitive about where that video data goes. What are Instance's data handling commitments?

---

## 11. Founder Interview Questions

1. Your benchmark shows 0.76 vs. 0.53 macro F1 against Claude Opus 4.8 across 8 datasets. Walk me through your benchmark methodology -- were these held-out test sets, how were the Claude baselines run, and can you point me to any independent replication?

2. Which tier 1 robotics companies (Physical Intelligence, Figure, 1X, etc.) have you spoken with, and what is the specific feedback on your accuracy benchmarks and API experience? Have any begun using Instance in production or in evaluation?

3. Your fine-tuned model outperforms zero-shot Opus 4.8 on the evaluated task families. How does performance hold up on task types outside your training distribution? Is the fine-tuned advantage a general evaluation capability or specific to manipulation/tabletop scenarios?

4. Robotics companies are acutely sensitive about proprietary rollout data. Your API model means video of their robot attempts is leaving their infrastructure. How are you addressing data privacy, and what is your on-premise/local deployment story for enterprises that cannot share video externally?

5. The most direct business model analogy is replacing $0.50-$2.00 per human annotation with automated evaluation. At what per-rollout price does the product deliver compelling ROI for a company running 10,000 rollouts per day, and what gross margin does that yield for you?

6. Physical Intelligence, Google DeepMind, and Tesla Bot presumably build their own internal eval infrastructure. Where does your go-to-market focus fall -- the tier 2 and tier 3 robotics companies that lack ML infrastructure, or do you believe tier 1 companies will buy rather than build?

7. The subtask breakdown feature (grounded captions for each phase of an attempt) seems like it could be as valuable as the binary verdict for debugging policy failures. Have customers responded more strongly to the verdict or to the diagnostic decomposition?

8. Your model runs on "one local GPU." What specific hardware spec? For customers who want to run Instance on-premise but do not have GPU infrastructure, does that create a barrier -- and are you considering a managed inference option?

9. Reinforcement learning reward shaping is the most ambitious expansion -- using Instance's verdict as the reward signal in a training loop. Have you tested this? What happens to policy training quality when your model's false positive/negative rate is used as the reward signal rather than human annotation?

10. You are two MIT CS graduates who are friends since middle school, with backgrounds at NASA JPL, SpaceX, and AWS -- very strong on technical and systems credibility. What is your go-to-market motion for reaching enterprise robotics buyers, and how are you thinking about building commercial and BD capabilities alongside the technical product?
