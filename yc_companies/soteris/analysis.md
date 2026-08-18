# Soteris -- Investment Memo

**Batch:** S19 | **Status:** Active | **Team:** 4 | **Location:** San Francisco | **Founded:** 2018
**Tagline:** We write ML software to more accurately select and price insurance risk
**Vertical:** Personal auto insurance underwriting and pricing

---

## 1. Industry Reality and Underlying Pain

Property and casualty insurance is a multi-hundred-billion-dollar industry that lives or dies on pricing accuracy. The fundamental economics are simple and brutal: if you charge $1,200 per year for a policy that generates $1,400 in expected losses and expenses, you lose money on that policy. Do this at scale and you have a loss ratio problem. Do it selectively -- underwriting the bad risks and ceding the good ones to competitors -- and you have an adverse selection death spiral.

Personal auto is the largest single P&C line in the US, with approximately $300 billion in annual written premiums. It has also been one of the most unprofitable lines in recent years: post-COVID inflation in vehicle repair costs, rising medical expenses, legal system abuse through social inflation, and increasing severe weather events have pushed combined ratios at major carriers above 105-110 in multiple consecutive years, meaning carriers lost money on underwriting before investment income.

The traditional response to poor underwriting results is blunt: raise rates, exit adverse territories, or tighten eligibility standards broadly. All of these are expensive and slow. Rate changes require regulatory filing processes that take 6-18 months. Geographic exits abandon profitable customers alongside unprofitable ones. Blanket eligibility restrictions exclude good risks. What carriers actually need is surgical precision -- knowing which specific policies in their existing book are underpriced or mispriced, and acting on that knowledge at the individual policy level before and after binding.

Traditional actuarial models -- predominantly generalized linear models (GLMs) built on a relatively small set of rating factors (age, zip code, vehicle type, prior claims, credit score) -- cannot deliver this precision. They were designed for rate level adequacy across a portfolio, not for policy-level profitability prediction.

---

## 2. Why This Problem Deserves a Company Now

The machine learning tooling and data infrastructure to meaningfully improve on GLM-based pricing has existed for several years, but two specific developments have made the commercial opportunity acute.

First, the personal auto profitability crisis has forced executive attention onto pricing precision in a way that did not exist in the 2015-2019 period when carriers were profitable. Chief Actuaries and CFOs who previously questioned the ROI of ML-based pricing are now desperate for anything that can improve loss ratios without triggering rate filing delays. The urgency has risen dramatically.

Second, regulatory constraint has paradoxically created an opening. Because rate changes require filing and approval, carriers cannot simply reprice their entire book quickly. But a scoring system that identifies which specific policies to non-renew, which agents to counsel, or how to allocate retention incentives can improve portfolio quality without touching filed rates. Soteris' specific design choice -- real-time scoring under 250ms via API that does not require rate refiling -- is precisely calibrated to this regulatory reality. It threads the needle between actionability and compliance in a way that a traditional pricing model replacement cannot.

---

## 3. What Customers Did Before

Mid-size and large personal auto carriers have historically relied on three layers of risk intelligence: bureau rate plans from ISO (now Verisk), which provide industrywide actuarial data and model rating plans that carriers file; third-party data providers including LexisNexis, ISO ClaimSearch, and motor vehicle records that supply individual-level risk signals; and proprietary actuarial model development using internal data science teams. Small to mid-size carriers without sophisticated internal actuarial departments relied almost entirely on bureau rates, leaving them exposed to systematic adverse selection from carriers with better models.

The status quo produces a predictable pathology: carriers with better models skim the best risks from carriers with worse models. Over time, those with inferior pricing accuracy see their books deteriorate as adverse selection concentrates. The problem is not that insurers do not know they have a pricing accuracy problem -- every major carrier's actuarial leadership is aware of the limitation. The problem is that building a genuinely superior ML-based pricing system internally requires ML talent, data infrastructure, actuarial oversight, regulatory compliance expertise, and production engineering capability that is nearly impossible to assemble and maintain at a mid-size carrier.

---

## 4. Product Mechanics

Soteris delivers a real-time risk score via API, returning results in under 250 milliseconds. The score predicts the profitability of an individual policy -- not just whether it will have a claim, but whether the premium charged is adequate for the expected losses.

