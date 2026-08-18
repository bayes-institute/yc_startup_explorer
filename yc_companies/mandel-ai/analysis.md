# Investment Memo: Mandel AI

**Batch:** S23 | **Stage:** Early | **Team:** 1 founder, 2 total | **Location:** Bulgaria
**Website:** https://www.mandel.ai/ | **Category:** Supply Chain / Procurement AI

---

## 1. Industry Reality and Underlying Pain

Manufacturing procurement is one of the last major business functions still managed primarily through email and spreadsheets. A procurement team at a mid-market manufacturer might manage hundreds of active supplier relationships, each generating a continuous stream of emails covering purchase order confirmations, quote responses, delivery date changes, pricing adjustments, customs holds, capacity alerts, and dispute notifications. The volume is enormous and the consequences of missing a critical update are severe: a single unread email about a supplier delay can halt a production line that costs tens of thousands of dollars per hour.

The core problem is data extraction and routing. Every supplier communication contains structured information -- PO numbers, delivery dates, pricing figures, item quantities -- but that information arrives in unstructured form: email prose, attached PDFs, embedded tables, scanned documents, and portal notifications. Procurement teams spend the majority of their working time manually reading these communications, extracting the relevant data, updating their ERP or spreadsheet, and deciding what action to take. Industry estimates consistently place this overhead at 60-70% of a procurement professional's workday.

This is not a problem that has been solved by existing ERP systems. SAP, Oracle, and their equivalents require suppliers to conform to EDI or portal-based input formats that most small and medium suppliers cannot or will not adopt. The result is that even companies with sophisticated ERP infrastructure still receive the majority of supplier communications as unstructured email that requires human reading and manual data entry.

---

## 2. Why This Problem Deserves a Company Now

The enabling condition is large language model capability. Extracting structured data from supplier email required either human labor or rule-based parsing (which breaks on format variation). LLMs can now read any supplier email format -- whether it is a scanned invoice attachment, a prose paragraph in a forwarded thread, or a tiered pricing table in a PDF -- and reliably extract the relevant structured fields. The accuracy threshold for this task crossed commercial viability in 2023.

The timing is also right from a market context perspective. Supply chains experienced unprecedented disruption in 2020-2023, which raised the organizational attention on procurement risk management. Companies that previously treated supplier relationship management as administrative overhead now recognize it as a strategic function. This increases willingness to invest in tools that reduce disruption risk, not merely tools that reduce administrative cost.

The specific framing of Mandel -- catching disruptions before they cost you -- positions the product as risk management rather than back-office automation, which commands a higher willingness to pay and engages more senior buyers.

---

## 3. What Customers Did Before

**Manual inbox management.** Procurement teams maintained shared inboxes where team members took turns monitoring supplier communications and manually routing information to colleagues or updating ERP records. This creates single points of failure, inconsistent coverage, and significant context loss when team members are unavailable.

**Supplier portals.** Companies like Ariba, Coupa, and Jaggaer built supplier portals that digitize procurement workflows for suppliers willing to adopt them. The fundamental limitation is that adoption requires supplier compliance -- and smaller, regional, or specialized suppliers frequently cannot or will not integrate with procurement portals, leaving the email problem unsolved for a significant fraction of the supply base.

**ERP email connectors.** Some ERP systems have built-in email parsing or integration capabilities, but these are typically limited to specific formats (EDI, structured emails) and require significant configuration. They do not handle the diversity of free-form supplier communications.

**Outsourcing and offshore teams.** Larger manufacturers sometimes use offshore teams specifically for data entry from supplier communications. This solves the labor cost problem but not the speed or coverage problem -- offshore teams still operate on business hours and cannot catch a disruption notification that arrives at 2 AM.

---

## 4. Product Mechanics

Mandel connects to the customer's email inbox (Outlook, Gmail, or IMAP via one-click integration) and ERP system. It reads every supplier thread continuously, extracts structured data, and triggers workflows based on what it finds.

The platform operates across several functional areas:

