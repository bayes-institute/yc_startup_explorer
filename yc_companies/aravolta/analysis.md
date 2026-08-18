# Aravolta — VC Analyst Investment Memo

**YC Batch:** P25 (Spring 2025) | **Location:** San Francisco, CA | **Category:** Enterprise Software, Cloud Computing, Monitoring, Data Center Infrastructure Management
**Team:** 2 founders (Margarita Groisman, Jack Sutton) | **Founded:** 2024 | **Website:** https://www.aravolta.com
**Data Confidence:** High — detailed product website with customer testimonials, case studies, feature documentation, and named customers (OpenColo, Flexnode, USD.AI)

---

## Industry Reality and Underlying Pain

Data center operators — colocation providers, enterprise IT facilities, hyperscaler edge nodes, and now AI GPU clusters — are running some of the world's most capital-intensive physical infrastructure on software stacks designed in the 2000s. The standard toolchain involves a patchwork of five or more separately procured systems: a DCIM (Data Center Infrastructure Management) platform for asset tracking and floor plans, a BMS (Building Management System) for cooling and environmental controls, an EPMS (Electrical Power Monitoring System) for power metering, a SCADA system for control of electrical and mechanical equipment, and a NOC (Network Operations Center) platform for network management. These systems are typically procured from different vendors, store data in incompatible schemas, and require different specialist operators to interact with them. The result is that when something goes wrong — a cooling unit fails, a circuit overloads, a network port disappears — the on-call operator is toggling between four browser tabs pulling from four different data sources, trying to manually correlate signals that should have been unified from the start.

The cost of this fragmentation is enormous and rising. Data center downtime costs the industry an estimated $9,000 per minute for enterprise facilities, and substantially more for colocations serving financial or hyperscaler tenants. But the operational cost of the fragmented toolchain is less dramatic and more insidious: it manifests as bloated NOC headcount (operators on overnight shifts reading from systems that cannot talk to each other), manual spreadsheet workflows for tenant billing and power allocation, lengthy equipment onboarding processes that require specialist knowledge of Modbus registers and BACnet OID maps, and slow response times when environmental anomalies emerge. For a colocation operator whose value proposition to tenants is uptime and transparency, these inefficiencies directly erode margin and customer satisfaction.

The timing of AI infrastructure investment has added new urgency. The explosion of GPU clusters for AI training and inference has brought a new class of customer to colocation providers: AI companies that are power-dense, high-value, and extremely sensitive to thermal and power stability. This customer segment demands real-time telemetry and rapid response capabilities that legacy DCIM toolchains simply cannot deliver reliably.

## Why This Problem Deserves a Company Now

The traditional DCIM market is dominated by Nlyte, Vertiv, Sunbird, and Schneider Electric's EcoStruxure — all enterprise software products that reflect the priorities of their eras: comprehensive feature sets, lengthy implementation timelines, and pricing models that charge per monitored data point. The per-point pricing model is particularly problematic in 2024–2026, as the density of monitored devices has increased dramatically with the deployment of smart PDUs, intelligent cooling units, and GPU servers that each expose hundreds of metrics via Redfish or IPMI. The economics of legacy DCIM have become untenable as data point counts multiply.

Aravolta's founding moment is enabled by the convergence of protocol standardization (Redfish, SNMP v3, Modbus TCP, BACnet/IP are now mature and widely implemented), cloud-native software delivery (a SaaS DCIM can be deployed in 48 hours rather than months), and the availability of a founder with direct data center deployment experience at Microsoft who deeply understands both the operational pain and the technical requirements.

## What Customers Did Before

Aravolta's own case studies document the pre-Aravolta state precisely. OpenColo was running Nlyte for DCIM alongside SOCOMEC EasyConfig for power management and Google Sheets for manual asset tracking — three separate systems with no automation connecting them. Deploying a new tapbox (a power distribution unit for colocation racks) required 16 manual steps and three hours of operator time. Flexnode was running separate monitoring tools for power and environmental systems with no unified dashboard. The OpenColo case study documents a 97% reduction in tapbox deployment time after switching to Aravolta — from three hours to under five minutes — and the elimination of 16 manual steps through automation.

