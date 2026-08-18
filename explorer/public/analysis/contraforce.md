# Investment Memo: ContraForce

**Agentic Security Delivery Platform for MSPs and MSSPs**
YC S21 | McKinney, TX | 15-person team | Founded 2021 | $2M Seed (DataTribe)

---

## 1. Executive Summary

ContraForce builds the Agentic Security Delivery Platform for Managed Service Providers (MSPs), MSSPs, and enterprise security teams running Microsoft Sentinel and Defender XDR. The platform deploys AI Security Delivery Agents that execute the full incident response loop -- triage, investigation, enrichment, response, documentation, and ticketing -- in 140 seconds mean time to response, at 100% automated triage, governed by customer-defined procedures called Gamebooks.

As MSPs grow their security customer books from 10 to 100+ clients, analyst headcount must scale linearly under the status quo. ContraForce breaks that constraint by running a multi-tenant control plane where agents handle delivery at scale while analysts govern outcomes. The company claims 30%+ margin expansion in the first quarter for new customers and flat per-client pricing starting at $249/month.

With $2M in seed funding from DataTribe, 15 employees, live customer references (Abra, GCS Technologies), and five years of product iteration, ContraForce has durable fundamentals. The primary investor question is revenue scale and growth trajectory relative to the team and timeline.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2021 |
| Batch | YC S21 |
| Headquarters | McKinney, TX |
| Team Size | 15 |
| Industries | SaaS, Security, AI |
| Seed Funding | $2M from DataTribe (December 2021) |
| Website | contraforce.com |

ContraForce operates in what it calls the "Security Delivery Gap" -- the distance between security tools purchased and security outcomes actually delivered -- and has coined the category "Agentic Security Delivery" to frame its operating model.

---

## 3. Problem

**The Security Delivery Gap.** Demand for managed security (MDR, SOC-as-a-service) is growing rapidly. Supply of qualified security analysts is not. Cybersecurity effectively has 0% unemployment, and analyst burnout and turnover are endemic. MSPs win new clients but cannot staff delivery without compressing margin.

**The 10-to-100 fracture.** At 10 clients, manual processes work. At 100, triage queues overflow, SLAs slip, coverage drifts, and every automation script adds a new failure mode.

**Consistency and auditability failure.** Analyst A handles an incident differently than Analyst B. There is no systematic enforcement mechanism and no complete audit trail -- problems that become critical at enterprise and regulated client scales.

**The MDR alternative misaligns incentives.** Traditional MDR vendors (CrowdStrike Falcon Complete, Arctic Wolf) sit between the MSP and the customer, capture the relationship, and compete directly with the MSP's own services.

---

## 4. Solution and Product

**Security Delivery Agents.** AI agents that run the complete delivery chain: triage, enrichment, investigation, evidence gathering, documentation, ticketing, and response. Operate 24/7 across all connected client environments. Claimed metrics: 140-second MTTR; 100% automated triage and investigation.

**Gamebooks.** SOPs converted into executable, governed workflows with configurable approval gates. Every incident follows the same procedure regardless of which analyst is on duty. High-risk actions require human-in-loop approval. Every action is logged to the audit trail. Autonomy is graduated: start in review mode, expand one Gamebook at a time as the team validates agent behavior.

**Multi-tenant Control Plane.** Fleet-wide management of all customer Sentinel and Defender XDR environments from a single operations layer. Federated access: customer data never leaves the customer tenant. Flat per-client pricing with no per-user, per-endpoint, or per-alert variables. Also supports SentinelOne and CrowdStrike.

---

## 5. Business Model

Published pricing begins at $249/month per client with commit plans providing unlimited workspaces, agents, and integrations. The flat per-client model improves MSP economics as the book grows -- cost per client is constant, but agent productivity scales.

Revenue scales via (1) new MSP customers adopting the platform and (2) net expansion as existing MSPs add more client workspaces. The claimed 30%+ margin expansion implies significant analyst hour displacement per customer, suggesting very high net revenue retention.

---

## 6. Market Opportunity

**MSSP market:** $46B globally in 2023, projected to exceed $100B by 2028 at approximately 20% CAGR. Managed security is a secular growth category driven by the talent shortage, rising threat volume, and regulatory compliance requirements across industries.

**MSP universe:** Over 40,000 MSPs in North America, of which approximately 5,000-10,000 have meaningful cybersecurity practices or aspirations. ContraForce's flat-pricing model is designed for the 10-to-1,000 client range.

**Microsoft Sentinel installed base:** 25,000+ enterprise tenants running Sentinel as of 2024. ContraForce's native integration gives it a natural partner ecosystem distribution path through the Microsoft MSSP/CSP partner channel.

**Analyst displacement as TAM:** The US spends approximately $28B annually on SOC analyst labor. If ContraForce displaces 20% of that cost within its addressable MSP segment, the software TAM alone is multi-billion dollars.

---

## 7. Traction and Metrics

- $2M seed from DataTribe (Dec 2021) -- a highly respected cybersecurity-focused fund
- 15 employees from a 2-person founding stage
- Live customers: Abra and GCS Technologies confirmed as reference MSP customers
- Product screenshots show 12 connected workspaces in the control plane UI
- Published metrics: 140-second MTTR, 100% automated triage/investigation, 30%+ margin expansion in Q1, pricing from $249/month

