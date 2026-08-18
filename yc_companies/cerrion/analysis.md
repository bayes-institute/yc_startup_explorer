# Cerrion — VC Analyst Investment Memo

**YC Batch:** S22 | **Location:** Zurich, Switzerland | **Category:** Computer Vision / Industrial AI / Manufacturing Intelligence
**Team:** 16 | **Founded:** 2021 | **Website:** cerrion.com
**Data Confidence:** Medium-High — Cerrion has two public funding rounds ($5M in September 2024, $18M in November 2025 from Axios coverage), a named enterprise customer (Pepsi supplier), and a credible technical founding team with PhD-level computer vision credentials. No ARR figures, customer count, or retention data are publicly available.

---

## Industry Reality and Underlying Pain

Manufacturing lines are among the most expensive physical assets in the world to operate. A bottling line producing 500 units per minute has a throughput value of $5-$50 per minute depending on the product. A single undetected anomaly — a fallen bottle, a misaligned cap, a label applied at the wrong angle — can trigger a cascade: bottles back up, the line jams, production stops, and an engineer must physically inspect and clear the line. The downtime cost of a 30-minute shutdown on a high-speed production line can reach $50,000-$500,000 in lost throughput and restart costs.

The traditional approach is manual quality control: human inspectors walk the line or watch camera feeds for problems. This fails in three fundamental ways. First, human attention degrades over the course of a shift — a person watching a high-speed line for 8 hours will miss anomalies that they would catch in the first hour. Second, the volume and speed of modern production lines exceeds human inspection capacity — 500 bottles per minute is 30,000 per hour; no human can track individual units at that rate. Third, many problems are visible only in aggregate patterns that cannot be detected by moment-to-moment observation.

Statistical sampling (pulling 1-in-100 units for inspection) misses the vast majority of defects and cannot detect real-time process drift before a large batch is affected. Existing automated inspection systems (inline vision systems from Cognex, Keyence, or Teledyne) solve for specific, pre-programmed defect types but require expensive custom installation, can only check for defects they were explicitly programmed to detect, and break when the production environment changes.

## Why This Problem Deserves a Company Now

Three converging forces make 2022-2026 the right window for a new approach:

1. **Deep learning has crossed the threshold for production-environment computer vision.** Earlier vision systems required controlled lighting, rigid camera positioning, and explicit rule-based defect definitions. Modern deep learning models can learn what "normal" looks like from raw video and flag deviations without programming. This makes deployment dramatically simpler and removes the need to enumerate every possible defect type upfront.

2. **Standard CCTV hardware is now high-resolution and ubiquitous.** Most manufacturing facilities already have extensive camera coverage installed for security. Cerrion ability to leverage existing CCTV cameras rather than requiring specialized industrial cameras eliminates the largest infrastructure cost and procurement barrier.

3. **Industry 4.0 pressure has made ROI conversations easier.** Manufacturing executives are under active pressure to demonstrate digital transformation. A system that reduces line downtime and improves yield — with a clear before/after metric — fits directly into capital expenditure frameworks that already exist.

## What Customers Did Before

Manufacturing customers addressed production line monitoring through four approaches:

- **Human line operators and quality inspectors:** Standard staffing at most facilities. High ongoing labor cost (typically $40-$70K fully loaded per inspector per year), subject to fatigue and attention degradation, and incapable of real-time reaction at machine speeds.

- **Statistical process control (SPC) and sampling:** Pulling periodic samples for inspection catches systemic problems eventually but misses transient events and requires a defect to have already affected a batch before detection occurs.

- **Inline machine vision systems (Cognex, Keyence, Teledyne):** Purpose-built for specific inspection tasks (label presence, cap torque, fill level). Excellent for the specific defect they were designed to catch; cannot detect novel anomalies. Require specialized installation and programming. Cost $50K-$500K per inspection station.