The more painful pre-existing workflow for colocation operators was tenant billing. Power is the primary cost driver for colocation revenue, but calculating per-tenant power consumption required manually pulling branch circuit readings, loading them into spreadsheets, reconciling against contractual limits, and invoicing — a monthly process that was both error-prone and labor-intensive. This created overage disputes with tenants and left money on the table when overages went undetected. Aravolta's branch circuit monitoring and automated tenant billing directly eliminate this workflow.

## Product Mechanics

Aravolta deploys as a single hardware node — the "Aravolta Node" — that is installed in the data center facility and acts as a virtual PLC (programmable logic controller). This node auto-discovers every device on the network using a patent-pending discovery engine, connecting to IT and OT devices via an extensive protocol library: Modbus TCP/RTU, BACnet IP/MS-TP, SNMP v3, Redfish, IPMI, OPC-UA, gNMI, and others. The node pulls every metric each device exposes, using pre-built make/model templates with register maps, OIDs, scalars, and units already mapped for 25,000+ device types. Devices not in the library are mapped within 48 hours at no cost to the customer.

The software layer provides five unified systems through a single login: EPMS (branch circuit monitoring from utility intake to rack outlet), BMS (vendor-agnostic building management for chillers, CRACs, and fire suppression), SCADA (browser-accessible monitoring and control for generators, cooling setpoints, and power paths), NOC (network topology visualization and alerting), and DCIM (auto-discovered assets, rack elevations, floor plans, and capacity planning). Tenant-facing features include a white-label customer portal where colocation tenants view their own power usage, configure alerts, and submit service requests — and automated billing that runs on the same real-time data as the monitoring system, eliminating invoice disputes. Enterprise integrations push data to Snowflake, Kafka, and AWS Kinesis, and connect alerting to PagerDuty, ServiceNow, and Jira.

## Key Wedge and Differentiation

Aravolta's primary differentiation is the combination of unlimited data points with per-device pricing and a 48-hour deployment SLA. Legacy DCIM vendors charge per monitored data point, which creates a perverse incentive: operators monitor fewer metrics to control costs, degrading the quality of operational visibility. Aravolta's model aligns pricing with the number of devices rather than the data density, allowing operators to expose every available metric without economic penalty. The 48-hour onboarding commitment is a direct attack on the months-long implementation timelines associated with legacy enterprise DCIM. The all-in-one architecture (replacing five separate systems with one) reduces licensing complexity, training overhead, and integration maintenance — all pain points that are well-documented in the colocation operator community.

The USD.AI case study adds a dimension that competitors have not addressed: using Aravolta's real-time infrastructure telemetry for asset-backed lending and credit verification. As AI infrastructure financing grows, lenders need live data to verify that the physical assets backing a credit facility are operational — Aravolta's API provides that data stream, opening a financial services use case that incumbent DCIM vendors have not contemplated.

## Customer Profile

Aravolta's primary buyers are operations executives (CTO, VP of Operations, Facilities Director) at colocation data centers, enterprise data centers, and AI infrastructure operators. The OpenColo and Flexnode named customers represent the core ICP: mid-size colocation facilities that are large enough to have complex operational needs but not so large that they have custom-built internal tooling. The USD.AI customer represents a second emerging segment: AI infrastructure-backed lenders and asset financiers who need live telemetry for underwriting. Buying decisions are made by the operations leadership and driven by a specific operational pain — broken tenant billing, fragmented monitoring, slow equipment onboarding — rather than a comprehensive platform evaluation.

## Business Model and Pricing

