# IoTFlows Inc -- Investment Memo

**Batch:** YC W22
**Founded:** 2020
**Location:** Atlanta, GA
**Team Size:** 60
**Tagline:** Plug-and-play AI platform with sensors and dashboards for manufacturers

---

## 1. Industry Reality and Underlying Pain

Manufacturing is an industry where machines represent the largest capital investment and where downtime is the most expensive operational event. A single CNC machine going down on an automotive production line can cost $10,000-$50,000 per hour in lost production, expedited shipping costs, and downstream schedule disruption. Yet the majority of manufacturing plants -- particularly the mid-size facilities in the $50M-$500M revenue range -- have near-zero real-time visibility into what their machines are actually doing.

The fundamental problem is instrumentation debt. Most industrial equipment was designed and manufactured before the era of networked sensors. A CNC mill, a packaging line, a robotic welding cell -- these machines generate enormous operational signal (vibration, temperature, cycle count, acoustic signature, power draw) but have no mechanism to capture, transmit, and interpret that signal in real time. Plant managers know their Overall Equipment Effectiveness (OEE) is poor -- industry benchmarks suggest the average manufacturing plant operates at 60-65% OEE versus a theoretical maximum of 100% -- but they cannot identify in real time which machines are underperforming, why, or what the cost is.

The consequences: maintenance is reactive rather than predictive (fix it when it breaks, not before), production planning is based on historical averages rather than real-time machine state, downtime events are logged manually on paper clipboards if at all, and root cause analysis happens days or weeks after the event when memories have faded and data is unavailable.

The market for manufacturing operations technology (MOT), industrial IoT monitoring, and predictive maintenance collectively represents a multi-hundred-billion-dollar global market, with particularly strong tailwinds from the reshoring trend in the United States, Industry 4.0 adoption pressure, and labor shortages that make labor productivity visibility more valuable than ever.

---

## 2. Why This Problem Deserves a Company Now

Several forces converged around 2020-2022 to make IoTFlows approach viable:

**Sensor cost collapse:** Edge-capable IoT sensors with wireless connectivity, sufficient processing power for onboard inference, and industrial-grade ruggedization have dropped dramatically in cost. A sensor that cost $500-$1,000 per unit in 2015 now costs $100-$200. This changes the ROI math for attaching sensors to every machine in a 50-machine shop.

**AI/ML for anomaly detection:** Vibration signature analysis, acoustic monitoring for bearing wear, and thermal anomaly detection have historically required expensive specialist engineers. AI models can now detect these signatures at a quality level comparable to expert human analysis, making predictive maintenance accessible to facilities without in-house reliability engineers.

**Cloud cost reduction:** The cost of ingesting, storing, and processing continuous time-series data from hundreds of machines in real time has dropped to the point where a SaaS subscription model is economically viable at mid-market manufacturing scale.

**Workforce changes:** Experienced maintenance technicians who could diagnose bearing wear by the sound of a machine are retiring. AI-powered diagnostics can partially replace that institutional knowledge with documented, reproducible analytical processes.

**Reshoring imperative:** The US manufacturing base is under pressure to increase output without proportionally increasing headcount. Operational efficiency tools that improve OEE by even 5-10 percentage points can substitute for significant additional labor.

---

## 3. What Customers Did Before

The pre-IoTFlows reality in manufacturing operations monitoring:

- **Paper-based downtime logs:** Operators write downtime events on clipboards. These logs are reviewed in weekly meetings. By the time the data is analyzed, the machine that was down Monday is already down again.
- **Manual OEE calculation:** Plant managers pull production data from ERP systems, manually calculate OEE in Excel, and produce reports that are 1-2 weeks stale by the time they reach decision-makers.
- **Break-fix maintenance:** Machines are repaired when they fail. Planned maintenance happens on calendar schedules regardless of actual usage or condition, resulting in both over-maintenance and under-maintenance.
- **Vibration analysis by specialists:** Larger facilities contract with vibration analysis specialists who perform periodic audits using handheld tools. These audits are expensive, infrequent (quarterly at best), and capture only a snapshot rather than a trend.
- **Expensive enterprise solutions:** SAP PM, IBM Maximo, Emerson AMS, Rockwell FactoryTalk -- enterprise-grade platforms requiring 12-18 month implementation projects, dedicated IT support, and $500,000+ implementation costs before a single machine is monitored. Inaccessible to the mid-market.

