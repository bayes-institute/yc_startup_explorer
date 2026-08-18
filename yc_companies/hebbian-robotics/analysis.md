# Hebbian Robotics - VC Investment Memo

**Company:** Hebbian Robotics | **Batch:** S26 (Summer 2026)
**Category:** Artificial Intelligence, Robotics, Data Science, Data Engineering
**Location:** San Francisco, CA | **Team Size:** 2
**Website:** https://hebbianrobotics.com/ | **YC Partner:** Diana Hu

---

## 1. Industry Reality and Underlying Pain

The robotics industry is in the midst of a data-driven training revolution. Following the
success of foundation models in language and vision, leading robotics labs and humanoid
companies have concluded that the path to general manipulation capability runs through
large-scale imitation learning on high-quality teleoperation data. Companies like Physical
Intelligence (PI), Figure, 1X, Apptronik, Covariant, and Skild are spending tens of
millions annually on data collection -- funding army-scale operations where humans remotely
operate robot arms to demonstrate tasks the model will learn to perform.

The resulting data market is nascent but growing explosively. Robotics data providers --
companies and academic labs that collect, curate, and sell teleoperation datasets -- are
being asked to supply datasets measured in thousands of hours of robot interaction footage.
But the market has a fundamental information problem: **buyers cannot efficiently verify
the quality of data before purchasing it, and sellers have no reliable way to demonstrate
quality without expensive proxy tests**.

What matters for robotics model performance is not visible in raw metadata (hours of
footage, number of episodes). What matters is whether the data contains sufficient hand-
object contact, diverse action primitives, consistent illumination, appropriate visual
motion, and coverage across object categories. The only current method to validate data
quality is to actually train a model on it -- which costs $10,000-$100,000 and takes weeks.
By the time quality problems are discovered, the data purchase has been made and training
budget partially consumed.

This creates a trust gap in the data marketplace: sellers must price low to account for
buyer risk, buyers over-specify requirements without being able to verify them, and the
overall efficiency of data capital allocation is poor.

---

## 2. Why This Problem Deserves a Company Now

**The physical AI data market is forming right now.** Humanoid and manipulation robotics
companies are raising billions and buying data at unprecedented pace. Standards for quality
have not yet been established. Companies that set those standards become infrastructure.

**Model training costs have made data quality evaluation economically critical.** A single
training run for a manipulation policy can cost $10,000-$100,000 in compute. If 20% of
the training dataset is low-quality, the training run produces a suboptimal model at great
expense. A $500-5,000 API call to pre-screen the data before training is an obvious ROI
trade.

**The founders have directly experienced this problem.** Brandon Ong built two-arm
industrial cleaning robots and was co-founder and CTO of Gigit AI (backed by Sequoia and
Pear VC). Kingston Kuan worked at Jane Street and Verkada. Their blog post on finetuning
Physical Intelligence's Pi05 model at $10K hardware cost (vs. the typical $20K setup)
demonstrates hands-on robotics model training experience that is rare.

**There is no existing solution.** No API-based, standardized quality measurement product
exists for physical AI data. The alternatives are manual visual inspection (slow and
subjective), custom scripts written by each lab for their own use, or simply training and
discarding.


---

## 3. What Customers Did Before

Before Hebbian Robotics, robotics data providers and buyers had three imperfect approaches:

**Manual visual review:** A trained team member watches samples of the recorded teleoperation
footage and subjectively assesses quality -- looking for blur, passive hands, non-
representative environments. This is slow (reviewing 100 hours of footage for a 1,000-hour
dataset takes weeks) and non-reproducible.

**Custom internal scripts:** Teams at well-resourced labs write Python scripts to extract
frame-level statistics -- blur scores using Laplacian variance, luminance histograms, basic
motion metrics. These scripts are ad-hoc, not validated against downstream model performance,
and not shared or standardized across the industry.

**Proxy training runs:** The most rigorous approach -- train a small model on a data sample
and evaluate policy performance. This is expensive in compute time and engineering effort and
provides results only after significant investment.

**Buying blind:** In practice, most data transactions involve buying primarily on metadata
claims (number of episodes, scene diversity descriptions, operator credentials) without
independent verification. The buyer absorbs quality risk through discounting or contractual
warranties that are hard to enforce.

---

## 4. Product Mechanics

Hebbian Robotics' core product is a REST API (currently in v1beta) that ingests robotics
training datasets and returns structured quality metrics. The current endpoint set:

