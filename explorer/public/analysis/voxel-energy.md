# Investment Memo: Voxel Energy (YC W26)

**Company:** Voxel Energy
**Batch:** Winter 2026
**Stage:** Early-stage, seed
**Location:** Undisclosed
**Team Size:** 3
**Website:** https://voxelenergy.com
**YC Partner:** Jon Xu

---

## 1. Industry Reality and Underlying Pain

The AI infrastructure buildout of the 2020s has run into a physical constraint that no amount of software engineering can solve: power. Data centers require reliable, high-density electrical power, and the US electrical grid -- built over decades for a different load profile -- cannot deliver it fast enough. Utility interconnection queues have stretched to 5-10 years in many regions. The wait time between a hyperscaler or colocation operator signing a lease and receiving grid power is now the primary bottleneck in AI compute deployment.

This is not a regulatory or policy problem in the short run -- it is a physical infrastructure problem. Substations take 18-36 months to build. Transmission lines take 7-10 years to permit and construct. The demand for AI compute is growing faster than the grid can respond. Every month of interconnection delay represents tens of millions of dollars of lost revenue for data center operators and their customers.

The secondary problem is cost. Traditional grid-connected data centers pay retail or commercial electricity rates, incur demand charges, and are subject to rate increases. For an AI training cluster consuming 10-100 MW of power continuously, electricity is one of the largest operating cost items.

---

## 2. Why This Problem Deserves a Company Now

**Interconnection queue crisis is acute and worsening.** FERC data shows the US interconnection queue surpassed 2,600 GW of proposed capacity in 2024. Average wait times have more than doubled in the past five years. This is not a temporary backlog -- it reflects a structural mismatch between grid infrastructure investment and demand growth driven by AI.

**Second-life EV battery supply is reaching scale.** The first wave of mass-market EVs (Nissan Leaf, early Tesla Model S, Chevy Bolt) is now reaching end-of-first-life. These batteries retain 70-80% of their original capacity and are mechanically sound but no longer suitable for automotive use. Supply is growing rapidly -- BloombergNEF projects millions of EV battery packs reaching end-of-automotive-life annually by 2030. This creates a large and growing source of low-cost energy storage that is currently underutilized.

**Solar economics have reached parity.** Utility-scale solar LCOE is now below $0.03/kWh in many US markets. Combined with second-life battery storage, on-site power generation can be cost-competitive with grid power while eliminating the interconnection wait entirely.

**AI compute demand is the forcing function.** The hyperscalers and their customers need power NOW, not in 5-7 years. Any solution that compresses time-to-power has an urgent, paying buyer with substantial willingness to pay.

---

## 3. What Customers Did Before

Data center operators facing interconnection delays had limited options:

1. **Wait for grid interconnection:** The default path. Accept the 5-10 year queue, pay deposits, and lose revenue during the delay period. For speculative developers, this means building nothing until power is confirmed.

2. **Natural gas generators:** Diesel or natural gas backup generators can provide temporary or permanent power, but are expensive (fuel costs are high), environmentally problematic (carbon emissions, air quality permits), and face their own permitting challenges. Many jurisdictions are restricting new natural gas installations.

3. **Nuclear partnerships:** A handful of hyperscalers (Microsoft, Amazon) have announced deals to co-locate near nuclear plants or restart decommissioned nuclear facilities. These are multi-year, multi-billion-dollar arrangements available only to the largest players.

4. **Geographic arbitrage:** Site data centers in regions with shorter interconnection queues (Texas ERCOT, certain rural areas). This works but limits geographic flexibility and often places compute far from end users.

5. **Pre-purchase PPAs from renewables:** Long-term power purchase agreements from wind or solar farms -- but these still require grid interconnection at the data center end.

None of these paths offers rapid deployment of clean, cost-competitive power at the point of compute need.

---

## 4. Product Mechanics

Voxel Energy builds vertically integrated, off-grid power systems for data centers using two primary technology components:

**Second-life EV batteries for energy storage:** Rather than purchasing purpose-built grid-scale battery systems (BESS), Voxel sources and repurposes EV battery packs at end-of-automotive-life. These batteries are acquired at a significant discount to new cells (typically 20-40% of new cell cost), tested and graded, then integrated into Voxel's energy storage systems. The DC architecture of EV batteries is preserved, avoiding the costly AC conversion that traditional BESS systems require.

**DC microgrid architecture:** The key technical innovation is a native DC microgrid that connects solar generation, battery storage, and data center compute loads without unnecessary AC conversion stages. Traditional power systems convert DC solar output to AC for grid connection, then back to DC for server power supplies -- each conversion losing 5-10% of energy. Voxel's DC-native architecture eliminates these conversion losses, improving overall system efficiency and reducing system cost.