---

## 4. Product Mechanics

IoTFlows offers a hardware-plus-software platform combining proprietary sensors with a cloud-based analytics and operations management platform.

**Hardware products:**

- **SenseAi:** A wireless, magnetically-attached vibration and acoustic monitoring sensor. Installs in 2 minutes with no wiring. Monitors vibration (RMS, crest factor, kurtosis, peak velocity, FFT spectral analysis), temperature, and acoustic signatures. Connects via 4G cellular, requiring no facility Wi-Fi. Starting at $149 hardware + $119/month subscription.
- **SenseAi Embedded:** IP67-rated waterproof version for harsh industrial environments (coolant, dust, outdoor). Same monitoring capabilities in a more ruggedized form factor.
- **BeamTracker:** A laser-based production counting sensor. Mounts at a machine output point and counts parts/cycles in real time. Does not require machine connectivity -- it counts beam interruptions as parts pass. Starting at $299 hardware + $99/month subscription.

**Software platform capabilities:**

- **Real-time OEE monitoring:** Live dashboards showing machine utilization, downtime events, and production rates versus targets across shifts, machines, and departments.
- **Automated downtime detection and classification:** The system detects when machines stop automatically, prompts operators to classify the reason, and builds a tagged downtime database without manual logging.
- **Root cause analysis:** Downtime events are categorized and trended over time. Recurring causes are surfaced automatically. The platform quantifies the financial cost of each downtime category.
- **Predictive maintenance via 7 health scores:** SenseAi computes real-time health scores based on vibration signature analysis. The system detects bearing wear, shaft misalignment, rotor imbalance, and other mechanical fault signatures before they cause failure. Work orders are automatically created when health thresholds are crossed.
- **AI-driven production scheduling:** Job scheduling with demand-based prioritization, live job progress tracking, and dynamic schedule adjustment when conditions change.
- **ERP integration:** Bi-directional integration with SAP, Oracle, Epicor, and other ERP systems to eliminate manual data entry.
- **Mobile and tablet interface:** Operator-facing interface optimized for shop floor use, enabling one-tap downtime classification, instant notifications, and work order creation.

The company claims ROI in under 3 months and references 30% reduction in unplanned downtime. Parker Hannifin (one of the largest industrial conglomerates in the world) is named as a customer.

---

## 5. Key Wedge and Differentiation

IoTFlows primary wedge is plug-and-play installation that removes the integration barrier entirely. The fundamental problem with traditional industrial monitoring solutions is that they require machine connectivity (OPC-UA, MQTT, or proprietary protocols) that most legacy equipment does not have, and retrofitting that connectivity requires downtime, electrical work, and IT involvement. IoTFlows solves this by sensing the output of machine operation (vibration, sound, laser interruption) rather than requiring connectivity into the machine control system.

This is architecturally distinct from competitors. A 40-year-old CNC machine that predates digital control systems can be monitored by SenseAi magnetically attached to its spindle housing. No machine downtime, no electrical work, no IT ticket. This removes the primary adoption barrier in the mid-market.

Secondary differentiation:
- **Combined hardware and software:** IoTFlows controls the full stack from sensor to dashboard. Hardware reliability is a product responsibility rather than a third-party dependency.
- **4G cellular connectivity:** Eliminates the need to negotiate with facility IT about Wi-Fi access, network security zones, and firewall configurations -- a significant friction point in enterprise IoT deployments.
- **AI-native analytics:** Rather than presenting raw sensor data, IoTFlows translates sensor data into health scores, actionable alerts, and work order triggers. This makes the platform accessible to operations managers without signal processing expertise.
- **Usage-based maintenance triggers:** Maintenance tasks are triggered by actual runtime hours or production counts, not calendar dates. This reduces unnecessary maintenance while catching condition-based failures earlier.

