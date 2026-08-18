# The Forecasting Company — Investment Memo

**Batch:** S24 (Summer 2024)
**Location:** Paris, France
**Industry:** Artificial Intelligence, B2B, Supply Chain, Enterprise Software
**Status:** Active
**Founders:** Geoffrey Negiar (CEO), Joachim Fainberg (CTO)
**Website:** https://www.theforecastingcompany.com
**Team Size:** 7
**YC Group Partner:** Jared Friedman

---

## 1. Industry Reality and Underlying Pain

Time series forecasting sits at the operational core of virtually every industry: retailers forecast demand to set inventory; manufacturers forecast production to schedule capacity; utilities forecast load to manage grid stability; financial institutions forecast credit flows to manage capital. The accuracy of these forecasts directly determines business performance — McKinsey estimates that demand forecasting improvements reduce inventory costs by 20 to 30% and lost sales by 10 to 15% for retail and CPG companies alone.

The structural problem is that traditional forecasting tools are fundamentally limited in three ways. First, they are univariate — classical models (ARIMA, exponential smoothing, Prophet) treat each series in isolation, ignoring the interdependencies between related metrics that a human domain expert would immediately recognize. Second, they require extensive feature engineering and hyperparameter tuning by data scientists — making them expensive to build, fragile to maintain, and inaccessible to business users who need forecasts but cannot write Python. Third, they are dataset-specific — a model trained on one company data cannot transfer knowledge to another company, meaning every new deployment starts from scratch regardless of how many similar problems have been solved before.

The result is that most enterprises either rely on simple heuristic forecasts (last year plus a percentage) that leave significant accuracy on the table, or invest heavily in bespoke ML teams that build custom models which are expensive to maintain and slow to update as conditions change.

---

## 2. Why This Problem Deserves a Company Now

The inflection point is the emergence of foundation models for time series — a technical development analogous to what GPT-3 did for text:

- **Foundation models for time series**: Research from Amazon (Chronos), Google (TimesFM), Salesforce (Moirai), and now The Forecasting Company has demonstrated that large models trained on diverse time series datasets achieve state-of-the-art zero-shot performance on new series without retraining. This eliminates the feature engineering and model training bottleneck that made custom ML forecasting expensive.
- **World context integration**: Unlike classical statistical models that are purely data-driven, next-generation foundation models can incorporate external context (economic conditions, weather, market events, news) as additional signals — approaching the reasoning that skilled human forecasters apply but at machine scale and speed.
- **Supply chain disruption aftermath**: The 2020 to 2023 supply chain crisis exposed the fragility of traditional demand planning systems and created strong institutional demand for more robust, context-aware forecasting tools. Procurement and operations executives are actively looking for alternatives to the systems that failed them.
- **Data infrastructure maturity**: Cloud data warehouses (Snowflake, Databricks, BigQuery) have made enterprise time series data accessible in a way that was not true five years ago, enabling external forecasting vendors to integrate with customer data pipelines at reasonable cost and latency.

---

## 3. What Customers Did Before

Before foundation model forecasting, enterprises relied on:

- **Classical statistical models**: ARIMA, exponential smoothing, and seasonal decomposition models that are well-understood and interpretable but require manual specification, cannot incorporate external signals easily, and underperform on complex, noisy series.
- **Prophet (Meta)**: The open-source time series forecasting library from Meta became widely adopted for its ease of use, but it is a general-purpose tool not fine-tuned on domain-specific patterns and requires individual model fitting for each series.
- **Enterprise planning software (SAP IBP, Anaplan, Blue Yonder)**: Large ERP-adjacent planning platforms with built-in forecasting modules. These are expensive (seven-figure deployments), slow to implement (12 to 24 months), and have forecasting engines that are 10 to 15 years behind the state of the art.
- **Bespoke ML teams**: Companies like Amazon, Google, and large retailers have built internal ML forecasting teams — typically 5 to 20 data scientists dedicated to demand forecasting. This is effective but only feasible at enterprise scale, and even these teams cannot match the breadth of pattern recognition available in foundation models.
- **Gut-feel heuristics**: The majority of mid-market companies (below $500M revenue) simply use last-year-plus-growth-rate or moving averages, accepting poor forecast accuracy as a cost of not having data science resources.

---

## 4. Product Mechanics

The Forecasting Company offers two primary product surfaces:

**In-house foundation model**: The core technical asset is a proprietary large model for time series trained on diverse datasets across industries and geographies. The model is designed to:
- Forecast any time series without requiring retraining (zero-shot generalization)
- Incorporate world context and external signals as conditioning inputs
- Produce probabilistic forecasts with calibrated uncertainty estimates, not just point predictions
- Achieve high accuracy in seconds rather than the hours or days required for custom model training

