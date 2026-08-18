# Investment Memo: Lumari

**Company:** Lumari | **Batch:** P25 (Spring 2025) | **Location:** San Francisco, CA | **Team:** 5
**Tagline:** AI Digital Workers for Supply Chain | **Website:** https://lumari.ai

---

## 1. Industry Reality and Underlying Pain

Direct materials procurement is one of the most operationally intensive and least automated functions in manufacturing. While indirect procurement (office supplies, SaaS, professional services) has been largely automated through tools like Coupa, Ariba, and Zip, direct materials procurement -- the sourcing and purchasing of components, raw materials, and assemblies that go into a physical product -- has resisted automation for structural reasons: it is highly negotiated, requires constant human coordination across dozens or hundreds of counterparties, and is deeply embedded in email, spreadsheets, and legacy ERP systems.

The OFS case study quantifies the problem precisely: a global furniture manufacturer spent 20-25 hours per week per specialist on manual sourcing administration -- more than half the working week. Preparing a single RFQ took 1-2 days. Supplier communication happened across disconnected email threads, spreadsheets, and PDFs synchronized by hand.

The macro context is amplifying the pain. Supply chain disruptions from COVID, geopolitical shifts, tariff volatility, and semiconductor shortages have made supply chain resilience a board-level priority. Procurement teams are being asked to do more -- diversify suppliers, improve demand visibility, compress lead times -- with existing headcount.

---

## 2. Why This Problem Deserves a Company Now

Three developments make 2025-2026 the right moment for AI-native procurement automation:

**Email-native AI agents are production-ready.** The most fundamental problem in direct procurement is unstructured communication: supplier quotes arrive as PDFs, shipping delay notices arrive in narrative email prose, PO acknowledgments come in every format imaginable. Modern LLMs can read unstructured supplier emails, extract the relevant data (price, lead time, item number, shipment date), and take action -- without requiring any change to how suppliers communicate. This was not credibly achievable before 2023.

**ERP integration without rip-and-replace is now feasible.** Direct materials procurement is inseparable from ERP systems (SAP, Oracle, NetSuite, Epicor) that serve as systems of record for purchase orders, inventory, and financials. Modern API and middleware tooling, combined with LLM-based document understanding, allows a new layer to sit on top of existing ERPs without replacing them.

**AI agent workforce concept is gaining enterprise acceptance.** The framing of AI as digital workers rather than software tools is cultural as well as technical. Enterprise buyers who understand that AI can do repeatable cognitive work -- not just automate rigid workflows -- are now asking their software vendors to demonstrate this. The mental model shift from AI assistant to AI worker who handles the whole task unlocks procurement workflows where the current solution is a human spending most of their week on coordination.

---

## 3. What Customers Did Before

Direct procurement teams prior to Lumari operated through a labor-intensive combination of:

**Manual RFQ preparation:** Identify suppliers from approved vendor lists, construct an RFQ package (spec sheet, quantity, delivery requirements), send individually to each supplier via email or supplier portal, track receipt and follow up.

**Supplier communication management:** Monitor email inboxes for quote responses, shipping delay notifications, PO acknowledgments, and exceptions. For a team managing hundreds of open POs, this inbox management alone consumed significant daily attention.

**Data extraction from unstructured documents:** Supplier quotes arrive as PDFs, Word documents, or inline email text in non-standardized formats. Extracting price, lead time, MOQ, and validity date required manual reading and re-entry into comparison spreadsheets.

**Landed-cost comparison:** Calculating total landed cost (unit price + freight + duties + risk premium) across suppliers required spreadsheet work combining data from multiple sources.

**ERP data maintenance:** Purchase order status, delivery confirmations, and changes had to be manually entered or uploaded to the ERP. ERP data was perpetually behind actual operational reality.

**Expediting:** When a supplier missed a delivery or flagged a delay, an expediting process began -- email threads, calls, escalations -- entirely managed by human specialists.

---

## 4. Product Mechanics

Lumari deploys AI agents that operate across the procurement lifecycle without requiring suppliers to change how they work or ERP systems to be replaced:

**Intelligent email processing:** Lumari agents monitor supplier email communications, parse unstructured content (quotes, delay notices, shipping confirmations, PO acknowledgments), and take action -- updating ERP records, flagging exceptions, triggering follow-ups. Suppliers continue emailing as they always have, but instead of a human reading and processing those emails, Lumari agents do it continuously.

**RFQ management:** Lumari automates the construction, distribution, and tracking of RFQs across the approved supplier list. When a response arrives, the agent extracts pricing and terms, compares across suppliers, and presents a structured analysis. What previously took 1-2 days of manual work per RFQ becomes hours.

