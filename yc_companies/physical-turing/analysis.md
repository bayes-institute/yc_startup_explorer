# Physical Turing -- Investment Memo

**Company:** Physical Turing
**Website:** https://physicalturing.ai/
**Batch:** S25 (Summer 2025)
**Stage:** Pre-seed / YC (Early Adopter Program)
**Team:** 2 (San Francisco)
**Sector:** Robotics / AI Testing and Evaluation / B2B Services

---

## 1. Industry Reality and Underlying Pain

The humanoid robot industry is in a pre-deployment crisis. Dozens of companies -- Figure, Agility, Apptronik, Boston Dynamics, 1X, Unitree, and more -- have raised billions of dollars to build humanoid robots and the AI policies that control them. Yet deployment into real enterprise environments remains fragile, unreliable, and unpredictable in ways that no amount of internal simulation or controlled-lab testing can fully expose.

The core problem is that real-world environments are adversarially complex: floors have debris, objects are misplaced, humans behave unpredictably, lighting varies, and edge cases arise that no simulation anticipated. A robot that achieves 95% task completion in a controlled lab may fail 30% of the time in a live warehouse. These failures are not just operationally costly -- they are safety risks, and a highly-publicized robot failure at an enterprise customer site can set back an entire company commercial timeline.

Today, there is no independent, standardized way to evaluate humanoid performance before deployment. Buyers (enterprises considering purchasing or leasing humanoids) have no neutral third party to tell them which robot is actually ready for their environment. Manufacturers have no objective benchmark for how their robot compares to competitors in real operational conditions. Model companies developing policies for third-party hardware need real-world failure data to close the sim-to-real gap but lack the infrastructure to collect it at scale.

Physical Turing thesis is that this testing and validation gap is large, is growing rapidly as the industry scales, and is best solved by an independent specialist lab rather than in-house by each robot company.

---

## 2. Why This Problem Deserves a Company Now

The humanoid deployment wave is beginning in 2025. Tesla, Figure, Agility, and others are moving from single-digit pilot deployments to tens and hundreds of units at real enterprise customers. BMW, Amazon, GE Aerospace, and other manufacturers have announced humanoid pilots. This is the moment when the testing infrastructure question becomes urgent -- before at scale means before the failures are expensive and public.

Three dynamics converge to make this the right time:
1. **Volume**: As humanoid fleets scale from 10 units to 1,000 units at a single customer, the cost and consequence of undiscovered failure modes scales proportionally. The economic case for independent pre-deployment validation grows rapidly.
2. **Buyer sophistication**: Enterprise procurement teams buying or leasing humanoids need independent benchmarks to make purchase decisions. Without an independent lab, they must trust manufacturer-provided data, which is obviously conflicted.
3. **Regulatory precursor**: Aviation has FAA type certification; automotive has crash testing and IIHS ratings; medical devices have FDA clearance. Physical robotics in enterprise environments is heading toward some form of safety certification requirement, and Physical Turing is positioning to be the de facto testing standard ahead of any formal regulatory framework.

The analogy to Underwriters Laboratories (UL) or the IIHS is intentional: an independent, trusted testing organization that provides objective benchmarks is a durable business because its independence is its product.

---

## 3. What Customers Did Before

**Humanoid manufacturers** did their own internal testing -- in controlled labs, on proprietary obstacle courses, in purpose-built test environments. This testing is inherently biased and does not reflect the conditions of actual deployment sites.

**Model companies** (those building AI policies for existing hardware) relied on simulation environments (Isaac Gym, MuJoCo, Genesis) and small-scale real-world data collection. Simulation does not capture real-world failure modes; real-world collection at scale requires robots and environments they do not own.

**Enterprise buyers** had no independent resource. They could request pilot programs, but pilots are controlled by the robot manufacturer and do not constitute neutral benchmarking. Some enterprises did self-organized pilot programs in their own facilities, but without the expertise to design rigorous evaluation protocols.

The gap Physical Turing fills did not previously exist as a commercial offering.

---

## 4. Product Mechanics

Physical Turing operates as an independent test and validation lab with the following workflow:

