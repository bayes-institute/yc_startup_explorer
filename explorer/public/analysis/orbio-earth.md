# Investment Memo: Orbio Earth

**Batch:** YC S23
**Category:** Climate Tech / Earth Observation / Data Analytics
**Stage:** Seed (TechCrunch seed round coverage, March 2024)
**Team Size:** 6
**Founded:** 2021
**Website:** https://www.orbio.earth/

---

## 1. Industry Reality and Underlying Pain

The global oil and gas industry emits approximately 80 million tonnes of methane annually. Methane is roughly 80 times more potent than CO2 over a 20-year horizon, making it the highest-leverage near-term lever for climate impact. The structural problem is that the industry has almost no credible mechanism to measure what it actually emits.

Operators calculate methane emissions using Excel-based emission factors -- generic multipliers derived from outdated engineering assumptions applied to equipment counts. These factors systematically underestimate actual emissions by approximately 70%, per multiple peer-reviewed studies. When a valve fails, a tank overflows, or a compressor leaks, emission factors have no mechanism to detect the event. The gap between reported and actual emissions is not a rounding error; it is a structural blind spot of enormous financial consequence.

Financial institutions that invest in or lend to oil and gas companies have built their ESG models, risk frameworks, and regulatory filings on this corrupted data. The incoming wave of methane-specific regulations -- the US Inflation Reduction Act methane fee and EU methane regulation requiring facility-level monitoring -- is set to translate this measurement gap into direct financial liability. Companies that have been underreporting will face unexpected fees, stranded assets, and regulatory penalties. Investors exposed to those companies will absorb the losses.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged in the 2022-2025 window to make satellite-based methane monitoring both technically feasible and commercially urgent.

First, the satellite constellation matured. ESA Sentinel-5P, the TROPOMI instrument, and commercial observation satellites created sufficient temporal and spatial resolution to detect facility-level methane plumes from orbit. Methane has distinctive spectroscopic absorption signatures extractable from multispectral imagery with the right ML stack. What was impossible at global scale three years ago is now achievable across 12 million oil and gas facilities every few days.

Second, regulation moved from possibility to certainty. The IRA methane fee became law in August 2022, creating a direct tax on excess methane emissions beginning in 2024. The EU methane regulation, finalized in 2024, requires importers and producers to measure and verify emissions at facility level. Compliance is no longer voluntary, and the cost of non-compliance is measurable in dollars.

Third, financial sector demand for non-financial risk data crossed an inflection point. ESG integration is standard at major asset managers, and methane exposure became a specific line item in energy portfolio risk assessments -- not a generic climate sentiment score.

---

## 3. What Customers Did Before

Before Orbio, financial companies investing in oil and gas had three imperfect options.

Operator self-reporting: Companies publish annual sustainability reports with emission inventories based on the same inaccurate emission factors -- systematically underestimated and audited by third parties lacking the technical expertise to challenge the methodology.

Aerial surveys: Aircraft carrying methane sensors measure facility-level emissions directly, but at approximately $5,000 per flight, limited to where you fly, and covering most facilities only once every one to three years -- missing most emissions events by design.

Early satellite competitors: Companies like Kayrros and GHGSat offered satellite-derived methane data, but coverage, update frequency, and accuracy were historically insufficient for asset-level financial risk analysis. Multi-billion dollar players like Maxar had satellite assets but lacked specialized ML for methane extraction.

The net result: institutional investors in energy have been flying blind on one of their most material emerging regulatory risks.

---

## 4. Product Mechanics

Orbio core product is a data platform delivering continuous, asset-level methane emissions intelligence for every oil and gas facility on Earth.

The technical pipeline: Orbio ingests imagery from existing public satellites (Sentinel-5P and others) on a recurring schedule. Proprietary ML models extract methane concentration signals from multispectral data, compensating for atmospheric interference, terrain, and cloud cover. The output is a facility-level emissions timeseries across 12 million global oil and gas sites.

