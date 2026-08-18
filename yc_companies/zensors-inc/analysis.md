# Investment Memo: Zensors

**Company:** Zensors
**Batch:** YC S21
**Location:** San Francisco, CA
**Team Size:** 12
**Website:** https://www.zensors.com
**Tagline:** AI to understand and automate the physical world

---

## 1. Industry Reality and Underlying Pain

Large physical spaces — airports, retail stores, office campuses, warehouses, hospitals, hotels — generate enormous volumes of operational questions that are answered too slowly, too expensively, or not at all. How many people are currently in queue at Gate B12? Is the floor wet in aisle 7? Is the loading dock clear? Is this section of warehouse below required staffing density? These questions exist right now in physical environments, but the answers require either a human to go look or a bespoke sensor system designed for one specific query.

The current state is a patchwork of point solutions: occupancy sensors for one use case, LIDAR for another, a separate camera system for a third, manual labor for everything else. Each system is expensive to deploy, produces proprietary data formats, requires its own integration, and is trained for exactly one function. When an operations team needs a new answer — why is throughput lower on Tuesdays? — it typically cannot get it from existing systems without a new hardware deployment.

The underlying pain is that physical world operations run on a data deficit. Unlike digital systems where every click is logged, physical environments produce rich sensor data that operations teams cannot currently query effectively. This creates decisions made on intuition or lagging reports rather than real-time situational awareness.

---

## 2. Why This Problem Deserves a Company Now

Two technical shifts create the opening: foundation models trained on massive multimodal datasets (vision, video, text) can now perform spatial understanding tasks that previously required purpose-built models with extensive retraining; and commodity camera hardware already deployed in most large commercial spaces for security has become dense enough to serve as a sensor substrate for AI without requiring new hardware investment.

The practical implication is that a system can be trained to understand a physical space from cameras that already exist, rather than requiring customers to deploy bespoke sensor networks. This dramatically changes the economics of the first deployment.

The market timing argument is that foundation AI models have only recently become capable enough to generalize across spatial contexts, and the companies that build the training pipelines and deployment infrastructure now will hold the data advantage when the market scales.

---

## 3. What Customers Did Before

Prior to multimodal physical AI platforms:

- **Manual observation**: Supervisors and floor managers physically walking spaces, counting queues, checking safety compliance, and reporting issues — subjective, delayed, and labor-intensive.
- **Point-solution sensors**: LIDAR for occupancy, traditional CV systems for specific object detection (person counting, forklift detection), beacons for location tracking — each solving one problem with its own integration complexity.
- **Security camera footage reviewed post-hoc**: Cameras generate footage that operations teams cannot query in real-time and review only after an incident, converting reactive rather than predictive insights.
- **Manual reporting and spreadsheets**: Operations data aggregated through human-submitted reports on shift changes and floor walkthroughs — delayed, inconsistent, and incomplete.
- **Bespoke computer vision systems**: Large enterprises with sufficient budget built custom CV pipelines for specific use cases, but these require ongoing engineering investment and do not generalize.

---

## 4. Product Mechanics

Zensors operates as a physical AI platform with four integrated layers:

**Data Fusion Layer**: Ingests data from cameras, sensors (IoT devices), and external data sources (POS systems, scheduling software, weather), normalizing it into a standardized spatial data format. This normalization step allows AI models trained on one customer environment to transfer more readily to others.

**Multimodal AI Core with Spatial Guardrails**: Foundation AI models that run across video, time-series data, and text simultaneously. The spatial guardrail concept implies models are constrained by spatial context — the AI understands that certain events can only happen in certain zones of a space, reducing false positives from models that see video without understanding physical layout.

**Pre-Trained Vertical AI**: Industry-specific models trained on large labeled datasets for airports, retail, offices, and other verticals. The claim of high accuracy out of the box on day one implies customers deploy without the extensive site-specific retraining that legacy CV systems required — a major friction reducer.

**AI Agent Layer**: Automated decision-making agents that translate spatial insights into operational actions. Rather than producing a dashboard that a human must interpret and act on, agents can autonomously escalate incidents, alert staff, adjust schedules, or trigger downstream workflows.

---

## 5. Key Wedge and Differentiation

The wedge is the combination of multi-purpose AI (one system for multiple use cases) and fast time-to-value (pre-trained models that work on day one). This directly attacks the two reasons physical AI has historically failed at enterprise: high deployment cost and slow value realization.

The replace a dozen point solutions with a single AI positioning echoes the consolidation argument of horizontal software platforms. If a single Zensors deployment answers questions that previously required LIDAR, occupancy sensors, manual safety inspection, and custom CV models, the ROI case improves dramatically.

The spatial guardrail concept suggests Zensors is building domain-specific spatial understanding rather than simply wrapping a general-purpose vision model — which would give it an accuracy advantage in complex physical environments.

---

## 6. Customer Profile

Primary buyer: VP of Operations or Head of Facilities at a large commercial space operator (airports, large retail, hospitality, corporate campuses, healthcare). The buyer experiences pain in the form of safety incidents, throughput inefficiency, staffing imbalance, or compliance risk — and has already invested in camera infrastructure.