**PO tracking and expediting:** Once a PO is issued, Lumari agents track it through delivery -- monitoring for acknowledgment, tracking shipment milestones, and identifying delays before they become crises. Carbon Robotics uses Lumari specifically to surface supplier delays earlier, allowing proactive rather than reactive response.

**ERP synchronization:** Lumari layers on top of existing systems. Actions taken by the agents flow back into the ERP, keeping the system of record current without human re-entry.

**Workflow customization:** Lumari adapts to each organization approval chains, naming conventions, and escalation logic. This is essential for direct materials procurement where workflows are idiosyncratic.

**Continuous learning:** Agents incorporate feedback and corrections over time, improving accuracy without requiring reconfiguration.

Implementation is measured in weeks: OFS went live in 2 weeks with 100% supplier adoption -- zero supplier behavior change required.

---

## 5. Key Wedge and Differentiation

**Direct materials focus:** The market for procurement software is segmented between indirect (Coupa, Ariba, Zip) and direct materials. The indirect market has been well-served by software for 20 years. Direct materials has been neglected because it requires ERP integration, supplier communication management, and commodity-specific logic that general-purpose procurement tools cannot handle.

**No supplier onboarding requirement:** Most procurement platforms require suppliers to adopt a portal to participate. Supplier adoption is the graveyard of procurement software -- most suppliers, especially smaller ones, refuse to change how they communicate. Lumari eliminates this barrier entirely by operating natively in email.

**Works alongside ERPs:** The absence of a rip-and-replace requirement means enterprise customers can buy Lumari without triggering an ERP migration project. The buyer is a procurement manager or VP of Supply Chain, not the CIO.

**Founding team pedigree:** Engineers from Google, Amazon, Stripe, and Uber (Eshani Mehta ex-Stripe, Sam Lamba ex-Uber/Google) bring experience building systems at the scale and reliability required for mission-critical enterprise operations.

**Early customer proof:** OFS (global furniture manufacturer, founded 1937, multi-hundred-supplier operation) and Carbon Robotics (industrial robotics manufacturer) are not toy customers. They represent complex, real-world direct materials procurement environments where the problem is acute and the ROI is verifiable.

---

## 6. Customer Profile

**Primary buyers:** Procurement and supply chain teams at mid-to-large manufacturing companies. Relevant sectors include industrial equipment, consumer electronics, automotive components, medical devices, furniture, and robotics. The ideal customer has 100+ active SKUs, 50+ suppliers, and a procurement team of 3-20 specialists who spend the majority of their time on coordination rather than strategic work.

**Decision makers:** VP of Supply Chain, Director of Procurement, or Sourcing Manager. These are operational buyers who feel the pain directly and can justify ROI on labor hours saved and cycle time compression. Budget typically lives within operations or supply chain rather than IT.

**Enterprise segment:** Fortune 500 manufacturing companies have larger procurement teams and more complex supplier networks, but also slower procurement cycles and more security requirements. Lumari naming Fortune 500 customers in its positioning suggests it is pursuing this segment.

**Startup and growth company segment:** Fast-growing hardware and manufacturing startups (like Carbon Robotics) have limited procurement headcount and acute need to scale sourcing capacity without proportional headcount growth.

---

## 7. Business Model and Pricing

Lumari pricing is not publicly disclosed, but the enterprise software analog suggests:

**Annual contract SaaS:** Annual subscription priced on a per-seat, per-entity (number of suppliers, number of POs managed), or outcome-based model. Given the value-based pricing opportunity -- Lumari saves 20-25 hours per week per specialist (at 80,000-120,000 USD annual fully loaded cost, that is 40,000-60,000 USD in annual labor value per specialist) -- contracts in the 50,000-200,000 USD per year per customer range are defensible.

**Implementation fees:** Given the ERP integration work and workflow configuration required, an upfront implementation or onboarding fee is likely. The OFS 2-week implementation timeline suggests this can be made lightweight, but some professional services revenue is probable.

**Usage-based expansion:** As customers add more suppliers, more commodity categories, or more business units to the platform, usage-based expansion revenue would follow naturally.

The competitive dynamic works in Lumari favor for pricing: direct materials procurement automation is not a commodity market. There is no incumbent pricing anchor. Customers who have quantified the labor cost of their current process are capable of paying significant software fees that still represent a fraction of the value delivered.

---

## 8. Competitive Landscape

**Indirect procurement platforms (Coupa, Ariba, Zip, Ivalua):** The dominant enterprise procurement platforms, but structurally not designed for direct materials. They were built for PO management and spend analysis across indirect categories, with supplier portals that require supplier onboarding.

**ERP vendors (SAP, Oracle, NetSuite):** ERP systems have procurement modules that handle PO issuance and tracking, but they are passive record-keepers rather than active agents. They do not autonomously communicate with suppliers, parse unstructured emails, or make procurement decisions.