Real-time super-emitter detection: The system identifies emission events at 10-100x a facility baseline and flags them within the platform update cycle. This enables rapid operator intervention before IRA fee exposure compounds and changes the actuarial calculus for insurers underwriting those assets.

Super-emitter duration tracking: Orbio proves how long a super-emitter event lasted by reconstructing its historical timeline from satellite overpass data. A 72-hour event carries very different regulatory fine exposure than a 30-day event -- this is legally material.

Root cause analysis: The platform attributes emissions to specific equipment types or failure modes at a facility, moving from detection toward actionable operational guidance for the operator.

The Stanford University peer-reviewed study in Summer 2023 ranked Orbio number one in both accuracy and sensitivity among all tested approaches, beating Maxar and a field of multi-billion dollar competitors. This external validation is significant and rare for an early-stage company.

---

## 5. Key Wedge and Differentiation

Orbio primary wedge is technical superiority at the accuracy layer, validated by an independent third party (Stanford) at the moment the market is beginning to demand credible data.

Global continuous coverage at asset level: Orbio ML extracts facility-level signals from existing public satellite infrastructure, making global monitoring economically viable without launching proprietary hardware. Most competitors either have high accuracy over limited geography or broad coverage with insufficient resolution.

Stanford ranking as a sales asset: In a data market where trust is the core product, a peer-reviewed number one accuracy ranking from a top university creates durable credibility with financial sector buyers who are themselves accountable to LPs and regulators for data quality.

Financial sector go-to-market: Selling to financial companies first is the higher-margin, faster-cycle path. Portfolio managers at large energy funds have the willingness to pay and budget authority to purchase proprietary data without a six-month procurement process.

Regulatory timing advantage: Data contracts established before mandatory reporting begins lock in multi-year agreements. Orbio is positioned to be the data infrastructure layer underneath an entire industry compliance workflow.

---

## 6. Customer Profile

Primary (current): Financial institutions with material oil and gas exposure -- energy-focused hedge funds, private equity firms with midstream or upstream assets, institutional asset managers running ESG screens, commodity trading firms, and insurers underwriting oil and gas operations. These buyers have existing budget for market data (Bloomberg, Wood Mackenzie) and a clear financial motivation to understand regulatory risk in their portfolios.

Secondary (emerging): Oil and gas operators. The IRA methane fee creates a direct financial incentive for operators to know their emissions before regulators do. An operator with 500 wells across the Permian Basin who identifies super-emitters early can intervene and reduce fee liability. Operators are slower to buy due to longer procurement cycles, but contract values are potentially larger.

Tertiary (future): Regulatory agencies, environmental NGOs, and carbon market verifiers needing independent third-party emissions data. These customers validate data quality but are lower-value commercially.

---

## 7. Business Model and Pricing

Orbio sells data subscriptions to financial and energy companies. Specific pricing is not disclosed publicly, but the comparable market is energy data where Wood Mackenzie and S&P Global Commodity Insights sell $50,000-$500,000 annual licenses to similar buyer types.

The unit economics should be favorable at scale: once the satellite data processing pipeline is built, the marginal cost of serving an additional financial client is low. Hard costs are cloud compute for ML inference, satellite data licensing fees, and data science headcount. Revenue model likely includes a base platform license tiered by geography or number of facilities monitored, with add-ons for real-time super-emitter alerts, root cause analysis modules, and custom API access.

---

## 8. Competitive Landscape

Kayrros (Paris, circa 2016): The most direct competitor. French satellite analytics company focused on oil and gas methane detection with substantial capital raised and established financial sector relationships. Orbio claims superior accuracy per the Stanford study.

GHGSat (Montreal, 2011): Operates proprietary satellites for greenhouse gas monitoring. Higher resolution on specific sites but limited coverage -- cannot continuously monitor all 12 million global facilities. Sells primarily to operators.

Maxar Technologies: Has satellite assets but has not built specialized ML for methane extraction. The Stanford study noted Orbio outperformed Maxar on accuracy. Maxar primary business is commercial imagery and government contracts.

Carbon Mapper: NGO-affiliated initiative (Planet Labs partnership, NASA JPL involvement). Strong scientific credibility but nonprofit business model limits commercial velocity.