**Automated data extraction:** AI reads every supplier communication and extracts purchase order data, quotes, delivery dates, pricing changes, and exception notifications. This runs continuously across all supplier threads, not just emails that are opened.

**Disruption detection:** Mandel proactively identifies communications that indicate a problem -- a delayed delivery, a price change, a capacity constraint -- and surfaces them before they affect production. The system can also proactively contact suppliers to request status updates on in-flight orders.

**Quote automation:** Mandel sends RFQs to suppliers and parses responses in any format -- tiered pricing structures, multi-line quotes, complex specifications. It produces structured comparisons ready for decision-making.

**Auto-reconciliation:** Mandel cross-checks packing lists, invoices, POs, and other documents automatically. Mismatches are flagged the moment documents arrive rather than discovered during manual review.

**Workflow configuration:** Customers write procurement SOPs in plain English; Mandel follows them, escalating and responding according to the configured rules.

**Stack integration:** Connects to all major email providers and major ERPs. No migration or middleware required. The platform is described as live in hours with ROI by the following day.

---

## 5. Key Wedge and Differentiation

The initial wedge is zero-friction deployment into an existing email workflow. Unlike supplier portals that require supplier-side adoption, Mandel operates entirely on the buyer side -- it reads existing email, works with existing suppliers in their existing communication format, and integrates with existing ERP. A procurement team can go live without changing anything in how their suppliers communicate.

This is a significant differentiation from the portal-based incumbents. Ariba and Coupa digitize procurement by pulling suppliers into the buyer's system. Mandel digitizes procurement by reading what suppliers already send. The latter approach has a dramatically lower deployment barrier and works immediately with 100% of the existing supply base.

Differentiation deepens through the quality of AI extraction across diverse document formats. A procurement AI that only works with well-structured emails is a narrow tool. One that handles scanned PDFs, embedded tables, tiered pricing in non-standard formats, and multilingual communications is meaningfully more complete.

The SOP-in-plain-English capability positions Mandel as configurable by the procurement team rather than requiring IT involvement or vendor professional services -- a meaningful operational advantage for mid-market buyers.

---

## 6. Customer Profile

**Primary:** Mid-market manufacturers and distributors with a high volume of active supplier relationships (typically 50-500 suppliers) and a procurement team of 3-20 people. These companies have too many supplier relationships to manage manually but too few to justify enterprise portal implementations.

**Secondary:** Procurement teams at larger manufacturers that have ERP and portal infrastructure for large strategic suppliers but still receive unstructured email from the long tail of smaller, regional, or specialized suppliers.

The ideal customer has experienced a specific, memorable production disruption caused by a missed supplier communication. This provides a clear ROI narrative and an executive sponsor who understands the problem at a visceral level.

The Bulgaria HQ is worth noting: this may reflect founder background but has no bearing on the customer base, which is clearly US and European manufacturers and distributors.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Given the positioning as ROI-positive from day one and the "live in hours" deployment framing, the likely model is SaaS subscription with pricing based on number of suppliers monitored, email volume, or team seats.

The ROI narrative is strong: if a single caught disruption prevents a production halt worth $50,000 in downtime, an annual subscription of almost any reasonable price is justified. This enables premium pricing anchored to risk-avoidance value rather than cost-reduction metrics.

The integration with ERP creates natural expansion opportunities: as Mandel builds a data layer of supplier communication history, it can offer analytics, supplier performance scoring, and contract negotiation intelligence as premium features.

---

## 8. Competitive Landscape

**Ariba (SAP) and Coupa:** Dominant supply chain software platforms. Both require supplier portal adoption, which is their fundamental limitation for the unstructured email problem. Both are sold at enterprise scale with long sales cycles and significant implementation costs. Mandel is not competing for the same buyer at the same moment -- it targets the gap that portals cannot fill.

**Procurement AI startups:** Several companies are building AI for procurement, including Zip, Tonkean, and Keelvar. Most focus on procurement process orchestration (approval workflows, spend analytics) rather than the specific problem of unstructured supplier communication extraction.