Secondary buyer: Chief Digital Officer or IT leader at enterprises undergoing digital transformation of physical operations.

Ideal customer characteristics: large physical footprint (multiple facilities or very large single facility), existing camera infrastructure, data-forward operations culture, and operations team with budget authority independent of IT.

The airport vertical appears to be a core focus based on published content, which makes strategic sense: airports have extreme complexity, high economic cost of inefficiency, existing dense camera coverage, and budget for technology that improves throughput and safety.

---

## 7. Business Model and Pricing

Pricing details are not public. The likely model for enterprise physical AI:

- **Platform subscription**: Annual or multi-year contract for access to the AI platform, agent layer, and dashboards — priced per facility, per camera, or per use case
- **Professional services**: Initial deployment, spatial mapping, model customization, and integration with existing operational systems
- **Expansion revenue**: Additional use cases within the same physical deployment, or expansion to new facilities within the same enterprise

With 12 employees and 4 open job postings, the company appears to be in early commercial stage with a few reference customers. The team size suggests they are still pre-scale.

---

## 8. Competitive Landscape

**Vertical physical AI competitors:**
- **Samsara**: Fleet and physical operations AI, strong in logistics and transportation, expanding into facility operations
- **Verkada**: Physical security camera platform expanding into operations analytics
- **Avigilon (Motorola Solutions)**: Enterprise video analytics, strong in security and access control

**Horizontal AI platform competitors:**
- **Cognite**: Industrial AI platform focused on oil and gas, manufacturing — similar multimodal fusion approach
- **Palantir**: Large enterprise data fusion and operations intelligence, much higher cost and complexity

**Startup competitors:**
- **Spot AI**: AI-powered security camera intelligence for business operations
- **Voxel**: Workplace safety AI using existing camera infrastructure
- **Dragonfruit AI**: Video analytics for retail and warehouse operations

The competitive landscape is crowded at the individual use-case level but fragmented at the platform level — Zensors bets that the multi-purpose, multi-vertical platform wins over individual vertical point solutions.

---

## 9. Expansion Path

Near-term expansion: additional verticals beyond airports. Retail (loss prevention, queue management, planogram compliance), healthcare (patient flow, staff utilization, hygiene compliance), and logistics (dock management, inventory movement, safety compliance) are natural extensions of the core platform.

Medium-term: expanding the agent layer to handle more complex multi-step operational decisions — moving from detection and alerting to autonomous action (automatically scheduling cleaning crews based on restroom sensor data, or adjusting gate staffing based on real-time arrival predictions).

Long-term: the operational data collected across hundreds of physical deployments becomes a benchmark dataset. If Zensors processes enough airport operations data, the company can offer airports benchmarking against comparable facilities — a data product that creates recurring revenue independent of any individual deployment.

---

## 10. What Is Missing from Public Data

- Revenue, customer count, and growth trajectory are not disclosed
- The description field in company.yaml is null, suggesting limited public profile management — possibly intentional given enterprise-focused go-to-market
- Named customer references are described as global companies without specifics — cannot assess concentration risk or industry mix
- The accuracy claims (high accuracy out of the box on day one) are not independently validated
- The competitive differentiation of the spatial guardrail concept versus general-purpose vision models is not quantified
- Team composition at 12 people is unknown — cannot assess engineering versus sales balance
- Founder Anuraag Jain background beyond Twitter and LinkedIn presence is thin in public data

---

## 11. Founder Interview Questions

1. You describe high accuracy out of the box on day one for industry-specific models — what does accuracy actually mean in your deployments (precision, recall, F1 on what event types?), and can you share a specific deployment example where accuracy was measured against ground truth?

2. The airport vertical appears to be a focus area based on your published content — how many airport deployments are live today, and what specific operational metrics have customers improved as a result of Zensors?

3. The replace a dozen point solutions with a single AI claim requires customers to remove and consolidate existing systems — how long does a typical enterprise decision cycle take from first contact to signed contract, and what are the primary objections that kill deals?

4. Camera infrastructure already exists in most target environments, which reduces deployment friction — but integration with existing VMS (video management systems) and security infrastructure is often complex. How do you approach the IT and security team in a customer organization?

5. Privacy is an obvious concern when deploying camera AI in public spaces — how do you handle GDPR and CCPA compliance in your deployments, and have you had any customer contracts delayed or lost because of privacy concerns?

6. You mention AI agents that automate operational decisions — give me a specific example of an agent deployed in production, the decision it automated, and the measurable outcome it produced.

7. With 12 employees, you appear to be in early commercial stage — what is your current ARR, and what is the constraint on growth: product readiness, sales capacity, customer procurement timelines, or something else?

8. The competitive landscape includes specialized vertical players (Voxel for safety, Spot AI for security analytics) and large incumbents (Samsara, Avigilon) — where does Zensors reliably win against each of these, and where do you lose?

9. Your platform processes physical world data from cameras and sensors — what data rights do you retain over the spatial and operational data you process, and are customers aware of and comfortable with your data model?

10. Anuraag, what is the founding story — what specific problem or customer interaction led you to start Zensors in 2019, and what has changed most about your vision for the company since then?
