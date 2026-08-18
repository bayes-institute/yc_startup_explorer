# Investment Memo: Zoa Research

**Batch:** S24 | **Stage:** Early / Pre-commercial | **Sector:** Quantitative Finance / AI Forecasting
**HQ:** New York City, NY | **Team Size:** 5 | **Founded:** 2024 | **YC Group Partner:** Harj Taggar

---

## 1. Industry Reality and Underlying Pain

Quantitative forecasting is dominated by narrow, domain-specific models that are expensive to build and fragile to change. A quantitative trading firm that builds a world-class model for U.S. equity volatility cannot reuse that model's architecture or learned representations for energy demand forecasting or supply chain disruption prediction -- despite the fact that the underlying mathematical structure of time-series forecasting is largely the same across domains. Brilliant people spend years developing intuitions about a single domain, hand-crafting features, tuning architectures, and iterating on a model that works for one narrow problem -- only to discover that their insights do not transfer.

The root cause is that forecasting models have historically been built with heavy human priors. Domain experts encode their understanding of causal relationships, seasonality, and anomaly patterns directly into the model architecture, feature engineering, and training objectives. This approach works but does not scale: each new forecasting problem requires a new team of domain experts, years of iteration, and institutional knowledge that exists in people's heads rather than in transferable code. The result is that the world is dramatically underserved on rigorous quantitative forecasting outside a handful of domains (equities, weather) where the economic return on model building is high enough to justify the investment.

The parallel problem is the model-building lifecycle itself. The build-test-improve cycle for a quantitative model is manual, slow, and expert-dependent: propose a hypothesis, engineer features, train, evaluate against backtests, revise. This cycle can run for months or years before a model is production-ready, and the evaluation criteria are often poorly specified or inconsistently applied across iterations.

## 2. Why This Problem Deserves a Company Now

Two capabilities have matured simultaneously that make this moment different from prior attempts at general forecasting models. First, LLMs are now capable of meaningfully assisting in the model iteration loop -- proposing features, writing code, interpreting results, and generating candidate architectures -- enabling a level of automation in the build-test-improve cycle that was not feasible with prior AI tools. Second, large-scale pretraining has demonstrated that models trained across diverse domains with sufficient data can develop general representations that outperform narrow specialist models, even with less domain-specific tuning.

