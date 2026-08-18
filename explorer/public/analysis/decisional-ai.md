# Investment Memo: Decisional AI

**YC Batch:** S24 | **Stage:** Seed/Early Series A | **Status:** Active
**Date of Analysis:** August 2026
**Analyst:** VC Research Team

---

## 1. Executive Summary

Decisional AI is building self-healing automation agents for commercial contractors -- roofing companies, HVAC/mechanical contractors, and auto dealerships -- targeting the back-office workflows that keep these businesses running but have never been meaningfully automated. The product allows non-technical operators to describe a workflow in natural language, and an AI agent builds, tests, and runs it continuously in the background. After starting as an AI agent for financial analysts, Decisional has pivoted to focus on SMB commercial contractors, where the pain is acute and the competition is thin. The three co-founders bring unusually strong technical depth (Uber ML, Razorpay engineering, ML at J.P. Morgan), combined with real operator-side product experience. The risk is a well-executed vertical B2B SaaS play that has chosen a market with lower ACV ceilings; the opportunity is to be the workflow automation layer for a fragmented industry before Zapier, ServiceTitan, or a generalist AI agent platform notices.

---

## 2. Company & Product Overview

| Attribute | Detail |
|---|---|
| Product Name | Decisional |
| Founded | 2024 |
| Headquarters | San Francisco, CA (London office also listed) |
| Team Size | 3 |
| YC Batch | Summer 2024 |
| Website | decisional.com |
| YC Partner | Aaron Epstein |

Decisional's core product is an AI agent builder that requires no code. A roofing company owner describes what they want ("when I get a new estimate, pull the supplier invoices, cross-reference the job-cost spreadsheet, and send me a variance report") and Decisional builds, tests, and deploys that workflow as an autonomous agent that runs continuously. The agent monitors for inputs (incoming documents, form submissions, CRM updates), processes them across integrated SaaS tools, and outputs structured results. The "self-healing" aspect refers to the agent's ability to detect when an upstream source has changed (an invoice format changed, an API updated) and adjust without manual re-configuration.

Vertical-specific use cases:
- **Roofing contractors:** Estimates, supplier invoices, and inspection reports flow into live job-cost spreadsheets
- **HVAC/Mechanical contractors:** Work orders and field tickets flow straight into invoices and billing schedules
- **Auto dealerships:** Customer inquiries become complete quotes with pricing, inventory, trade-in values, and finance options

Pricing is usage-based (credits), with Free, Growth, and Enterprise tiers. The company signs DPAs and BAAs, supports EU/US data residency, and offers on-prem deployment -- signals of enterprise-grade ambition even within SMB verticals.

---

## 3. Problem

Commercial contractors -- roofing, HVAC, plumbing, electrical, and similar trades -- run significant revenue operations with lean administrative staff. A mid-size roofing contractor doing $5-20M in annual revenue may have 2-5 office staff managing dozens of active jobs simultaneously, each involving estimates, supplier invoices, subcontractor payments, client billing, and regulatory documentation. The volume of paperwork is enormous; the tooling is not.

These businesses typically use a patchwork of tools: a field service management system (ServiceTitan, Jobber, AccuLynx), QuickBooks for accounting, email, and often still spreadsheets. Data moves between these systems manually -- an admin re-enters data from a field ticket into an invoice, copies numbers from a supplier invoice into a cost spreadsheet, manually compares estimates to actuals. This re-keying is slow, error-prone, and scales linearly with job volume.

The consequence is twofold:
- **Missed billables:** Work performed that is not captured on an invoice because the field ticket was not processed in time or was misread
- **Cost overruns undetected in real time:** Job costs that exceed estimates are not flagged until the monthly close, by which point it is too late to adjust the job

Generic automation tools (Zapier, Make) are technically capable of connecting these systems but require configuration skills that most contractor office managers do not have and are not paid to develop. The opportunity is a natural-language-first automation product that a non-technical office manager can configure in minutes.

---

## 4. Solution & Technology

Decisional's technical differentiation rests on three claims.