- **OEM production equipment sensors:** Detect equipment malfunctions but not production outcome problems — a bottle can pass through a properly functioning line and still emerge defective.

None of these provide a general-purpose, real-time view of what is actually happening on the line as a system.

## Product Mechanics

Cerrion operates as a video AI platform with three core technical components:

**Baseline Learning:** The system is deployed on existing CCTV cameras and trains on historical and real-time video to develop a model of normal production behavior. This is not rule-based ("detect if bottle is fallen") but pattern-based ("learn the statistical distribution of all observable events across this line"). This is methodologically distinct from traditional machine vision systems.

**Real-Time Anomaly Detection:** Once a baseline is established, Cerrion monitors the live video stream continuously and flags deviations from the learned normal. The system can detect problems that were never explicitly programmed — it finds anomalies that human operators would eventually notice but catches them minutes or hours earlier.

**Automated Response Triggering:** Beyond detection, the platform connects to production control systems to trigger automated responses (alerts, line slow-downs, stop signals) before a minor problem becomes a major jam. The Pepsi supplier example — detecting a fallen bottle before it blocks a 500-bottle-per-minute line — illustrates the economic value directly.

**Continuous Improvement Loop:** The system accumulates production data over time, enabling root cause analysis on recurring problems and predictive maintenance signals beyond real-time anomaly detection.
## Key Wedge and Differentiation

Cerrion primary differentiation is the use of existing CCTV infrastructure combined with a self-learning, anomaly-based model. This creates two structural advantages:

1. **Deployment cost and speed:** Because Cerrion uses cameras already installed in the facility, the capital cost of deployment is dramatically lower than purpose-built inspection systems. A traditional inline vision system requires custom mounting, controlled illumination, and weeks of commissioning. A Cerrion deployment can start with software configuration and camera access credentials.

2. **Breadth of detection:** A programmed vision system can only detect what it was programmed to detect. Cerrion anomaly detection model can flag any observable deviation from normal — including problems that operators did not anticipate. This is a fundamentally different (and broader) inspection capability.

The founding team technical credibility is a significant differentiator in enterprise manufacturing sales. Nikolay Kobyshev holds a PhD in computer vision from ETH Zurich and previously built Assaia (computer vision for airport ground operations). This is not a team applying generic AI to manufacturing; it is a team with domain-specific computer vision expertise.

## Customer Profile

**Primary buyer:** VP of Operations, Director of Manufacturing, Plant Manager at mid-to-large manufacturing companies in food and beverage, consumer goods, pharmaceuticals, and automotive/electronics manufacturing.

**Secondary buyer:** Quality Directors and Continuous Improvement (CI) teams who own defect rate and OEE (Overall Equipment Effectiveness) metrics.

**Economic profile:** Facilities with high-speed production lines where downtime cost is material. The ROI case is strongest where a 30-minute shutdown has a cost that exceeds Cerrion annual contract value.

**Named customer:** A Pepsi supplier operating at 500 bottles/minute is the single public reference — a credible-scale food and beverage customer.

## Business Model and Pricing

Pricing is not publicly disclosed. Based on the product type and customer profile, the likely model is:

- **Per-line or per-facility SaaS subscription:** Annual contract priced per production line monitored, likely $30K-$150K per line per year depending on camera feeds, detection complexity, and integration depth
- **Implementation/onboarding fee:** For enterprise deployments, a professional services component covering baseline learning, integration, and alerting configuration
- **Expansion via additional lines:** Natural land-and-expand motion — prove ROI on one line, expand to the full facility, then to additional facilities

Total contract value for a large manufacturing company with 10+ lines across multiple facilities could reach $1M-$5M annually.
## Competitive Landscape