**Retrocast (browser-based planning platform)**:
- Upload any time series data in the browser
- Perform backtests in a single click to evaluate model performance on historical data
- Predict from any point in time and compare predictions against actual data
- Forecast horizons from the next quarter to the next two years
- No-code interface that makes the foundation model accessible to business users without data science expertise

The platform is positioned for supply chain and enterprise planning workflows, with API access for technical teams and the Retrocast browser interface for business analysts.

---

## 5. Key Wedge and Differentiation

- **Proprietary foundation model**: The core moat is an in-house foundation model for time series — trained on proprietary datasets and optimized for enterprise planning use cases. Unlike companies that are wrappers around open-source models (Chronos, Moirai), The Forecasting Company controls its model architecture, training data, and fine-tuning process. This is an R&D-intensive moat that takes years to build.
- **World context integration**: The ability to condition forecasts on external context (macro-economic signals, weather, market events) distinguishes the model from pure data-driven statistical approaches. This is a capability that traditional planning software cannot replicate without a research team.
- **Speed**: Forecasting in seconds rather than hours or days is a workflow-transforming capability. Planners who previously waited overnight for updated forecasts can now iterate in real time — changing the way they use forecasting in operational decisions.
- **Founder research pedigree**: Geoffrey Negiar has a PhD from UC Berkeley BAIR, published research in forecasting, and worked at Amazon Forecasting Science in SCOT (Supply Chain Optimization Technologies) — the exact team that builds Amazon demand forecasting. Joachim Fainberg has a PhD in ML for speech and worked at JPMorgan ML Center of Excellence. This is a research-credentialed team building a research-differentiated product — a rare and defensible combination.
- **Paris-based AI research ecosystem**: France has invested heavily in AI research (Inria, CNRS, FAIR Paris lab) and produces world-class ML researchers. The team geographic positioning gives access to research talent and collaboration opportunities that are harder to achieve in an overcrowded Bay Area market.

---

## 6. Customer Profile

Primary customer segments, in order of adoption readiness:

1. **Retail and CPG companies ($100M to $5B revenue)**: Demand forecasting for inventory optimization is the highest-ROI application. Companies in this range are large enough to have measurable inventory carrying costs but too small to have built proprietary ML forecasting teams. Typical pain: seasonal inventory errors, new product introduction failures, promotional demand spikes.
2. **Manufacturing companies (discrete and process)**: Production scheduling, raw material procurement, and capacity planning all require accurate demand forecasts. Supply chain disruptions have made operations leaders actively receptive to improved forecasting tools.
3. **Utilities and energy companies**: Load forecasting for grid management, renewable generation forecasting (wind, solar), and fuel procurement planning. Regulatory requirements and large financial consequences of forecast errors create high willingness to pay.
4. **Financial services**: Revenue forecasting, credit risk modeling, and trading strategy backtesting all involve time series at scale. The foundation model approach is particularly valuable for forecasting in emerging markets or new product lines with limited historical data.
5. **Supply chain consultancies and planning platforms**: Integrators and planning software vendors that could embed The Forecasting Company model as a superior forecasting engine within their existing offerings.

The ideal champion is a Head of Supply Chain or VP of Operations who has lived through inventory disasters or demand surprises and has budget authority for planning software that can demonstrably reduce those errors.

---

## 7. Business Model and Pricing

No specific pricing is publicly disclosed. Likely model structures:

- **API pricing (pay-per-forecast)**: Usage-based pricing for API access to the foundation model — appropriate for technical teams and platform integrators. Benchmark: $0.01 to $0.10 per time series forecast depending on horizon and complexity.
- **Platform subscription (Retrocast)**: Annual subscription for the browser-based Retrocast platform, likely tiered by number of series, forecast frequency, and user seats — estimated $20K to $200K ARR for mid-market enterprise deployments.
- **Enterprise licensing**: Custom contracts for high-volume enterprise deployments with on-premise or private cloud deployment, custom fine-tuning on customer-specific historical data, and professional services for integration — estimated $200K to $1M+ ARR per enterprise contract.

The ROI case is straightforward and quantifiable: if a $500M revenue manufacturer can reduce inventory carrying costs by 5% through better demand forecasting, that is $5M to $15M in annual savings — making $200K to $500K for a forecasting platform an easy budget conversation.

---

## 8. Competitive Landscape

