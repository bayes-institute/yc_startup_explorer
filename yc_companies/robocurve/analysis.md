# Robocurve -- Investment Memo

**Batch:** S26 | **Stage:** Pre-seed | **Location:** San Francisco
**Tagline:** Evaluating robots in the real world
**Website:** https://robocurve.org

---

## 1. Industry Reality and Underlying Pain

The robotics industry is experiencing the same inflection that large language models brought to software AI -- foundation models for physical intelligence (vision-language-action models, or VLAs) are proliferating rapidly, and every major lab has a roadmap to general-purpose robots by 2028. Figure, Physical Intelligence, Boston Dynamics, 1X, and dozens of others are racing. The compute supply chain itself is being targeted: Robocurve's DataCenterBench covers data-center construction tasks, naming the loop where robots build the infrastructure that trains the robots.

The problem that has not been solved -- and that is shockingly basic given the stakes -- is measurement. How do you know which robot is actually better? Right now, you mostly cannot. Labs run proprietary in-house benchmarks, publish curated demo videos, and make capability claims that no independent party can verify or reproduce. The field of robotics evaluation barely exists as a professional discipline. The result is that buyers, investors, researchers, and the public have no trusted reference for where the real frontier sits.

This is not a niche academic problem. It is the same problem the semiconductor industry solved with SPEC benchmarks, the AI NLP community partly solved with GLUE and BIG-bench, and the autonomous vehicle industry is still struggling to solve. Every time a major technology becomes infrastructure, the industry eventually needs trusted independent measurement. Robotics is at that threshold now.

---

## 2. Why This Problem Deserves a Company Now

**The 2028 general-purpose robot target is credible.** Frontier labs are not publicly predicting general-purpose robotics by 2028 as marketing -- they are hiring accordingly, raising accordingly, and acquiring accordingly. This means the evaluation problem is not a future problem: it is a 2025-2026 problem. The benchmarks that become the reference standard will be set before the capability gap is closed, not after.

**Simulation is insufficient.** The standard playbook for measuring AI systems -- test in simulation, publish benchmark numbers -- does not work for physical intelligence. Models that look strong in Isaac Lab or MuJoCo show large performance gaps when deployed on real hardware in real environments. The simulation-to-real-world transfer gap is well-documented and unsolved. Trustworthy robotics evaluation requires physical hardware, real environments, and real task execution. That is expensive and operationally hard, which is exactly why no one has done it at scale -- and why it is a genuine business, not just a research project.

**Independent credibility is the core product.** When Physical Intelligence publishes a benchmark, no one trusts it completely -- they are judging their own work. When the UK AI Security Institute published independent evals of frontier language models, those numbers became the reference. Robocurve is trying to be the AISI for physical intelligence: institutionally independent, open-source methodology, reproducible results. That institutional position is not something a lab can build for itself.

**The open-source framework already has GitHub traction.** The inspect-robots repository has 131 stars -- small but meaningful for a two-person pre-seed company that shipped v1 recently.

---

## 3. What Customers Did Before

There is no good answer here, which is itself the signal:

- **Labs run internal evals.** Every frontier robotics lab has an internal benchmarking function. These are expensive to build, not shared externally, and optimized to make the lab's own work look good. Results are not reproducible by outsiders.
- **Demo videos.** The de facto benchmark for robotics capabilities is a curated video of a robot succeeding at a task. These are not reproducible, not standardized, and selected for success. They are marketing, not measurement.
- **Academic benchmarks.** A handful of academic robotics benchmarks exist (RoboSuite, LIBERO, RoboAgent) but they are simulation-based, narrow in scope, infrequently updated, and not run as a service. No one is running continuous benchmarking on real hardware.
- **Nothing credible.** The honest answer for most robotics buyers -- enterprises considering robot deployment, investors evaluating lab capabilities -- is that there is no independent measurement they can rely on.

---

## 4. Product Mechanics

Robocurve operates at three levels:

**Inspect Robots (open-source evaluation framework).** Built as a robotics analog to the UK AISI's Inspect AI -- a standardized way to run any model (LLM, VLA, coding agent) on any robot embodiment (arms, humanoids, AMRs, quadrupeds) against any benchmark. It produces full trace logs and live Rerun visualization. It integrates natively with ROS, Isaac Lab, Robolab, Cap-X, and XPolicyLab's library of 40+ VLAs. Open-source under MIT. Current adapter repositories include inspect-robots-yam (YAM bimanual arms driven by MolmoAct2), inspect-robots-franka (Franka FR3/Panda arms driven by openpi DROID policies), inspect-robots-so101 (LeRobot SO-ARM followers), and inspect-robots-unitree-g1 (Unitree G1 humanoids driven by GR00T policy servers).

