# Tenyks — VC Investment Memo

**Batch:** YC S21 | **Status:** Active | **Location:** Bulgaria (Cambridge University spinout) | **Team:** 11 | **Founded:** 2021

---

## 1. Industry Reality and Underlying Pain

Brick-and-mortar food service — quick service restaurants (QSRs), casual dining, drive-thrus, and coffee chains — is a business of inches. Operators compete on service speed measured in seconds, labor costs that routinely exceed 25% of revenue, and guest experience metrics that directly translate to loyalty and repeat visits. A major QSR franchisee operating 100 locations generates $300M+ in annual revenue; even a 1% improvement in throughput or a 2% reduction in labor cost represents millions of dollars.

The central problem is that restaurant operators are flying blind. They have substantial camera infrastructure — the average QSR has 8–20 security cameras — but these cameras were installed for theft deterrence and loss prevention, not operational intelligence. Management historically relies on anecdotal observations, mystery shopper reports, and lagging POS data to make decisions about staffing, layout, and service flow. By the time a manager knows there was a 20-minute queue spike at 12:15 PM on Tuesday, the opportunity to intervene has long passed.

The resulting waste is quantifiable and large: understaffed peak periods lead to customer walk-offs and revenue loss; overstaffed slow periods burn labor budget; inconsistent food prep creates order errors costing hundreds of dollars per store per month; poor kitchen flow creates idle time that compounds during rush periods.

---

## 2. Why This Problem Deserves a Company Now

Two enabling technologies converged to make camera-based operational intelligence viable in 2021 and beyond:

First, Vision-Language Models (VLMs) matured sufficiently to enable comprehensive, general-purpose understanding of video footage without requiring purpose-built computer vision models trained on narrow tasks. The ability to ask arbitrary questions of video footage — how many customers are in queue? is the fry station unmanned? — was not commercially viable before transformer-based multimodal models became accessible.

Second, QSR operators began facing acute labor market disruption after 2020. Rising minimum wages in the US (and globally), post-pandemic labor shortages, and declining applicant pools forced operators to do more with fewer people and to be more deliberate about how labor hours were deployed. This elevated the value of labor optimization tools from nice-to-have to critical for margin survival.

The timing of Tenyks' QSR pivot — which appears to have happened after the initial YC S21 batch — is well-suited to this moment.

---

## 3. What Customers Did Before

Before Tenyks, QSR operators addressed operational visibility through:

- **Mystery shoppers:** Third-party audit firms that dispatch observers to rate service speed, order accuracy, and hospitality. Expensive ($50–$200 per visit), infrequent (monthly at best), and subject to observer effect — staff behave differently when they know they might be observed.
- **Manual timing studies:** Industrial engineers timing service steps with stopwatches during site visits — a practice borrowed from manufacturing lean programs. Accurate but extremely labor-intensive and not scalable.
- **POS data analysis:** Transaction-level data from point-of-sale systems shows aggregate throughput but cannot explain the operational root cause of slow periods or high error rates.
- **Video review after incidents:** Managers reviewing camera footage only after a complaint, incident, or loss prevention trigger — entirely reactive, not predictive or continuous.
- **Call center monitoring services:** Some large chains use offshore teams in the Philippines and similar locations to manually review camera footage and flag issues — high cost, high latency, and limited to what a human reviewer can notice in sampled footage.

---

## 4. Product Mechanics

Tenyks integrates with a restaurant's existing camera infrastructure — no new hardware is required. This is the critical unlock: QSRs already have cameras; the deployment barrier is software-only.

The platform deploys VLMs and specialized computer vision models to analyze live and recorded video feeds across multiple dimensions simultaneously:

- **Queue monitoring:** Real-time tracking of customer count and queue depth, with alerts when queues exceed thresholds that trigger walk-offs.
- **Service time tracking:** End-to-end timing from customer arrival to order receipt, broken down by station and service step.
- **Staff movement analytics ("spaghetti charts"):** Visual mapping of staff movement paths to identify wasted motion, bottlenecks, and imbalanced station coverage.
- **Order accuracy verification:** Automated checking of assembled orders before handoff, cross-referenced with POS records.
- **Labor optimization recommendations:** Historical traffic pattern analysis to generate staffing level recommendations per shift and time slot.
- **Drive-thru flow analytics:** Queue length and vehicle wait time monitoring at the drive-thru lane.
- **Gamified staff dashboards:** Real-time feedback loops for employees on their own performance metrics, creating accountability and motivation.