Aravolta uses per-device pricing with no per-point pricing cap, which is explicitly positioned as a differentiator versus legacy DCIM. The exact per-device price is not disclosed publicly. The model includes the Aravolta Node hardware (likely sold or leased), software subscription, and protocol library access. The white-label tenant portal and automated billing features are likely upsells or included in premium tiers (inferred). Aravolta is SOC 2 Type II certified, which is a meaningful enterprise sales enabler and suggests the company has invested in compliance infrastructure appropriate for enterprise contracts. Three active job postings suggest active growth investment.

## Competitive Landscape

The legacy DCIM market is dominated by Nlyte (IBM acquisition), Sunbird DCIM, Vertiv (formerly Emerson Network Power), and Schneider Electric's EcoStruxure IT. These products are feature-complete but characterized by long implementation timelines, per-point pricing, and architectures that assume separate BMS and EPMS layers rather than unifying them. Device42 and Nlyte are the most commonly cited alternatives in mid-market colocation RFPs. Uptime Institute and 42U consulting firms often influence purchasing decisions. On the startup side, no direct competitor has achieved the same breadth of protocol support combined with the 48-hour deployment SLA and unified five-system approach. The closest analogue is Rackspace's internal tooling, but that is not a commercial product. The risk is that Schneider Electric or Vertiv could bundle a similar all-in-one offering into their hardware sales motion, given their existing data center relationships.

## Expansion Path

Aravolta's most natural expansion moves are geographic (international data center operators face the same fragmented toolchain problem) and vertical (hyperscaler edge nodes, AI-specific GPU cluster facilities, and modular data center deployments). The telemetry API opens a financial services expansion — infrastructure-backed lending, insurance underwriting for data center assets — that could be monetized as a separate data product. As AI workloads increasingly require dynamic power allocation and real-time thermal management, Aravolta could expand its SCADA and BMS capabilities into AI-specific cooling optimization, a high-value automation layer for operators running GPU clusters.

## What Is Missing from Public Data

- Current ARR, customer count, and net revenue retention figures
- Per-device pricing specifics and average contract value
- Details on the Aravolta Node hardware — is it sold, leased, or embedded in software subscription cost?
- Whether the company is growing primarily through direct sales or channel partnerships (with data center construction firms, power infrastructure vendors, etc.)
- Competitive win rates against Nlyte and Sunbird in formal RFPs
- International customer traction or go-to-market plans outside the US

## Founder Interview Questions

1. Margarita, your Microsoft data center background is a clear technical credential — but enterprise DCIM sales cycles can be long and relationship-driven. What is your current sales motion, and who is typically the first person you speak with at a prospect?
2. The Aravolta Node is a hardware component in a software company — what are the COGS for the node, how does it affect your gross margin, and is there a path to eliminating the hardware requirement?
3. Per-device pricing is your key differentiator against per-point pricing — but what prevents Nlyte or Sunbird from simply changing their pricing model to match you once you start winning deals?
4. The 48-hour onboarding SLA is aggressive — what happens when a customer has legacy proprietary equipment that is not in your 25,000-device library, and how often do you miss the 48-hour commitment?
5. The USD.AI use case — using Aravolta telemetry for infrastructure-backed lending — is a genuinely novel angle. Are you actively selling into that segment, and do you see it as a separate product line or an expansion of the core platform?
6. You are SOC 2 Type II certified, which is unusual for a company this young — was that driven by a specific customer requirement, and have you encountered GDPR or international data residency requirements from European prospects?
7. What does the current customer distribution look like by segment — colocation, enterprise, AI infrastructure — and which segment is growing fastest?
8. Colocation operators are your most visible customers, but enterprise data centers (financial services, healthcare, large manufacturers) are potentially a larger market. What is your go-to-market approach for reaching enterprise facilities buyers?
9. Three job postings at a two-founder company suggests you are starting to scale — what functions are you hiring for, and what does the next 12-month team build-out look like?
10. The patent-pending auto-discovery engine is a core technical asset — what is the patent claim, and how defensible is that IP against a well-resourced competitor replicating the approach?
