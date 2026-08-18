# Metreecs -- Investment Memo

**Batch:** F24 | **Founded:** 2024 | **Location:** Paris, France (+ San Francisco) | **Team:** 6
**Website:** metreecs.com | **YC Partner:** Nicolas Dessaigne

---

## 1. Industry Reality and Underlying Pain

Inventory is the single largest working capital line item for most retailers, often representing 30-50% of total assets. Getting inventory right -- having the right product in the right place at the right time in the right quantity -- is the central operational challenge of retail. Despite this centrality, inventory planning in retail remains shockingly manual and inaccurate.

The two failure modes are mirror images of each other and both are costly:

**Overstock:** A buyer purchases 5,000 units of a product based on a gut-feel forecast, the product sells 2,000 units, and the remaining 3,000 units sit in a warehouse accruing holding costs, tying up capital, and eventually requiring markdown at a loss. In apparel, end-of-season markdowns routinely exceed 30% of original price. The fashion industry alone destroys an estimated $500B in unsold inventory globally per year.

**Stockout:** A product that is selling well runs out of inventory because the reorder point was set too low, or the replenishment lead time from a supplier was underestimated. A stockout costs the immediate lost sale (often $50-$500 per transaction) plus longer-term brand damage as customers who cannot find what they want go to a competitor.

The underlying cause of both failure modes is the same: demand forecasting is hard, and the methods most retailers use are inadequate. The typical mid-market retailer is running demand forecasts in Excel, using simple moving averages or linear regression on historical sales data, adjusted manually by a planner who is applying tribal knowledge about seasonal patterns, promotional lifts, and competitive dynamics.

---

## 2. Why This Problem Deserves a Company Now

Demand forecasting as a field is not new -- operations research and statistical forecasting have existed in academia since the mid-20th century. What has changed is the availability of data and the capability of models to process it:

1. **Data availability:** Retailers now generate enormous amounts of structured operational data (POS data, inventory movements, supplier lead times) and have access to unprecedented external signal data (social media engagement with products, search trend data, weather, competitor pricing scraped in real time).

2. **Model capability:** Modern machine learning -- gradient boosted trees, neural networks, and temporal fusion transformers -- significantly outperforms classical statistical methods on intermittent, sparse, and non-stationary demand signals. These models can handle hundreds of correlated SKUs, incorporate categorical features (product attributes, store characteristics), and adapt to distribution shift faster than ARIMA or Holt-Winters.

3. **Cloud infrastructure:** Retraining large forecasting models daily across thousands of SKUs is now economically feasible on cloud compute in a way that was not true even 5 years ago.

Metreecs claims 92% forecast accuracy and 78% reduction in stockouts -- metrics that, if real, represent a substantial improvement over the 60-70% accuracy typical of manual planning. The timing is right because the models to achieve this performance now exist, the data to train them is available, and a generation of mid-market retailers are sophisticated enough to adopt AI tooling but too small to build it in-house.

---

## 3. What Customers Did Before

Before Metreecs, the mid-market retailer planning process typically looked like:

1. **Excel-based demand forecasting:** A planner downloads POS data from the ERP or POS system, builds a seasonal average or regression model in Excel, adjusts manually for promotions and events, and produces a 12-week forward forecast. This takes 1-2 days per planning cycle.
2. **Static reorder points in the ERP:** Most ERPs allow configuration of reorder points (min/max stock levels), but these are set manually, rarely updated, and do not account for seasonality or lead time variability.
3. **Buyer intuition:** Senior buyers at established retailers use years of category experience to override statistical forecasts. This produces inconsistent, non-auditable decisions that are hard to improve systematically.
4. **Expensive enterprise software:** Large retailers (Walmart, Zara, H&M) have invested tens of millions in proprietary demand planning software (Blue Yonder, o9 Solutions, Kinaxis). These platforms require 6-18 month implementations, data science teams to maintain, and cost $500K-$5M annually -- not accessible to the mid-market.

The mid-market retailer (50-500 stores, or $10M-$500M online GMV) is systematically underserved: too big for pure manual planning, too small for enterprise-grade tools.

---

## 4. Product Mechanics

Metreecs operates as an AI supply chain platform with four interconnected modules:

**AI Forecasting:** Generates demand forecasts at the SKU/location/day level. Claims 92% accuracy. Incorporates seasonality, promotions, and market signals automatically. The CTO background in financial forecasting models (Ecole Polytechnique + Columbia) suggests sophisticated time-series modeling, likely gradient boosting or deep learning approaches.