**Solar generation on-site:** Voxel selects sites with good solar resources, designs the solar array sized to the data center load profile, and integrates it with the battery storage system to provide 24/7 power availability despite the intermittency of solar generation.

**Prefabricated and modular systems:** Components are manufactured and assembled in parallel with permitting and site preparation, dramatically compressing the deployment timeline. This is the analog of the production-hell insight from the Tesla Model 3 ramp -- parallel rather than sequential processes.

The result: a data center that is energized months after site selection, with no utility interconnection required, powered by low-cost solar and second-life batteries.

---

## 5. Key Wedge and Differentiation

**Time-to-power as the primary value proposition.** In a market where interconnection delays measure in years, a solution that delivers power in months has enormous economic value. The willingness-to-pay for accelerated power is high -- every month of delay at a 10 MW data center represents millions of dollars of lost revenue.

**Second-life battery cost advantage.** Using repurposed EV batteries rather than new cells creates a structural cost advantage that competitors using standard BESS systems cannot easily replicate. As EV battery supply grows (and it will, dramatically, over the next decade), this cost advantage becomes more pronounced.

**DC-native architecture efficiency.** The elimination of AC conversion stages improves round-trip efficiency of the storage system and reduces hardware cost. This is an engineering advantage that is not easily copied without fundamental redesign of the power system architecture.

**Vertical integration.** Voxel controls the full system -- site selection, power system design, battery sourcing, integration, and deployment. This is harder to build than a single-component solution but creates a more defensible position and allows optimization across the full system.

**Founder operational credibility.** Casey Spencer's role in Tesla's Model 3 production hell -- actually building cars on ad-hoc assembly lines -- is exactly the kind of operational experience needed to execute complex hardware manufacturing at pace. Max Pfeiffer built Maxwell Vehicles from scratch with second-life EV batteries and achieved profitability without VC funding (Forbes 30 Under 30). Evan Schmidt has data center construction experience. This team has done this before in adjacent domains.

---

## 6. Customer Profile

**Primary buyer:** Data center developers and operators who need power quickly and cannot wait for utility interconnection. This includes:

- Hyperscale cloud providers (AWS, Microsoft Azure, Google Cloud) building new regions or expanding existing capacity
- AI-focused colocation providers (CoreWeave, Lambda Labs, Crusoe Energy) with urgent compute deployment timelines
- Enterprise private data center builders who have secured tenant commitments but cannot get power
- Speculative data center developers in markets with severe interconnection congestion (Northern Virginia, Silicon Valley, Austin, Phoenix)

**Secondary buyer:** AI companies or enterprises that want to build dedicated compute infrastructure for specific AI workloads and are willing to co-invest in the power solution to control their own destiny.

**Key buyer motivation:** The economic case is straightforward -- interconnection delay costs money. A buyer willing to pay a premium for Voxel's system over grid power needs only to calculate the value of the months of revenue generation that Voxel enables.

---

## 7. Business Model and Pricing

Based on the product and market, several revenue models are plausible:

**Build-own-operate (BOO):** Voxel builds and owns the power infrastructure, selling electricity to the data center operator under a long-term power purchase agreement (PPA) at a fixed rate. This is capital-intensive but creates recurring revenue with long contract terms (10-20 years). The PPA rate needs to be competitive with grid power ($0.04-0.08/kWh for commercial/industrial) while generating acceptable returns on capital.

**Engineering, procurement and construction (EPC):** Voxel designs and builds the power system for a fee, then hands it over to the data center operator to own and operate. Less capital-intensive, but also less recurring and potentially less defensible.

**Hybrid:** Build and operate initially (generating data and operational track record), then potentially sell or recapitalize mature assets to infrastructure investors, recycling capital into new deployments.

The capital intensity of this model requires either significant equity funding, debt financing (infrastructure debt or project finance), or large customer prepayments. The business model that works at a 1 MW pilot looks very different from the one that works at a 100 MW deployment.

---

## 8. Competitive Landscape

**Direct competitors (off-grid/behind-the-meter data center power):**
- **Crusoe Energy:** Pioneers of "stranded energy" data centers, originally using flared natural gas from oil fields. Has expanded to other modalities. Different primary fuel source but same underlying insight (bypass grid).
- **Applied Digital:** Data center developer with focus on low-cost power markets, often in renewable-rich areas. Grid-connected but grid-opportunistic.
- **Giga Energy:** Modular data centers using stranded natural gas. Competes on speed and cost but with fossil fuel.

