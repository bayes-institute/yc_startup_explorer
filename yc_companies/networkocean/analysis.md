# NetworkOcean -- Investment Memo

**Batch:** S24 | **Stage:** Seed | **Location:** San Francisco | **Team Size:** 4
**Founded:** 2023 | **Sector:** Infrastructure / Hard Tech / ClimateTech

---

## 1. Industry Reality and Underlying Pain

Data center infrastructure is in crisis. The AI compute buildout of 2023-2026 has exposed two fundamental constraints that traditional land-based data centers cannot solve simultaneously: power and cooling. High-density GPU racks -- particularly NVIDIA H100/H200 clusters and GB200 NVL72 configurations -- generate heat loads that are catastrophically expensive to manage with traditional air cooling. Hyperscalers are buying every available megawatt of power, facing 2-5 year queues for new grid connections, and increasingly confronting water consumption concerns as liquid cooling becomes standard.

The macro numbers are stark: data center power consumption is projected to double or triple within five years, driven by AI workloads. Water usage is already attracting regulatory and reputational scrutiny. And the cost of power is the single largest operating expense for cloud providers -- a 30-40% reduction in power usage is the difference between competitive and uncompetitive GPU compute pricing.

---

## 2. Why This Problem Deserves a Company Now

The AI compute buildout has created an acute, time-sensitive infrastructure problem. Every major cloud provider (AWS, Azure, GCP) and GPU cloud operator (CoreWeave, Lambda, Crusoe) is capacity-constrained. Alternative cooling architectures -- immersion cooling, direct liquid cooling, and now ocean/seawater cooling -- are moving from experimental to production-viable precisely because the cost pressure justifies engineering complexity.

NetworkOcean's thesis is that seawater provides the cheapest, most abundant, and most thermally stable cooling medium on Earth, and that deploying data center infrastructure on or under the ocean is a legitimate engineering approach given that two-thirds of the Earth's surface is water. Microsoft's Project Natick proved the concept technically -- a submarine data center operated for two years on the seafloor with lower failure rates than land-based equivalents. NetworkOcean is commercializing a version of this insight.

The 4-month deployment timeline is a critical differentiator. Land-based data centers take 2-4 years to permit, build, and connect to power grid. A 4-month ocean deployment timeline -- if achievable at scale -- is a transformative competitive advantage for operators who need capacity now.

---

## 3. What Customers Did Before

GPU cloud providers and AI companies needing compute capacity have had three options: (1) buy capacity from hyperscalers at premium prices, (2) build land-based data centers with 2-4 year timelines and significant capital expenditure, or (3) lease from specialty GPU cloud providers (CoreWeave, Lambda) at still-high rates. None of these options address the fundamental cost structure of cooling power-hungry GPU clusters in thermally efficient ways.

For companies specifically interested in sustainable compute, the options were even more limited: renewable-powered land-based data centers (which still require water cooling), or paying premium ESG pricing to certain providers without meaningful efficiency gains.

---

## 4. Product Mechanics

NetworkOcean builds and operates two types of ocean-based compute infrastructure:

**Floating data center barges:** Surface vessels housing liquid-cooled compute racks that draw seawater for cooling. Deployment flexibility -- can be repositioned, scaled, or redeployed as demand shifts.

**Underwater data center capsules:** Submersible pressure vessels housing compute hardware, cooled passively by surrounding seawater. The company is testing a 1 MW capsule in San Francisco Bay. This is the higher-engineering-challenge option with potentially superior thermal properties.

Key metrics claimed:
- 40% lower power usage (Power Usage Effectiveness improvement through seawater cooling eliminating chilling overhead)
- Zero freshwater consumption (versus hundreds of millions of gallons annually for equivalent land-based facilities)
- 4-month deployment time (versus 2-4 years for land-based)

The business model involves building and operating the infrastructure, offering customers colocation (rack space rental), managed compute (GPU reservations), and potentially new buildout partnerships. The ToS describes a cloud computing services offering covering virtual machines, networking, and storage.

---

## 5. Key Wedge and Differentiation

