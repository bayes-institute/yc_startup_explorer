# Investment Memo: StratumAI

**Batch:** W20 | **Status:** Active | **Team:** 5 | **Location:** Toronto, Canada
**Website:** https://www.stratum.ai | **YC Profile:** https://www.ycombinator.com/companies/stratumai

---

## 1. Industry Reality and Underlying Pain

The global mining industry spends approximately $10-15 billion annually on exploration drilling
-- the process of drilling narrow holes (drillholes) into the earth to sample rock and assess
the concentration of target minerals (gold, copper, nickel, lithium, and others). These drillholes
are expensive: a single exploration or grade control hole can cost $200-$1,000 per meter to drill,
and a comprehensive drilling campaign for a single deposit can run into the tens to hundreds of
millions of dollars.

Because drilling is expensive, the industry has historically relied on statistical interpolation
methods -- primarily kriging, a geostatistical technique developed in the 1950s -- to estimate
the grade (mineral concentration) of the rock between drillholes. The accuracy of these
interpolations directly drives mine planning decisions: where to mine next, which ore to
prioritize for processing, what grade to feed to the processing plant. Errors in resource modeling
propagate into operational decisions that determine whether a mine is profitable or not.

The underlying pain is threefold. First, traditional interpolation methods assume spatial
continuity based on relatively simple statistical models that do not capture the complex,
non-linear geology of ore deposits. Gold in particular occurs in highly irregular distributions
(veins, faults, hydrothermal alteration zones) that violate the assumptions underlying kriging.
Second, drill optimization -- deciding where to drill next -- is typically done by experienced
geologists using judgment, which is slow, expensive, and non-scalable. Third, grade control
decisions (which material goes to the mill vs. the waste dump) are made under uncertainty, and
misclassification directly erodes mine economics.

---

## 2. Why This Problem Deserves a Company Now

Three enabling factors have matured. First, deep learning architectures -- particularly 3D
convolutional networks and geospatial AI methods -- have demonstrated the ability to learn
complex, non-linear spatial patterns from structured drilling data in a way that classical
geostatistical methods cannot. StratumAI bets that a neural network trained on a mine's existing
drillhole database can learn the geological structure of that deposit and outperform kriging on
both grade prediction and drill targeting.

Second, mining companies are sitting on massive historical drilling databases. Mature mines may
have decades of drillhole data, assay results, geological logs, and production reconciliation
data. This historical data is the training signal that deep learning requires -- and it is
largely untapped by traditional analytical methods.

Third, the mining industry is under intense pressure to improve capital efficiency. After a
decade of commodity price volatility, mining companies are intensely focused on doing more with
less: reducing exploration drilling costs while improving the quality of resource estimates.
AI tools that demonstrably reduce drilling cost while improving grade estimation accuracy have a
clear value proposition and a measurable ROI.

---

## 3. What Customers Did Before

Mining companies have historically approached resource modeling and drill targeting through:

- **Kriging and variogram modeling:** The industry-standard geostatistical interpolation method,
  implemented in specialized mining software (Leapfrog, Datamine, Vulcan, MineSight). These
  tools require expert geostatisticians to build and calibrate the variogram models, which is
  expensive and time-consuming.
- **Nearest-neighbor interpolation:** A simpler but cruder method used for rapid resource
  estimation, with known accuracy limitations.
- **Geologist judgment for drill targeting:** Senior exploration geologists with decades of
  domain experience deciding where to drill next based on geological interpretation of existing
  data and conceptual understanding of the deposit type. This approach is expert-dependent,
  slow to scale, and not reproducible.
- **Traditional 3D geological modeling:** Building explicit geological models in software like
  Leapfrog, then estimating grades within those domains using classical interpolation.
- **Production reconciliation post-mining:** Comparing predicted grades against actual mill
  feed grades after mining, which identifies model errors only after the damage to mine planning
  has occurred.

---

## 4. Product Mechanics

StratumAI builds AI resource, grade control, and mine planning models using deep learning applied
to drillhole data.

The core product operates in two complementary modes:

- **Grade prediction (resource modeling):** A deep learning model trained on the mine's
  historical drillhole assay data, geological logs, and structural data learns the spatial
  distribution of grade between holes. This model generates a resource estimate -- a 3D grade
  model of the deposit -- that the company claims outperforms traditional kriging in terms of
  accuracy when validated against held-out data or production reconciliation.
