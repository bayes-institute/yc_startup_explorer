# Investment Memo: Entangl

**Date:** August 2026
**Batch:** YC S24
**Stage:** Seed / Early Series A
**Sector:** AI Infrastructure / Data Center Operations / Critical Infrastructure
**Location:** San Francisco, CA
**Total Raised:** Not disclosed
**Team Size:** 11
**YC Partner:** Tom Blomfield

---

## 1. Company Overview

Entangl is an AI platform that helps teams operating critical data center infrastructure detect and automatically resolve issues before they cause outages. The company's core product cross-checks operational procedures (Methods of Procedure, or MOPs) against data center engineering design documentation, identifying conflicts, errors, and risks before a technician executes a change that causes downtime.

Founded in 2024 and selected for YC Summer 2024, Entangl has grown to 11 employees. Its customers include AGI labs and financial infrastructure that processes over 90% of the world's derivatives. It is backed by YC and by leaders from Nvidia, Cloudflare, AMD, Hugging Face, and the author of the Attention Is All You Need paper.

---

## 2. Problem and Market Opportunity

Data center downtime is catastrophic and expensive:

- **65% of data center outages are caused by human error** during the execution of Methods of Procedure (MOPs), the step-by-step operational guides technicians follow when performing maintenance, upgrades, or configuration changes.
- **$600,000 average cost per outage** for enterprise data centers, and dramatically higher for hyperscale AI training facilities where GPU compute runs at $3-5 per hour per H100.
- **The complexity problem is accelerating:** Modern AI training clusters involve tens of thousands of GPUs interconnected by InfiniBand and Ethernet fabrics, liquid cooling systems, power distribution units, and sophisticated networking equipment, all requiring precise operational procedures.

A single incorrect MOP step can take an entire training cluster offline. For an AGI lab running a 10,000 H100 cluster, an hour of downtime costs $300,000-$500,000 in direct compute cost alone.

The DCIM market is $3B+ growing at 12-15% annually, significantly underestimating the AI-driven expansion. Global data center construction spending exceeded $50B in 2025 and is projected to nearly double by 2030. Every new data center requires operational procedures, and every procedure execution is a potential failure point.

---

## 3. Solution and Product

Entangl's platform provides AI-driven procedure validation and issue resolution for data center operations:

**MOP Cross-Validation:** Entangl ingests data center engineering design documentation (rack elevation diagrams, network topology maps, power schematics, cooling system diagrams) and cross-checks proposed MOPs against this design baseline before execution. If a MOP instructs a technician to disconnect port 47 on TOR switch A, Entangl verifies whether that port is carrying active traffic, whether the procedure accounts for failover, and whether the design documentation matches the current state of the physical infrastructure.

**Issue Detection:** Continuous monitoring of the data center environment against the engineering design baseline identifies configuration drift, anomalies, and pre-failure conditions before they become outages.

**Automated Resolution:** For identified issues within defined parameters, Entangl can automatically trigger remediation workflows: escalation to on-call engineers, automated failover, or configuration correction.

**Design Documentation Management:** Maintaining accurate as-built documentation for large data centers is itself a major operational challenge. Entangl provides tooling for keeping engineering documentation synchronized with the physical state of the infrastructure.

---

## 4. Business Model

Entangl's revenue model follows a standard enterprise infrastructure SaaS structure with high contract values:

**Annual enterprise contracts:** Data center operations software is sold on annual or multi-year contracts. Given the criticality of the application and the ROI (avoiding a single $600K outage pays for several years of software), contract values of $100K-$1M+ annually per major data center site are realistic.

**Outcome-based pricing potential:** The platform's value is directly measurable in avoided downtime. An outcome-based pricing model is attractive in this market.

**Site-based expansion:** Large enterprise customers operate multiple data centers. A beachhead at one site creates a natural expansion path to other sites within the same organization.

**Professional services:** Implementation at a complex data center facility requires professional services engagement, adding near-term revenue while deepening customer relationships.

---

## 5. Traction and Milestones