**Email AI tools (Superhuman, Shortwave):** General email productivity tools do not have procurement-specific data models, ERP integration, or supplier-specific extraction logic.

**Traditional RPA:** Companies have attempted to use robotic process automation to extract data from supplier emails. RPA is brittle on format variation and requires constant maintenance as supplier communication formats change. LLM-based extraction is more robust.

**Point solutions:** Smaller tools for specific procurement tasks (invoice matching, quote comparison). Mandel is building the comprehensive layer that connects these workflows.

---

## 9. Expansion Path

**Depth within existing customers:** The initial value is disruption detection. Adjacent expansions include full PO lifecycle management, supplier performance analytics, contract renewal intelligence, and automated supplier onboarding.

**Vertical expansion:** The initial focus appears to be manufacturing and distribution. Adjacent verticals with high supplier email volume include construction, food and beverage, pharmaceutical manufacturing, and retail with complex supply chains.

**Supplier-side intelligence:** As Mandel accumulates data across multiple buyer relationships with the same suppliers, it gains a unique cross-customer view of supplier behavior and reliability that could become a marketable data product.

**Autonomous action:** The current product automates data extraction and surfaces issues. The natural evolution is autonomous resolution -- Mandel not only detecting a delivery delay but automatically sourcing an alternative, placing a bridge order, and updating the production schedule, with human approval only for exceptions above a defined threshold.

---

## 10. What Is Missing from Public Data

Current revenue and customer count are not disclosed. The team is described as 2 people with only one founder listed publicly (Nick Gospodinov as CEO), which raises a question about team completeness for a company building enterprise B2B software. ERP integration depth and which specific ERP systems are fully supported is not detailed. Accuracy metrics for the AI extraction in production -- particularly for edge cases like scanned documents and multilingual communications -- are not provided. Customer names and case studies are absent, which makes it difficult to assess the maturity of the product and the depth of current deployments. The fundraising status beyond YC is unknown; with a team of 2, the capital picture matters significantly for hiring and sales capacity.

---

## 11. Founder Interview Questions

1. What is the current monthly recurring revenue, how many paying customers do you have, and what does the average contract value look like for your current book of business?

2. The team is listed as 2 people -- who is the second person, what is their role, and what is your hiring plan for the next 12 months given that enterprise B2B procurement software typically requires dedicated customer success and integration support?

3. Your marketing says "live in hours, ROI by tomorrow" -- walk me through an actual customer onboarding: what does the first 48 hours look like technically, what are the most common integration failure points, and what is your real median time to first value delivery?

4. ERP integration is described broadly -- which specific ERP systems are fully integrated today, and for customers on systems you do not yet fully support, what does the fallback workflow look like?

5. LLM accuracy on diverse supplier document formats is the core technical risk -- what is the measured extraction accuracy rate for structured fields across your current customer base, how do you handle errors, and what happens when Mandel misclassifies a communication or extracts a field incorrectly?

6. Ariba and Coupa have enormous install bases and could in principle build LLM-based email extraction as a feature -- what is Mandel's defensive moat if one of these incumbents ships a credible version of your core capability?

7. You are based in Bulgaria -- where are your customers located, how do you sell to them, and does the geographic distance create any challenges in enterprise procurement sales that typically involve in-person relationship-building?

8. The disruption detection framing positions Mandel as risk management rather than cost reduction -- are you finding that buyers primarily justify the purchase on risk-avoidance value, cost reduction, or headcount efficiency, and which framing generates the shortest sales cycle?

9. What does your ideal Series A milestone look like in terms of ARR, customer count, and product capability, and are you currently on a trajectory to reach it on the YC funding alone?

10. Procurement AI is a space where trust is paramount -- a false positive (flagging a normal email as a disruption) or false negative (missing a real disruption) both have meaningful consequences -- how do you communicate and manage these error modes with customers, and has any customer churned or reduced usage because of AI accuracy issues?