---

## 6. Customer Profile

IoTFlows target customer is a mid-size manufacturing facility (50-500 machines) in process manufacturing, discrete manufacturing, or assembly operations. The economic buyer is the VP of Operations or Plant Manager, supported by maintenance engineering teams.

The reference to Parker Hannifin as a customer is significant. Parker Hannifin has 300+ facilities globally. If IoTFlows has a meaningful deployment at Parker Hannifin, the land-and-expand potential within that single account is substantial -- each new facility deployment represents additional revenue, and a proven Parker Hannifin deployment is a powerful reference for procurement conversations at other industrial conglomerates.

Specific verticals where the product has demonstrated fit include:
- **Packaging and fulfillment** (BeamTracker for conveyor and packaging line production counting)
- **Sheet metal fabrication** (cycle time and utilization tracking for press brakes)
- **Manufacturing assembly lines** (OEE monitoring and downtime analysis)
- **Robotic automation cells** (cycle completion monitoring for pick-and-place operations)

---

## 7. Business Model and Pricing

IoTFlows operates a hardware-plus-recurring-subscription model:

**SenseAi:**
- Hardware: $149 one-time (per device)
- Software subscription: $119/device/month (Pro tier); $249/device/month (Enterprise tier with SSO/SAML, SLA, dedicated support)
- Annual and 3-year billing options with volume discounts

**BeamTracker:**
- Hardware: $299 one-time (per device, includes M12 connector, mounting hardware, 1-year warranty)
- Software subscription: $99/device/month
- Volume-based pricing available

The recurring revenue per device is high relative to hardware cost. At $119/month, a SenseAi device generates $1,428/year in software revenue -- 9.6x the hardware cost in year 1, and pure margin from year 2 onward (excluding support costs). At a facility with 50 monitored machines, the ARR contribution is approximately $71,000 per year from software alone.

The SaaS model benefits from strong natural retention: once a facility integrates downtime tracking, OEE reporting, and maintenance workflows into their operations management process, the switching cost is very high. Ripping out a monitoring platform means losing historical trend data, retraining operators, and rebuilding maintenance workflows.

---

## 8. Competitive Landscape

**Direct competitors (mid-market, plug-and-play positioning):**

- **Samsara (industrial IoT division):** Primarily fleet management and asset tracking with some machine monitoring. Larger company, more sales resources, but less specialized in manufacturing OEE and predictive maintenance.
- **MachineMetrics:** Boston-based manufacturing analytics company. Focuses on CNC machine monitoring with direct machine connectivity via agents on the machine controller. More accurate for CNC-specific metrics but requires machine connectivity that IoTFlows avoids.
- **Augury:** Predictive maintenance via vibration analysis, focused on rotating equipment. Well-funded, strong on the sensing and ML side. Competes directly with SenseAi for the predictive maintenance use case. Augury sensors are also non-invasive but typically require professional installation and calibration.
- **Vorne:** OEE improvement systems for manufacturers. Focused specifically on OEE visibility without the predictive maintenance/health monitoring component.

**Enterprise competitors:**

- **Rockwell FactoryTalk / Emerson Plantweb / Siemens MindSphere:** Enterprise-grade platforms requiring months of implementation and significant capital investment. Not competitive in the mid-market on cost or implementation speed.

IoTFlows differentiation from Augury (the closest comparable in predictive maintenance) is its combination of production monitoring (BeamTracker), health monitoring (SenseAi), scheduling, collaboration, and ERP integration into a single platform. Augury is a specialist; IoTFlows is a platform.

---

## 9. Expansion Path

1. **Land-and-expand within enterprise accounts:** Parker Hannifin as a reference customer unlocks conversations with other facilities in the same organization. Industrial conglomerates often have informal technology sharing networks across plants.