**WorldEvals (benchmark catalog).** A curated catalog of real-world benchmarks organized by task domain, each runnable against real hardware or a digital twin. Currently active benchmarks:
- KitchenBench: Ten bimanual kitchen tasks (pouring, lid removal, folding, part-mating, two-arm handover, tool-mediated scooping).
- DataCenterBench: Data-center construction tasks (racking servers, routing cable), informed by the Texas Electrician Exam.
- LaundryBench: Ten laundry tasks focused on deformable manipulation (folding t-shirts, hoodies, pants; sock pairing and sorting).
- CoffeeBench: Coffee-making tasks from grinding and tamping to pulling a shot and steaming milk.
- ClapboardBench: Real-robot eval traces with browsable run pages showing frames each frontier model saw.

**Benchmarking-as-a-Service.** The business model evolution: labs pay Robocurve to run their models against standardized benchmarks on real hardware, receiving independent scores they can publish. Early evidence: the team has already run Claude Opus 5 on YAM arms for bowl-stacking, and run frontier VLMs (Claude Opus, Gemini Robotics-ER) on the clapperboard benchmark with browsable run traces.

---

## 5. Key Wedge and Differentiation

**Physical hardware operation is the moat.** Running real-world benchmarks requires robots, physical environments, task-domain expertise, and operational reliability -- not just software. This is a capital-intensive and operationally hard capability that cannot be replicated by someone who only builds software. A well-funded competitor building from scratch would need six to twelve months just to establish the hardware operations function.

**Institutional independence is the product.** Robocurve is structured as a Public Benefit Corporation, an explicit signal that the mission (transparent, independent measurement) is legally embedded in the corporate structure. Labs that want their scores to be trusted by third parties need them to come from an institution that cannot be accused of selling favorable results.

**Open-source methodology creates a community flywheel.** By open-sourcing Inspect Robots and WorldEvals, Robocurve creates a community of researchers, robotics engineers, and lab employees who use the framework, contribute improvements, and trust the methodology because they can see it. The 131 GitHub stars on inspect-robots, for a pre-seed company that shipped v1 recently, is a signal that the community is noticing.

**Founder credentials are uniquely suited to this problem.** Jay Chooi led top contributions to the UK AISI's Inspect Evals framework -- the exact institutional analog to what Robocurve is building for robotics. He predicted the 2024 election correctly in all 50 states, won a Rhodes Scholarship, and has published at ICML, ACL, EMNLP, and ACM EC. Aris Zhu built navigation stacks at Yondu Robotics (YC W24), deployed vision models to production edge devices at Amazon Robotics, and improved NovaAct (Amazon AGI Labs' browser agent) with test-time scaling research. The combination of world-class AI evals expertise and hands-on robotics systems engineering in two people is rare.

---

## 6. Customer Profile

**Primary buyers (benchmarking services):**
- Frontier robotics labs (Physical Intelligence, Figure, 1X, Apptronik, Boston Dynamics AI Institute) that need third-party validation of their VLA model capabilities to share with enterprise customers, investors, or researchers.
- Robot foundation model companies that want credible third-party benchmark results to compete for deployment contracts.

**Secondary buyers (framework users and evaluation clients):**
- Academic robotics labs that want a standardized framework for running reproducible real-world evals.
- Enterprise companies planning large robot deployments who need an independent capability assessment before committing to a vendor.
- Government agencies and AI safety organizations tracking the progress of physical AI.
- VCs investing in robotics companies who would pay for independent capability assessments of portfolio candidates.

---

## 7. Business Model and Pricing

The open-source framework is the land layer. Revenue comes from:

**Benchmarking-as-a-service:** Labs pay to have their models evaluated on real hardware in reproducible conditions. Pricing would be per benchmark run, per benchmark suite, or on retainer for continuous evaluation. Given the hardware and operational cost, these contracts are likely in the USD 20K-200K range per engagement.

**Continuous evaluation subscriptions:** As the field professionalizes, leading labs will want ongoing benchmarking -- monthly or quarterly runs across multiple benchmarks to track progress. This is a recurring revenue model with strong retention characteristics if the benchmarks become the industry reference.

**Enterprise consulting:** Companies planning robot deployments may pay for custom evaluation of specific robot models against task-specific benchmarks.

**Data and reporting:** If Robocurve accumulates comparative performance data across labs and models, they could publish paid research reports for investors, procurement teams, and analysts -- analogous to analyst firms covering AI progress.