The product operates in two distinct modes: pre-bind scoring (scoring an applicant before a policy is written, enabling underwriting selection and agent incentive decisions) and in-force portfolio management (scoring the existing book daily to identify policies that have deteriorated or were mispriced at inception and now require intervention -- non-renewal, coverage adjustment, or targeted re-underwriting).

The tagline "Know which policies to write, fix, or walk away from" precisely captures these two modes. The "8 figures to the bottom line" claim suggests the value realization for a carrier with a substantial book is in the $10M-$99M annual EBITDA improvement range -- a large enough number to justify both the investment and the change management required to act on scores.

Technical characteristics: no PII handling (a critical compliance differentiator -- carrier customer data stays in the carrier's environment), SOC 2 Type 2 certified, NIST AI RMF underway (positioning for federal and regulatory acceptance), and a 90-day implementation timeline. The explicit "not an LLM" framing is a deliberate signal to actuarial buyers who distrust probabilistic generative AI for underwriting decisions -- Soteris is purpose-built, interpretable, and purpose-validated.

---

## 5. Key Wedge and Differentiation

Sunit Shah's credentials represent some of the most relevant founder-market fit in the YC portfolio for this specific problem. A PhD in Economics from UVA. Six years building life insurance pricing models -- the most quantitatively rigorous pricing discipline in insurance. Two years at Pine River Capital (a $16B hedge fund) building a $750M P&C insurance company from scratch -- meaning he has operated on both the carrier economics side and the model development side simultaneously. Authorship of academic texts on behavioral finance and the principal-agent problem in finance -- the theoretical underpinning of adverse selection in insurance markets. Advisory faculty at UVA. Partner-level work at BCG on insurance clients.

This founder has spent 15+ years at the intersection of quantitative modeling, insurance economics, and institutional capital. He is not a technologist who discovered insurance -- he is an insurance economist who acquired ML capability. For a category where buyer credibility comes from actuarial depth, this matters enormously.

The "no rate refiling required" characteristic is the most important commercial differentiator. Insurance rate changes in most US states require regulatory approval processes that take 6-18 months. Soteris scores can be used for underwriting selection and portfolio management decisions that do not touch the filed rating plan -- meaning a carrier can realize economic benefit in 90 days without waiting for regulatory approval. This turns a structural industry constraint into a sales accelerant.

---

## 6. Customer Profile

**Primary:** Mid-size to large personal auto insurance carriers (written premium books of $500M-$5B+), where the absolute EBITDA impact of improved pricing accuracy is large enough to justify the investment and organizational change. Managing General Agents (MGAs) writing personal auto on behalf of carriers are also natural customers -- they bear underwriting risk and have strong incentive to select better risks.

**Buyer persona:** Chief Actuary (product champion), Chief Underwriting Officer (operational sponsor), CFO and CEO (economic justification). At MGAs, the President or Chief Underwriting Officer typically owns the purchasing decision.

**Not the customer (yet):** Small carriers (too small for the absolute dollar impact to justify change management overhead), state-owned residual market mechanisms (regulatory constraints on pricing innovation), life insurance or specialty lines (different data structures and loss development patterns).

---

## 7. Business Model and Pricing

The natural pricing model is either per-policy-scored or as a fraction of premium book size -- both common in insurtech B2B. Given the "8 figures to bottom line" value claim, Soteris should be able to charge pricing in the range of $500K-$2M+ annual contract value for a large carrier relationship, capturing a modest fraction of the economic value delivered.

A subscription and API model with tiered pricing based on volume (number of policies scored or premium equivalent) is the most likely structure. SOC 2 Type 2 certification and the 90-day implementation promise are both designed to reduce procurement friction in enterprise carrier sales cycles.

After 7+ years of development and 4 years post-YC, with a 4-person team, the company is almost certainly either deliberately staying small and profitable with a handful of high-value carrier contracts, or growth has been slower than expected. The absence of public revenue metrics or case studies makes it impossible to determine which without direct conversation.

---

## 8. Competitive Landscape

**Verisk (LexisNexis Risk Solutions, ISO):** The entrenched incumbent data and analytics provider to the insurance industry. Enormous distribution advantage, but built on legacy data infrastructure and traditional actuarial models. Has been slow to adopt ML-native approaches.

**Shift Technology:** Focus on fraud detection and claims automation -- adjacent but not competing in the underwriting pricing layer.

**Planck Data:** ML-based commercial lines underwriting intelligence -- adjacent vertical (commercial, not personal auto).

**DataRobot and H2O.ai:** General ML platforms that carriers can use to build their own pricing models -- the DIY alternative that requires significant internal talent.

**Internal data science teams at major carriers (GEICO, Progressive, State Farm):** The biggest carriers have proprietary ML pricing capabilities. Soteris' target market is explicitly mid-size carriers that cannot replicate this internally.

Progressive's Snapshot and GEICO's internal telematics programs represent the state-of-the-art in personal auto pricing innovation at large carriers. Soteris' competitive angle is delivering a comparable capability to the 80% of the market that is not Progressive or GEICO.

---

## 9. Expansion Path

**Phase 1:** Deepen penetration in personal auto with mid-size carrier customers. Build case study evidence -- specific loss ratio improvement and EBITDA lift -- that can be quantified and referenced in sales processes.

**Phase 2:** Expand to commercial auto (the same risk selection problem with more complex vehicle classifications and business use cases) and homeowners (catastrophe-exposed property pricing, a massive current industry pain point post-climate).

**Phase 3:** Expand the scoring product into a broader underwriting intelligence platform -- identifying not just mispriced policies but also agent channel quality, geography-level risk concentration, and reinsurance structure optimization.

**Phase 4:** Reinsurance and capital markets. A carrier with demonstrably superior risk selection has better economics that can be leveraged in reinsurance negotiations and potentially in catastrophe bond structures.

---

## 10. What Is Missing from Public Data

- Revenue and customer count: After 7 years of building, there is no public ARR figure or named customer list. This silence is unusual for a company seeking investment attention and raises the question of whether the business is at significant scale or still at early customer validation.
- Team trajectory: A 4-person team 7 years after founding either means the business is highly profitable and lean with a few high-ACV carrier contracts, or growth has been slower than expected.
- Carrier customer names: Insurance carrier reference customers are typically willing to be named in case studies if results are strong. The absence of named customers is notable.
- Actuarial validation: Has Soteris' model been independently validated by carrier actuarial departments against their own loss development data? This is a prerequisite for regulatory acceptance in most states.
- Rate filing status: In some states, ML-based scores used in underwriting decisions require regulatory approval even if they do not touch the filed rating plan. What is Soteris' regulatory clearance status across key state markets?
- Model explainability: Actuarial regulators increasingly require model explainability for underwriting decisions. What is Soteris' approach to model interpretability and adverse action documentation?

---

## 11. Founder Interview Questions

1. You founded Soteris in 2018 and have been building for 7+ years with a team of 4. Help me understand the business trajectory -- how many carrier clients are active today, and what does the ARR look like? Is the business profitable at current scale?

2. The "no rate refiling required" positioning is your clearest commercial wedge. Walk me through exactly how a carrier uses your score operationally -- at what point in the underwriting workflow, who sees it, and what action do they take -- in a way that definitively does not require rate regulatory filing.

3. You claim up to 8 figures in EBITDA impact for a carrier client. Can you walk through the math for a specific (even anonymized) client -- what was their premium book size, what was the model precision in identifying underpriced policies, and what was the realized financial outcome?

4. Progressive has Snapshot and GEICO has proprietary telematics pricing -- how does Soteris' model compare to the state-of-the-art in personal auto pricing at the carriers that have invested heavily in their own ML systems?

5. SOC 2 Type 2 is excellent for security, but actuarial regulators in many states require model validation and documentation for ML models used in underwriting. Which states have you cleared, and what has the regulatory engagement process looked like?

6. Your model claims no PII. How does it achieve predictive accuracy for individual policy risk without individual-level behavioral data, and what are the primary features driving model lift over traditional actuarial rating plans?

7. Verisk has relationships with virtually every carrier in the US through LexisNexis and ISO data. If they decided to build a competing ML scoring product, what is your sustainable competitive advantage given their data distribution and relationships?

8. What is the typical sales cycle for a carrier customer -- from first conversation to API in production -- and what are the most common stall points in the process?

9. You have deep personal networks in the insurance industry from your Pine River and consulting years. How much of your current customer base came from those networks versus cold outbound, and what does the sales motion look like for net new relationships?

10. If you raised a meaningful Series A tomorrow, what would you specifically spend it on -- more ML research, more sales capacity, regulatory expansion, new lines of business -- and why is that the highest-ROI use of capital at this stage?