- **AGI lab customers:** Frontier AI labs use Entangl to keep their data centers online, the highest-value and most demanding reference customer category available
- **Financial infrastructure:** Over 90% of the world's derivatives rely on data centers Entangl supports
- **Growth claim:** Growing more than twice as fast as Microsoft when they were our age, a provocative but unverifiable claim signaling significant revenue growth momentum
- **Headcount:** 11 employees, suggesting meaningful funding and intentional scaling
- **6 open job postings:** Active hiring across technical and go-to-market roles

The advisor and investor roster is particularly notable: Nvidia, Cloudflare, AMD, and Hugging Face leadership, plus the author of Attention Is All You Need, signals deep technical credibility within the AI infrastructure community.

---

## 6. Competitive Landscape

| Competitor | Approach | Entangl Advantage |
|---|---|---|
| Nlyte (legacy DCIM) | Asset management, capacity planning | Legacy tool, no AI-native issue detection, no MOP validation |
| Sunbird DCIM | Physical infrastructure management | Analytics-focused, not procedure validation or automated resolution |
| Vertiv | Hardware + software for critical infrastructure | Hardware vendor, not a software-first approach |
| ServiceNow (ITSM) | IT operations management | General-purpose, not data center physical infrastructure specific |
| Splunk / Datadog | Observability and monitoring | Software/network monitoring, not physical infrastructure procedure validation |
| IBM Maximo | Asset management | Enterprise-heavy, expensive, not AI-native |

The DCIM market is dominated by legacy software vendors who built their tools before AI training clusters existed. None of them have a native capability to cross-reference physical design documentation against proposed operational procedures in real time. Entangl is building the first AI-native operational assurance platform for the hyperscale data center era.

---

## 7. Team Assessment

**Shapol M (Co-Founder and CEO):** Shapol's public profile is deliberately sparse, consistent with operating in sensitive infrastructure environments where publicity can create security concerns. Entangl's recruiting page states they recruit through direct outreach or trusted introductions, suggesting a culture of engineering excellence over rapid hiring.

**Team of 11:** The team has grown to 11 in roughly two years, suggesting meaningful funding and intentional scaling. The recruiting philosophy (Option A: direct outreach; Option B: introduction from someone we trust) is highly selective.

**Advisors:** Backing from leaders at Nvidia (GPU compute), Cloudflare (massive distributed infrastructure operator), AMD (GPU and CPU silicon), and Hugging Face (AI infrastructure user), plus the Attention Is All You Need author, creates an advisory network spanning the entire AI compute stack.

**YC partner Tom Blomfield** (co-founder of Monzo, previously GoCardless) brings scale-up execution experience from building critical financial infrastructure with millions of customers.

---

## 8. Technology and Moat

**Engineering documentation graph:** Entangl's core proprietary asset is the structured knowledge graph it builds from a customer's engineering documentation (rack layouts, power diagrams, network topologies, cooling schematics). This graph is the ground truth against which all procedures are validated. Building and maintaining this graph correctly across years of infrastructure change creates deep integration and high switching costs.

**Procedure validation AI:** The AI that reads a proposed MOP, understands its intent, maps its steps to the engineering knowledge graph, and identifies conflicts is a specialized capability. Training this AI on real data center incident data creates a proprietary model that improves with each customer deployment.

**Incident resolution database:** Over time, Entangl accumulates a proprietary database of data center issues and their resolutions, a compound learning asset that improves automated resolution accuracy and allows predictive issue detection.

**Customer stickiness:** Once a customer's full infrastructure documentation is ingested into Entangl and the team's operational workflow depends on procedure validation, replacing the system requires re-ingesting all documentation into a competitor and retraining the operations team. The switching cost is measured in months and hundreds of thousands of dollars.

---

## 9. Risks and Mitigations

**Risk 1: Data center operators may resist external software with visibility into their physical infrastructure.** Security-conscious operators (AGI labs, financial services, defense) may be reluctant to allow an external SaaS platform to ingest their complete infrastructure documentation. Mitigation: Offer on-premise or private cloud deployment options.

**Risk 2: Entangl's claims are difficult to independently verify at this stage.** The 90% of world derivatives and twice as fast as Microsoft claims are striking but unverifiable without reference customer conversations. Mitigation: Customer reference calls are the critical first due diligence step.