**Video Characteristics (`GET /api/v1beta/quality/video-characteristics`):**
- Blur score (Laplacian variance or equivalent)
- Temporal Information (measuring frame-to-frame motion consistency -- key for detecting
  passive, static scenes)
- Luminance statistics (under/over-exposure, consistency across episodes)

**Hand Activity (`GET /api/v1beta/quality/hand-activity`):**
- Hand visibility (percentage of frames with visible hands)
- Active manipulation rate (percentage of frames where hands are actively manipulating an
  object -- critical for learning contact-rich tasks)
- Hand-object contact detection (whether the hand is actually touching the object)

**Content Diversity (`GET /api/v1beta/quality/content-diversity`):**
- Observed environments (diversity of backgrounds, workspace configurations)
- Visible and interacted objects (object category coverage)
- Action verbs (manipulation primitive representation)
- Object-action pairs (combinatorial coverage -- whether the dataset covers a wide variety
  of object-action combinations or is dominated by one task)

The associated data curation product is called **Pareto**, named after the Pareto
principle: a subset of a dataset typically explains most of the model improvement. Pareto
helps data providers identify and surface their highest-quality episodes for sale at
premium prices, and helps buyers curate a high-signal subset from a large dataset.

---

## 5. Key Wedge and Differentiation

The wedge is **domain-specific quality metrics that generalist video analytics will not
produce**. A commodity video quality API can measure blur and luminance. It cannot measure
hand-object contact frequency or object-action pair diversity -- metrics that require
understanding the physical manipulation task context.

Hebbian Robotics' metrics are grounded in the specific factors that predict robotics model
performance, not general video production quality. The blog evidence supports this: the
company has hands-on experience finetuning physical AI models and has built their metric
set around domain knowledge acquired from doing it themselves.

The secondary wedge is **being first to create a standard**. Quality metrics that become
the industry standard for robotics data transactions create a platform. If data providers
list quality scores alongside their datasets and buyers require Hebbian quality scores
before purchase, Hebbian becomes the measurement layer of the entire physical AI data
market -- analogous to what S&P credit ratings are to bond markets.


---

## 6. Customer Profile

**Primary customers (supply side): Robotics data providers**
- Companies whose business is collecting and selling teleoperation datasets
- Academic robotics labs that have generated datasets (DROID, BridgeData, Open-X
  Embodiment contributors) and want to understand and monetize data quality
- Robot fleet operators who collect data as a byproduct of operations and want to sell it
- Data collection startups targeting the humanoid training data market

These customers want: better visibility into which episodes are high vs. low quality, a
credible quality signal to include in sales collateral, and insight into where to invest
additional data collection effort.

**Secondary customers (demand side): Robotics model trainers**
- Foundation model companies for robotics (Physical Intelligence, Covariant, Skild)
- Humanoid robot companies (Figure, 1X, Apptronik, Agility Robotics)
- Large tech companies building robotic systems (Tesla Optimus, Amazon Robotics)
- Academic labs running large-scale training experiments

These customers want: pre-purchase dataset quality verification, post-purchase curation
support to identify highest-value episodes, and ongoing QC as data collection continues.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The most likely structures:

**Usage-based API pricing:** Per-hour of video processed or per-dataset-evaluation. This
aligns cost with value -- a large dataset costs more to evaluate but is also more important
to get right. Hebbian's specialized metrics likely command a premium over commodity video
analytics pricing.

**Subscription with volume tiers:** Monthly platform access fee plus per-evaluation usage
component. Suitable for data providers who evaluate new datasets regularly.

**Marketplace revenue share:** If Hebbian evolves toward operating a data marketplace
(where quality-certified datasets are bought and sold), revenue sharing on transactions
becomes a high-leverage model.

The current product saves buyers and sellers significant money on avoided bad training runs
and mis-priced data. At a price of $1,000 per dataset evaluation, the ROI is obvious if the
dataset costs $50,000 and a bad training run costs $50,000 in compute.

---

## 8. Competitive Landscape

**No direct competitor currently exists** in the physical AI data quality measurement space.
The market is too nascent for incumbents to have moved.

**Adjacent players:**
- **Scale AI:** The dominant data labeling company, expanding into robotics. Scale provides
  labeled data but does not provide quality metrics on unlabeled raw teleoperation footage.
  More likely a potential partner than a competitor.
- **Hugging Face / Lerobot:** Dataset hosting and open-source robotics dataset infrastructure.
  Does not provide quality measurement or curation tools.
- **Custom internal tools at major labs:** Physical Intelligence, Covariant, and others have
  internal data quality pipelines. They have not productized these as APIs. They could choose
  to do so, but their core business is building robots, not selling data infrastructure.