**Natural language workflow definition.** The operator describes the workflow in plain English; Decisional's LLM-based engine translates that into a structured automation graph. This eliminates the need for visual flowchart builders (Zapier's model) or code.

**Self-healing automation.** When an upstream system changes -- an API endpoint moves, a document format shifts, a third-party integration breaks -- the agent detects the failure and attempts to repair the workflow autonomously. This addresses the primary failure mode of rule-based automation: brittleness over time.

**Continuous background operation.** The agent runs on a schedule or trigger-based model without human initiation. It is not a chatbot that responds to queries; it is a background process that monitors, processes, and outputs continuously.

**Industry-specific training.** By focusing on commercial contractors first, Decisional can train its agents on industry-specific document types (material estimates, inspection reports, field tickets, lien waivers) and workflows, improving accuracy relative to a generalist automation tool.

The technical architecture likely involves an LLM-based planner layer (workflow generation), integration connectors to common contractor software (ServiceTitan, AccuLynx, QuickBooks, Xero, Jobber), a document parsing layer for unstructured inputs (PDFs, images of invoices), and an execution monitoring layer for self-healing.

---

## 5. Market Opportunity

The commercial contractor market in the US is substantial:

- **Roofing contractors:** ~100,000 businesses, $60B+ in annual revenue
- **HVAC/mechanical contractors:** ~120,000 businesses, $150B+ in annual revenue
- **Auto dealerships:** ~18,000 franchise dealerships, $1.3T+ in annual revenue

The relevant addressable market is contractor back-office software spend. Comparable tools like ServiceTitan command $10,000-$50,000/year per contractor for their core field service management platform. If Decisional captures $300-$1,500/month per contractor for workflow automation (a reasonable add-on to existing software spend), the SAM across roofing and HVAC alone is $500M-$2B+.

The broader workflow automation market context: Zapier is processing billions of tasks/month and was valued at $5B+ in its last round; ServiceNow's workflow automation revenue exceeds $10B. The SMB segment of workflow automation remains underpenetrated by dedicated vertical solutions.

---

## 6. Business Model & Monetization

Decisional uses a usage-based credit model with three tiers:

**Free tier:** Entry point for exploration. Appropriate for contractors testing automation concepts before committing budget.

**Growth tier:** For teams scaling agent-driven operations. Likely $200-$500/month based on comparable tools in the SMB automation space.

**Enterprise tier:** Custom contracts with dedicated support, compliance features (DPA, BAA, on-prem deployment, data residency). For larger contractor chains or franchise groups.

Key questions: What is the credit-to-workflow-run conversion, and how predictable is usage? Does pricing scale naturally with contractor job volume? What is the ACV for a typical Growth-tier customer?

The "pay only when it's live and delivering ROI" messaging (from the roofing industry page) suggests a results-based or delayed-payment model for enterprise customers -- a sophisticated sales tactic that reduces adoption friction but delays revenue recognition.

The London office listing implies international expansion ambitions, likely into UK/European contractor markets where back-office automation tools are similarly underdeveloped.

---

## 7. Traction & Metrics

No public revenue metrics are disclosed. Observable signals:

- Two YC launch posts: initial "AI agent for Financial Analysts" and "Decisional Knowledge Engines" -- both preceding the contractor pivot
- Vertical landing pages for roofing, HVAC/mechanical, and dealerships -- suggesting active customer development in these verticals
- Pricing page with three tiers -- suggesting the monetization model is established
- London office listed -- suggesting the team is geographically distributed and possibly has UK customers
- No job postings -- team of 3 is focused on product and early sales

The pivot from "financial analysts" to "commercial contractors" is significant. Financial analysts are a higher-ACV but harder-to-penetrate buyer (long procurement cycles, enterprise security reviews). Commercial contractors are lower-ACV but faster to close (founder-led sales, intuitive ROI, low IT gatekeeping). The pivot suggests the team found better product-market fit in the contractor vertical.

---

## 8. Competitive Landscape