**Adjacent competitors (grid-scale storage):**
- **Fluence, Powin, Form Energy:** Grid-scale BESS suppliers. Could theoretically supply storage to data center operators directly, but do not offer the full integrated solution.
- **Second-life battery aggregators:** Moment Energy, B2U Storage Solutions, Aceleron -- companies aggregating and repurposing EV batteries for grid storage. Potential competitors in battery supply chain or potential partners.

**The real competitive threat** is the hyperscalers themselves. If Microsoft or Google decides to build in-house power infrastructure teams capable of doing what Voxel does, they have the capital and engineering talent to do so. Voxel's best defense is becoming the trusted operator before the hyperscalers internalize the capability.

---

## 9. Expansion Path

**Near-term (0-24 months):** Prove the technical model with a first deployment -- a 1-5 MW off-grid data center running AI compute workloads. The YC Product Showcase win suggests early validation. Secure a second customer before the first deployment is complete to demonstrate repeatability.

**Medium-term (2-5 years):** Scale to 10-100 MW deployments. Develop standardized system designs and supply chain relationships for second-life batteries at volume. Build a project finance track record that enables infrastructure debt financing, dramatically reducing the cost of capital.

**Geographic expansion:** Initially US-focused (where interconnection queues are worst and AI capital deployment is highest), then international markets with similar dynamics (UK, Germany, Japan, Australia).

**Vertical integration of battery supply:** As second-life battery volume grows, Voxel could develop its own battery testing, grading, and refurbishment capability rather than sourcing pre-processed packs. This would reduce costs further and create a more proprietary supply chain.

**Adjacencies:** Once the power infrastructure is in place, Voxel could offer additional services -- cooling, network, facility management -- moving up the data center stack toward a full "power included" colocation product.

---

## 10. What Is Missing from Public Data

- **First deployment status:** Has Voxel completed any deployment, even at pilot scale? The YC launch (January 2026) and the company's founding (2025) suggest this is very early.
- **Battery sourcing agreements:** The second-life battery supply chain requires relationships with automotive OEMs, battery recyclers, or fleet operators. What agreements does Voxel have in place, and at what cost?
- **System cost and economics:** What is Voxel's all-in cost per kW of installed capacity, and how does this compare to grid-connected data center power infrastructure?
- **Regulatory and permitting:** Off-grid power systems still require permits (electrical, structural, environmental). What has Voxel learned about permitting timelines?
- **Capital requirements:** How much capital does it take to build a first commercial deployment, and what is Voxel's current funding position?
- **Customer pipeline:** Are any hyperscalers or AI compute operators in active conversations? Letters of intent or signed contracts would dramatically de-risk the investment thesis.
- **Technical validation of DC architecture:** The DC microgrid claim is central to the efficiency and cost advantage. Has this been independently validated at any scale?

---

## 11. Founder Interview Questions

1. You have three founders -- one with Tesla hardware/manufacturing experience, one with EV business and second-life battery experience, and one with data center construction experience. That is a well-matched team for this problem. Who is CEO, who owns which domain, and how do you make decisions when you disagree?

2. Walk me through the economics of a hypothetical 10 MW deployment: land cost, solar installation cost, battery sourcing and integration cost, civil/electrical construction, and what you would charge the customer. What is the IRR on that project and at what power price?

3. Second-life battery sourcing is central to your cost advantage. What is your current access to supply -- are you buying from recyclers, OEMs, fleet operators? What does the supply chain look like at 100 MW of storage capacity?

4. The DC microgrid architecture is your key technical claim. Has it been validated in a working system at any scale, or is this still a design that exists on paper? What are the hardest unsolved engineering problems remaining?

5. Crusoe Energy built a successful business on stranded natural gas as the off-grid power source before pivoting to broader applications. What have you learned from their trajectory, and what mistakes of theirs are you deliberately avoiding?

6. What is your go-to-market path to a first paying customer? Are you building speculatively and selling the output, or do you have a customer commitment before you break ground? How are you thinking about the chicken-and-egg problem of needing a track record to get customers but needing customers to build a track record?

7. The hyperscalers (AWS, Microsoft, Google) have the engineering talent and capital to build in-house what you are building. What is the moat that prevents them from doing so, and how do you make yourself a supplier rather than a target for internalization?

8. What regulatory or environmental permits does your system require, and how long does the permitting process take? The value proposition depends on being faster than grid interconnection -- what is the realistic deployment timeline from site selection to energization?

9. How are you thinking about the capital structure for scaling? Project finance, corporate equity, customer prepayments? At what scale does infrastructure debt become available, and what returns do infrastructure investors require?

10. If solar-plus-storage becomes commodity enough that large integrators (Fluence, Sunrun, utility-scale EPC firms) can do what you do without the second-life battery specialization, what remains proprietary? What is the defensible core of Voxel five years from now?