- **Drill targeting optimization:** The model identifies where to drill next to most efficiently
  reduce uncertainty in the resource model or to confirm high-grade targets, optimizing the
  drilling program to maximize information value per dollar spent.
- **Grade control:** In operating mines, the model can be applied to grade control decisions --
  distinguishing ore from waste in the mining bench -- reducing misclassification rates and
  improving mill feed grade consistency.

The technology is not gold-specific. The company has demonstrated it on copper and other base
metals, suggesting the underlying model architecture generalizes across deposit types.

---

## 5. Key Wedge and Differentiation

StratumAI's primary wedge is **demonstrated $10M annual value creation per mine** based on
current pilots. If this figure is validated by independent production reconciliation (comparing
predicted vs. actual production grades), it is a compelling and unusually specific ROI claim.
At $10M of value per mine, the willingness to pay is substantial -- even a 10% value capture
rate would support a $1M annual contract per mine.

The secondary wedge is **deposit-specific model training**. Unlike general-purpose AI tools,
StratumAI trains a model on each mine's specific geological data. This creates a virtuous cycle:
the more production data a mine generates, the better the model becomes, and switching to a
competitor requires re-training on the full data history. This is a data flywheel with genuine
switching costs.

The technical differentiator is the **3D spatial learning capability**. Kriging is a linear
method that cannot capture the non-linear spatial patterns in complex geological structures.
Deep learning on 3D geological data has been demonstrated in academic literature to outperform
kriging in specific settings. StratumAI's founders (Daniel Mogilny from University of Toronto
machine intelligence and Farzi Yusufali with hardware engineering, quantum computing, and
geology background) are uniquely positioned to translate that academic work into a production
system.

---

## 6. Customer Profile

**Primary buyers:** VP of Exploration, Chief Geologist, and VP of Mining Operations at:
- Mid-tier to major gold producers: Kinross, Eldorado Gold, Agnico Eagle, B2Gold
- Copper producers and diversified miners: Lundin Mining, First Quantum, Teck Resources
- Junior mining companies conducting resource definition drilling (often with tight capital
  constraints but high sensitivity to drilling efficiency)

**Pain severity signals:** Mines with significant drilling programs ($10M+ annual exploration
budgets), mines with complex geology (structurally controlled gold deposits, skarn deposits,
porphyry copper deposits), and mines where recent production reconciliation showed significant
grade overestimation or underestimation relative to the resource model.

**Buying motion:** Resource modeling decisions are made by chief geologists and exploration VPs.
The technical sale requires convincing a geologist that the AI model is trustworthy and more
accurate than their current kriging-based approach -- a high bar requiring rigorous demonstration
on the mine's own historical data. Pilot programs with production reconciliation validation are
the critical proof point.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Given the value creation framing ($10M per mine) and the B2B
enterprise context, likely structures include:

- **Annual SaaS subscription per mine site:** At $10M of value creation per mine, pricing in the
  $500K-$2M per mine per year range would represent a value capture rate of 5-20% -- consistent
  with enterprise software norms for tools with measurable, direct financial impact.
- **Project-based modeling fees:** For exploration companies conducting resource definition
  drilling, StratumAI could charge per resource estimate or per drilling program optimization
  engagement.
- **Success fees or value-share:** A percentage of demonstrated value improvement tied to
  production reconciliation metrics.

At W20 vintage with 5 employees in 2026 (six years post-YC), the company appears to be in a
sustained early/niche customer phase. The small team size six years post-YC warrants
investigation into the growth trajectory.

---

## 8. Competitive Landscape

**Traditional geostatistics software:**
- **Leapfrog (Seequent/Bentley), Datamine, Vulcan (Hexagon), MineSight:** The established
  mining software platforms that implement kriging and geological modeling. Large installed
  bases, deep integrations with mine planning workflows, and established trust with chief
  geologists. The incumbents Stratum must displace or integrate with.

**Emerging AI mining analytics competitors:**
- **KoBold Metals:** Well-funded AI exploration company (Breakthrough Energy backed) using AI
  for greenfield mineral discovery -- different use case (exploration targeting) but shares the
  AI-for-geology thesis.
- **GoldSpot Discoveries:** Public company (TSX-V: SPOT) applying AI to mineral exploration
  targeting -- direct competitor in the drill targeting use case. Public company status and
  institutional mining relationships give it distribution advantages.
