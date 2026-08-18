# Aura Vision — VC Analyst Investment Memo

**YC Batch:** W19 | **Location:** London, United Kingdom | **Category:** SaaS, IoT, Computer Vision
**Team:** 10 (Jonathon Blok; Jaime Lomeli-Rodriguez - CTO; Daniel Martinho-Corbishley) | **Founded:** 2017 | **Website:** auravision.ai
**Data Confidence:** High — Multiple crawled pages including main site, about page, and extensive case studies page with named customers, specific ROI figures, and detailed deployment information. Company is clearly mature with strong evidence of commercial traction.

---

## Industry Reality and Underlying Pain

Physical retail has suffered from a fundamental analytics deficit relative to e-commerce for the past two decades. Online retailers have access to extraordinarily granular data: every click, every scroll, every path a user takes through a website, every product interaction, every cart abandonment, every A/B test result. They know exactly which page placements drive purchases, which layouts improve conversion, and which customer segments respond to which promotions. This data infrastructure has enabled e-commerce companies to optimize their stores with scientific rigor.

Brick-and-mortar retailers, by contrast, have historically operated largely on intuition, anecdote, and lagging indicators. Point-of-sale data tells them what sold, not why it sold or what nearly sold. Traditional footfall counters placed at store entrances count total visitors but cannot distinguish customers from staff, cannot track journey paths within the store, cannot measure dwell time at specific displays, and cannot segment visitors by demographic. Mystery shoppers and manual observation studies provide qualitative insight but are expensive, infrequent, and observer-effect-prone. The result is that physical retail store optimization — display placement, staffing levels, store layout — is driven by gut feel and periodic manual audits rather than continuous data.

The scale of the problem is enormous. Physical retail still accounts for approximately 80% of global retail sales despite decades of e-commerce growth. Even conservative estimates suggest that small improvements in conversion rates (the percentage of store visitors who make a purchase) translate into billions of dollars of incremental revenue across the industry. A 1% improvement in conversion rate for a 300-store UK retail chain would be worth tens of millions of pounds in annual revenue.

Aura Vision's case studies quantify this opportunity compellingly: Schuh identified a £9.9M annual revenue opportunity from optimal digital point-of-sale placement. DFS uncovered a £2M revenue opportunity from product placement changes. Krys Group found a €1.1M revenue uplift opportunity across 1,600 locations. These are specific, named customers with quantified outcomes, providing unusually strong evidence of the commercial value of in-store analytics.

## Why This Problem Deserves a Company Now

Aura Vision was founded in 2017 based on a specific insight from the founders' PhD work in computer vision: that deep learning algorithms applied to standard security camera footage could accurately count and segment store visitors for the first time. The enabling technology was deep learning — specifically, object detection and person recognition algorithms that became commercially viable with GPU acceleration around 2015-2016.

The key technical insight is that the cameras were already there. Almost every retail store of any size has security cameras as a standard infrastructure component. These cameras generate continuous video footage that, before Aura Vision, was only used for security review after incidents. By adding an AI processing layer to the existing camera infrastructure, Aura Vision can provide rich analytics without any additional hardware sensors, new data capture infrastructure, or in-store installation work. The "plug & play" framing — connecting a small APU device to the store's existing internet and camera network — is the direct consequence of this architectural insight.

The market timing in 2019 (YC batch) was appropriate because deep learning person detection had matured sufficiently to be reliable on low-quality CCTV footage. Earlier attempts at video analytics had failed on accuracy — the models were not good enough to consistently and correctly identify people, distinguish customers from staff, and estimate demographics reliably.

## What Customers Did Before

Before Aura Vision, retailers used a combination of: basic door-counting systems (infrared beam or thermal sensor footfall counters placed at entrances, typically accurate to within 5-10% of actual count but providing no journey or demographic data), manual observation audits (hired consultants counting customers and tracking paths on clipboards, expensive and infrequent), mystery shopping programs (providing qualitative insights on service and layout but not quantitative behavioral data), and loyalty card analytics (rich data but only for a subset of customers who opt into loyalty programs).

The Aura Vision case study for Kruidvat explicitly quantifies the improvement: "automatically segmenting staff from customers for 8% more accurate counts" versus the previous traditional footfall counter. Purple (the mattress company) saw "24% more accurate customer counts than the previous traditional footfall counter with automatic staff segmentation." These are direct, measured improvements over the prior state of the art in footfall measurement technology.

## Product Mechanics

Aura Vision's product works through a small APU (AI processing unit) device that connects to the store's existing CCTV camera network. The device processes video in real-time, applying computer vision models to identify and track individuals through the store. Key capabilities include:

Anonymous full-store analytics: every person in the store (customer or staff) is tracked through the store's camera network without storing personal identifying information. The system estimates age range and gender for demographic segmentation without using facial recognition. Journey mapping: the system records the path each individual takes through the store, enabling heatmaps showing which areas receive the most traffic and dwell time by zone. Segment analytics: customers are distinguished from staff automatically, providing accurate net customer counts. The "Ask Aura" feature allows retail teams to ask natural language questions about store performance ("Which entrance gets the most traffic on weekday mornings?") and receive instant answers.

The privacy architecture is built around anonymization — the system does not store identifiable video or face images, using computer vision to extract behavioral analytics without enabling individual tracking. This "privacy by design" approach is both a technical choice and a regulatory necessity in the EU context where GDPR applies strictly to personal data.