| Competitor | Strength | Gap vs. Cerrion |
|---|---|---|
| Cognex | Market leader in industrial machine vision; deep OEM relationships | Rule-based, not anomaly-learning; requires custom programming per defect type; expensive specialized hardware |
| Keyence | High-precision inline inspection systems | Not camera-agnostic; not video AI; same programming limitations |
| Instrumental | AI-powered PCB and electronics manufacturing inspection | Electronics-focused; not food/beverage or general manufacturing |
| Landing AI (Andrew Ng) | Visual inspection AI for industrial use cases | Broader AI platform play; less real-time/operational focus |
| Samsara | IoT sensors and video AI for operations | Primarily safety and fleet management; not production line anomaly detection |

Cerrion closest competitors in the self-learning video anomaly detection space are Landing AI and a small set of industrial AI startups. The incumbents (Cognex, Keyence) are strong in their specific domains but structurally unable to offer the "learn from existing cameras" model because their business model is built on selling proprietary hardware.

## Expansion Path

**Near-term (0-18 months):**
- Deepen food and beverage vertical penetration — the Pepsi supplier is a strong reference; expand within the same supply chain
- Add predictive maintenance signals alongside real-time anomaly detection

**Medium-term (18-36 months):**
- Expand to pharmaceutical manufacturing — a higher-margin vertical where compliance requirements (FDA 21 CFR Part 11, GMP) make video-based documentation valuable
- Automotive and electronics: higher defect cost per unit, sophisticated quality infrastructure that Cerrion would augment
- Build a cross-facility production intelligence layer — aggregate anomaly data across all customer lines

**Long-term:**
- Become the operating system for manufacturing production intelligence
- Potential acquisition target for major industrial automation companies (Siemens, Rockwell Automation, Honeywell)

## What Is Missing from Public Data

- ARR and growth rate — the funding rounds provide capital context but no revenue signal
- Customer count and geographic distribution
- Average contract value and sales cycle length — manufacturing enterprise sales is notoriously long (6-18 months)
- Baseline learning timeline — how many hours/days of video does the system need before reliably detecting anomalies in a new environment?
- False positive rate — in manufacturing, an alert that triggers a false line stop has real cost
- Integration complexity with existing MES and PLC infrastructure

## Founder Interview Questions

1. The Pepsi supplier reference is compelling. Walk me through that specific deployment — what was the installation process, how long did the baseline learning take, what false positive rate did you achieve, and what is the quantified downtime reduction over the first 12 months?

2. Nikolay, you built Assaia for airport ground operations — computer vision detecting irregularities at airport gates. What translated directly from that experience to manufacturing, and what turned out to be fundamentally different about the manufacturing environment?

3. Your competitive position rests on using existing CCTV cameras. What happens when a prospective customer cameras are low-resolution, poorly positioned, or have inadequate frame rates? Do you require them to upgrade, and how often does that become a barrier to closing?

4. Manufacturing enterprise sales typically has 9-18 month sales cycles involving procurement, IT, OT security, and operations teams. What does your current sales motion look like, and how are you accelerating the cycle?

5. The $18M round (November 2025) was a significant step up from $5M (September 2024). What were the specific milestones — customer count, ARR, product capabilities — that justified that valuation, and what is the next fundraise milestone?

6. Computer vision anomaly detection depends on the quality and consistency of the video signal. How does Cerrion perform when production conditions change — shift changes that alter lighting, seasonal product variations, equipment changeovers? Is baseline relearning required?

7. Industrial AI has had many false starts because OT environments are notoriously hostile to cloud-connected software — air-gapped networks, legacy PLCs, security-conscious IT departments. How are you handling the OT/IT integration challenge?

8. With 16 people, you are still a small team selling to large manufacturing enterprises. What does your customer success and deployment capacity look like, and what is the constraint on how many simultaneous deployments you can run?

9. The food and beverage vertical is your current beachhead. Which vertical do you believe has the highest long-term value per customer — food/beverage, pharma, auto, or electronics — and why?

10. Siemens, Rockwell Automation, and Honeywell all have meaningful investments in factory digitalization AI. Are they potential partners, potential competitors, or potential acquirers — and how does your strategic roadmap account for each possibility?