| Competitor | Approach | Weakness vs. Decisional |
|---|---|---|
| Zapier / Make | General-purpose workflow automation | Requires technical configuration; not NL-first; not self-healing |
| ServiceTitan (workflows) | Field service management platform | Workflow automation is ancillary; not NL-first |
| Jobber (automations) | SMB contractor management | Limited automation depth; not cross-system |
| BuildOps / Commusoft | Contractor-specific software | Workflow automation not a core competency |
| Relay (YC) | SMB workflow automation (broader) | Horizontal, not vertical-specific; NL-first competitor |
| Microsoft Power Automate | Enterprise workflow automation | Complex UI; not SMB-friendly; requires M365 ecosystem |
| Relevance AI / Bardeen | AI workflow builders | Developer-facing; not contractor-specific |

Decisional's clearest advantage over Zapier and Make is the natural language interface (no-code setup) and the self-healing claim. Over ServiceTitan and Jobber, it is the cross-system integration capability -- those tools do not integrate well with each other or with accounting systems. The risk is that ServiceTitan or Jobber launches a native AI workflow feature, which would be a distribution threat.

---

## 9. Team Assessment

**Dhruv Tandon -- CEO & Co-Founder**
LBS and BITS Pilani. Product at Razorpay (YC W15) and Drip Capital (YC S15) -- both high-growth fintech companies, giving him direct experience in fast-scaling product environments. Analyst at Moonfire Ventures and Concentric Capital, providing VC market pattern recognition. Strong commercial and product background.

**Sai Neeraj Kanuri -- Head of Engineering & Co-Founder**
NYU. Engineering at Razorpay. Engineering at Arthur AI -- an ML platform that helps J.P. Morgan and other financial services firms reduce hallucinations in AI outputs. This is directly relevant: building reliable AI systems for high-stakes environments is the same discipline required to make self-healing automation agents that contractors trust.

**Adit Sanghvi -- CTO & Co-Founder**
CMU. Deep learning and ML at Uber -- generated incremental $100M+ in revenue from ML models (pricing, demand forecasting, or marketplace optimization). Holds patents on AI since 2017. This is a serious ML pedigree. Building ML systems that generate $100M+ in measurable business impact at Uber requires both technical depth and commercial calibration that most founders do not have.

**Assessment:** Three co-founders with complementary backgrounds -- commercial product (Dhruv), applied ML for enterprises (Sai at Arthur AI), and high-stakes ML systems at scale (Adit at Uber). The concern is that the founding team's backgrounds (finance, ride-share, international payments) are not in the commercial contractor vertical they are now targeting. The domain pivot requires learning the contractor business from scratch, though this is manageable with direct customer access which the vertical landing pages suggest they have.

---

## 10. Risks & Mitigants

**Risk 1: Vertical pivot coherence**
Moving from financial analysts to commercial contractors is a significant pivot that may mean starting customer development largely from scratch.
*Mitigant:* The contractor focus shows in the depth of industry-specific pages (roofing, HVAC, dealerships). This is not a superficial repositioning -- the team appears to be deeply engaged with contractor buyers. The pivot may be the right call.

**Risk 2: Low ACV ceiling in SMB contractors**
A roofing contractor doing $3M in revenue is not going to pay $24,000/year for back-office software. The SMB price ceiling limits the path to venture-scale revenue without significant customer volume.
*Mitigant:* Two paths exist: (1) go up-market to multi-location contractor chains or franchise groups (higher ACV), or (2) achieve very high volume at $200-$500/month per customer. The dealership vertical has higher ACV potential ($1,000-$3,000/month per dealership is more realistic given their revenue scale).

**Risk 3: Vertical-specific software incumbents adding AI automation**
ServiceTitan has a large installed base in HVAC and has the distribution to add AI workflow automation as a feature. If they move aggressively, Decisional's primary go-to-market channel becomes a churn risk.
*Mitigant:* ServiceTitan's strength is field operations (scheduling, dispatch, customer management). Cross-system automation (connecting ServiceTitan to QuickBooks to supplier portals) is not their core product -- they have an incentive to keep the ecosystem open.