1. **Customer scopes a trial**: A model lab, manufacturer, or enterprise describes the embodiment (which robot), the target environment type (warehouse, factory floor, kitchen, hospital), and the specific policy or capability to be evaluated
2. **Physical Turing sources the environment**: They operate a network of real-world environments (or operate directly in the customer target environment) -- warehouses, manufacturing cells, domestic settings, outdoor environments
3. **Rollouts are executed with operator intervention**: Human operators with domain expertise run the robot through the target environment, intervene when failures occur (capturing the failure data), and log results
4. **Results delivered for benchmarking and post-training**: The failure cases, success rates, edge cases, and annotated intervention data are delivered to the customer for use in model improvement, investor reporting, or purchase decision-making

Three distinct customer types are explicitly served:
- **Model labs**: Get real-world failure data with human intervention labels -- the exact data format needed for post-training improvement
- **Humanoid manufacturers**: Get failure cases in the specific vertical their robot will operate in, with domain-expert operators providing context
- **Enterprise customers**: Get a neutral benchmark to assess reliability and safety before purchasing or deploying

The company explicitly positions as independent and unbiased, NDA by default, reproducible results -- signaling that confidentiality and neutrality are core to the product value proposition.

Note: The original YC launch title (Riff -- Cursor for music production) appears to be from a prior pivot; the current product direction is entirely in humanoid robot evaluation.

---

## 5. Key Wedge and Differentiation

The core differentiation is **independence**. In a market where every other evaluation source is conflicted -- manufacturers evaluate their own products, customers lack expertise, simulation is inaccurate -- an independent lab with reproducible methodology is structurally differentiated.

The second differentiator is the **multi-stakeholder model**. Most testing businesses serve one customer type; Physical Turing serves three (model labs, manufacturers, enterprises) in a way that is mutually reinforcing. Failure data collected for a model lab improves the policies that a manufacturer deploys, which makes the enterprise customer purchase decision more reliable. This creates a data flywheel: more rollouts yield richer failure taxonomies, which makes Physical Turing evaluation protocols more authoritative, which attracts more customers.

The third differentiator is **early mover advantage in a winner-take-few market**. Testing and certification is a business where reputation and track record compound. The organization that runs the first 1,000 humanoid evaluations owns the methodology, the failure taxonomy, and the relationships that will define industry standards.

---

## 6. Customer Profile

**Model labs** (e.g., Physical Intelligence, Covariant, Embodied Intelligence): These teams are optimizing robot policies using real-world data. They need failure cases with human intervention labels -- exactly the output format of a Physical Turing rollout. They are research-sophisticated, data-hungry, and willing to pay for high-quality labeled real-world data.

**Humanoid manufacturers** (e.g., Figure, Agility, Apptronik, 1X): These teams need to demonstrate readiness to enterprise buyers, differentiate against competitors, and identify failure modes before enterprise deployment makes them expensive. They are both a customer (buying evaluation services) and a potential channel partner (recommending Physical Turing to enterprise buyers as a trust mechanism).

**Enterprise customers** (e.g., BMW, Amazon Robotics partner networks, GE Aerospace): These teams are evaluating robots for purchase or lease decisions worth millions of dollars annually. Physical Turing provides the neutral benchmark they cannot get from the manufacturer.

---

## 7. Business Model and Pricing

No public pricing. The business model is almost certainly project-based or retainer-based professional services, with potential transition to a platform model as the evaluation network scales.

Analogous pricing frameworks:
- **Software testing and QA services**: $50K-500K per engagement depending on scope and duration
- **IIHS crash testing**: Vehicle manufacturers pay per-test fees with a defined protocol
- **Contract research organizations**: Day-rates for specialized personnel plus environment and equipment costs

A Physical Turing engagement might price at $10K-100K per evaluation depending on environment complexity, rollout duration, and number of failure cases collected. The Early Adopter Program likely offers discounted rates in exchange for early access and reference relationships.

The path to scale is infrastructure: as the network of pre-contracted environments grows, the marginal cost of adding a new customer drops while pricing per evaluation holds or increases due to reputation effects.

---

## 8. Competitive Landscape

Physical Turing is creating a category. There is no direct competitor providing independent humanoid evaluation as a commercial service today. However, the space will attract competition as it matures:

**Robot manufacturers internal testing labs**: The conflict of interest is structural -- buyers will not trust manufacturer self-reported data for purchase decisions, and regulators will demand independent certification.