---

## 8. Competitive Landscape

No direct competitor runs independent real-world robotics benchmarks as a service. This is a new category.

**Adjacent competitive threats:**
- Academic benchmarking groups (Stanford, CMU, MIT) run influential robotics benchmarks but not as a commercial service and not continuously. They are credibility enhancers, not competitors.
- Simulation-based AI eval companies (Scale AI's SEAL, Artificial Analysis) have the eval methodology but not physical hardware operations. Bridging to real-world robotics is a significant operational leap.
- The labs themselves: The biggest risk is that a major lab decides independent benchmarking is bad for them and refuses to participate, or creates a competing open-standard consortium that they control. The SPEC benchmark consortium model shows this is possible.

---

## 9. Expansion Path

**Near-term:** Expand the benchmark library (more task domains, more embodiments) and deepen hardware partnerships with arms and humanoid vendors. Each benchmark suite in a new domain expands the addressable market.

**Medium-term:** Build a recurring evaluation subscription model with frontier labs. The goal is to be the monthly benchmark report that investors and enterprise buyers cite when evaluating robot capabilities -- the Artificial Analysis of physical AI.

**Long-term:** The data asset is the deepest strategic play. If Robocurve runs every major VLA against standardized benchmarks on real hardware over multiple years, it accumulates the world's most comprehensive comparative dataset of robot capabilities -- indexed by model, task, embodiment, and time. This dataset would be extraordinarily valuable for training future VLA models, for AI safety research, and for enterprise procurement decisions.

**Public benefit angle:** Robocurve's PBC structure and mission create potential government and foundation grant revenue -- DARPA, NSF, and AI safety foundations are actively funding independent AI evaluation capacity.

---

## 10. What Is Missing from Public Data

- **Revenue and paying customers.** Robocurve is effectively pre-revenue -- the open-source framework is out and at least one pilot benchmark run has been completed. Whether any lab has paid for benchmarking services is not disclosed.
- **Hardware cost structure.** Real-world benchmarking requires owning or leasing robots, real-world environments, and staff to operate them. This capital structure is invisible from public data.
- **Lab engagement level.** Which frontier labs, if any, are actively engaged for paid benchmarking? The first paying lab customer is the critical signal.
- **Benchmark reproducibility methodology.** The defensibility of results depends on rigorous statistical methodology: how many runs per benchmark, how much variance in physical setup, how are edge cases handled.
- **Independence mechanisms.** What prevents a lab from paying for benchmarking and requesting specific tasks where they know their models perform well? This is the core credibility risk.

---

## 11. Founder Interview Questions

1. You have run at least one real-world benchmark pilot -- scoring a frontier model on a real robot. Walk me through what that operationally looked like: whose hardware, which environment, how many runs, what did reproducibility look like, and what did you charge?

2. The institutional credibility of Robocurve's benchmarks depends on no lab being able to game or influence the evaluation. What structural mechanisms have you built or planned to ensure that a paying lab customer cannot bias the results?

3. Your framework currently integrates with YAM arms, Franka arms, SO-101, and Unitree G1. How do you decide which robot embodiments to support, and what is the hardware cost structure -- do you own robots, lease them, or work with lab facilities?

4. The strongest analog to what you are building is the UK AI Security Institute's eval function for LLMs. Jay built the framework there. What does the AISI's operating model teach you about what works and what does not when running independent AI evals commercially?

5. Frontier labs have strong incentives to avoid independent evaluation if they think results will be unflattering. How are you thinking about the go-to-market challenge of getting labs to participate, especially before you have a critical mass of comparative data that makes participation mandatory for credibility?

6. The data network effect thesis -- accumulating comparative performance data across all labs over time -- is compelling. Have you thought about how to license or monetize that dataset, and does doing so create tension with the PBC mission?

7. DataCenterBench is a fascinating benchmark domain. Are you in conversations with any data-center operators or hyperscalers about the prospect of having an independent measure of robot performance for their own procurement decisions?

8. With a two-person team, running real-world benchmarks is operationally intensive. What does your ops staffing model look like as you scale to multiple benchmarks running concurrently -- do you hire in-house robotics technicians, partner with facilities, or something else?

9. Open-source benchmarks can be forked and run internally by labs, potentially without paying Robocurve. How do you think about the risk that a well-resourced lab takes your open-source methodology and runs it themselves, removing the need for your service?

10. Your founding team brings complementary skills -- AI evals and robotics systems -- that are rare in combination. What is the third critical hire, and how are you thinking about team construction over the next 18 months?
