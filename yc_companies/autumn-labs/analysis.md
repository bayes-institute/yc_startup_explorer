# Autumn Labs — VC Analyst Investment Memo

**YC Batch:** S24 (Summer 2024) | **Location:** San Francisco, CA | **Category:** Industrial IoT / Manufacturing Intelligence
**Team:** 3 founders (Prathik Muppidi, Harsh Bhatt, Sam Monga) | **Founded:** 2023 | **Website:** https://www.autumnlabs.io/
**Data Confidence:** Medium — website and documentation are technically detailed, with Pegatron referenced as a customer. YC profile provides founder context. No revenue or contract data is publicly disclosed.

---

## Industry Reality and Underlying Pain

Modern manufacturing lines — particularly those involving robotic assembly, automated test stations, and industrial arms — generate enormous volumes of operational data that most factories cannot meaningfully act on. A robotic assembly cell might record thousands of sensor readings per second across dozens of parameters: cycle times, torque values, temperature profiles, test pass/fail results, and machine state transitions. This data is captured by PLCs, SCADA systems, or machine-native software and typically sits in siloed, vendor-specific formats that are difficult to aggregate, impossible to query across stations, and practically inaccessible to the engineers who most need it.

The consequence is that factories diagnose problems reactively rather than proactively. A yield drop is investigated after it has already produced defective units; a machine failure is diagnosed after it has stopped the line; a bottleneck is identified after it has held up a production run. Root cause analysis in this environment requires engineers to manually correlate data from multiple disconnected systems — MES logs, machine dashboards, email notifications from operators — a process that can take days and frequently fails to identify the true root cause.

The problem is particularly acute in advanced manufacturing that has adopted robots and automated test stations over the past decade, driven by labor shortages and quality requirements in sectors like consumer electronics, automotive electronics, and medical devices. These manufacturers have invested heavily in automation hardware but have not correspondingly invested in the software layer needed to monitor and optimize that automation.

## Why This Problem Deserves a Company Now

The timing is driven by the maturation of two enabling technologies: affordable edge compute and LLM-driven intelligence. Five years ago, aggregating real-time sensor data from a heterogeneous set of industrial machines required purpose-built hardware and expensive SCADA integration — projects costing $500K+ and taking 12 months. Today, commodity edge compute running modern software can perform the same data aggregation at a fraction of the cost.

The insight in Autumn Labs' positioning — "AI that stitches your machines, MES, documents, and emails into an actual smart factory" — is that the factory's knowledge is not just in machine data but also in documents, SOPs, emails, and tribal knowledge that engineers carry in their heads. LLMs can now serve as a semantic bridge between structured time-series data and unstructured operational knowledge, enabling root cause analysis that previously required experienced engineers to perform manually. This is a genuinely new capability that makes the value proposition of a platform like Autumn Labs significantly more compelling than older IoT monitoring tools.

## What Customers Did Before

The incumbent approaches to factory monitoring all carry significant limitations. Large manufacturers with internal IT capabilities have built custom integrations using OPC-UA connected to historians like OSIsoft PI or Honeywell Uniformance, feeding dashboards in tools like Grafana or Power BI. These systems are expensive to build (often $1M+ implementations), require ongoing maintenance by specialized industrial IT staff, and are typically limited to a single facility. They provide data visibility but not actionable intelligence — they show that a problem occurred, not why it occurred or what to do about it.

Smaller manufacturers — including contract manufacturers and suppliers of major OEMs like Apple and Tesla — lack the resources for custom integrations and instead rely on manual data collection: operators walking the line with clipboards, supervisors pulling reports from individual machine dashboards at the end of each shift. This approach is slow, error-prone, and produces insights hours or days after the underlying issue has occurred. The 30-minute setup claim from Autumn Labs — versus weeks or months for traditional integrations — is therefore a genuine and significant improvement.

## Product Mechanics

Autumn Labs deploys a monitoring platform that integrates with robotic stations, automated test stations, and industrial arms by connecting to the machine's native communication interfaces. The platform collects real-time metrics including station yield, throughput, cycle times, equipment state with second-level granularity, and test results at the unit level. All of this streams into a centralized dashboard providing live visibility across every station on the line simultaneously.

The product breaks down into three functional layers. The first is real-time operational visibility: live station metrics, equipment state tracking, and instant alerts for stations or processes that deviate from expected parameters. The second is product traceability: tracking each unit from serial number to final assembly, with full test history, pass/fail results, and station timing attached to each unit's record — critical for quality audits, warranty claims, and field defect investigations. The third layer is intelligence and prediction: SPC analysis across stations, anomaly detection for early identification of process drift, and predictive analytics for yield, throughput, and equipment health.

