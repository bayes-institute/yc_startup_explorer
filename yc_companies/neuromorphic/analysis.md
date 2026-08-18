# Neuromorphic -- Investment Memo

**Batch:** S26 | **Stage:** Pre-seed | **Location:** San Francisco | **Team Size:** 3
**Founded:** 2026 | **Sector:** Robotics / AI / B2B / Biotech
**YC Group Partner:** Diana Hu (robotics specialist)

---

## 1. Industry Reality and Underlying Pain

Physical industries -- wet labs, pharmaceutical manufacturing, logistics, construction, agriculture -- are facing a compounding labor problem. Skilled technician roles are difficult to fill, expensive to train, and structurally undersupplied relative to demand. Wet labs in particular are experiencing acute bottlenecks: drug discovery and development pipelines require repetitive, high-precision manual work (pipetting, assay preparation, sample handling) performed by human scientists who have advanced degrees but spend the majority of their time on tasks that could be automated.

The robots exist. Articulated arms, mobile platforms, and specialized lab automation systems have been available for decades. The bottleneck is not hardware -- it is software. Deploying a robot in a new environment today requires months of specialized robotics engineering: writing custom motion plans, tuning controllers for the specific environment, building integrations with lab management software, and training operators. This process is so expensive and time-consuming that only the largest pharmaceutical companies can afford it, and even they struggle to generalize robots across different tasks or locations.

---

## 2. Why This Problem Deserves a Company Now

Two capabilities converged in 2024-2026 that make Neuromorphic's thesis viable now:

First, large language models have become capable enough to interpret natural language instructions and translate them into structured task specifications that can drive robotic execution. An LLM can understand pipette 200 uL of reagent A into columns 1-3 of the 96-well plate and generate the structured workflow that a robot control system can execute -- a capability that did not exist reliably at production quality before 2024.

Second, foundation models for robotics (including manipulation) are maturing. Models trained on broad manipulation datasets are beginning to generalize across object types and environments in ways that reduce the need for per-task engineering. Neuromorphic is building on top of these capabilities to create a brain layer that abstracts away robot-specific engineering.

The wet lab wedge is particularly smart: it is a high-value, controlled environment where robot deployment is highly motivated (expensive human time doing repetitive tasks) and where safety constraints are well-defined (physical containment, no moving humans in most lab automation zones).

---

## 3. What Customers Did Before

**Wet lab customers:** Human scientists perform repetitive pipetting, plate preparation, colony picking, and sample handling manually. Higher-throughput labs invest in single-purpose automation hardware (liquid handlers from Hamilton, Tecan, or Beckman) that automate one specific task but cannot be reprogrammed for new tasks without significant engineering effort. Integrating multiple automation instruments into a coordinated workflow requires a dedicated automation engineer role.

**General physical industry:** Factory and warehouse automation has followed a similar pattern -- purpose-built systems for specific tasks (pick-and-place robots, conveyor systems) that are expensive to retrain and inflexible to environmental changes. The promise of general-purpose manipulation robots has existed for decades but deployment has been limited by software complexity.

**The status quo cost:** A pharmaceutical company wanting to automate its sample preparation workflow pays $1-5M in hardware and $200K-$1M in integration engineering, waits 6-18 months for deployment, and then discovers the system breaks when the lab layout changes or a new assay protocol is introduced.

---

## 4. Product Mechanics

Neuromorphic is building what it calls an embodiment-agnostic robot brain -- a software layer that sits between natural language instructions and robot hardware, enabling operators to control robots through familiar interfaces (Slack, email, phone) rather than specialized programming environments.

The core architecture as described:
- **Understand layer:** An onboard LLM converts plain-language requests into structured robotic workflows (e.g., translating a Slack message into a sequence of manipulation primitives)
- **Execute layer:** Motion planning and control algorithms translate workflow specifications into robot-specific commands, adapted to the specific robot body in use
- **Manage layer:** Natural language interfaces for monitoring, adjusting, and redeploying robots without engineering intervention

The embodiment-agnostic claim is the key technical assertion: the brain can be ported across different robot hardware (different arm geometries, different end effectors, different mobility platforms) without rebuilding from scratch. This is technically ambitious -- kinematics, dynamics, and sensor modalities differ significantly across robot bodies.