**Vertical direct materials tools (Anvyl):** A few vertical-specific tools address direct materials in narrow categories. Anvyl targets consumer goods supply chain management but is not designed for the automated agent-based communication approach Lumari uses.

**Internal automation (RPA, email automation):** Large enterprise procurement teams have attempted to automate parts of this workflow using robotic process automation (UiPath, Automation Anywhere). These solutions are brittle -- they break when supplier email formats change -- and cannot handle the semantic understanding required for unstructured communication.

---

## 9. Expansion Path

**Near term (Year 1-2):** Deepen capability within manufacturing sectors where direct materials complexity is highest -- automotive, electronics, medical devices, industrial equipment. Expand ERP integrations to cover the full enterprise ERP landscape (SAP, Oracle, NetSuite, Epicor, Infor).

**Commodity category expansion:** Direct materials procurement spans hundreds of commodity categories (metals, plastics, electronics, textiles, packaging) with different supplier dynamics. Building commodity-specific intelligence creates deepening differentiation over time.

**Supplier network effects:** As Lumari processes communication across a large base of manufacturing customers, it accumulates data on supplier behavior patterns -- response times, delivery reliability, price trends -- that can be shared across its customer base (appropriately anonymized). This data network effect is a powerful long-term moat.

**International expansion:** Global manufacturing supply chains are by definition international. European and Asian manufacturers face the same direct materials procurement challenges with additional complexity (multi-currency, multi-language, cross-border logistics).

**Adjacent workflows:** Supplier qualification, sustainability reporting, risk monitoring, and contract management are all adjacent workflows that a platform with existing supplier data and ERP integrations could plausibly own.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** Lumari has not disclosed ARR, number of customers, or growth rate. The two published case studies and two pending suggest a small but growing customer base.
- **Unit economics:** The cost to serve each customer -- ERP integration work, onboarding support, ongoing customer success -- is not disclosed and materially affects profitability trajectory.
- **Accuracy and error rates:** AI agents operating in procurement make consequential decisions -- issuing POs, confirming prices, representing commitments to suppliers. The error rate and escalation rate for AI-handled decisions is critical to enterprise acceptance.
- **ERP integration breadth:** Which ERP systems Lumari currently supports and the depth of those integrations is not publicly specified. This is a key gating factor for enterprise sales.
- **Team composition:** With only 5 team members, how Lumari supports enterprise customers through implementation and ongoing operation is unclear.

---

## 11. Founder Interview Questions

1. Eshani, your Stripe background likely gives you strong intuitions about building developer-friendly, API-first infrastructure. How does that experience translate to direct materials procurement, which is operationally complex and buyer-averse to technical integration? What surprised you most about selling to procurement teams?

2. Direct materials procurement decisions have real financial consequences -- a wrong price accepted, a PO issued at the wrong quantity, a supplier commitment made without authority. How do you define the boundary between what Lumari agents can do autonomously vs. what requires human confirmation, and how does that boundary change as customer trust builds?

3. The OFS case study shows 100% supplier adoption. Walk us through the supplier onboarding experience -- is there truly zero change required on the supplier side, or are there edge cases where suppliers had to adjust anything?

4. ERP integration is typically the longest-lead-time element of enterprise procurement software deployment. How does Lumari achieve 2-week implementation timelines -- what is the technical approach, and what limitations does a rapid integration impose?

5. You target companies from Fortune 500s to fast-growing startups. These require very different sales motions -- enterprise requires security reviews and legal negotiations; startups move much faster. Which segment is generating the majority of your current revenue, and where do you plan to concentrate in the next 12 months?

6. As AI agents take more autonomous action in procurement -- sending emails to suppliers, accepting quotes, updating ERP records -- what liability questions have come up with customers, and how do your contracts address errors or unauthorized commitments?

7. The supplier data Lumari accumulates across its customer base -- response times, delivery reliability, pricing patterns -- is potentially a powerful data asset. Do you have a strategy for productizing this data as a supplier intelligence layer?

8. Direct materials procurement is highly industry-specific -- the dynamics of steel sourcing are completely different from electronic components. How much of your product is truly horizontal, and how much needs to be re-built or heavily customized for each new vertical?

9. Your core technology reads unstructured supplier emails and takes action. What is the failure mode when a supplier sends an email that is genuinely ambiguous -- say, a partial acceptance with conditions -- and how does the system handle the edge between confident automated action and escalation to a human?

10. With a 5-person team, you are supporting Fortune 500 customers through implementation and ongoing operation. How do you plan to scale customer success without proportional headcount growth, and what does the path to a self-serve or lighter-touch support model look like?
