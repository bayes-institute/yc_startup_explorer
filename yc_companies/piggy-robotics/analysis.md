# Investment Memo: Piggy Robotics

**Batch:** F25 | **Stage:** Pre-Revenue / R&D | **Team:** 5 | **Location:** London, UK
**Tagline:** Humanoid robots that do your chores for the price of an iPhone!

---

## 1. Industry Reality and Underlying Pain

The domestic chores burden is one of the most universally shared and under-solved problems in daily life. Cooking, cleaning, laundry, tidying, dishes -- the average person spends 2-3 hours per day on household tasks, and this burden falls disproportionately on caregivers, elderly individuals, and people with limited mobility. The aspiration to offload domestic labor to machines is as old as the vacuum cleaner, but a truly general-purpose household robot has remained a permanent "10-years-away" promise. The structural reason is twofold: hardware has been too expensive (industrial-grade servo motors, custom actuators, and precision gearboxes drive per-unit costs into the tens of thousands of dollars), and the AI required for general-purpose manipulation in unstructured home environments has been insufficient. Both constraints are shifting simultaneously in the mid-2020s, creating a genuine window for a new approach to humanoid hardware design that enables mass-market pricing.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge in 2024-2025 to make consumer humanoid robotics plausible for the first time. First, foundation models for robot control (trained on large-scale demonstration data) are maturing -- DeepMind RT-2, Figure with OpenAI, Physical Intelligence pi0 -- meaning the software intelligence layer is becoming available as a commodity rather than requiring bespoke engineering. Second, the data flywheel insight is now widely understood: the company that deploys the most robots into real home environments earliest accumulates the most diverse training data, compounding its software lead. Third, the hardware cost barrier is the remaining unsolved problem -- and it is solvable through actuator redesign. Piggy Robotics' thesis is specifically that artificial muscle actuators (a tube wrapped in braided fibre, powered by a single pneumatic pump) can replace conventional electric servo motor arrays, dramatically reducing both per-unit cost and assembly complexity. The timing is right because the AI layer is ready but the hardware layer needed a breakthrough to make the economics work at consumer scale.

---

## 3. What Customers Did Before

Before affordable humanoid robots, households managed domestic labor through a combination of: (1) human time investment (the default for most households globally); (2) hiring domestic workers (cleaning services, au pairs, elder care aides -- available only to higher-income households and subject to labor availability constraints); (3) purchasing category-specific robots (Roomba for vacuuming, Ecovacs for mopping) that address single tasks but cannot generalize; and (4) accepting that certain tasks (dishes, laundry folding, meal preparation) simply remain manual. The market for domestic cleaning services alone is estimated at $10B+ in the US. None of the prior options solves the general-purpose problem -- they all require either human labor or accept severe task limitations.

---

## 4. Product Mechanics

Piggy Robotics' core innovation is the actuator technology: artificial muscles made from tubes wrapped in braided fibre (a biomimetic approach similar to McKibben actuators), powered by a single central pump rather than individual motor-per-joint architectures used by Boston Dynamics, Tesla Optimus, Figure, and other humanoid companies. This design has several implications: (1) the muscle units are simple enough to manufacture at scale using standard materials and processes, unlike precision-ground servo gearboxes which require expensive machining; (2) the single-pump architecture dramatically reduces the number of distinct electrical and mechanical subsystems; (3) the soft actuator approach may enable safer human interaction (muscles compress rather than rigidly drive in collisions). The target price point of "iPhone prices" implies a sub-$1,000 aspirational target, though the practical first-generation price is likely higher. The robot is humanoid in form factor, designed for the unstructured home environment where bipedalism and hand manipulation are required for generalizable task execution.

---

## 5. Key Wedge and Differentiation

The core differentiator is the actuator design and its downstream manufacturing economics. Every other humanoid company in the space (Tesla Optimus, Figure AI, Agility Robotics, 1X Technologies, Unitree) uses conventional electric servo motors which are expensive, heavy, require complex gearing, and are slow to produce. If Piggy Robotics' artificial muscle approach achieves comparable force output and controllability at a fraction of the cost and assembly time, it represents a fundamental manufacturing advantage that enables a price point the rest of the market cannot match. The secondary differentiator is the strategic clarity of the data flywheel argument: the team explicitly frames mass deployment into homes as the path to accumulating the real-world training data needed for general-purpose robotics, which positions hardware not just as a product but as a data collection mechanism -- the same model Tesla used with FSD.

---

## 6. Customer Profile

The immediate target is early-adopter households willing to pay a premium for a first-generation home robot -- technically sophisticated consumers, families with aging parents who need care assistance, households in developed markets with high labor costs (UK, US, Japan, Northern Europe), and potentially institutional buyers (assisted living facilities, hotels, logistics warehouses for indoor material handling). At iPhone prices, the addressable market becomes effectively any household in OECD countries -- roughly 400M+ households in the US and Europe combined. The specific household chore use cases that drive the highest value proposition are: loading/unloading dishwashers, folding laundry, basic meal preparation, tidying rooms, and elder care assistance tasks (medication reminders, mobility support, fall prevention monitoring).