- **General video analytics platforms:** AWS, Google, Azure offer video intelligence APIs
  that lack physical manipulation domain specificity.

Hebbian's first-mover advantage in building the quality measurement standard is the primary
defense against future new entrants.

---

## 9. Expansion Path

**Near-term: Expand the metric set**
- Add proprietary metrics for specific task types (grasping, placement, bimanual coordination)
- Add trajectory quality metrics (smoothness, joint space coverage, velocity profiles)
- Add environment diversity metrics beyond object-action pairs

**Medium-term: Become the marketplace layer**
- Evolve from quality measurement API into a certified data marketplace: data providers submit
  datasets, Hebbian certifies quality, certified datasets are listed at higher prices with
  Hebbian's quality score attached
- This transforms Hebbian from a tool into a platform -- taking a transaction fee on every
  data sale, not just a service fee on every quality evaluation
- Analogy: from bond rating agency to bond trading platform

**Longer-term: Expand from quality to selection**
- Given quality metrics across a large dataset, the natural next step is recommending which
  episodes to include in a training run -- active data selection/curriculum learning
- This moves Hebbian from measurement to optimization, from infrastructure to intelligence
- The company's name (Hebbian, referencing Hebbian learning theory) suggests this
  longer-term thesis

**Vertical expansion: Beyond manipulation**
- Navigation data (for mobile robots and autonomous vehicles) has different but similarly
  large-scale quality measurement needs
- Drone footage and aerial robotics represent another data-intensive training category


---

## 10. What Is Missing from Public Data

- **Customer names and revenue:** No disclosed customers or ARR. The product is in v1beta --
  the maturity of the customer base is unknown.
- **Validation of metrics against model performance:** The critical open question is whether
  Hebbian's quality metrics actually predict downstream robotics model performance. The company
  needs to demonstrate that their quality metrics correlate with policy success rates.
- **Dataset format compatibility:** The robotics community uses heterogeneous data formats
  (RLDS, HDF5, custom schemas). How broad is Hebbian's format support, and what is the
  onboarding friction for a new data provider?
- **Whether they are building a marketplace or staying API-first:** The difference between
  a tooling company and a marketplace company is a 10x difference in eventual valuation.
- **Founder funding:** S26 is brand-new. YC funding is $500K standard. Are they raising a
  seed round, and what is the cash runway?
- **The Pareto product status:** Blog posts about Pareto exist from July 2026; whether
  Pareto is a separate product, a feature of the API, or primarily a marketing frame is not
  clear from public information.

---

## 11. Founder Interview Questions

1. Have you validated that your quality metrics -- specifically hand-activity and content-
   diversity scores -- actually predict downstream robotics model performance? Can you show
   a correlation between Hebbian quality scores and policy success rates across real
   training runs?
2. Who are your first paying customers, what are they paying, and what specific use case
   drove them to pay for a quality measurement API rather than relying on existing internal
   tools?
3. You are two people in a space requiring deep robotics domain expertise, infrastructure
   engineering, and enterprise sales simultaneously -- how are you dividing responsibilities,
   and where are the biggest gaps you need to hire into first?
4. The physical AI data market is forming rapidly. Have you had direct conversations with
   data teams at Figure, 1X, or Physical Intelligence, and if so, what is their feedback
   on what quality metrics they actually care about versus what you are measuring?
5. Walk me through the Pareto product specifically: is it a curation tool that helps data
   providers identify their best episodes for sale, a buyer-side tool for selecting episodes
   from a purchased dataset, or both -- and what does the product experience look like?
6. What dataset formats do you currently support, and what is the onboarding process for a
   data provider with a proprietary storage format? Where is the data processed -- in your
   infrastructure or in the customer's cloud?
7. Scale AI has the distribution, capital, and robotics data relationships to build this
   themselves. What is your specific defensibility if Scale decides to launch a data quality
   API in the next 12 months?
8. You mention in your blog that you finetuned Physical Intelligence's Pi05 model for
   approximately $10K -- have you used your own quality API to evaluate what made that
   dataset work or not work, and what did you learn?
9. The name Hebbian Robotics references Hebbian learning theory -- neurons that fire
   together, wire together. Is there a longer-term thesis embedded in the name, and what
   does the roadmap look like beyond quality measurement toward training curriculum or data
   selection?
10. What does the path to a certified data marketplace look like, and is that explicitly
    in your roadmap -- or are you planning to remain a tooling company that sits upstream
    of wherever data transactions happen?
