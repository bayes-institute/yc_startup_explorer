# Atmeto — VC Analyst Investment Memo

**YC Batch:** W23 | **Location:** Los Angeles, CA | **Category:** ClimateTech / Energy Storage / ML
**Team:** 2 | **Founded:** 2022 | **Website:** https://www.atmeto.com
**Data Confidence:** Low — website content was minimal; analysis relies primarily on YC profile, founder background, and the energy storage technology domain

---

## Industry Reality and Underlying Pain

The energy transition from fossil fuels to renewables has a well-understood bottleneck: the grid cannot run on solar and wind power alone because neither source is dispatchable. Solar generates power during daylight, wind generates when it blows, but electricity demand does not align with these patterns. The solution is battery energy storage systems (BESS) — large-scale lithium-ion installations that store excess renewable generation and discharge it when demand exceeds supply. The US has deployed gigawatts of BESS capacity and the pipeline continues to grow rapidly, driven by IRA incentives and falling battery costs.

The less-discussed problem is that the algorithms controlling these batteries are poor. The core function of a grid-scale BESS is to decide, at each point in time, whether to charge (absorb grid power into the battery), discharge (send stored energy back to the grid), or hold. This decision is made by a battery management and dispatch algorithm that interacts with energy markets, grid operator signals, weather forecasts, and battery degradation models. The conventional approach uses rule-based or simple optimization algorithms that were designed for a simpler grid environment — lower renewable penetration, more predictable demand curves, slower market signals.

These algorithms systematically underperform because they cannot handle the complexity of modern energy markets. A battery operator in California participates in multiple simultaneous market mechanisms: day-ahead energy markets, real-time energy markets, frequency regulation, and capacity markets. The optimal dispatch strategy across all of these simultaneously, accounting for battery degradation, predicted renewable generation, and price forecasts, is a genuinely complex optimization problem that deterministic rules cannot solve well. The result is that batteries leave significant revenue on the table — capacity that exists physically sits idle because the algorithm does not know when to use it.

## Why This Problem Deserves a Company Now

Reinforcement learning and modern machine learning have matured to the point where they can be applied to battery dispatch optimization with genuinely superior results compared to rule-based or classical optimization approaches. The success of DeepMind's AlphaGo and its successors demonstrated that RL can outperform human-designed heuristics in complex sequential decision problems. Energy storage dispatch is exactly this type of problem: a sequential decision-making task where the optimal action at each time step depends on uncertain future states (prices, renewable generation, demand).

The policy environment is also creating urgency. The IRA's production tax credits for battery storage have accelerated BESS deployment significantly, meaning there are rapidly more batteries being deployed that could benefit from better dispatch algorithms. The proliferation of co-located solar-plus-storage projects creates an especially complex optimization problem — the dispatch algorithm must simultaneously optimize solar curtailment decisions, battery charge/discharge, and market participation.

## What Customers Did Before

Grid-scale battery operators have historically used vendor-supplied battery management systems (BMS) from the battery manufacturer (LG, Samsung SDI, CATL, Tesla) that include basic dispatch logic. For more sophisticated market participation, operators have used energy management systems (EMS) from companies like AutoGrid, Stem, or Enbala — which use analytics and rule-based optimization. The most sophisticated operators hire quant teams to build proprietary algorithms, similar to how hedge funds approach market making. None of these approaches applies reinforcement learning — the most sophisticated ML technique for sequential decision problems — to the dispatch optimization problem at scale.

## Product Mechanics

Based on the YC description and founder background, Atmeto builds reinforcement learning algorithms for battery dispatch optimization. The RL agent learns to make charge/discharge decisions by repeatedly interacting with the energy market environment — either in simulation or on real deployed batteries — and receiving reward signals based on revenue generated minus degradation costs. Over time, the agent learns policies that outperform static rules by exploiting market patterns that are difficult to encode explicitly.

The specific technical advantage comes from the founder's background: Jack O'Grady built battery data science from the ground up at Rivian and focused on applied RL for battery optimization in the R1T and R1S vehicles. This is domain-specific RL expertise applied to grid storage — the combination of energy systems knowledge and RL engineering that is rare even in research settings.

The website is sparse — a short mission statement and investor list — suggesting the company is focused on technical development and direct customer engagement rather than marketing. Investors include Collab Fund (climate-focused), Pioneer Fund, and Tango.vc, which validates the investment thesis.

## Key Wedge and Differentiation

The key differentiation is applying RL to a domain where conventional algorithms are genuinely inferior and where the performance gap has direct economic consequences measurable in dollars per MWh. Unlike many ML applications where the improvement over existing methods is incremental, battery dispatch optimization is a case where the problem complexity fundamentally exceeds what deterministic rules can handle well — particularly as renewable penetration increases and market dynamics become more volatile.