The primary wedge is thermodynamic: seawater is the most efficient cooling medium available at industrial scale. The ocean is at stable temperatures (4-15 degrees C at depth), requires no refrigeration infrastructure, and is essentially infinite in supply. Traditional data centers spend 30-40% of total power consumption on cooling alone (captured in the PUE metric). Eliminating or dramatically reducing cooling power consumption directly translates to cheaper compute for customers.

The secondary wedge is freshwater avoidance. Large data centers consume millions of gallons of freshwater annually for evaporative cooling. This is becoming a regulatory and reputational risk in drought-prone regions. NetworkOcean eliminates freshwater consumption entirely -- a genuine ESG differentiator that is also a regulatory hedge.

The deployment speed advantage (4 months versus 2-4 years for land-based) is potentially the most commercially significant differentiator in the current AI compute shortage. The companies most willing to pay a premium for GPU compute are the same companies that cannot wait 4 years for new data center capacity.

The competitive moat is primarily execution: Microsoft demonstrated the concept technically with Project Natick (2018-2020), but did not commercialize it. NetworkOcean is attempting to build the operational playbook for ocean-based data center deployment and operation -- a capability that takes time and real-world engineering to develop.

---

## 6. Customer Profile

**Primary target:** GPU cloud providers (CoreWeave, Lambda Labs, Crusoe Energy) and AI labs (Mistral, Cohere, Inflection) that need to expand compute capacity quickly and are sensitive to power costs. These customers buy capacity by the megawatt and care deeply about $ per GPU-hour.

**Secondary target:** Hyperscalers (AWS, Azure, GCP) seeking alternative cooling approaches for specific high-density GPU deployments. These are harder to reach (long procurement cycles) but represent enormous scale.

**Tertiary target:** Enterprise AI teams at large companies building on-premise AI infrastructure who need cooling-efficient GPU capacity without building their own data centers.

The ideal early customer is a GPU cloud provider that is already paying high power costs and has immediate capacity needs -- the kind of buyer who would sign a 3-5 year colocation contract in exchange for locked-in compute pricing.

---

## 7. Business Model and Pricing

NetworkOcean operates as a data center infrastructure provider with multiple revenue models:

- **Colocation:** Customers place their own hardware in NetworkOcean ocean infrastructure and pay for space, power, and cooling. Revenue tied to rack-months and power consumed.
- **Managed compute:** NetworkOcean owns the GPU hardware and sells compute capacity (GPU-hours). Higher margin but more capital intensive.
- **New buildout partnerships:** Working with customers or investors to co-develop new ocean data center deployments at specific locations.

Pricing would be competitive with land-based colocation (typically $200-$500 per kW per month) with a premium justified by the lower PUE (more usable compute per dollar of total power). For managed GPU compute, pricing would be competitive with GPU cloud rates.

The capital model is infrastructure-intensive: each 1 MW deployment requires significant upfront capital for the vessel, hardware installation, power connectivity, and undersea cables. This is a capital-raising business -- the ability to secure project finance or infrastructure investors is as important as the technology.

---

## 8. Competitive Landscape

**Traditional colocation:** Equinix, Digital Realty, Iron Mountain -- massive scale, proven operations, but facing the same power and cooling constraints as their hyperscaler customers.

**Liquid cooling innovators:** LiquidStack (immersion cooling), Submer (immersion cooling), GRC (liquid cooling) -- these bring cooling efficiency gains without the ocean deployment complexity, and can be deployed in existing data center shells.

**Offshore and alternative location data centers:** Crusoe Energy (flare gas-powered data centers), Nautilus Data Technologies (floating barge data centers) -- Nautilus is the most direct competitor, operating barge-based liquid-cooled data centers already in commercial operation.

**Microsoft Project Natick:** Proved submarine data center viability but Microsoft chose not to commercialize. Represents both validation and a potential latent threat if Microsoft resurfaces the program.

The key competitive risk is that liquid cooling (immersion or direct) applied to land-based data centers achieves similar PUE improvements without the operational complexity of ocean deployment. NetworkOcean needs to demonstrate that the ocean environment provides cooling advantages that land-based liquid cooling cannot match, or that the deployment speed advantage is large enough to justify the operational complexity.