**Inventory Optimization:** Translates demand forecasts into inventory decisions. Sub-modules include:
- *Digital Twins:* Simulation models of the retailer supply chain to test inventory policies before implementing them.
- *Replenishment:* Automated reorder recommendations based on current inventory levels, forecasted demand, and supplier lead times.
- *Rebalancing:* Recommendations for moving inventory between locations when one location is overstocked and another is stocked out.
- *Reordering:* Optimized purchase order generation for suppliers.

**Demand Planning:** Extends the AI forecast into planning workflows including demand planning, supply planning, buying simulation, and tactical simulation. The buying simulation allows a retail buyer to model what happens to their inventory position before committing.

**AI Agents:** Autonomous agents that monitor inventory, trigger replenishment workflows, and surface real-time alerts. The agent types (Forecasting Agent, Analytics Agent, Planner Agent) suggest a workflow automation layer on top of the core forecasting engine.

**Control Tower:** A centralized KPI dashboard aggregating inventory, sales, and product performance metrics across systems.

---

## 5. Key Wedge and Differentiation

Metreecs primary wedge is accuracy + accessibility: better forecasting than Excel, at a price point accessible to mid-market retailers who cannot afford Blue Yonder or o9 Solutions.

**Accuracy claim (92%):** If validated, this is significant. Most mid-market retailers operate at 60-70% forecast accuracy. A 20-30 point improvement translates directly into reduced overstock (lower markdowns, freed working capital) and fewer stockouts (higher revenue, better customer experience). The ROI case is straightforward.

**vs. Blue Yonder / o9 / Kinaxis:** These platforms require 6-18 month implementations, dedicated data science teams, and $500K+ annual commitments. Metreecs platform pages describe something deployable to mid-market retailers who need measurable results fast.

**vs. Excel:** No real comparison -- Metreecs offers automation, external signal integration, and AI modeling that Excel cannot provide.

**vs. ERP native forecasting (SAP, NetSuite):** ERP-native forecasting is statistical (ARIMA, moving averages) and does not integrate external signals. Metreecs ML approach should outperform on any dataset with sufficient history.

**The CTO background** (financial institution forecasting at Ecole Polytechnique + Columbia) is directly applicable -- financial time-series forecasting and retail demand forecasting share mathematical structure, and the rigor of financial modeling transferred to retail forecasting is a real differentiator.

---

## 6. Customer Profile

**Primary buyer:** Mid-market retailers and consumer brands with 20-500 SKUs in physical retail (multi-store) or e-commerce, $10M-$200M in annual revenue. These are companies with a dedicated buying or planning function (1-5 people) who are actively experiencing the pain of over/understocking.

**Target verticals:** Fashion and apparel (highest overstock cost), beauty and personal care (high velocity, promotional sensitivity), and general merchandise.

**Decision maker:** Head of Buying, VP of Planning, or Supply Chain Director. The CFO may be the financial sponsor for a tool with direct working capital implications.

**Geographic anchor:** Paris is a natural base for European fashion and luxury goods brands -- a strong first market. The San Francisco presence extends reach to US-based DTC and e-commerce brands.

---

## 7. Business Model and Pricing

No public pricing available. The likely model for retail supply chain software:

- **SaaS subscription:** Annual contracts with pricing tied to business size (GMV, number of SKUs, number of locations, or number of users).
- **Pricing range estimate:** Based on comparable tools, likely $1,500-$10,000/month for mid-market customers. Blue Yonder and o9 are $40,000-$400,000/year; Metreecs should price well below that while remaining above commodity forecasting tools.
- **Implementation fee:** Onboarding likely requires a data integration phase (connecting to ERP/POS) and model training period.
- **Freemium/pilot:** A common sales motion for AI forecasting tools is a free accuracy proof-of-concept -- running Metreecs model on historical data and showing that it would have outperformed the customer existing approach.

The team of 6 with dual presence in Paris and San Francisco suggests some geographic separation between the tech team (likely Paris-centric) and the US market development.

---

## 8. Competitive Landscape

| Player | Target segment | AI/ML depth | Implementation time | Price range |
|--------|---------------|-------------|---------------------|-------------|
| Metreecs | Mid-market retail | High (core product) | Fast | $1,500-10K/month est. |
| Blue Yonder | Enterprise | High | 12-18 months | $500K-$5M/year |
| o9 Solutions | Enterprise | High | 9-12 months | $300K-$3M/year |
| Kinaxis | Enterprise | High | 9-18 months | $300K-$2M/year |
| Relex Solutions | Enterprise/mid-market | High | 6-12 months | $150K-$1M/year |
| Slim4 | Mid-market | Medium | 3-6 months | $50K-$200K/year |
| Excel + manual | All segments | None | 0 | Internal cost |