MethaneSAT (EDF): Environmental Defense Fund satellite monitoring initiative. Scientific rather than commercial focus.

The structural dynamic: most serious competitors are either non-commercial, geographically limited, or operating at resolution insufficient for asset-level financial analysis.

---

## 9. Expansion Path

Near-term (2024-2026): Expand European financial sector customer base ahead of EU methane regulation enforcement. Deepen operator relationships as IRA fee liability becomes measurable. Build the super-emitter alert product into a real-time SaaS subscription with API integration for risk platforms (Bloomberg, FactSet, MSCI ESG).

Medium-term (2025-2028): Extend monitoring to midstream pipeline networks and LNG terminals. Add emission types beyond methane -- NOx, VOCs -- to become a broader industrial emissions intelligence platform. Expand geographically into the Middle East and Southeast Asia.

Long-term: Agriculture (livestock, rice paddies), coal mining, landfills, and wastewater treatment all emit methane detectable from the same satellite data and ML stack. The financial sector customer relationship expands into climate risk advisory, carbon credit verification, and supply chain emissions tracking.

---

## 10. What Is Missing from Public Data

Revenue and customer count: No disclosed ARR, customer names, or contract values. TechCrunch confirmed a seed round in March 2024 without disclosing the amount or valuation.

Seed round details: Round size, lead investor, valuation, and cap table are not public.

Pricing structure: No published pricing. Average contract value is critical to assess whether the required sales motion is enterprise, self-serve, or consulting-led.

Update frequency: Exactly how often each facility is monitored is not specified publicly. The difference between a 3-day and 14-day overpass cycle has completely different commercial and regulatory utility.

Operator penetration: It is unclear whether any oil and gas operators (as distinct from financial clients) have signed contracts, which would validate the regulatory compliance use case.

Satellite dependency risk: Orbio relies on public satellites. Any degradation in EU satellite program funding or orbital issues would affect data availability.

Data audit trail: For regulatory use cases, the chain of custody from raw satellite data to delivered emission measurement is legally significant.

---

## 11. Founder Interview Questions

1. The Stanford study validated your accuracy in Summer 2023. Now roughly two years later, what has your head-to-head accuracy performance looked like in real-world deployments against Kayrros and GHGSat, and what is your technical moat as competitors invest in closing the gap?

2. You positioned yourselves initially as a financial sector data business rather than selling directly to operators. How many paying financial clients do you have today, what does a typical contract look like in size and scope, and at what ARR level do you plan to aggressively target operator compliance budgets?

3. The IRA methane fee went into effect for large operators in 2024. How has this regulatory trigger changed your sales cycle and inbound interest, and have you seen operators begin purchasing specifically to manage fee liability?

4. You monitor 12 million global oil and gas facilities using public satellite infrastructure. What is your current overpass frequency per facility, and what is the technological or economic barrier to achieving daily monitoring for all assets?

5. Your business model relies on data subscriptions, but satellite-derived data businesses historically face commoditization pressure as the underlying data proliferates. What is your defensible moat beyond accuracy -- proprietary algorithms, data network effects, customer lock-in through integration, or something else?

6. The EU methane regulation and IRA methane fee are the primary regulatory drivers. Which specific provisions are creating the most urgent purchase behavior, and how exposed is your growth plan to regulatory rollback risk in a potential US administration change?

7. With a team of 6, how are you allocating between ML research, data engineering, and commercial go-to-market? What are the next three hires, and what does the team look like at $5M ARR?

8. What percentage of the 12 million global facilities are currently covered at actionable resolution, and what is the roadmap to comprehensive global coverage?

9. Climate tech data companies often encounter a willingness-to-pay gap where customers agree the data is valuable but expect NGO or government pricing. How price-sensitive are your financial sector buyers, and what pushback do you encounter most often in the sales process?

10. Beyond methane, what is the 5-year vision? Do you see Orbio as a methane specialist that expands within oil and gas, or as a general industrial emissions intelligence platform extending into agriculture, coal, and landfills?