2. **Vertical-specific depth:** Food and beverage manufacturing (cold chain monitoring, pasteurization temperature control, fermentation temperature tracking), pharmaceutical manufacturing (cleanroom equipment monitoring), and oil and gas (pump monitoring, compressor health) are verticals with distinct monitoring requirements and willingness to pay premium for compliance-grade documentation.

3. **ERP integration partnerships:** Deep integrations with SAP and Oracle create reseller and co-sell opportunities with those ERP vendors partner ecosystems. An SAP-certified IoTFlows integration makes IoTFlows visible to every SAP manufacturing customer considering Industry 4.0 projects.

4. **Managed service offering:** Some manufacturing customers will not want to manage their own monitoring infrastructure. A managed service tier where IoTFlows installs, configures, and operates the monitoring platform on behalf of the customer could unlock customers who want outcomes rather than tool ownership.

5. **International expansion:** US manufacturing is the beachhead, but the mid-market manufacturing problem exists globally. European manufacturers (Germany, Italy, France) and LATAM manufacturing (Mexico in particular, given nearshoring trends) are underserved markets.

---

## 10. What Is Missing from Public Data

- **Revenue and ARR:** No financial metrics are disclosed. With 60 employees, the company is clearly beyond early stage, but the revenue level, growth rate, and path to profitability are unknown.
- **Parker Hannifin relationship scope:** The Parker Hannifin reference is significant but unquantified. Is this a pilot at one facility, or a multi-facility deployment?
- **Churn rates and expansion revenue:** Does the company see meaningful expansion as customers add more machines, or do customers install sensors on a fixed set of machines and never expand?
- **Hardware gross margin:** Whether the company takes thin or negative hardware margin to establish the sensor footprint creates a capital drain question at scale.
- **Accuracy of predictive maintenance models:** Real-world false positive and false negative rates for bearing wear detection and other failure predictions are not disclosed.
- **Sales motion and cycle length:** Industrial IoT sales typically involve long cycles (3-9 months), multiple stakeholders, and pilot periods before full deployment. Whether IoTFlows has systematized this process is important for evaluating growth scalability.

---

## 11. Founder Interview Questions

1. Parker Hannifin is named as a customer. Can you describe the nature and scope of that deployment -- how many facilities, how many machines, what specific product suite, and what outcomes they have documented?

2. Your product claims 30% reduction in unplanned downtime as a benchmark outcome. Across your 100+ customer base, what is the actual distribution of downtime reduction results -- what percentage of customers achieve that benchmark, and what is the typical improvement trajectory from deployment to steady state?

3. The SenseAi predictive maintenance health scores are a core differentiator. What is the false positive rate for critical alerts across your deployed base, and how does that affect operator trust in the alert system over time?

4. You have 60 employees for a company founded in 2020. What is the revenue level that supports that headcount, and are you profitable or still burning toward a growth target?

5. Your competitive differentiation is plug-and-play installation requiring no machine connectivity. As more modern machine tools ship with native OPC-UA or Ethernet connectivity, does your value proposition change for those machines -- do you integrate with native connectivity, or do you still prefer to sense externally?

6. The ERP integration story (SAP, Oracle, Epicor) is compelling for enterprise accounts but implies a significant integration engineering burden. How many of your current customers have live ERP integrations, and how does the presence or absence of ERP integration affect customer retention rates?

7. You mention subscription pricing at $119/month/device for SenseAi. What is the typical number of devices per customer in your current book, and what does the ACV distribution look like across your customer base?

8. You are a hardware-plus-software company, which means higher capital intensity than pure SaaS. How are you financing the hardware inventory and the cost of goods sold -- is hardware sold at a profit, at cost, or as a subsidized cost of customer acquisition?

9. What is your go-to-market motion -- primarily inbound/self-serve, outbound enterprise sales, channel partner driven (system integrators, machinery distributors), or some combination? And what does your sales team composition look like?

10. The mid-market manufacturing segment you target is often notoriously slow-moving on technology adoption. How long does a typical sales cycle run from first contact to first device deployed, and what are the primary objections you encounter and how do you address them?
