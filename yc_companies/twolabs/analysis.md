# Twolabs — Investment Memo

**Batch:** P26 | **Stage:** Pre-seed | **Team:** 2 | **Location:** San Francisco, CA
**Tagline:** Humanoid robot platform for builders
**Website:** https://www.twolabs.ai

---

## 1. Industry Reality and Underlying Pain

The humanoid robotics industry is simultaneously over-hyped and under-built. Over-hyped because the timeline projections from major players (Tesla Optimus, Figure, Agility, 1X) have consistently slipped and the economic case for specific deployments remains unproven at scale. Under-built because the actual infrastructure for training, deploying, and managing humanoid robots in real-world environments is almost entirely missing.

The core problem is that teaching a robot a new physical skill is extraordinarily expensive and slow. Current humanoid development requires a multi-disciplinary team — mechanical engineers, robotics software engineers, machine learning engineers, and infrastructure engineers — plus significant compute resources and months of data collection. This creates a world where humanoid robots can only economically exist inside companies large enough to staff that full team.

A second, subtler problem: existing humanoid embodiments are designed for specific use cases. Tesla Optimus is optimized for automotive factory floor tasks. Figure is designed for warehouse logistics. Agility Digit was built for pallet handling. None of these platforms are well-suited to the enormous variety of real-world environments where physical labor actually occurs — caregiving facilities, construction sites, farms, restaurants, small manufacturers.

The labor market context makes this urgent. The US faces structural labor shortages in physical work sectors — elder care, construction, and light manufacturing all report persistent inability to fill positions at any wage premium. The demographic math means these shortages will worsen over the next 20 years. Robots are the only structural solution.

---

## 2. Why This Problem Deserves a Company Now

The enabling conditions coalesced in 2024-2026:

**Foundation model-driven policy training:** Diffusion policy, ACT, and related imitation learning architectures have dramatically reduced the data needed to train a useful robot manipulation skill. Skills that previously required millions of demonstration examples can now be learned from hundreds.

**Hardware commoditization:** Actuators, sensors, and compute for humanoid platforms have dropped significantly in cost as the supply chain matures following the 2022-2024 investment wave.

**The embodied data moment:** The company that can systematically collect, curate, and train on embodied data across diverse environments has the same advantage that ImageNet gave computer vision.

**Acceleration at frontier AI labs:** Co-founder Sardor Rahmatulloev's background at Meta Superintelligence Labs is directly relevant — frontier AI organizations are treating physical intelligence as the next critical research frontier.

---

## 3. What Customers Did Before

Organizations wanting to automate physical tasks before a platform like Twolabs had inadequate options:

- **Buy from a single-purpose robotics vendor:** A specialized robot purpose-built for one task that cannot be repurposed when the task changes.
- **Partner with a humanoid OEM:** Engage directly with Figure, Agility, 1X, or Tesla Robotics for early access programs requiring 12-24 month procurement timelines and significant upfront commitment.
- **Do nothing and accept the labor shortage:** The default for most mid-market organizations.
- **Attempt in-house robotics:** Requires 50+ engineers and multi-year timelines — inaccessible to everyone except the Fortune 100.

The net result is a market where the technology is theoretically available but practically unreachable for 95% of potential adopters.

---

## 4. Product Mechanics

Twolabs is building along two interlocked tracks:

**Hardware (modular robot platform):**
- Humanoid form factor with interchangeable end effectors — hands and tool interfaces can be swapped depending on the task (gripping, pushing, operating equipment, etc.)
- Configurable sensor suite — camera arrays, depth sensors, tactile feedback
- Multiple deployment configurations for different mobility requirements
- The modular philosophy addresses the overfit problem of existing humanoids: the same base platform can be configured for caregiving, light assembly, or logistics

**Software (training platform):**
- The Record to Upload to Train to Deploy pipeline is the core product claim: operators record demonstrations, upload to the Twolabs cloud, training runs automatically, and the resulting policy is deployed back to the robot
- This abstracts away the ML engineering, training infrastructure management, and policy evaluation steps that currently require specialized headcount
- A marketplace of pre-trained skills creates network effects: skills trained in one environment can be adapted to similar environments across customers

The caregiving launch angle suggests the initial wedge is elder care, where the manipulation task profile is relatively well-defined and the labor shortage is acute.

---

## 5. Key Wedge and Differentiation

The wedge is accessibility: making humanoid robot deployment achievable by organizations that cannot staff a full robotics engineering team.

- **Modular hardware:** The same robot works across deployment contexts, giving customers optionality that single-purpose humanoids cannot offer.
- **No-code skill training:** The Record to Deploy loop enables an occupational therapist or shift supervisor to teach the robot a new task without an ML engineer.
- **Platform economics:** The software platform generates recurring revenue from training compute, skill updates, and platform access — independent of hardware margins.
- **Caregiving initial market:** Elder care generates favorable press, regulatory goodwill, and human-interest attention that accelerates adoption beyond early technical buyers.

Founders' backgrounds are directly relevant: Sardor Rahmatulloev's experience at Meta Superintelligence Labs and with combat robotics at Cornell, combined with Danyal Ahmad's MS in AI from Georgia Tech and Salesforce engineering background.

