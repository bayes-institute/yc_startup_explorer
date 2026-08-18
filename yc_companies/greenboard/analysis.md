# Investment Memo: Greenboard
**YC Batch:** W24 | **Stage:** Seed / Early Growth | **Location:** New York City, NY | **Team:** 26
**Funding:** $4.5M Seed (May 2024) | **Customers:** 500+ financial institutions

---

## 1. Industry Reality and Underlying Pain

SEC and FINRA-registered investment advisors, broker-dealers, and private funds operate under a compliance burden that is simultaneously mission-critical, heavily manual, and fragmented across legacy tooling. The core compliance obligation for a registered investment advisor includes: archiving and supervising all business communications (email, chat, social media); monitoring employee personal trading for conflicts with client portfolios; reviewing marketing materials before publication; maintaining firm-level policies and annual review documentation; tracking third-party vendor risk; and preparing for examinations by regulators who arrive with detailed document requests and tight response deadlines.

The market runs on legacy tools, many built in the 2000s, designed for a different communication environment and before the explosion of channels (Slack, WhatsApp, social media). Chief Compliance Officers at most firms manage all of this across five to eight separate software systems with no unified data layer, manual attestation workflows in spreadsheets, and review queues in email. The result: a compliance program that is expensive in human hours, inconsistent in quality, and perpetually behind on new channels and requirements regulators impose.

---

## 2. Why This Problem Deserves a Company Now

Three forces make 2023-2025 the right founding window:

First, regulators have dramatically increased enforcement on communications supervision. The SEC's 2023 sweep on off-channel communications generated $1.8B+ in fines across major broker-dealers, redrawing the risk calculus for every firm. This pressure is now flowing downstream to RIAs and smaller firms.

Second, AI-native compliance supervision is now genuinely feasible. Detecting prohibited communications in millions of messages requires machine learning at scale - the previous generation of tools used keyword matching that produced massive false-positive volumes. LLM-based supervision can dramatically reduce false positives while improving detection of subtler violations.

Third, the legacy compliance tech stack (Smarsh, Global Relay, NRS RegEd, Compliance11) was not designed for unification. The market has been waiting for a consolidation play that provides modern UX and a unified data layer - the Rippling for financial compliance positioning that Greenboard explicitly adopts.

---

## 3. What Customers Did Before

A typical registered investment advisor before Greenboard would use: Smarsh or Global Relay for communications archiving; a separate trading surveillance tool for personal trading monitoring; email for marketing review workflows; Microsoft Word/SharePoint for policy documentation; and a spreadsheet-based annual review tracker. For smaller firms, the CCO (often a dual-hat partner who also serves clients) manages all of this personally, creating enormous personal liability and time burden.

The fragmentation creates regulatory risk beyond inconvenience. Without a unified data layer, demonstrating to an examiner that all required supervisory steps were completed across all channels and employees requires assembling evidence from six different systems. The examination experience is a common trigger for switching to better tooling.

---

## 4. Product Mechanics

Greenboard is organized around a system-of-action architecture - unlike a system of record (where compliance data is stored) or a system of engagement (where work is done elsewhere and logged here), Greenboard is designed to be where compliance work is actually executed.

**Communications Archiving and Supervision:** WORM-based, 17a-4 compliant archiving across email, chat, and social channels. AI-powered supervision that flags potentially problematic communications with lower false-positive rates than traditional keyword systems.

**Employee Compliance:** Personal trading monitoring (pre-clearance, position tracking, conflict detection) and attestation management. Automates the manual collection of employee certifications and disclosures that most firms handle via email.

**Marketing Compliance:** AI-assisted review of marketing materials before publication. Turns marketing review from a manual queue with the CCO as bottleneck into a semi-automated workflow with human approval at the end.

**Firm Compliance:** Annual review tracking, policy management, risk assessment, and examination preparation.

**Third-Party Compliance:** Due diligence workflow for vendors and counterparties.

**GreenboardGo:** AI-native automation built into each workflow - described as not a chatbot layered on top of old tools but automation embedded directly in workflow execution.

**Service Provider Platform:** A multi-tenant architecture for compliance consulting firms managing multiple RIA clients - white-label portal, multi-tenant command center, usage-based pricing. This B2B2B channel is a significant expansion vector.

Greenboard earned the highest rating in the 2026 T3 Software Survey (a key industry benchmark for advisor technology) and serves 500+ financial institutions.

---

## 5. Key Wedge and Differentiation

The initial wedge is the unification play: 88% of customers report eliminating the need for multiple compliance tools by switching to Greenboard. Once a firm's communications archive, employee compliance, and marketing review live in one platform, the switching cost is enormous (historical data migration, re-training, and regulatory documentation of the system change).

The service provider channel is a structural moat: compliance consulting firms that adopt Greenboard's white-label platform become the sales channel for the underlying platform. A consulting firm managing 30 RIA clients onboards all 30 onto Greenboard.

The Kroll partnership (referenced in Greenboard resources) suggests institutional credibility in the compliance advisory market.

---

## 6. Customer Profile

500+ financial institutions across: registered investment advisors, broker-dealers, private funds, hedge funds, and their compliance service providers. The T3 Survey recognition and Kroll partnership indicate penetration into the professional compliance community.