**Gamma:** A specific dual-arm robot technician product that appears to be the company first commercial application, described as a technician for wet labs and physical industries. The positioning of Gamma as a complete solution (brain + body) suggests Neuromorphic may be vertically integrating for initial market entry rather than purely selling software.

---

## 5. Key Wedge and Differentiation

The wedge is the natural language interface abstraction. Current robot deployment requires robotic engineers who speak the language of motion planning, kinematics, and ROS (Robot Operating System). Neuromorphic is building a layer that translates scientist/operator language into robot language -- enabling lab managers and operations teams to deploy and adjust robots without specialized engineering.

The embodiment-agnostic approach is a strong technical wedge if achieved: it means a customer can change robot hardware vendors without changing the software stack. In the current market, switching from one robot arm to another requires rebuilding the entire software integration -- a massive switching cost that locks customers into specific hardware vendors. Neuromorphic is trying to be the layer that sits above hardware and eliminates this lock-in, which paradoxically could create significant lock-in to Neuromorphic itself.

The team is a genuine technical moat: Vatan Aksoy Tezer has deployed production robotics systems at scale (100+ robots at KABAM, 1000+ at Rapyuta, sub-mm accuracy motion planning at Augmentus). Cem Toker has industrial robot calibration experience (30% precision improvement at Zeeko) and LLM integration background (ErgoFlow). Ege Doganay brings AI and robotics research with published work at top conferences and practical hackathon wins. This is not a team that is learning robotics -- they have done it at production scale.

---

## 6. Customer Profile

**Primary initial target:** Wet lab operators in pharmaceutical drug discovery, CRO (contract research organizations), and academic research institutions. These environments have:
- High labor costs for repetitive manual work
- Controlled, structured physical environments (favorable for robot deployment)
- Strong motivation to reduce scientist time on routine tasks
- Budget authority at the lab manager or head of automation level

**Secondary target:** Physical industries with analogous characteristics -- manufacturing QC, food processing, chemical production -- where repetitive manipulation tasks are performed in structured environments.

The onboarding analogy (deploying robots like onboarding a new employee) is precisely calibrated for this buyer: a lab manager who has onboarded human technicians understands the process and the investment required. Neuromorphic is promising that robot onboarding is no more complex -- a powerful positioning that speaks directly to the buyer experience.

---

## 7. Business Model and Pricing

Unknown from public data, but the likely model structure:

- **Software subscription (SaaS):** Monthly or annual fee per deployed robot for the brain software layer -- analogous to how robotics software companies like Formant or InOrbit price fleet management software. Potentially $500-$5,000 per robot per month depending on feature tier.
- **Deployment services:** Professional services for initial robot onboarding, workflow definition, and environment mapping
- **Hardware partnership or resale:** If Neuromorphic is bundling Gamma (their own dual-arm robot) as a complete solution, hardware margin becomes part of the model

The software-first model is preferable for venture scale: recurring revenue, high margins, and scalable without proportional cost growth. The risk is that pure software requires the customer to already own compatible robot hardware -- which limits the addressable market to companies that have made hardware investments.

The Gamma product (their own robot body) suggests Neuromorphic may be taking an integrated approach initially to control the full deployment experience and prove the concept before separating the software layer.

---

## 8. Competitive Landscape

**Lab automation incumbents:** Hamilton, Tecan, Beckman Coulter -- these companies sell purpose-built liquid handling systems to pharmaceutical and academic labs. They have deep customer relationships and validated accuracy but are hardware-centric and not designed for general-purpose robotics. They are slow-moving and have not credibly built general manipulation software.

**General-purpose robotics software platforms:** Cobot software stacks (Universal Robots, Fanuc) include programming environments but require specialized robotics engineers. ROS (Robot Operating System) is the open-source standard but remains inaccessible to non-roboticists.

**AI-first robotics startups:** Covariant (picked Amazon as deployment partner), Physical Intelligence (Pi, founded by Google Brain alumni, raised $400M+), Figure AI, 1X Technologies -- these are well-funded teams building general-purpose manipulation models. They are primarily targeting logistics and warehouse environments rather than wet labs.