The most dangerous near-term competitor is Relex Solutions, which has been moving downmarket and has strong credibility in grocery and fashion retail. The long-term structural risk is that Shopify, Salesforce Commerce Cloud, or another platform that already holds retailers data builds a native AI forecasting layer.

---

## 9. Expansion Path

**Near term (0-18 months):** Win 10-20 reference customers in European fashion/apparel and US DTC e-commerce. Validate the 92% accuracy claim in live customer environments with documented before/after comparisons. Build integrations with the most common retail ERPs (SAP S/4HANA, Microsoft Dynamics, Shopify Plus, NetSuite for retail).

**Medium term (18-36 months):** Expand into grocery and FMCG (higher SKU velocity, stronger data, larger potential customer base). Build the AI Agents layer into a workflow automation product that reduces planning team headcount requirement.

**Long term:** Become the demand intelligence operating system for mid-market retail globally. The data flywheel is significant -- as Metreecs runs forecasting across more categories and geographies, the model improves and the competitive gap to a cold-start competitor widens.

International expansion is natural from the Paris base: UK, DACH, Benelux, and Nordics are all strong mid-market retail markets with similar supply chain structures. The US DTC market is a separate motion addressable from the San Francisco office.

---

## 10. What Is Missing from Public Data

- **The 92% accuracy claim methodology:** Is this measured as MAPE (Mean Absolute Percentage Error), WMAPE, or bias-adjusted MAPE? At what granularity (SKU/day, SKU/week, category/month)? On which customer datasets? The specific definition of 92% accuracy dramatically affects how impressive it is.
- **Customer count and ARR:** A F24 company with a team of 6 -- what is the current ARR, how many paying customers, and what is the growth rate?
- **Integrations live vs. roadmap:** Which ERPs and POS systems are fully integrated vs. on the roadmap? The integration landscape determines the addressable market in practice.
- **The AI Agents product maturity:** The agent framework (Forecasting Agent, Analytics Agent, Planner Agent) is either a differentiating product feature or a roadmap item. The maturity level is unclear.
- **Digital Twins implementation:** Running supply chain digital twins is technically complex. Understanding how Metreecs operationalizes digital twins for customers -- is this a full simulation environment or a simplified what-if analysis -- is important.
- **Win/loss data:** Who are they losing to, and why? Given the crowded competitive landscape, understanding where Metreecs is winning is critical.

---

## 11. Founder Interview Questions

1. The 92% forecast accuracy claim is your headline metric. How exactly is it measured -- at what SKU/location/time granularity, using which accuracy metric (MAPE, WMAPE, bias), and across how many customers and SKUs? What is the baseline accuracy of the customer prior method that you are comparing against?

2. Your CTO built forecasting models for financial institutions at Polytechnique and Columbia. What specific modeling techniques does Metreecs use -- are you using gradient boosting (LightGBM, XGBoost), neural networks (LSTM, temporal fusion transformers), or an ensemble approach? And how do you handle the cold-start problem for new products with no sales history?

3. Thibaut co-founded a leather bag company before moving to consulting. How does direct founder experience as a retailer inform the product -- are there specific decisions in the product design that came directly from having been a buyer or planner?

4. You have a team split between Paris and San Francisco. How is the team structured geographically -- who is in each city, and how are you managing the collaboration?

5. Blue Yonder and o9 are the category leaders but cost $500K-$5M/year. What does your typical sales conversation look like with a mid-market retailer -- are they coming from Excel, from an inadequate ERP native tool, or are they trying to replace a legacy tool like Slim4?

6. The 78% fewer stockouts claim is a strong outcome metric. What does the implementation process look like that produces this result -- how long from contract signing to first AI-driven replenishment recommendation, and what are the key integration steps?

7. Retail is highly seasonal and promotional. How does Metreecs handle promotional events (Black Friday, end-of-season sales) and new product introductions where there is no historical data?

8. Martin, you were in early-stage venture capital investing in AI and B2B SaaS startups. How does your VC experience inform your fundraising strategy and investor targeting for Metreecs?

9. What percentage of your customers are seeing measurable ROI within 90 days of going live, and what is the most common bottleneck to value realization?

10. If Shopify or Salesforce Commerce Cloud built an AI demand forecasting feature natively into their platform, how does that affect Metreecs market position -- and what is your response strategy if a major platform player enters the mid-market AI forecasting space?