The primary buyer is the Chief Compliance Officer at a registered investment advisor or broker-dealer with 5-500 employees. At small RIAs, the CCO is often the owner or a senior advisor who also manages compliance - motivated by both regulatory protection and time savings. At larger firms, the CCO is a dedicated professional motivated by audit readiness and reducing manual review burden.

Secondary buyer: compliance consulting firms that manage multiple RIA clients and need a scalable platform to serve their book of business.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed, but market context implies: annual SaaS subscription per firm, tiered by firm size (number of employees/registered representatives, communication channels archived, and accounts supervised). Compliance software in this market typically ranges from $5,000-$50,000+ per firm annually depending on firm size and module scope.

The service provider platform uses usage-based pricing (aligned with billable work), creating a recurring revenue stream that scales with the consulting firm's book of business growth rather than requiring individual RIA sales.

With 500+ customers and a 26-person team, ARR is likely in the $2M-$8M range based on market comparable pricing - speculative without disclosed figures.

---

## 8. Competitive Landscape

- **Smarsh / Global Relay:** Communications archiving incumbents with dominant market share in large broker-dealers. Legacy architecture, weak UX, no unified compliance platform
- **NRS (National Regulatory Services) / Compliance11:** RIA compliance point solutions (firm compliance, marketing review). Point tools rather than platforms
- **ComplySci / Ropes and Gray Risk Management:** Employee compliance and personal trading monitoring tools. Narrow scope vs. Greenboard's unified platform
- **COMPLY (formerly RIA in a Box):** Compliance support services with software; competes directly in the RIA segment. Service-led rather than software-led
- **Advyzon / Orion / Nitrogen:** Advisor platforms that include some compliance functionality as secondary features - not compliance-first

Greenboard's strongest competitive risk is from Smarsh or Global Relay building AI-native workflow features on top of their archiving installed base. They have the data and the relationships; the risk is whether they can execute a modern UX and unified platform.

---

## 9. Expansion Path

**Near-term:** Deepen broker-dealer penetration (larger AUM, larger compliance budget) and expand the service provider channel. Each compliance consulting firm is a channel partner that brings multiple RIA clients.

**Medium-term:** International expansion to UK FCA-regulated firms and EU MiFID II compliance - similar supervisory requirements, similar fragmented tooling, and a regulatory environment that is actively intensifying.

**Long-term:** The OS for the financial back office mission statement is broader than compliance. Post-compliance consolidation, Greenboard's data layer (communications, employee activity, marketing, third-party risk) positions it to expand into adjacent back-office functions - accounting, reporting, and eventually the full operations stack.

Regulatory tailwinds: SEC and FINRA continue to increase examination frequency and document requests. Each enforcement action is a market development event for Greenboard.

---

## 10. What Is Missing from Public Data

- ARR and growth rate are not disclosed; the 500+ customer claim is impressive but customer concentration and ACV are unknown
- Net revenue retention and churn are not public - compliance software typically has high retention due to switching costs, but this needs verification
- The Kroll partnership is not detailed - understanding whether this is a formal distribution relationship or informal co-marketing is important
- Technical architecture for AI supervision is not described - how does GreenboardGo differ from a fine-tuned classifier vs. a full LLM-based supervision system?
- No broker-dealer customer names are disclosed - the segment with the largest compliance budgets may not yet be penetrated
- Founders (Dave Feldman from Guideline/Hive AI, Ed Schembor from Amazon/SageMaker) have strong technical backgrounds but no direct compliance industry experience - important to understand how they built domain credibility quickly

---

## 11. Founder Interview Questions

1. You have 500+ financial institution customers - what does ARR look like, and what is the distribution between small RIAs, larger broker-dealers, and service provider (consulting firm) accounts?

2. The T3 Survey highest rating is strong validation - what is your net promoter score among CCOs, and what is your churn rate? Communications archiving data is extremely sticky; have you experienced any meaningful churn?

3. GreenboardGo is positioned as AI-native automation embedded in workflows, not a chatbot - can you walk through a specific compliance workflow (such as marketing review or communication supervision) and show what GreenboardGo does differently than rule-based automation?

4. The service provider platform (white-label multi-tenant) seems like a powerful channel - how many compliance consulting firms are live on the platform today, and what is the average number of underlying RIA clients per consulting firm?

5. Smarsh and Global Relay own the communications archiving relationships at large broker-dealers - how are you approaching that segment, and do you have any broker-dealer logos?

6. Neither founder has a direct background in financial compliance - how did you build domain credibility with CCOs fast enough to acquire 500+ customers, and who are your key advisors or hires with compliance expertise?

7. The SEC off-channel communications enforcement has been a major market catalyst - are you seeing that as a pull into conversations with firms that were previously comfortable with legacy tools?

8. Communications data is highly sensitive - what is your security architecture, and how do you address CCO concerns about putting supervision data in a SaaS environment?

9. Your description of expanding to all back office processes beyond compliance is ambitious for a 26-person team - what is the sequencing of expansion, and how do you avoid losing depth in compliance while adding breadth?

10. What does competition with COMPLY (RIA in a Box) look like in evaluations - are you winning on product, price, or the combination of software and support, and how often does it come down to a head-to-head choice?