**Risk 3: DCIM incumbents acquire AI capabilities through acquisition or partnership.** If Nlyte, Sunbird, or ServiceNow acquires an AI-native procedure validation company, the competitive dynamic shifts. Mitigation: Entangl's head start in engineering documentation graph construction and AI model training gives a 2-3 year product lead.

**Risk 4: Liability exposure if an AI-validated MOP still causes an outage.** If Entangl validates a procedure that subsequently causes a $600K+ outage, there may be contractual or legal liability. Mitigation: Clear terms of service establishing that Entangl augments human decision-making rather than replacing it. Errors and omissions insurance.

**Risk 5: Limited team cannot handle the operational demands of multiple hyperscale customer implementations simultaneously.** Each new data center implementation requires significant documentation ingestion and validation effort. Mitigation: Build automated ingestion tooling that reduces professional services load per customer.

---

## 10. Investment Thesis

Data centers are the foundational physical infrastructure of the AI era. Every large language model, every autonomous system, and every AI application runs in a data center. The expansion of this infrastructure is the largest capital investment cycle since the build-out of cellular networks. Within this infrastructure, operational reliability is paramount.

Entangl has identified the most acute, least-addressed point of failure in data center operations: human error during procedure execution. The AI-native approach to MOP validation and automated issue resolution is directly applicable to the modern hyperscale data center in a way that no legacy DCIM tool is.

The advisory roster (Nvidia, Cloudflare, AMD, HuggingFace, Attention Is All You Need author) represents the network that opens doors to the most demanding and highest-value data center operators in the world. With 11 employees, active hiring, and a growth trajectory the company compares to early Microsoft, Entangl appears to be at an inflection point where investment capital will meaningfully accelerate customer acquisition.

---

## 11. Recommendation

**Verdict: High-priority investment consideration. Accelerate due diligence.**

Entangl is addressing a critical, underserved problem at the most important infrastructure buildout of our era. The combination of AGI lab customer relationships, financial infrastructure credibility, and an all-star advisory roster suggests a company with genuine enterprise traction. Customer reference conversations to validate the 90% of derivatives claim and AGI lab relationship are the first due diligence priority. If references are strong, this is a lead investment candidate at the current round.

---

## 10 Founder Questions

1. **Can you name or provide contact information for 2-3 reference customers we can speak with?** The claims about AGI labs and financial derivatives infrastructure are compelling but need verification. Reference checks are the single most important due diligence step.

2. **What does Entangl's engineering documentation ingestion process look like in practice?** For a new customer with 10 years of rack diagrams, network topology changes, and power schematics, how long does it take to ingest and build a usable knowledge graph? What is the error rate in automated ingestion?

3. **What is your current ARR, and what was your ARR 12 months ago?** The twice-as-fast-as-Microsoft growth claim is compelling if the revenue numbers support it. We need to understand the absolute revenue level and growth rate.

4. **How does Entangl handle the transition from as-designed documentation to as-built state in fast-moving data center environments?** Hyperscale data centers change constantly. How does Entangl stay current with the actual physical state of the infrastructure?

5. **What is the deployment model for security-sensitive customers: SaaS, on-premise, or private cloud?** AGI labs and financial services operators are unlikely to upload their complete infrastructure documentation to a shared SaaS environment. What deployment options are available today?

6. **What does automatically resolve issues mean in practice: does Entangl execute changes, or does it orchestrate humans?** The distinction between AI-augmented decision-making and AI-autonomous execution is critical for liability, adoption, and regulatory compliance.

7. **Who are your primary buyers within data center operators: the CISO, VP of Infrastructure, VP of Operations, or CTO?** Understanding the buyer profile and sales motion will help us evaluate the sales team you need to build.

8. **What is the average contract value for your current customers, and what is your average sales cycle length?** We need to understand the economics of each customer relationship.

9. **How do you think about international expansion?** Data center construction is occurring globally. Are any current customers international, and what is the product localization requirement for non-US regulatory environments?

10. **What is the CEO's background in data center operations specifically?** The deliberate low-profile approach suggests a specific operational background. We would like to understand the domain depth that informs the product strategy.