Setup is designed to be engineer-friendly: the company claims any station can be onboarded in under 30 minutes, implying the platform handles integration complexity rather than requiring factory engineers to write custom connectors. An SDK and CLI are available for programmatic integration. The explicit offer to handle architectures not yet natively supported suggests the team has built a flexible adapter layer.

## Key Wedge and Differentiation

The key wedge is the combination of rapid deployment and cross-station intelligence. Legacy manufacturing software vendors such as Rockwell Automation, Siemens Opcenter, and PTC FactoryTalk offer deep functionality but require months-long implementations and significant professional services engagement. Cloud-based IoT platforms offer flexible infrastructure but require factories to build the monitoring logic themselves. Autumn Labs offers the Datadog analogy: a developer-friendly, quick-to-deploy monitoring platform that provides intelligence out of the box rather than requiring the customer to build it.

The Pegatron logo visible on the website is a meaningful signal. Pegatron is one of Apple's primary contract manufacturers, assembling iPhones and other Apple products in high-volume, high-quality-requirement environments. A live deployment at a customer of that caliber validates both the product's technical capability and its ability to meet the trust and security requirements of enterprise manufacturing relationships.

## Customer Profile

The buyer is typically a VP of Manufacturing, Director of Operations, or VP of Engineering at a contract manufacturer or hardware product company. The user is the manufacturing engineer or process engineer who monitors the line daily. The evaluation process involves a pilot deployment on a specific line or set of stations, with the primary proof point being whether Autumn Labs identifies a yield or throughput issue that was previously invisible. The 30-minute setup claim is directly relevant: a fast-to-deploy platform means the pilot can produce real insights within hours rather than weeks.

## Business Model and Pricing

No pricing is publicly disclosed. The most plausible model (inference) is a SaaS subscription priced per station or per production line, potentially with a base platform fee plus a per-station expansion charge. Given the enterprise nature of the customer base, contract structures are likely annual with multi-year options, with pricing in the range of tens of thousands of dollars per line per year (inference). An implementation or onboarding service fee may also be charged given the hardware connectivity requirements.

## Competitive Landscape

The competitive landscape spans two segments. Legacy MES vendors — Siemens Opcenter, Rockwell FactoryTalk, SAP Manufacturing — are the incumbents in large enterprise manufacturing but carry prohibitive implementation costs for the mid-market. Modern industrial IoT platforms — Samsara, Rockwell FactoryTalk Edge, Plex Systems — address manufacturing monitoring but are not purpose-built for robotic and automated test station environments. The closest pure-play competitors are Sight Machine, Aspentech, and Tulip, which address manufacturing analytics with different technical approaches and higher implementation complexity.

The specific combination of robotic station integration, product-level traceability, and AI-driven root cause analysis in a developer-friendly deployment model is Autumn Labs' specific differentiation. The risk is that larger platforms accelerate their ML and developer-experience roadmaps, narrowing this gap over time.

## Expansion Path

The logical expansion path begins with deepening the integration library to cover more robot architectures and machine types, then expanding the intelligence layer to include more sophisticated predictive maintenance and automated quality control capabilities. Geographically, the East Asian contract manufacturing ecosystem — Taiwan, South Korea, Vietnam — represents a large opportunity where high-volume electronics assembly and increasing automation investment make the platform particularly relevant. A marketplace of integration partners such as systems integrators who can implement Autumn Labs at scale would accelerate this expansion without requiring direct headcount investment.

## What Is Missing from Public Data

No revenue figures, ARR, or number of production deployments are publicly disclosed. The specific robot architectures and machine communication protocols currently supported are not enumerated. The depth of the Pegatron deployment — whether it is a pilot or a production-wide implementation — is not described. No information about competitive displacements or win rates is available. The team's specific manufacturing domain experience (versus engineering and software experience) is not detailed.

## Founder Interview Questions

1. How many production stations are currently live on the Autumn Labs platform, and what is the total monitored manufacturing output value?
2. Can you describe the nature of the Pegatron engagement — is it a pilot or production deployment, and how many stations does it cover?
3. What is the set of robot and machine architectures you currently support natively, and how do you handle a factory with a machine type you have not seen before?
4. Who specifically deploys Autumn Labs — a manufacturing engineer, an IT engineer, or a systems integrator?
5. Walk me through a real root cause investigation that a customer ran on your platform — what was the issue and how did Autumn Labs surface it?
6. How do you handle the network security constraints of factory environments where internet connectivity may be limited or prohibited for certain machine networks?
7. What does the sales motion look like — do you sell top-down to VPs of Manufacturing or bottom-up through engineers? How long is the typical sales cycle?
8. What is your net revenue retention today?
9. Are the SPC analysis and predictive analytics AI-generated recommendations or rules-based alerts, and how do customers calibrate sensitivity?
10. The three founders have backgrounds in mechatronics engineering and software engineering. What manufacturing operations experience does the team have, and how are you compensating for any gaps?