---

## 6. Customer Profile

**Initial ICP (caregiving wedge):**
- Elder care facilities (assisted living, skilled nursing, memory care) with 50-500 residents experiencing staff shortages for routine physical tasks
- Home care agencies seeking to augment human caregiver capacity
- Rehabilitation centers where robot-assisted mobility support has clinical and labor efficiency benefits

**Second-wave ICP (expanding to builders):**
- Small-to-mid-size manufacturers who cannot justify bespoke industrial automation
- Construction companies for specific repetitive tasks (material handling, surveying, inspection)
- Food service and hospitality operators for back-of-house tasks
- Research institutions and university labs wanting accessible robot platforms for R&D

The for builders framing suggests a deliberate platform play — targeting developers and researchers who will build on top of the platform rather than just buying an end solution.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. The natural model:

- **Hardware sale or lease:** Robot units sold or leased per unit (likely $50K to $200K per unit)
- **Platform subscription:** Monthly or annual SaaS fee for training platform, skill library, and monitoring infrastructure
- **Training compute:** Usage-based fees for cloud compute consumed during skill training
- **Skill marketplace:** Revenue share on community-trained skills sold to other operators

The hybrid hardware plus software model is the Tesla playbook applied to commercial robots. The risk is hardware margin compression — the bill of materials will be the primary constraint on profitability until scale.

---

## 8. Competitive Landscape

**Direct humanoid competitors:**
- Figure (Figure 02 with BMW partnership) — specialized for automotive manufacturing, not modular
- Agility Robotics (Digit, partnered with Amazon) — warehouse logistics focus
- 1X Technologies (backed by OpenAI) — general humanoid but hardware-first approach
- Physical Intelligence (pi) — software-first, embodiment-agnostic policy training; most analogous to Twolabs' software platform vision but requires separate hardware
- Boston Dynamics (Spot and Atlas) — established but expensive, not accessible for mid-market

**Direct platform competitors:**
- Physical Intelligence (pi): The clearest competitive overlap. Well-funded and further along on the software platform vision.
- Hugging Face robotics initiative and open-source alternatives — commoditization risk from below
- Unitree Robotics: Low-cost Chinese humanoid hardware threatening hardware margin sustainability

Twolabs' distinction from Physical Intelligence is the hardware integration — controlling the full stack allows tighter optimization but requires more capital.

---

## 9. Expansion Path

1. **Caregiving vertical depth:** Prove the caregiving use case end-to-end before expanding horizontally.

2. **Skill library network effects:** Skills trained in one environment create value for every similar facility on the platform — the network effect that makes Twolabs more valuable with each customer.

3. **Horizontal to adjacent verticals:** Light manufacturing, food service, logistics — each with a different end effector and sensor configuration enabled by the modular platform.

4. **Platform openness:** Inviting external developers and robotics researchers to build on the Twolabs platform creates an ecosystem dynamic exceeding what the founding team could build alone.

5. **Robot-as-a-service:** Monthly subscription per robot unit including hardware, maintenance, software access, and training — lowering upfront cost barrier and creating predictable recurring revenue.

---

## 10. What Is Missing from Public Data

- No deployed robots or paying customers mentioned — P26 (Spring 2026) suggests pre-revenue or pilot
- No technical detail on the training pipeline — data quality requirements, training time, task success rate, and skill transfer across environments are all unknown
- No hardware specifications disclosed — cost of goods, weight, payload capacity, performance metrics
- No information on manufacturing approach
- The caregiving regulatory landscape (FDA, state licensing) is complex and not addressed publicly
- The team of 2 is thin for a company building both hardware and software simultaneously
- No disclosed advisors, academic collaborators, or elder care industry partners

---

## 11. Founder Interview Questions

1. You are a 2-person team building both a modular humanoid robot platform and the software training infrastructure — walk me through what you have actually built today, what works, and what is still on the roadmap.

2. The Record to Deploy pipeline is the core product claim — what is the current end-to-end time from recording a demonstration to having a deployable skill, and what task success rate do you achieve in real-world conditions versus controlled environments?

3. Your launch was humanoid robots for caregiving — have you run pilots in actual elder care facilities, and if so, what happened?

4. Physical Intelligence (pi) is building an embodiment-agnostic policy training platform with significant funding — why do you believe the right answer is to control the hardware as well as the software?

5. Sardor, your time at Meta Superintelligence Labs is directly relevant — what specific research or capabilities are you bringing from that experience, and are there any IP constraints?

6. The modular hardware design is a key claim — how modular is it really? Can a customer swap end effectors in the field without robotics engineering support?

7. Unitree and other Chinese manufacturers are producing humanoid hardware at dramatically lower cost than US competitors. If Unitree can match your hardware specs at 30-40% of your cost, what is the defense?

8. Caregiving involves close physical contact with vulnerable adults — what is your liability and insurance framework for a scenario where a robot causes harm to a resident?

9. You describe wanting robotics to be as accessible as software development — who is your specific target for the builders audience, and what does success look like in 18 months?

10. You are two people building hardware and software simultaneously — what is your hiring plan with current capital, who are the first three hires, and what is the runway to a meaningful inflection point in either technical or commercial validation?
