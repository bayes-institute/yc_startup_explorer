# Trelium — Investment Memo

**Batch:** F25 | **Stage:** Early / Seed | **Location:** San Francisco | **Team:** 6
**Tagline:** The Agent to Build Your Agents

---

## 1. Industry Reality and Underlying Pain

The promotional products and branded merchandise industry — a $26 billion sector in the US alone, comprising suppliers, distributors, decorators, and print shops — operates on paper-intensive, email-driven workflows that have not fundamentally changed in twenty years. A typical order moves through the following manual process:

A customer sends an email or submits an order form requesting branded merchandise (custom t-shirts, promotional pens, corporate gifts). A sales rep reads the request, manually enters the order into an order management system (Printavo, Commonsku, or an ERP), searches supplier catalogs for available products and pricing, builds a quote, emails it back. If the customer accepts, a purchase order is created manually and sent to the supplier. The supplier confirms availability, sends a proof for artwork approval. The distributor follows up with the customer on proof approval, tracks the production status through supplier portals and email, creates a shipping label, and sends tracking information. At the end, the PO is matched to the supplier invoice manually, and the accounts payable team processes payment.

Each of these steps involves a human reading an email, extracting information, entering it into a system, and generating another email or document. A mid-sized distributor processing 50–200 orders per day has their operations team spending the majority of their time on this cycle of read-enter-send, with minimal value-added judgment involved.

The specific pain points Trelium targets:
- PO-to-invoice matching: comparing purchase orders to supplier invoices line by line is tedious, error-prone, and low-value. Mismatches require investigation and slow payment cycles.
- Order entry: copying order details from customer emails and PDFs into order management systems is the most time-consuming step and the most error-prone.
- Order status replies: customers email asking for status updates; reps must look up the order, check production, and reply manually for each inquiry.
- Artwork and proof management: tracking which proofs have been sent, approved, or need revision requires constant manual monitoring across email and file systems.

---

## 2. Why This Problem Deserves a Company Now

The promotional products industry is a specific and well-defined target, but the timing argument is general:

**AI agent capability is now commercially viable.** The combination of LLMs that can read unstructured email and document content, extract structured information, and generate accurate replies, combined with workflow automation tools (Zapier, Make, direct API integrations) that can write to business systems, has crossed the threshold where a small team can build reliable automation for specific workflows. Two years ago, the reliability bar was too low for production use in customer-facing workflows. By 2025, well-designed agents can operate reliably on the specific, bounded tasks that make up the promotional products order cycle.