The QSR case study documents a 38% reduction in guest wait time (from 5.39 to 3.77 minutes average service time), 30% throughput increase, $78K additional annual revenue per store (4.8% lift), and $32K in annual labor savings per store (2% optimization). These are published outcome numbers from a real deployment, not projections.

---

## 5. Key Wedge and Differentiation

Tenyks' technical moat is the origin of its technology: a PhD research spinout from Cambridge University with a US patent covering methods for extracting concepts from visual information. This is not a thin wrapper on a commodity vision API — the founders have deep expertise in explainable computer vision and VLMs, and the patent suggests defensible IP at the model architecture level.

The go-to-market wedge is the "no new hardware" deployment model. Competing camera analytics platforms typically require hardware upgrades or proprietary camera systems. Tenyks' software-only integration removes the largest friction point in the sales cycle: the capital expenditure argument. A franchisee can trial Tenyks on existing infrastructure with no upfront hardware cost.

The QSR vertical focus also creates compounding advantages: as Tenyks deploys in more restaurants, its models see more varied operational environments, improving accuracy and enabling benchmarking — franchisees can see how their performance compares to peers, a powerful engagement mechanism.

The "from call to insights in 3 days" onboarding claim is meaningful. Enterprise software that deploys in days rather than months has a fundamentally different sales motion and expansion dynamic.

---

## 6. Customer Profile

The primary customer is a QSR franchisee — either a multi-unit operator (10–200 locations) or a larger franchise group. Key characteristics:

- Existing camera infrastructure (nearly universal in QSR).
- Margin pressure from rising labor costs and food inflation.
- Accountability to a franchisor for speed-of-service and order accuracy metrics.
- Operational management team that lacks dedicated data science or analytics resources.

Secondary customers include full-service restaurants, bar and brewery operators, coffee shops, and franchise parent companies that want visibility into franchisee performance across their entire network.

The Fortune 500 customer mentioned in the company description likely represents a franchise parent organization, a food service management company, or a large QSR chain operator — this is the high-value enterprise tier that could drive significantly larger contract values than individual franchisees.

---

## 7. Business Model and Pricing

The pricing page exists but tier details are not publicly disclosed, which is typical for enterprise B2B SaaS. Based on the industry context and the value delivered (the case study documents $110K+ in annual value per store), Tenyks is likely pricing in the range of:

- Per-location SaaS subscription: $500–$2,000/month per store.
- Potentially per-camera pricing in lower tiers.
- Enterprise agreements for large franchise groups likely involve discounted per-location rates with annual or multi-year commitments.

The pricing model benefits from strong unit economics: the software cost per store is a small fraction of the documented ROI ($78K revenue uplift + $32K labor savings = $110K annual value per store), leaving room for meaningful subscription pricing while maintaining a compelling payback for customers.

The "100+ restaurants trust Tenyks" claim, if accurate and at even $1,000/month per location, implies $1.2M+ ARR from the restaurant segment alone.

---

## 8. Competitive Landscape

**Presto Automation:** Deploys AI voice and computer vision at drive-thrus, but focused on order-taking automation rather than operational analytics. Requires hardware integration.

**Valyant AI:** Voice AI for drive-thrus, not visual operational intelligence.

**Envision AI / Dragonfruit AI:** Computer vision platforms for enterprise, including food service, but typically require custom model training and longer implementation cycles.

**Sift Analytics:** Drive-thru analytics using cameras, competing directly in the QSR space but with less sophisticated VLM-based analysis.

**PAX8 / Restaurant365 / Crunchtime:** Back-office restaurant management platforms that handle labor scheduling and food cost analytics from POS data — complementary rather than directly competitive, but represent potential integration points or acquirers.

**Manual/offshore alternatives:** The explicit competitive alternative described in Tenyks' own materials — call centers in the Philippines doing manual video review — represents the status quo that is most directly displaced.