The deployment model is "plug & play": a small device connecting to existing camera and internet infrastructure, with Aura Vision handling the AI processing and surfacing analytics through a cloud dashboard. This low-friction installation is the key commercial enabler — a retailer can pilot Aura Vision in a single store within days rather than weeks.

## Key Wedge and Differentiation

Aura Vision's core wedge is using existing CCTV infrastructure to deliver analytics that previously required expensive purpose-built sensor networks. The "no new hardware" value proposition eliminates the primary barrier to adoption for in-store analytics: capital expenditure on new sensor infrastructure. This is why Virgin Media O2 could roll out across all 307 UK stores — the deployment cost and complexity of adding a camera network would have made full-estate rollout prohibitive, but adding an APU to existing cameras is feasible at scale.

The differentiation from traditional footfall counters (infrared, thermal) is qualitative: traditional counters give you a number at the door, Aura Vision gives you journey maps, demographic segments, zone dwell times, and the ability to ask questions. The differentiation from purpose-built retail analytics systems (like those using dedicated overhead sensors from Sensormatic or RetailNext) is the no-new-hardware advantage and the consequent deployment speed and cost.

## Customer Profile

Aura Vision's customer base is clearly multi-tier retail — the case studies span specialty retail (Gymshark, Onitsuka Tiger, Flannels), consumer electronics and telecoms (Virgin Media O2, Adidas, Purple), sports and outdoor (Decathlon), and even non-retail applications (Bedford City Council using CCTV for town center analytics, c2c rail for passenger counting). The range of use cases suggests the platform is genuinely flexible rather than narrowly applicable.

The buyer persona varies by company size. For large retail chains (Virgin Media O2 at 307 stores, Flannels at 50+ stores), the buyer is likely a Head of Retail Operations, Head of Insights, or Chief Retail Officer who controls the analytics and store optimization budget. For smaller retailers, the owner or Director of Retail is typically the decision-maker. Evaluation typically involves a pilot in one to three stores with defined success metrics before a broader rollout.

## Business Model and Pricing

No pricing information is publicly available. The model is almost certainly a SaaS subscription based on the number of stores connected to the platform, potentially with a per-camera or per-store fee plus a platform subscription for the analytics and "Ask Aura" dashboard. The ROI multiples cited in case studies (22X for Virgin Media O2, 9X for Adidas, 6X for Decathlon, 8X for Flannels) suggest the pricing is meaningfully below the value delivered, which is consistent with a growth-stage company still building its customer base.

## Competitive Landscape

Aura Vision competes in the retail analytics market against several categories of solutions. Traditional footfall counting companies (Sensormatic Solutions, Axis Communications with AXIS People Counter) provide basic counting but not the journey analytics or demographic segmentation that Aura Vision offers. Dedicated overhead sensor companies (RetailNext, Shoppertrack now part of Sensormatic) provide richer analytics but require new sensor hardware installation. Video analytics companies (Genetec, VCA Technology, Briefcam) use existing cameras but are more focused on security than retail analytics. Computer vision retail startups like Standard AI (formerly AiFi) and Trigo focus on autonomous checkout rather than analytics.

Aura Vision's specific combination of no-new-hardware deployment, privacy-by-design architecture, and natural language query interface ("Ask Aura") creates a differentiated position in this landscape. The most direct competitive threat would come from major camera manufacturers (Axis, Hikvision, Dahua) building analytics capabilities directly into their cameras, or from major CCTV management platform vendors (Genetec, Milestone) adding retail-specific analytics modules.

## Expansion Path

From the current position of serving UK and European retail chains, the natural expansion runs in three directions. First, geographic: the US retail market is larger and has similar camera infrastructure but less mature in-store analytics adoption. The case studies already include US deployments (Purple across 78 US showrooms, Neighborhood Goods across 3 US locations). Second, new verticals: Bedford City Council's town center application and c2c rail's passenger counting application demonstrate that the technology generalizes beyond retail to any space with existing CCTV and a need to understand human behavior. Third, product depth: the "Ask Aura" natural language interface represents a move toward AI-native analytics that can answer increasingly sophisticated questions as the underlying data model matures.

## What Is Missing from Public Data

Revenue figures and growth trajectory are not publicly disclosed. The pricing model and typical contract values are unknown. The hardware (APU) specifications and whether it is proprietary or a commodity device are not described. The accuracy rates of demographic estimation (age, gender) are not independently validated in public materials. Whether Aura Vision is profitable or still burning cash at a team size of 10 is not determinable.

## Founder Interview Questions

1. What is the current annual recurring revenue, and how has it grown since the W19 batch?
2. What is the typical contract value for a multi-store deployment like Virgin Media O2's 307-store rollout?
3. How does the demographic estimation (age, gender) work technically — are you using on-device inference or cloud processing, and what accuracy do you achieve on typical low-quality CCTV footage?
4. The "Ask Aura" natural language interface is mentioned on the website — how developed is this capability, and is it a live product or in beta?
5. Have you received any regulatory scrutiny or challenges from EU data protection authorities regarding the use of camera footage for demographic analysis, even with anonymization?
6. What is the largest competitive threat you are seeing — is it from traditional footfall counter vendors upgrading their capabilities, or from new entrants?
7. What does the sales motion look like for a new enterprise customer — how long is the typical sales cycle from first contact to signed contract?
8. Are the ROI figures in your case studies (22X, 9X, 8X) based on your own analysis or customer-reported outcomes, and what is the methodology?
9. What is the geographic split of revenue between UK, Europe, and the US, and which market is growing fastest?
10. With a team of 10, how are you structured — engineering vs. sales vs. customer success — and what is the plan for scaling headcount?