Jack O'Grady's background at Rivian gives him domain-specific data science and RL expertise applied to batteries that is unusual. Most RL researchers come from gaming and robotics contexts; Atmeto's founder brings both the energy systems context and the RL engineering expertise.

## Customer Profile

The primary customers are grid-scale BESS operators: independent power producers (IPPs) who own large battery projects, utilities with battery storage in their portfolios, and renewable energy developers who co-locate storage with solar or wind projects. The buyer is the operations or asset management team at these organizations, with the CFO involved because the value proposition is direct revenue improvement. The customer geography is initially US (California and Texas markets where battery storage economics are strongest) with international expansion possible given the global deployment of BESS.

## Business Model and Pricing

Pricing is not publicly disclosed. The most logical model for an algorithmic dispatch optimization product is revenue sharing — Atmeto charges a percentage of the incremental revenue generated above what the customer's existing algorithm would have produced. This aligns incentives perfectly and eliminates pricing friction because the customer only pays if Atmeto performs. An alternative model is a fixed SaaS subscription based on installed megawatt-hours, which provides more predictable revenue for Atmeto but less direct alignment with performance. (Inference.) Revenue sharing is common in adjacent energy optimization markets and would likely resonate with risk-averse utility and IPP procurement teams.

## Competitive Landscape

The energy storage optimization market includes established players like Stem Inc (public company, stock symbol STEM), AutoGrid (now part of EDF's digital grid division), and Enbala (acquired by Generac). These companies use analytics and optimization but do not specifically apply RL at the sophistication that Atmeto claims. Tesla's software for Megapack deployments includes dispatch optimization, creating a vertically integrated competitor for customers using Tesla hardware. Upside Energy (UK) and Modo Energy apply analytics to energy storage but with different technical approaches.

The specific RL-based approach to dispatch optimization is not widely commercialized, creating a genuine technical differentiation window. The risk is that established players like Stem or AutoGrid invest in RL-based algorithms internally, given that the academic literature is increasingly clear that RL outperforms classical methods for sequential energy market optimization.

## Expansion Path

The natural expansion path is broadening from battery dispatch to the full energy asset optimization stack — virtual power plants (aggregations of distributed batteries and demand-response assets), EV fleet charging optimization, and demand response programs. Each of these is a sequential decision-making problem where RL provides advantages. Geographic expansion to European and Australian energy markets, which have high renewable penetration and active battery storage markets, is also a logical next step.

## What Is Missing from Public Data

The website is almost entirely empty — mission statement and investor logos only. There is no disclosed customer list, no performance data (revenue improvement percentages achieved), no information on battery fleet size currently under management, and no product documentation. The team is listed as 2 people, which is very small for a company targeting utility-scale battery operators with direct revenue implications. It is unclear whether Atmeto is in production deployment with real battery assets or still in research and simulation. The renamed company (from Keeling Labs to Atmeto) and the sparse web presence suggest early-stage operation with limited marketing investment.

## Founder Interview Questions

1. Is the Atmeto RL algorithm currently deployed on live battery assets generating real revenue for customers, or is it still in simulation and testing phase?

2. What is the revenue improvement you have demonstrated above baseline algorithms — in percentage terms and in absolute dollars per MWh — and over what time period was that measured?

3. Given the safety-critical nature of battery dispatch (overdischarge, thermal management, degradation), how do you handle the exploration-exploitation tradeoff in RL training on live assets without causing hardware damage?

4. What is your target customer size — are you pursuing the 10-50 MW projects that independent power producers typically develop, or the 100+ MW projects deployed by utilities?

5. Revenue sharing creates alignment but also makes Atmeto's revenue volatile — how are you thinking about the business model as you scale, and is there a transition toward fixed subscription pricing at some point?

6. The energy market signal data (CAISO, ERCOT, PJM) that the RL model trains on is publicly available — what proprietary data advantages does Atmeto build over time that makes the model progressively harder to replicate?

7. Battery degradation is a complex function of charge cycles, temperature, and depth of discharge — how does the Atmeto algorithm model degradation, and does it explicitly trade off short-term revenue optimization against long-term asset life?

8. Tesla's Megapack software includes dispatch optimization, and Tesla has a large installed base — how do you approach customers who are locked into Tesla software as part of their hardware purchase?

9. What does the sales cycle look like for a utility or IPP customer — from first conversation to deployed algorithm — and who is the procurement decision-maker?

10. The IRA has dramatically accelerated US BESS deployment — which markets (California, Texas, etc.) are seeing the most demand for your product and why?