- **Open-source foundation models (Amazon Chronos, Google TimesFM, Salesforce Moirai)**: Freely available foundation models that companies with ML teams can run themselves. The competitive response is in-house model superiority (better accuracy, more context integration) and the no-code platform (Retrocast) that makes the model accessible without ML expertise.
- **SAP IBP / Anaplan / Blue Yonder**: Enterprise planning platforms with integrated forecasting. Strong on workflow and ERP integration but running forecasting engines that are 10 to 15 years behind the state of the art. Long sales cycles and high switching costs protect incumbents but also create opportunity for a superior point solution.
- **Palantir Foundry / C3.ai**: AI-for-enterprise platforms that include demand forecasting as a use case. Expensive, complex deployments with general-purpose AI platforms — not specialized in time series foundation models.
- **Nixtla (TimeGPT)**: Direct competitor with a LLM-based time series forecasting API. Well-funded and targeting a similar customer profile. The key differentiation question is model accuracy, world-context integration, and go-to-market execution.
- **DataRobot / H2O.ai**: Automated ML platforms that can generate time series models. More general-purpose and require data science involvement — not positioned as a no-code planning tool.

The competitive landscape is heating up quickly as the opportunity is recognized. The Forecasting Company window is to establish reference customers and model accuracy superiority before Nixtla or an enterprise incumbent closes the gap.

---

## 9. Expansion Path

- **Phase 1 — Wedge with supply chain**: Establish the company as the superior demand forecasting solution for retail, CPG, and manufacturing companies. Win 10 to 20 enterprise customers with documented accuracy improvements over baseline, generating $2M to $5M ARR.
- **Phase 2 — Platform expansion (Retrocast)**: Scale the browser-based platform to a broader audience of business analysts and planners who cannot use API access. This creates a self-serve growth motion alongside the enterprise sales cycle.
- **Phase 3 — Vertical expansion**: Bring the foundation model to utilities, financial services, and healthcare — each requiring modest customization but sharing the core model architecture. Each vertical is a meaningful expansion TAM with different buyers and procurement processes.
- **Phase 4 — Planning system integration**: Become the embedded forecasting engine inside enterprise planning platforms (SAP, Anaplan, Blue Yonder) through OEM or API partnerships — dramatically expanding distribution without proportional CAC increase.
- **Phase 5 — Full planning platform**: Evolve from forecasting to the full planning workflow — demand sensing, inventory optimization, production scheduling, financial planning — using the foundation model as the core intelligence layer. This is the path to an ERP-competitor valuation.

---

## 10. What Is Missing from Public Data

- **Benchmark accuracy data**: The most critical missing information is third-party-validated accuracy benchmarks comparing The Forecasting Company model against Nixtla, Chronos, Prophet, and enterprise planning software on standard datasets. Without this, the model superiority claim is unverifiable.
- **Customer names and ARR**: No public reference customers are disclosed. Given the S24 batch timing (two years in market), the company should have enterprise customers by now — their identity and the magnitude of ROI demonstrated are critical signals.
- **World context specifics**: How external signals (macro data, weather, news) are integrated into the model, what sources are used, and how much accuracy lift this provides in practice are not publicly detailed.
- **Model training data**: What data the foundation model was trained on, whether proprietary datasets exist, and whether customer data is used to improve the shared model are critical questions for enterprise data security review.
- **Fundraising details**: Total capital raised, valuation, and investor composition beyond YC are not disclosed. Understanding the runway and capital efficiency is important given the R&D intensity of foundation model development.
- **European vs. US market focus**: Based in Paris with S24 YC batch, it is unclear whether the company is primarily selling in Europe or the US — and whether the regulatory environment (GDPR, data residency) is a tailwind or a headwind for enterprise sales.

---

## 11. Founder Interview Questions

1. How does your foundation model perform against Nixtla TimeGPT, Amazon Chronos, and Google TimesFM on standard time series benchmarks — and can you share the specific datasets and metrics?

2. Who are your first three enterprise customers, what specific forecasting problem did they solve with your platform, and what accuracy improvement did they achieve over their previous approach?

3. What is the world context integration — specifically, what external data sources can the model condition on, and what accuracy lift does incorporating those signals provide in practice?

4. Is your foundation model trained on customer data after deployment, or does each customer get a private model? And what happens to model quality if a customer churns?

5. The supply chain planning software market is dominated by SAP, Anaplan, and Blue Yonder with strong switching costs — how do you displace an incumbent, and what is your typical deal structure (standalone point solution vs. integration alongside existing ERP)?

6. What is your current ARR and growth rate, and what is the primary bottleneck to accelerating revenue — is it top-of-funnel awareness, sales cycle length, data integration complexity, or model performance?

7. The Retrocast platform is browser-based and no-code — what percentage of your revenue comes from Retrocast subscribers versus API contracts, and which segment has better retention?

8. As a Paris-based company with YC backing, how are you navigating the US enterprise sales motion — do you have US-based sales people, and what is your strategy for building a US go-to-market presence?

9. What is the compute cost structure for running foundation model inference at enterprise scale, and how does that affect your gross margin at $1M ARR versus $10M ARR?

10. What is the path to being the default forecasting infrastructure for enterprise planning — are you trying to be a point solution embedded in ERP workflows, a full planning platform, or a model API that becomes industry standard?