Tenyks' Cambridge research heritage and US patent position it well against newer entrants building on commodity vision APIs, though the competitive landscape in restaurant AI is moving quickly and several well-funded competitors are entering.

---

## 9. Expansion Path

**Horizontal QSR expansion:** The 100+ restaurant base, if it includes multiple franchise brands, provides a template for expanding to new brands and franchisors. A single partnership with a QSR parent company (McDonald's, Yum Brands, Restaurant Brands International) could unlock thousands of locations.

**Vertical expansion within existing locations:** Adding capabilities beyond operations — alcohol compliance verification, food safety monitoring (temperature, handling procedures), customer sentiment analysis — deepens the platform's value and increases switching costs.

**New verticals:** Retail (loss prevention, queue management, staff productivity), healthcare (patient flow in clinics and hospitals), and logistics (warehouse operations monitoring) all have camera infrastructure and operational visibility needs that share structural similarities with QSR.

**Benchmarking and data network effects:** As the dataset of operational footage across hundreds of locations grows, Tenyks can offer peer benchmarking — your drive-thru speed is in the bottom quartile for your geography — a product feature that becomes more valuable as the network grows and creates lock-in.

**Franchisor-level enterprise sales:** Selling to a franchisor who mandates Tenyks deployment across their franchisee network is a fundamentally different go-to-market than selling to individual franchisees — it represents a step-function increase in distribution efficiency.

---

## 10. What Is Missing from Public Data

- **ARR and growth rate:** The "100+ restaurants" claim does not translate directly to ARR without pricing information. Whether this represents $500K or $5M in ARR is unknowable from public data.
- **Fortune 500 customer identity and size:** A single Fortune 500 customer could represent a very large contract or a small pilot — the revenue impact is unclear.
- **Churn:** Restaurant closures and franchisee turnover are high in the QSR space. Whether Tenyks retains subscribers through ownership changes is unknown.
- **Pricing architecture:** The pricing page reveals no tier details. Whether there is a self-serve tier or all deals are enterprise sales-led is unclear.
- **Technical depth vs. API wrapper:** While the Cambridge PhD and US patent are credible signals of technical depth, the degree to which core models are proprietary versus built on top of commodity VLM APIs is not disclosed.
- **Path to US market:** Currently described as based in Bulgaria with restaurant customers — whether the 100+ restaurants are primarily European or US-based matters enormously for the growth trajectory.
- **Competition dynamics:** The QSR AI space is moving fast; whether Tenyks is winning head-to-head competitive evaluations against well-funded US-based competitors is unknown.

---

## 11. Founder Interview Questions

1. Your case study documents $110K+ in annual value per store from a single QSR pilot. What is your current average contract value per location, and how does pricing scale for multi-unit operators versus individual franchisees?

2. You claim 100+ restaurants. What is your total ARR today, and what is the ARR split between individual franchisees and enterprise (franchise parent) customers?

3. The Cambridge PhD and US patent are strong technical signals. Can you walk me through specifically what the patent covers and how it creates a defensible advantage over competitors building on top of commodity vision APIs?

4. Your Fortune 500 customer — what does that relationship look like in terms of contract scope, number of locations, and potential expansion? Is this an enterprise pilot or a rolled-out production deployment?

5. Restaurant churn is structurally high — locations close, ownership changes hands. What is your net revenue retention, and how do you handle contract continuity through franchisee ownership transitions?

6. You are based in Bulgaria but selling primarily to QSR operators. Where geographically are your 100+ restaurant customers — Europe, US, or both — and what is your go-to-market strategy for the US franchise market specifically?

7. The "no new hardware" pitch is a powerful wedge for the initial sale. What happens at renewal — do customers stay because the ROI is compelling, or are you seeing churn as operators try competitive solutions after the first term?

8. Who are the 2–3 competitors you most frequently encounter in QSR sales cycles, and what is your win rate against each of them?

9. What does it take to get a QSR franchisor to mandate your platform across their franchisee network — have you closed any such deals, or are all current customers individual franchise operators choosing Tenyks independently?

10. Your team is 11 people. As you scale from 100 to 1,000 restaurants, what breaks first — sales capacity, customer success, model accuracy, or infrastructure — and where does the next round of capital go?