**Contract engineering firms** (e.g., Intertek, SGS, TUV SUD): These established testing and certification businesses serve industrial safety markets. They have the enterprise relationships and accreditation infrastructure but lack the humanoid-specific expertise and real-world environment network.

**Academic robotics labs**: Universities (CMU, MIT, Stanford, Berkeley) run rigorous robot evaluations but are not organized as commercial services and do not provide the operational depth that enterprise buyers need.

**Simulation companies** (NVIDIA Isaac, Genesis): Not real-world, but improving rapidly. The risk is that if sim-to-real transfer becomes reliable enough, real-world testing becomes less essential. Physical Turing response is that real-world evaluation will remain necessary for certification and liability purposes even if simulation improves.

---

## 9. Expansion Path

1. **Build the environment network**: The defensible moat is access to diverse, pre-contracted real-world environments. Each environment type added (auto factory, hospital corridor, restaurant kitchen, logistics hub) expands the addressable customer base.
2. **Publish evaluation standards**: Develop and publish standardized evaluation protocols -- like IIHS star ratings -- that become the industry reference. Once standards are adopted, Physical Turing becomes the de facto certification body.
3. **Software platform for failure taxonomy**: Build a structured database of failure modes, failure rates by environment type, and post-training recommendations. Sell access to this database as a subscription alongside the physical evaluation service.
4. **Regulatory partnership**: As humanoid deployment regulations emerge (OSHA guidelines, ISO safety standards), position Physical Turing evaluation protocols as the pre-certification methodology that satisfies regulators.
5. **International expansion**: Japan, Germany, and South Korea have large industrial robotics markets with enterprise buyers actively evaluating humanoids.

---

## 10. What Is Missing from Public Data

- **Completed evaluations**: Whether Physical Turing has completed any paid evaluations or is still in pre-revenue Early Adopter pilots is unknown
- **Environment network specifics**: The network of environments is referenced but not described -- how many environments, of what types, and in what geographies
- **Pricing and contract structure**: No public pricing; the revenue model and contract terms are entirely unclear
- **Robot manufacturer relationships**: Which, if any, major humanoid manufacturers have engaged Physical Turing as a customer or partner
- **Founder robotics expertise**: The founders backgrounds are in CS and tech (Berkeley CS, Tencent, Amazon) but there is no disclosed robotics or mechanical engineering expertise on the team
- **Prior pivot context**: The YC launch title references Riff -- Cursor for music production with no explanation of how or when the pivot to humanoid evaluation occurred

---

## 11. Founder Interview Questions

1. You launched on YC as Riff -- Cursor for music production and are now building Physical Turing, an independent humanoid robot evaluation lab. Walk me through the pivot -- what convinced you this was the right problem and that you were the right people to solve it?
2. How many paid evaluations has Physical Turing completed to date, and who were the customers -- model labs, manufacturers, or enterprise buyers? What is the MRR or project revenue?
3. Your team backgrounds are in CS and tech (Berkeley, Tencent, Amazon) rather than robotics or mechanical engineering. Who on your team has the robotics and domain expertise to design rigorous evaluation protocols, and what does your advisory network look like?
4. The network of environments is a core part of the value proposition. What does that network look like today -- how many environments, of what types, in which geographies -- and how did you contract access to them?
5. Intertek, TUV SUD, and other established testing/certification firms have the enterprise relationships, accreditation, and infrastructure to move into humanoid evaluation. Why would they not simply add humanoid testing to their portfolio and outcompete you on reputation and relationships?
6. If NVIDIA simulation platform (Isaac Sim, Genesis) achieves high enough fidelity to reliably predict real-world performance, what happens to the Physical Turing value proposition? Is real-world testing still necessary?
7. The IIHS/UL analogy implies that Physical Turing could become a standards-setting body. Have you had any conversations with IEEE, ISO, OSHA, or other standards organizations about formalizing your evaluation methodology?
8. How do you design an evaluation that is both standardized enough to be reproducible and specific enough to reflect the actual deployment environment of a given enterprise customer? How do you balance generality and specificity?
9. Your early adopter program offers discounted rates in exchange for early access. What are the terms -- what do you give up, what do you learn, and when does the pricing normalize?
10. What does the business look like at scale? How many evaluations per year, at what average contract value, would make Physical Turing a $10M ARR business, and what is the capital required to build the environment network and team to get there?