---

## 7. Business Model and Pricing

At the current stage, the business model is hardware sales with a strong implicit case for software subscription revenue layered on top. A $1,000 hardware sale margin would be thin or negative at first generation, but the recurring software subscription (model updates, new skill packs, cloud processing for complex tasks) creates a platform revenue stream. The data flywheel model also creates potential for licensing proprietary manipulation datasets or trained models to other robotics companies, industrial players, or AI labs that need real-world home data. Long-term, robot-as-a-service (monthly subscription for access to a home robot without upfront capital cost) could dramatically expand the addressable market beyond early adopters.

---

## 8. Competitive Landscape

The humanoid robotics space is experiencing unprecedented investment: Figure AI (raised $675M), 1X Technologies (OpenAI-backed), Agility Robotics (Amazon-backed, focused on warehouse), Tesla Optimus (internal, targeting automotive and then general), Unitree (Chinese, lowest current price point at approximately $16K for H1 model), Boston Dynamics Atlas (premium/enterprise). None of these are targeting consumer home use at iPhone price points. The closest competitor on price ambition is Unitree, which has demonstrated the fastest price reduction in the industry through Chinese manufacturing scale. The risk is that Unitree or another Chinese manufacturer replicates the artificial muscle approach and wins on supply chain and volume economics. Piggy Robotics' advantage is the specific actuator IP and the Oxford R&D origin, though IP protection for novel actuator mechanisms is non-trivial.

---

## 9. Expansion Path

The expansion path is clear and sequenced: (1) prove the artificial muscle actuator at lab scale -- demonstrate force output, repeatability, and control precision sufficient for manipulation tasks; (2) build and demonstrate a first prototype performing one or two home tasks reliably; (3) deploy a small fleet of pilot robots into homes to begin accumulating manipulation data; (4) use that data to train and improve the robot control model; (5) manufacture at progressively larger volumes as unit costs fall and capabilities improve; (6) expand to institutional buyers (elder care, hospitality, light industrial) as a higher-margin early market while the consumer market matures. The long-term vision is millions of Piggy robots deployed globally, creating the most comprehensive real-world home manipulation dataset in existence, which becomes the foundation for general-purpose household AI.

---

## 10. What Is Missing from Public Data

The company is extremely early-stage, and almost all critical technical and commercial information is unavailable from public sources. Key unknowns: has the artificial muscle actuator been demonstrated to achieve sufficient force (torque), speed, and position control accuracy for manipulation tasks at room temperature and atmospheric conditions (a known challenge for pneumatic systems)? What is the current technology readiness level -- bench test, prototype limb, or full robot prototype? How does the team plan to solve real-time position control of soft actuators (a notoriously difficult control problem)? What is the plan for the pneumatic pump -- a body-mounted compressed air source, or a tethered system? Who are the technical advisors or academic collaborators at Oxford? There is no visible funding beyond YC, and the website is a bare placeholder.

---

## 11. Founder Interview Questions

1. Artificial muscle actuators have been explored academically for decades -- what is the specific innovation in your design that makes force output, repeatability, and control accuracy suitable for home manipulation tasks, and what technical benchmarks have you achieved to date?
2. Pneumatic systems typically require a compressor or compressed air source -- what is your solution for the energy supply and portability challenge in a home environment, and what is the current weight and noise profile of your pump system?
3. Position and force control of soft actuators is one of the hardest problems in robotics -- what is your control architecture, and how do you achieve the precision required for tasks like picking up a glass or loading a dishwasher?
4. You describe "iPhone prices" as the target -- what is your current estimated bill of materials for a full robot at prototype, what does your cost reduction roadmap look like, and at what production volume does iPhone pricing become achievable?
5. Describe the specific home tasks your current prototype can perform reliably -- not aspirationally, but demonstrably and repeatably in an unstructured environment today.
6. The data flywheel argument assumes millions of deployed robots generating real-world training data -- what is the minimum viable fleet size to generate meaningful training signal, and how long does that take to reach at your projected production rate?
7. Richard dropped out of medicine at Oxford and Chenny is a PhD candidate in CS at Oxford -- how did the two of you meet, and what is the specific technical division of labor on the hardware and software sides?
8. Chinese manufacturers (Unitree in particular) have demonstrated the fastest cost reduction trajectory in humanoid robotics -- what is your manufacturing and supply chain strategy that allows you to compete on cost with Chinese production volumes?
9. Safety and liability in the home is a critical barrier to consumer adoption -- what is your approach to certifications (CE, UL), and how does the soft actuator design specifically address the human-robot collision safety problem?
10. What does success look like for Piggy Robotics in 24 months, and what is the single biggest technical risk that could prevent you from reaching that milestone?