**Risk 4: Self-healing claims need validation**
Self-healing is a strong marketing claim that requires significant engineering to deliver reliably. If an agent silently breaks and misses invoices or generates incorrect cost data, the contractor suffers financial harm.
*Mitigant:* Monitoring and alerting when self-healing fails is at least as important as the healing itself. Decisional needs to be transparent about failure modes, not just success claims.

**Risk 5: Three co-founders in a lean team**
A 3-person founding team with no disclosed additional hires means all co-founders are working on product, sales, and operations simultaneously.
*Mitigant:* First hires should be a dedicated sales/customer success person for the contractor vertical (ideally someone who has worked in or sold to contractors) and a full-stack engineer.

---

## 11. Investment Thesis

Decisional AI is a vertical B2B SaaS play on workflow automation for commercial contractors -- a large, fragmented market that is underserved by existing software and has not yet been penetrated by AI-native tools. The founding team has the ML depth to build reliable automation agents and the product experience to translate technical capability into contractor-friendly UX. The pivot from financial analysts to contractors reflects market learning rather than confusion, and the depth of vertical-specific content suggests real customer engagement in the new focus area.

The investment case is solid but conditional on ACV validation. If Decisional can demonstrate $500-$1,500/month per contractor customer (achievable given comparable tools like ServiceTitan and Jobber in the $500-$2,000/month range), the business has a clear path to $5M ARR with a reasonable number of customers.

**Recommendation:** INVEST at seed with a focus position. The team is strong, the vertical is right, and the product thesis (self-healing AI automation agents for non-technical operators) is differentiated from both legacy workflow tools and generalist AI agents. The primary diligence question is customer evidence -- how many contractors are paying today, at what price, and what is their retention?

**Target check:** $500K-$1M seed participation, looking for evidence of 20+ paying contractor customers and a clear NRR signal within 12 months.

**Bull case:** Decisional becomes the workflow automation standard across 3-5 contractor verticals, adding electrical, plumbing, and general contracting over time. With 5,000 contractor customers at $800/month average, that is $48M ARR -- a compelling Series B story. The platform becomes an acquisition target for ServiceTitan, Jobber, or a private equity roll-up in the contractor software space.

**Bear case:** SMB contractors churn when they do not see immediate ROI, the self-healing capability fails silently on critical workflows (generating financial errors), and the team discovers that contractors are too price-sensitive to pay for workflow automation at a venture-sustaining price point.

---

## 10 Questions for the Founders

1. **Revenue and customer count:** How many paying customers do you have today, across which verticals? What is the average monthly revenue per contractor, and what does your best month look like?

2. **The pivot story:** You started as an AI agent for financial analysts and pivoted to commercial contractors. What specifically did you learn that drove the pivot, and how confident are you that you have found the right vertical?

3. **Self-healing in practice:** Walk me through a specific case where an agent self-healed after an upstream change. What failed, how did the system detect it, and how long did the repair take without human intervention?

4. **Contractor willingness to pay:** What is the maximum monthly price a typical roofing or HVAC contractor has agreed to pay? Has price been an objection, and how have you handled it?

5. **ServiceTitan and Jobber relationship:** Are your customers already using ServiceTitan or Jobber? How does Decisional integrate with them, and do those platforms view you as a partner or a threat?

6. **Data and document parsing:** Contractor documents (invoices, field tickets, inspection reports) are often PDFs, photos, or scanned documents of varying quality. How reliable is your document ingestion, and what is the failure rate on low-quality inputs?

7. **Dealership vs. contractor ACV:** Dealerships likely have a higher ACV ceiling than roofing or HVAC contractors. Is the dealership vertical a deliberate strategic push for higher ACV, and how does the sales motion differ?

8. **London office:** You list a London office. Do you have customers in the UK? Is international expansion a near-term priority, and how do European contractor markets differ from the US?

9. **Error and liability:** If Decisional's agent misprocesses a supplier invoice and results in a contractor underpaying or overpaying a supplier, who is responsible? How do you handle errors in financially consequential workflows?

10. **Fundraising and runway:** What is your current runway, and what are the specific milestones you need to hit before raising a Series A? What would a Series A round fund?