**Lab-specific robotics:** Aprecia Pharmaceuticals internal systems, Automata (UK-based lab automation robotics), Emerge -- smaller players specifically targeting lab automation with robot arms.

The most important competitive dynamic: Physical Intelligence and similar foundation model robotics companies are building the manipulation model layer. If they succeed at generalizable manipulation, they become a potential partner or competitor depending on whether Neuromorphic builds on top of their models or competes with them. The integration strategy with foundation robotics models is a critical strategic question.

---

## 9. Expansion Path

**Phase 1 (current):** Deploy Gamma in 3-5 wet lab environments. Prove that a robot can be onboarded in minutes and perform reliably on a defined set of assay tasks. Build the case study library.

**Phase 2:** Expand within wet labs -- CRO (contract research organizations) networks, pharmaceutical company lab automation teams, academic research institutions with high throughput screening needs.

**Phase 3:** Expand the embodiment-agnostic brain to support additional robot hardware. Prove that the same software stack can be deployed on a new robot arm with minimal integration work. Begin licensing the brain to other robot hardware vendors.

**Platform play:** If the natural language to robot workflow translation layer is generalizable, Neuromorphic could become an operating system for industrial robots broadly -- the layer that makes any robot body deployable by non-roboticists. This is a multi-billion dollar market spanning logistics, manufacturing, construction, and agriculture.

---

## 10. What Is Missing from Public Data

- Whether Gamma is commercially available, in beta, or still in development
- Any customer deployments, pilot agreements, or letters of intent from wet lab customers
- Technical specifics: which robot hardware platforms does the brain currently support?
- Accuracy and reliability data for the assay tasks Gamma is targeting (pipetting accuracy, assay completion rates, failure modes)
- Business model specifics: is Neuromorphic selling software licenses, hardware-plus-software bundles, or outcomes-based contracts?
- Revenue or committed pipeline
- How Neuromorphic relates to foundation robotics model companies (Physical Intelligence, Covariant) -- partner, customer, or future competitor?
- The specific wet lab assay types Gamma can currently handle reliably
- Regulatory considerations for pharmaceutical lab use: FDA GMP compliance requirements for automated systems in drug development

---

## 11. Founder Interview Questions

1. Gamma is described as a dual-arm robot technician for wet labs -- is it commercially available today? If not, what is the deployment timeline, and what wet lab tasks can it reliably perform in your internal testing?

2. The embodiment-agnostic claim is technically ambitious. Which robot hardware platforms does the brain currently support, and what does the porting process actually look like when you move to a new robot body?

3. Physical Intelligence has raised $400M+ to build general-purpose manipulation foundation models. How does Neuromorphic relate to companies like Pi -- are you building on top of their models, competing with them, or solving a different problem?

4. Vatan has deployed 1000+ robots at Rapyuta. What specific lessons from those production deployments most directly inform how you are building the Neuromorphic brain, and what are the top three failure modes you are designing against?

5. Wet labs have strict accuracy requirements -- pipetting errors of 5% can ruin an entire assay. What accuracy specifications has Gamma achieved in testing, and how do you validate and certify accuracy for pharmaceutical use cases?

6. The onboarding analogy is compelling, but how literally should I take it? Walk me through what actually happens when a new lab deploys Gamma -- what does the lab manager do, what does the first day look like, and how long before Gamma is performing real assays?

7. Pharmaceutical companies using automated systems in GMP (Good Manufacturing Practice) environments have strict validation requirements (IQ/OQ/PQ). Is Neuromorphic targeting GMP environments or research/discovery labs? How does the regulatory context shape the product?

8. Your go-to-market requires reaching lab managers and heads of automation at pharmaceutical companies and CROs. What is your specific customer acquisition strategy -- how are you reaching these buyers and what does the sales cycle look like?

9. The platform vision -- an embodiment-agnostic OS for physical industry robots -- is very large. What is the minimum viable wedge that proves the core thesis without requiring you to solve the full general manipulation problem?

10. Diana Hu is your YC group partner and has deep robotics expertise. What is the most challenging technical or strategic question she has pushed you hardest on, and how has your thinking evolved as a result?