**Five-year timeline context:** At five years post-founding, investors should carefully probe ARR, growth rate, net revenue retention, and customer churn. The timeline suggests deliberate, quality-first growth -- appropriate for a security platform where trust is paramount, but must be tested.

---

## 8. Competitive Landscape

**Traditional MDR providers** (CrowdStrike Falcon Complete, Arctic Wolf, Expel, Red Canary): Direct-to-enterprise, not designed for MSP multi-tenancy. Compete for MSP customers, not with them. ContraForce enables MSPs to compete against these players.

**SOAR platforms** (Palo Alto XSOAR, Splunk SOAR, Tines, Torq): Tool-centric automation; require significant configuration; focused on playbook execution rather than full incident delivery.

**Microsoft Copilot for Security:** The most significant structural risk. Microsoft is investing heavily in agentic security capabilities natively within Sentinel and Defender. However, Microsoft's multi-tenant MSP tooling has historically been limited by enterprise-first architecture.

**ContraForce's differentiation:** (1) Multi-tenant MSP architecture as the foundational design principle; (2) Microsoft Sentinel native with cross-stack compatibility; (3) outcome-based model vs. tool licensing; (4) graduated autonomy governance model as a trust differentiator.

---

## 9. Team

**Stanislav Golubchik (Founder and CEO):** 15 years in IT and cybersecurity. Executive roles at McAfee (Intel Security) and Armor Cloud Security. Started career working in a Network Operations Center -- ground-up understanding of the operational delivery problem. Multiple industry certifications. The founder has lived the problem he is solving, giving both product intuition and credibility with buyer personas (MSP operations leaders, CISOs).

**Team assessment:** CEO credibility in the domain is strong. The 15-person team indicates sufficient organizational depth for a Series A stage company. The 5-year timeline with measured growth suggests a team that optimizes for product quality and customer trust over velocity -- a defensible posture in security, but one that investors should probe against market share capture metrics.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Microsoft Copilot for Security builds multi-tenant agentic SOC natively | High | MSP-specific economics, Gamebook governance, and cross-stack support differentiate |
| Revenue scale/growth rate insufficient for Series A | High | Investors must verify ARR and growth trajectory directly |
| AI agent error rate in security response (false positive containment) | High | Graduated autonomy model, human-in-loop gates, full audit trail |
| Category creation overhead requiring customer education | Medium | Clear ROI framing, reference customers as social proof |
| Competitive pressure from well-capitalized SOAR incumbents adding AI | Medium | Outcome-based model vs. tool-based model; SOAR retrofits AI on top of script architecture |
| Platform dependency on Microsoft Sentinel installed base | Medium | CrowdStrike and SentinelOne compatibility expands TAM |

---

## 11. Investment Thesis

The MSP/MSSP security market is purpose-built for AI agent disruption. The Security Delivery Gap is real, measurable, and growing: analyst shortages, alert volume inflation, and the complexity of multi-tenant security delivery create an inescapable operational ceiling under the headcount model.

ContraForce's architecture -- multi-tenant control plane, flat per-client pricing, Microsoft-native with cross-stack support, and a graduated autonomy governance model -- addresses the exact structural constraints MSPs face and preserves the MSP's customer relationship rather than disintermediating it. This is a meaningful strategic differentiation from the MDR model.

With $2M raised, 15 employees, live customers, and documented operational metrics after five years, ContraForce has durability and genuine product. The Series A thesis depends on demonstrated ARR scale, a growing pipeline from the Microsoft partner ecosystem, and a clear path to 50+ MSP customers at expanding contract values.

---

## 10 Founder Questions

1. What is your current ARR, and what has been the revenue growth rate over the past 12 months? What does the pipeline look like for the next two quarters?

2. How many MSP/MSSP customers are currently on the platform, and what is the average contract value and net revenue retention rate?

3. Walk us through a real customer incident from first alert to final report -- what percentage of the workflow is fully autonomous versus human-reviewed, and what does the audit trail look like for a contained endpoint?

4. When a Security Delivery Agent makes an incorrect response decision -- for example, containing a false positive -- what is the error rate, and how is the incident handled with the MSP customer?

5. Microsoft is investing aggressively in Copilot for Security and Sentinel AI capabilities. How do you position ContraForce relative to Microsoft's own agentic security roadmap?

6. What percentage of your current pipeline is inbound from the Microsoft MSSP/CSP partner ecosystem versus direct outbound, and what is your customer acquisition cost?

7. You were founded in 2021 and have grown to 15 employees over five years. What caused growth to be measured rather than rapid, and what has changed in the last 12 months that would accelerate the trajectory?

8. What does your MSP onboarding motion look like -- from signed contract to first agent-resolved incident -- and can you onboard 50 new MSPs in the next 12 months with the current team?

9. What is your path to profitability at current pricing, and at what ARR level does the model generate strongly positive unit economics?

10. What prevents a well-capitalized incumbent -- CrowdStrike, Arctic Wolf, or Palo Alto Networks -- from building a white-label MSP multi-tenant version of your platform and pricing you out of the market?