**Vertical specificity is the moat for AI agents.** Generic workflow automation (Zapier, Make, n8n) exists but requires technical configuration and does not understand industry-specific context (what a PO in the promo products industry looks like, what Printavo's data model is, how an artwork proof approval workflow works). A purpose-built agent that speaks the language of the industry and is pre-integrated with the specific tools the industry uses (Printavo, Commonsku, Salesforce for distributors) has a structural advantage over generic tools.

**Headcount pressure in operations.** Operations teams at small and mid-sized distributors and decorators are under pressure to process more volume without proportionally increasing headcount. The pandemic disrupted supply chains and drove demand volatility; the recovery has not been accompanied by a return to easy hiring. Automation that is tangibly measurable (orders entered per hour, time-to-quote reduction) is easy to cost-justify.

---

## 3. What Customers Did Before

Before Trelium and similar tools, the promotional products operations team managed workflows as follows:

- **Order entry:** A rep or ops person opened each customer email, read the order details, and manually typed them into Printavo or their ERP. For an email with a complex order (multiple line items, decoration specs, split shipping), this could take 20–30 minutes per order.
- **Quoting:** The rep opened supplier portals (SanMar, S&S Activewear, alphabroder), searched for the product, checked pricing and availability, calculated margins, and typed the quote into an email. Each quote took 30–60 minutes for complex orders.
- **PO-to-invoice matching:** At the end of each month, an accounts payable person compared each supplier invoice to the corresponding purchase order line by line. Mismatches (wrong quantity, wrong unit price) required emails to the supplier and delayed payment.
- **Status updates:** When a customer emailed asking for an update, a rep checked the order management system, sometimes called or emailed the supplier, and replied manually.
- **Proof tracking:** The decorating team tracked which jobs had been proofed, which were approved, and which were waiting on customer feedback through a combination of email, shared spreadsheets, and memory.

The attempted solutions: Some distributors used basic Zapier automations to move data between systems, but these required ongoing maintenance, broke frequently when email formats changed, and had no understanding of context. Others hired virtual assistants in lower-cost markets (Philippines, India) to handle repetitive entry tasks — a genuine market signal that the pain is real and willingness to pay exists.

---

## 4. Product Mechanics

Trelium builds "AI employees" — purpose-built AI agents for specific workflow functions in the promotional products supply chain. The product architecture based on public information:

**Agent catalog by function:**

*Operations:*
- **Order Entry Agent:** Reads emails, PDFs, forms, and portal notes; extracts order data (product, SKU, quantity, decoration spec, ship date, address); flags gaps; enters clean data into the ERP after human review.
- **PO Creation Agent:** Takes a plain-language Slack message ("create a PO for the Arbor Lane order") and generates a complete supplier purchase order in the order management system.
- **Order Status Agent:** Monitors inboxes, order management systems, and supplier portals; consolidates status across sources; flags blockers; prepares status reply drafts.
- **Proofing Status Agent:** Tracks proof approval status; sends automated follow-up to customers who have not replied; flags artwork change requests.

*Sales:*
- **Outbound Sales Agent:** Searches accounts and seasonal patterns; identifies likely buyers; prepares follow-up drafts.
- **Quoting Email Agent:** Reads quote requests; pulls supplier and margin context; prepares a rep-ready quote reply.
- **Customer Reactivation Agent:** Identifies dormant customers; prepares targeted follow-up.

*Logistics:*
- **Shipping Label Creation Agent:** Creates labels, validates addresses, attaches tracking.
- **Inventory Agent:** Checks supplier/warehouse availability; flags stock risks; suggests substitutions.
- **Shipment Tracking Agent:** Monitors carrier updates; detects exceptions; drafts customer notifications.

The implementation model is noteworthy: Trelium's call-to-action is "one 30-minute call — we automate one of your actual workflows." This suggests a consultative, done-for-you deployment model rather than a self-serve SaaS product, at least in the early stage. This matches the complexity of the use cases (agents that write to customer ERPs and communicate with customers require careful, customized configuration) and the sophistication mismatch of the target buyer (a distributor owner is not a software engineer).

Key technical integration: Printavo (order management system used widely in the promo products and decorated apparel industry) and Salesforce appear to be the primary integration targets.

---

## 5. Key Wedge and Differentiation

The wedge is vertical specificity in a fragmented, unsexy industry: Trelium has chosen a target market that is large enough to support a significant business, specific enough that industry-specialized agents are meaningfully better than generic tools, and poorly served by existing software vendors.

The differentiation levers:

- **Pre-built industry context:** An agent that understands what a "decoration spec" is, how supplier PO workflows work in the promo industry, what Printavo's data model looks like, and how artwork proofing fits into the production workflow does not require the customer to educate it. Generic tools require extensive configuration to reach equivalent functionality.
- **Printavo integration depth:** Printavo is the dominant order management platform in the decorated apparel and promotional products segment. Deep, reliable integration with Printavo means Trelium works out-of-the-box for the largest addressable segment of the market.
- **"AI employee" framing:** Positioning agents as employees rather than software tools lowers the technical barrier for buyers who are not software buyers. An operations manager who is reluctant to buy "another software subscription" may be more open to "an AI employee who handles order entry" — same functionality, more relatable framing.
- **Consultative deployment:** The 30-minute call model creates a customer success relationship from day one, enabling Trelium to identify the highest-value automation targets, deploy quickly, and expand based on demonstrated ROI.

Previous company name "Questom" (positioned as AI Agents for B2B Inbound Sales) suggests the founders pivoted from a more generic outbound sales automation play to the specific promotional products workflow automation focus — a meaningful sharpening of ICP.

---

## 6. Customer Profile

**Primary target:** Promotional products distributors and decorators processing 20–500 orders per day, with operations teams of 2–20 people. This segment has enough volume to feel the manual process pain acutely but is too small to build custom automation internally.

**Secondary target:** Promotional products suppliers (manufacturers and importers) who manage large PO and invoice volumes across hundreds of distributor customers.

**Geographic focus:** US market (the $26B US promotional products industry is the primary addressable market).

**Buyer persona:** Operations Manager, President, or Owner-Operator of a mid-sized promotional products distributor or decorator. This is a small business buyer: budget decisions are made quickly, justification is based on headcount savings or capacity increase, and the buying cycle is short compared to enterprise software.

**Ideal customer characteristics:**
- Using Printavo or Commonsku as their primary order management system
- Processing 30+ orders per day with a team that is capacity-constrained
- Currently using a mix of email, shared spreadsheets, and manual ERP entry for order processing
- Has an operations manager who is frustrated by repetitive data entry and happy to champion an automation solution

---

## 7. Business Model and Pricing

Publicly disclosed pricing is not available. The consultative deployment model and the "AI employees" framing suggest:

- **Per-agent subscription pricing:** Each deployed agent (Order Entry Agent, PO Creation Agent, etc.) priced as a monthly subscription, analogous to the cost of a part-time employee performing the same function. If an order entry clerk costs $3,000–$5,000/month fully loaded, an Order Entry Agent priced at $500–$1,500/month has a clear ROI argument.
- **Usage-based components:** For high-volume agents (order entry, PO matching), per-transaction pricing may layer on top of a platform fee as volume scales.
- **Implementation fee:** The 30-minute call that automates a workflow likely leads to a one-time setup fee for custom configuration.
- **Expansion model:** Initial deployment on one or two agents; expansion to full agent suite as trust is established. The catalog of 10+ agent types creates significant expansion revenue potential from each customer.

An ACV of $12K–$36K/year per customer (3–5 agents at $300–$600/month each) seems reasonable for the mid-market promo products distributor. At 100 customers this would be $1.2M–$3.6M ARR with a team of 6 — achievable within 18–24 months of the F25 batch.

---

## 8. Competitive Landscape

**Generic workflow automation:**
- **Zapier, Make (Integromat), n8n:** Widely used but require technical configuration and have no industry-specific context. Break frequently on format changes. Cannot handle truly unstructured input (an email with a handwritten-style order request).
- **Microsoft Power Automate:** Enterprise-grade but similarly generic; requires IT resources to configure and maintain.

**AI-native workflow automation:**
- **Relay.app, Bardeen, Lindy:** AI-assisted workflow tools; more capable than Zapier but still generic; not pre-configured for promotional products workflows.
- **Cassidy:** AI agents for business workflows; general-purpose positioning.

**Vertical-specific promo industry software:**
- **Printavo, Commonsku, SAGE:** Order management systems that solve the data storage problem but not the data entry and communication automation problem. They are integration targets for Trelium, not competitors.
- **PromoStandards:** Industry data standards initiative that attempts to connect industry systems via API; addresses data exchange between parties but not internal workflow automation.

**Trelium's position:** There is no close competitor in the specific promo products workflow automation space. The risk is that Printavo or Commonsku decides to build native AI automation into their products — they have the customer relationships, the data, and the integration depth. The countermove is ensuring Trelium builds workflow intelligence that goes cross-system (not just within Printavo but across email, Salesforce, shipping portals, and ERP), which is harder for a single-system vendor to replicate.

---

## 9. Expansion Path

**Phase 1 (current):** Win 30–50 promotional products distributors and decorators using Printavo. Demonstrate measurable ROI (orders entered per hour, time-to-quote reduction, PO matching time reduction). Build playbook for rapid deployment.

**Phase 2:** Expand within the promotional products industry to suppliers and full-service distributors. Move up-market to larger operations (100+ orders/day) with more complex workflow needs.

**Phase 3:** Expand to adjacent verticals with similar order-cycle characteristics: branded merchandise management, corporate gifts, uniform programs, print-on-demand fulfillment. The workflow pattern (quote-order-PO-proof-ship-invoice) is similar across these verticals; the integration and context requirements vary.

**Phase 4:** Build cross-customer intelligence. With agents running across hundreds of distributors, Trelium has visibility into industry pricing patterns, supplier reliability, and demand seasonality that no individual operator can see. This aggregated intelligence becomes a data product — a supplier performance index, a pricing benchmark, demand forecasting signals.

**Phase 5 (platform play):** Become the operational middleware layer between all parties in the promotional products supply chain — distributors, suppliers, decorators, end customers. If Trelium processes orders, POs, invoices, and shipping for enough parties on both sides of the transaction, they can become the industry's operational clearing house, analogous to what EDI providers did for retail supply chains in the 1990s but with AI-native interfaces.

---

## 10. What Is Missing from Public Data

- **Customer count and ARR:** No revenue figures are disclosed. The consultative deployment model suggests a managed growth approach; understanding how many live customers they have and at what ACV would determine whether the F25 trajectory is strong.
- **Printavo partnership or integration status:** Is the Printavo integration formally supported (via Printavo's API program) or built on unofficial API access? Official partnership would significantly accelerate sales by enabling Printavo-side referrals.
- **Agent reliability metrics:** What is the accuracy rate of the Order Entry Agent in production? An agent that enters orders with 95% accuracy vs. 99% accuracy is the difference between a product that saves time and one that creates rework.
- **Pivot history context:** The company launched as Questom (B2B inbound sales AI) before becoming Trelium (branded merchandise operations). What was learned from the Questom phase, and how did the founders identify promotional products as the target vertical?
- **Founder background:** The public bios describe the product but not the founders' prior experience. What is Abhimanyu Yadav and Ritanshu Dokania's background — are they from the promotional products industry, from enterprise software, from AI research?
- **GP engagement:** Tom Blomfield (Monzo founder) is the GP — what specifically drew him to this company, and what is the specific help he is providing beyond the standard YC program?

---

## 11. Founder Interview Questions

1. How many live paying customers do you have today, what is the average monthly recurring revenue per customer, and can you walk me through two or three specific deployments — what workflow you automated, how long implementation took, and what measurable impact the customer reported?

2. The company was previously called Questom and positioned as AI agents for B2B inbound sales. What specifically did you learn from that phase that led you to the promotional products workflow automation focus — was it a specific customer conversation, a failure in the Questom product, or an insight about where AI agents work reliably?

3. What is your agent accuracy rate in production on the Order Entry Agent — what percentage of orders are entered correctly without requiring human correction, and how does that compare to manual entry error rates?

4. Printavo appears to be your primary integration target. Is this integration officially supported through Printavo's partner program, or built on their API independently — and have you had any conversations with Printavo about a formal partnership or referral arrangement?

5. The 30-minute call deployment model is differentiated and customer-friendly, but it creates a per-customer labor cost. How are you thinking about productizing the deployment process so that customer acquisition does not scale linearly with your team size?

6. Promotional products orders, POs, and invoices come in dozens of different formats — customer email styles vary enormously. What is your approach to handling format variability, and what happens when the agent encounters an input format it has not seen before?

7. The most defensible long-term position would be cross-customer intelligence — aggregated pricing, supplier reliability, and demand data that no individual operator has. Are you building the infrastructure to capture this data, and do your customer agreements allow for aggregated analytics?

8. Printavo and Commonsku could theoretically build native AI automation into their platforms. What is your theory of why they would not, or would not do it well enough to threaten your business — and what does your roadmap look like if one of them launches a competitive agent product?

9. What is the next vertical after promotional products, and why — and do you view vertical expansion as the primary growth lever, or do you see deeper penetration in promotional products (moving from distributors to suppliers to decorators) as the near-term priority?

10. Tom Blomfield at YC has deep experience in consumer fintech (Monzo) but not in SMB workflow automation or the promotional products industry. What has been the most valuable thing he has contributed to your strategy, and what introduction or resource from the YC network has been most impactful so far?