---

## 9. Expansion Path

**Phase 1 (current):** Prove the 1 MW capsule in San Francisco Bay. Achieve operational reliability metrics that match or exceed land-based equivalents. Secure first commercial colocation customer.

**Phase 2:** Scale to 10-100 MW deployments in coastal locations with favorable regulatory environments and proximity to fiber infrastructure. The US West Coast, Pacific Northwest, and Northern Europe (Norway, Scotland) offer cold seawater and existing subsea cable infrastructure.

**Phase 3:** Develop the operational playbook for rapid deployment, maintenance at depth, and hardware refresh cycles. This operational knowledge is the real moat -- it takes time and experience to develop.

**International expansion:** Many of the largest AI compute clusters are being built in the Middle East (Saudi Arabia, UAE) and Southeast Asia (Singapore, Malaysia). These markets have warm water (less thermodynamically efficient) but are also the most constrained on traditional power and cooling infrastructure.

**Power co-location:** Offshore wind farms generate power where land is expensive and transmission is costly. An ocean data center co-located with offshore wind could eliminate both power transmission costs and cooling costs simultaneously -- a potentially transformative combination.

---

## 10. What Is Missing from Public Data

- Results from the SF Bay 1 MW capsule test: What were the operational reliability numbers? What was the actual power reduction achieved?
- First customer: Is there a signed commercial contract, and if so, with whom and at what scale?
- Capital raised beyond YC: Ocean data centers require project finance, not just VC equity. Has NetworkOcean secured any infrastructure investors or project finance commitments?
- Regulatory status: What permits are required for ocean-based data centers, and what is the regulatory experience in the SF Bay test?
- Maintenance costs: Servicing underwater equipment is expensive. What is the maintenance cost model and what failure rates has the SF Bay test revealed?
- Subsea power and fiber connectivity: How are the ocean capsules connected to power grids and internet backbones? What is the cost and complexity of this infrastructure?
- Team composition: With 4 people, what are the specific engineering disciplines represented and what are the near-term hiring plans?
- Comparison to Nautilus Data Technologies: Nautilus already operates barge-based liquid-cooled data centers commercially. How does NetworkOcean compare?

---

## 11. Founder Interview Questions

1. The SF Bay 1 MW capsule test -- what are the results so far? What is the actual measured PUE, and how does it compare to the 40% power reduction claim? What failure modes have you encountered?

2. Nautilus Data Technologies already operates barge-based liquid-cooled data centers commercially. How does NetworkOcean differentiate from Nautilus, and what advantages does an underwater capsule offer over a floating barge?

3. The 4-month deployment claim is striking. Walk me through the actual deployment process for the SF Bay capsule -- from site selection to first operational compute -- and what the timeline looked like in practice.

4. Ocean data centers are capital-intensive. What is the cost to deploy 1 MW of ocean compute capacity versus 1 MW of traditional data center capacity, and what is the payback period at your target customer pricing?

5. Maintenance at depth is operationally complex and expensive. What is your maintenance model for the underwater capsules -- how often do you need to surface them, what can be serviced in place, and what is the cost structure?

6. The regulatory environment for placing infrastructure in navigable waters and coastal zones is complex. What permits does the SF Bay deployment require, and what is your regulatory strategy for scaling to additional sites?

7. Your website targets the NVL72, GB200, and H100/200. These are the highest-power-density GPU configurations available. What thermal specifications have you validated for these configurations in the underwater environment?

8. Microsoft Project Natick demonstrated the technical concept but Microsoft chose not to commercialize it. What did Microsoft specifically learn that you are building on, and what are you doing differently?

9. Your ToS describes offering virtual machines, networking, and storage -- a full cloud computing service. Are you building the cloud software stack on top of the infrastructure, or is that a temporary positioning? Who is responsible for the cloud software layer?

10. If you had to name the single biggest technical risk to the underwater data center model -- not the commercial risk but the pure engineering/physics risk -- what is it and how are you mitigating it?