- **BHP, Rio Tinto, Newmont internal AI teams:** Major mining companies building internal AI
  capabilities for resource modeling and grade control. These represent both competition
  (in-house development) and validation (if majors are investing here, the problem is real).

**Moat assessment:** StratumAI's moat rests on site-specific model depth and production
reconciliation track record. A model validated against 3+ years of actual production data at a
specific mine is nearly impossible to replicate quickly. But building that track record takes
time and patient customers willing to run head-to-head validations.

---

## 9. Expansion Path

**Near-term (1-2 years):** Convert current pilots into paying long-term contracts with
documented production reconciliation data. Publish a case study with specific methodology so
third parties can evaluate claims. Expand within pilot accounts from single deposits to
company-wide deployments.

**Medium-term (2-4 years):** Expand beyond gold into copper (a strategic priority given the
energy transition demand surge), lithium, and nickel -- all deposit types with complex geology
where traditional interpolation struggles. Geographic expansion into Australia, West Africa,
and South America.

**Long-term (4+ years):** As the model is trained on more deposits across more geologies,
StratumAI builds a proprietary geological AI library -- trained representations of different
deposit types that transfer learning to new mines with less site-specific data. This creates
a compounding knowledge advantage and an eventual benchmarking product.

Integration with drone-based geophysics data, satellite imagery, and hyperspectral remote
sensing data would extend the model beyond drillholes into a full exploration intelligence
platform.

---

## 10. What Is Missing from Public Data

- **Production reconciliation data:** The $10M value per mine claim requires independent
  validation. Is this estimated value (model says the deposit is worth more) or realized value
  (actual production was better than the prior model would have predicted)?
- **Customer names and reference accounts:** No named customers or case studies are publicly
  available after six years of operation.
- **Revenue and growth trajectory:** Six years post-YC at 5 employees raises questions about
  growth rate, product-market fit at scale, and whether the mining sales cycle is a timing
  issue or a deeper adoption challenge.
- **Competitive benchmark data:** Head-to-head comparison of StratumAI grade predictions vs.
  kriging against production reconciliation data, with independent verification, is the key
  proof point that is not publicly available.
- **Regulatory and reserve reporting implications:** Resource estimates used for public company
  disclosure require sign-off by a Qualified Person (QP). Whether AI-generated estimates can
  satisfy QP sign-off requirements is a regulatory question affecting commercial adoption.

---

## 11. Founder Interview Questions

1. The $10M annual value per average mine is your headline claim. Walk me through the
   methodology: is this realized value demonstrated through production reconciliation (actual
   mill feed grade improvement), or is it modeled value based on resource estimate changes?
   Can you share the specific study?

2. You have been operating for 6 years post-YC with a team of 5. What has been the growth
   trajectory -- how many paying customers do you have, what is your ARR, and what has been
   the primary constraint on growth?

3. Mining geologists are famously skeptical of black-box AI models. How do you build trust
   with a chief geologist who has used kriging for 20 years? What does the pilot process
   look like, and what does a successful head-to-head comparison with kriging actually show
   in practice?

4. GoldSpot Discoveries is a public company on the TSX-V doing similar work in AI mineral
   targeting. What is your specific competitive differentiation versus GoldSpot, and have you
   competed with them in any direct deals?

5. The most valuable validation would be a documented case where your model predicted a drill
   result that kriging missed -- or vice versa. Can you walk me through a specific example
   from a customer's data?

6. Grade control (which material goes to the mill vs. the waste dump) is operationally very
   different from exploration resource modeling -- it requires near-real-time decisions in
   active mining environments. How does the product architecture handle the latency and data
   freshness requirements of grade control?

7. Resource estimates used for public company disclosure require sign-off by a Qualified
   Person under NI 43-101 (Canada) or JORC (Australia). Have you worked with QPs who have
   signed off on StratumAI-generated resource estimates for disclosure purposes? What was
   that process?

8. The energy transition is driving massive demand for copper, nickel, and lithium. These
   deposit types have very different geologies from gold vein deposits. How much re-work is
   required to adapt your model from a gold deposit to a porphyry copper deposit?

9. The major mining companies (BHP, Rio Tinto, Newmont) are building internal AI teams. Are
   they potential customers, potential in-house competitors, or both? Have you been in
   conversations with any majors?

10. What is your fundraising status and runway? After 6 years, what does the capitalization
    table look like, and what is the fundraising plan for the next phase of growth?