The analogy to AlphaEvolve (DeepMind's approach to automating scientific hypothesis generation) is instructive: if the model-building cycle can be automated using LLMs in an optimization loop evaluated against fixed quantitative metrics, the effective iteration speed increases by orders of magnitude. A team that was previously limited to testing dozens of hypotheses per month can now test thousands, dramatically expanding the search space and the probability of finding high-quality signals.

The specific timing is also shaped by data availability: the volume of structured time-series data across domains (satellite imagery, supply chain telemetry, environmental sensors, financial microstructure) has grown substantially, giving a cross-domain model more raw material to learn generalizable representations from.

## 3. What Customers Did Before

In trading (the current application), quantitative hedge funds and proprietary trading desks build large in-house quant teams to develop domain-specific models. The cost of this approach is high: salaries for top quantitative researchers are $500K-$2M+ annually, and the teams required to maintain competitive alpha in a single domain often number in the dozens. Smaller funds without these resources are priced out of competitive quantitative strategies.

For supply chain, energy, and scientific forecasting applications (the stated medium-term vision), the status quo is even worse: large organizations use a combination of regression models hand-built by internal data science teams, vendor forecasting software (SAP IBP, Blue Yonder, Oracle Demantra) with limited flexibility, and informal expert judgment. The accuracy of these approaches is well-documented to be poor in high-volatility or structurally-changing environments -- exactly where better forecasting would have the most value.

## 4. Product Mechanics

Zoa Research is building cross-domain event forecasting engines. The current implementation generates revenue through trading -- the models trade, presumably in public equities or futures markets, and profits fund ongoing research and model development. This is an intellectually elegant business model: the forecasting engine is validated in the most adversarial possible environment (markets that react to and quickly eliminate any persistent edge), and the validation is continuous and financially meaningful.

The technical approach has two components:

**Automated Iteration:** LLMs embedded in multi-agent optimization loops, evaluated against fixed quantitative metrics, automate the build-test-improve modeling cycle. Rather than a human researcher proposing and testing hypotheses sequentially, the system generates and evaluates candidate model modifications in parallel, guided by quantitative evaluation criteria. The human's role shifts from execution to designing the evaluation criteria and selecting which experimental directions to prioritize.

**Sample-Efficient General Models:** Cross-domain training with more inductive priors and heavier reliance on inference-time compute than standard LLMs. The claim is that by training on diverse time-series data from multiple domains and by building in appropriate structural assumptions about time-series data (temporal ordering, stationarity assumptions, seasonality patterns), Zoa's models can generalize to new domains more quickly than domain-specific models and outperform existing specialized models even in domains where those models have extensive hand-crafted features.

The website states: "For now, our models trade." This implies that the current product is an internal trading system, and the longer-term vision (supply chain volatility, energy supply/demand, earthquake risk) is R&D rather than currently commercialized.

## 5. Key Wedge and Differentiation

The primary wedge is validated performance in trading. Markets are the most rigorous possible evaluator of forecasting quality -- a model that consistently generates positive risk-adjusted returns over statistically meaningful time periods has demonstrated predictive accuracy in a way that no other benchmark can replicate. If Zoa's cross-domain models can generate alpha, it provides a validation signal for the broader general forecasting thesis that no competitor has demonstrated.

The claim to be "the first profitable AI lab" (from the website: "powerful quantitative forecasting models, by the first profitable AI lab") is a striking positioning statement. If true, it means Zoa has achieved something almost no early-stage AI research company has: self-funding through model performance rather than customer revenue or investor capital. This is operationally meaningful -- it suggests the models are generating real returns and the team can be selective about when and how they take external capital.

The automated iteration methodology is a research moat if it works as described. A system that can explore the model hypothesis space faster than human researchers compounds its advantage over time -- each iteration cycle produces better models, which generate more data, which improve the next iteration.

## 6. Customer Profile

**Current:** The company itself is the customer -- trading its own capital. This is both a strength (no sales cycle, no customer dependency, clear feedback signal) and a limitation (revenue is constrained by available capital to deploy, not by model quality or customer willingness to pay).

**Future (as described in company documentation):**

- **Quantitative hedge funds and asset managers:** Firms that lack the internal research capacity to build competitive quantitative strategies could license Zoa's signals or models. The target would be funds in the $500M-$5B AUM range that are too small to maintain world-class quant research teams but too sophisticated to rely on discretionary strategies.

- **Real-economy forecasting buyers:** Risk management teams at energy companies (demand/supply forecasting), supply chain executives at manufacturers (disruption and demand volatility forecasting), and scientific research institutions (experiment prioritization, uncertainty quantification). These are large organizations with explicit forecasting budgets and quantifiable ROI from better predictions.

- **Academic and government labs:** The company description mentions use by "labs and academics in data-heavy domains" -- suggesting a research collaboration or licensing model for scientific applications.

## 7. Business Model and Pricing

The current model is proprietary trading -- Zoa earns returns on its own capital. This is a defensible early-stage approach that eliminates customer dependency and provides the cleanest possible model validation environment. The limitation is that it is capital-constrained: returns scale with AUM, and growing AUM requires either investor capital or compounding retained earnings from trading profits.

The natural progression is to external customers: signal sales to hedge funds (typically priced as a percentage of AUM or performance fee), licensing of the general forecasting model to enterprise buyers (subscription or API access, priced per domain or per query), or asset management (launching a fund with external capital).

For the real-economy applications, enterprise SaaS pricing with annual contracts is the standard model. Supply chain and energy forecasting products from established vendors price in the $100K-$1M+ annual range for enterprise customers, suggesting meaningful TAM at even modest market penetration.

The self-described "first profitable AI lab" claim implies current positive cash flow from trading, which is an unusual and valuable position for a seed-stage company -- it suggests the team can be selective about when and how they take external capital.

## 8. Competitive Landscape

**Quantitative trading:** Proprietary trading firms (Jane Street, Two Sigma, DE Shaw, Citadel, Renaissance Technologies) employ the world's best quantitative researchers and have decades of institutional knowledge. They are not directly competitive as a business (they do not sell signals externally) but represent the talent and research standard against which Zoa's models will be evaluated. Sam Damashek's background at Jane Street (Options desk, algorithmic strategy development) is directly relevant -- he has worked inside one of the best quantitative research organizations in the world.

**Signal providers:** Quant Insight, Refinitiv, and others sell quantitative signals to fund managers. These are data-driven but do not use the cross-domain general model approach Zoa is developing.

**Enterprise forecasting:** Palantir Foundry (AI-powered enterprise analytics), C3.ai (AI applications including demand forecasting), and specialized vendors (Blue Yonder, o9 Solutions) compete in supply chain and operational forecasting. None have demonstrated the cross-domain general model approach.

**AI forecasting research:** Nixtla (TimeGPT, AutoTimeSeries), Salesforce Research (Moirai, foundation time-series models), and academic groups (N-BEATS, Temporal Fusion Transformer) are working on general-purpose time-series models. These are primarily research efforts without the trading validation Zoa has pursued.

## 9. Expansion Path

**Near-term:** Continue compounding trading profits to grow the research budget and capital base. Use trading performance as the primary validation signal. Recruit additional ML researchers with quantitative backgrounds to expand the model development team.

**Medium-term:** Launch the first external product -- likely a signal subscription for quantitative hedge funds, where the customer acquisition motion (manager conferences, prime brokerage introductions) and pricing model are well-understood, and where Zoa's Jane Street pedigree provides immediate credibility.

**Longer-term:** The general forecasting engine, once validated in trading, can be re-pointed at real-economy domains. Supply chain and energy forecasting are the most quantifiable (clear ROI from better predictions) and offer the largest enterprise contract values. Scientific research applications (experiment prioritization, uncertainty quantification for hypothesis selection) are the most philosophically aligned with the founding vision but have the longest sales cycles.

**Platform vision:** If the automated iteration methodology works as described, Zoa is not just building better forecasting models -- it is building a system that builds better forecasting models faster than any competing approach. This compounds: the platform gets better at building models, which produces better models, which validate the platform, which attract more capital and data. This is a genuine research moat if the methodology holds.

## 10. What Is Missing from Public Data

- Trading performance metrics -- Sharpe ratio, maximum drawdown, annual returns, and AUM -- are not disclosed. "First profitable AI lab" is a claim without public verification.
- The specific strategies and markets in which Zoa's models trade are not disclosed. Whether this is high-frequency, statistical arbitrage, macro, or something else significantly affects the signal-to-noise characteristics and the relevance of the methodology for non-trading applications.
- The automated iteration methodology is described conceptually but not in technical detail. How LLMs are embedded in the optimization loop, what the evaluation metrics are, and how hypothesis generation is guided are critical questions for assessing technical differentiation.
- Team composition beyond the two founders (Sam Damashek and Greg Volynsky) is not detailed. The website says team size is 5; who the other three are and what their backgrounds are is relevant for assessing research capacity.
- Fundraising status is unclear. YC backing is confirmed; whether a seed round beyond YC has been raised is not publicly available.
- The "first profitable AI lab" positioning -- when did profitability begin, what is the magnitude of profits, and has this been externally verified?

## 11. Founder Interview Questions

1. The "first profitable AI lab" claim is striking -- can you share the financial metrics behind that claim, including approximate AUM, annualized returns, and since when the trading operation has been profitable, and has this been audited by a third party?

2. Sam's Jane Street experience is directly relevant -- how much of the core methodology draws from Jane Street's approach to quantitative research (particularly around the build-test-improve cycle and evaluation rigor), and what specifically is the insight that Jane Street's approach does not capture that Zoa's automated iteration does?

3. The cross-domain general model hypothesis is intellectually compelling -- can you give a concrete example of a signal or pattern that the general model learned from one domain (say, energy) that produced alpha in a different domain (say, equities), demonstrating genuine cross-domain transfer?

4. Your current competitive advantage is self-reinforcing if the automated iteration methodology works: more compute, more iterations, better models. What is the single most important bottleneck in the current automated iteration loop -- compute cost, data availability, evaluation function design, or something else?

5. Trading is the most adversarial possible evaluation environment -- what is your worst-case scenario for model performance going forward (changing market structure, crowded signals, regulatory changes), and how do you think about the durability of your edge?

6. The team is 5 people with 2 named founders -- who are the other 3, and what is the research culture and team structure? Are you primarily a research organization that trades, or a trading organization that does research?

7. When you decide to launch an external product (signal licensing or enterprise forecasting), what is your go-to-market strategy? Jane Street's reputation is valuable internally but not to supply chain executives at Unilever -- how do you build commercial credibility in new verticals?

8. The "forecasting generalizes" thesis implies your models will eventually outperform specialized models in each domain given enough scale. How much training data and compute do you estimate is required before a general model outperforms the best specialized model in, say, energy demand forecasting -- and what is your timeline to reach that point?

9. You describe using LLMs in multi-agent optimization loops to automate model building -- what happens when the LLM makes a fundamentally incorrect hypothesis that evaluates well on the training set but fails out-of-sample? How do you prevent automated iteration from overfitting to the evaluation environment?

10. The science application thesis -- using better forecasting to select which experiments are most likely to reduce uncertainty and advance scientific knowledge -- is the most ambitious part of the vision. Which scientific domain would you pursue first if you had unlimited resources, and who would be your first research partner?
