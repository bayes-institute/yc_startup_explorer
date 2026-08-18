# Mod AI — VC Investment Memo

**Batch:** YC Fall 2025 (F25)
**Stage:** Seed
**Location:** San Francisco, CA
**Team Size:** 4
**Tagline:** Touchless AP Automation
**Website:** usemod.ai (product branded as Clerked)

---

## 1. Industry Reality and Underlying Pain

Accounts payable is one of the most labor-intensive back-office functions in any company that buys goods or services. Every invoice that arrives — by email, EDI, portal, or paper — must be read, coded to the correct general ledger account, matched against the corresponding purchase order and receiving document, routed to the right approver, responded to if the vendor asks a question, checked for fraud, and finally posted for payment. In mid-market and enterprise companies, this process involves dozens of touch points per invoice and is almost entirely performed by human AP staff.

The structural problem is that AP volume scales directly with business activity, but AP staffing is typically treated as an overhead cost to minimize. The result is chronically understaffed AP teams, high error rates on GL coding, late payments that damage vendor relationships, and a process that produces almost no strategic value — it is pure transaction processing. In high-invoice-volume industries such as construction, manufacturing, hospitality, and distribution, the problem is especially acute because invoice formats are heterogeneous, PO matching rules are complex, and approval workflows span multiple departments.

The pain has compounded as CFOs face pressure to reduce headcount while maintaining the same invoice throughput. AP is typically the first function targeted for automation, but prior automation tools have underdelivered — they require extensive rules-based configuration, break on novel invoice formats, and still require human intervention for exceptions.

## 2. Why This Problem Deserves a Company Now

AP automation is not a new category — vendors have existed in this space for 20 years (Tipalti, Bill.com, Coupa, Basware). The reason Mod AI deserves attention now is that the prior generation of tools was fundamentally rules-based. They could handle structured invoices in known formats but failed at unstructured inputs, novel vendor layouts, and exception handling, pushing everything unusual to a human queue.

Generative AI and document understanding have qualitatively changed the capability ceiling. An LLM-based system can read an invoice in any format, interpret natural language in the document, infer the correct GL code from context, understand vendor-specific conventions it has never seen before, and draft a vendor response in natural language. The technology now supports genuine end-to-end autonomy for the first time — not just 80% automation with a persistent human queue for exceptions. Mod AI positions itself explicitly on this threshold: "no manual steps required" is a stronger claim than any prior vendor has been able to credibly make.

Additionally, the ERP integration landscape has standardized enough that a startup with serious engineering resources can build connectors to 16+ ERP systems, eliminating the integration excuse that previously slowed AP automation adoption.

## 3. What Customers Did Before

Before purpose-built AP automation, companies relied on dedicated AP staff to manually key invoice data — a process that is both slow and error-prone. When the first wave of AP automation tools arrived (Bill.com, Tipalti, Basware, Coupa), they introduced OCR-based data capture and rules-based GL coding, reducing keystrokes but not eliminating the human-in-the-loop for anything outside a narrow set of expected invoice formats.

Mid-market companies that could not afford enterprise AP platforms typically used a combination of email-based invoice receipt, manual entry into QuickBooks or NetSuite, and Excel-based approval tracking. Invoice processing took days; vendor inquiries went unanswered for extended periods; duplicate payment detection was manual and inconsistent.

The prior automation tools also failed at vendor communication: they could process an invoice but could not respond to a vendor asking about payment status, dispute an invoice discrepancy, or request a corrected document — all tasks that still required human AP staff.

## 4. Product Mechanics

Mod AI (marketed as Clerked) deploys AI agents that operate directly inside the AP inbox and ERP system. The workflow covers the full AP lifecycle:

1. **Invoice ingestion:** The agent monitors the AP inbox (email or portal), reads all incoming invoices regardless of format, and extracts header and line-item data.
2. **GL coding:** The agent codes each line item to the correct GL account using a combination of historical coding patterns for that vendor, the company's chart of accounts, and contextual inference.
3. **PO matching:** The agent matches invoices against open purchase orders at the line level, flagging discrepancies for review.
4. **Approval routing:** Based on configurable rules, the agent routes invoices to the appropriate approver with relevant context.
5. **Vendor communication:** The agent reads vendor emails and drafts responses (payment status, dispute resolution, document requests) in the company's voice.
6. **Fraud detection:** The agent flags invoices with anomalous patterns — new bank accounts, duplicate amounts, unusual timing.
7. **Reporting:** The agent generates AP aging reports, exception summaries, and payment status dashboards.

The system integrates with 16+ ERPs including QuickBooks, NetSuite, SAP, Dynamics 365, and Workday, covering the majority of the mid-market and enterprise addressable market. The agent learns from human corrections over time, improving GL coding accuracy and exception handling as it processes more volume.

## 5. Key Wedge and Differentiation

The key wedge is "touchless" as a genuine product promise rather than marketing language. Prior AP automation tools achieved partial touchlessness — automating the easy invoices while queuing exceptions for humans. Mod AI's differentiation claim is that agents handle the full workflow including the exceptions that prior tools deferred: vendor response, document disputes, novel invoice formats.

The secondary wedge is ERP breadth. With 16+ ERP integrations, Mod AI can sell to companies on almost any accounting system, avoiding the single-ERP lock-in that constrains competitors like Tipalti (stronger on mid-market NetSuite) or Bill.com (stronger on QuickBooks SMB). This breadth is particularly valuable for PE-backed portfolio companies where the AP platform must work across acquired entities on different ERPs.

The "Clerked" brand positions the product as a staffing replacement rather than a software tool — "deploy 24/7 AP clerks" — which is a psychologically effective framing for CFOs who think in headcount terms. This positions Mod AI as a labor substitute with SaaS economics, making the ROI calculation straightforward.

## 6. Customer Profile

**Primary buyer:** CFOs and Controllers at mid-market companies ($20M to $500M revenue) with high invoice volumes. Particularly strong fit for industries with heterogeneous vendor bases and complex PO matching: construction, manufacturing, hospitality, distribution, healthcare.

**Secondary buyer:** AP Directors and VP Finance who own the day-to-day AP function and face headcount pressure or growth-without-hiring mandates.

**Decision-maker dynamics:** The CFO or Controller approves the contract; the AP Manager or Director is typically the champion who drives internal evaluation. Both care about accuracy (miscoded invoices create audit exposure) and the impact on vendor relationships (late or incorrect payments are CFO-level issues).

**Ideal early customer:** PE-backed portfolio companies or rapidly growing companies where AP volume is outpacing headcount. These buyers have both the urgency (investor pressure to optimize overhead) and the financial sophistication to evaluate labor-cost ROI.

## 7. Business Model and Pricing

No pricing details are publicly disclosed. The likely model is subscription-based with a usage component tied to invoice volume — either a per-invoice fee or a tiered subscription by invoice volume band. This is the standard structure for AP automation (Bill.com charges per transaction; Tipalti charges a percentage of payment volume for some products).

The labor-substitute framing supports premium pricing: an AP clerk costs $40,000 to $70,000 fully loaded annually; Mod AI can credibly price at a fraction of that cost while handling substantially more volume. At $500 to $2,000 per month for mid-market buyers, the ROI is demonstrable before the sales cycle even begins.

Expansion levers within an existing account include adding invoice volume tiers, enabling additional modules (fraud detection, vendor portal, advanced reporting), and adding ERP system connections for multi-entity customers.

## 8. Competitive Landscape

**Direct competitors:**
- **Bill.com:** Dominant in SMB AP automation. Strong QuickBooks integration, weaker at complex enterprise scenarios, not AI-native.
- **Tipalti:** Mid-market global payments and AP automation. Strong for companies paying international vendors. Not conversational AI.
- **Coupa, SAP Ariba, Oracle Fusion:** Enterprise procurement and AP suites. Expensive, complex implementation, well outside the mid-market.
- **Stampli:** AP automation with a collaboration layer — human-in-the-loop by design, not touchless.
- **Ramp, Brex (AP features):** Primarily corporate card and expense management with AP automation additions. Strong brand but limited depth in complex PO matching.

**Emerging AI-native competitors:** Several startups have emerged claiming AI-native AP (Docyt, Vic.ai, Glean). The category is increasingly crowded at the positioning level; differentiation will increasingly come from actual touchlessness rates and ERP integration depth.

## 9. Expansion Path

1. **Vertical expansion within finance operations:** From AP, the natural adjacent moves are accounts receivable automation, expense report processing, and vendor master data management.
2. **Procurement cycle expansion:** Upstream from invoice processing is purchase order creation, vendor onboarding, and contract management. Moving up the procurement cycle creates a more defensible platform and higher switching costs.
3. **ERP data intelligence:** An AP agent that processes thousands of invoices accumulates rich spend data. Spend analytics, budget forecasting, and vendor benchmarking are natural upsells.
4. **Vertical market depth:** Once the horizontal platform is established, depth in specific verticals (construction subcontractor compliance, healthcare vendor credentialing, restaurant food cost management) creates specialized products that command premium pricing.
5. **International expansion:** Multi-currency, multi-language AP processing is a natural product extension for mid-market companies with international vendor bases.

## 10. What Is Missing from Public Data

- **Live customer metrics:** No published data on invoice processing accuracy, touchless rates, or number of paying customers. These are the core proof points for an AP automation company.
- **Founder domain depth in AP specifically:** Evan Meyer's background is in data/ML/AI at LinkedIn; Sunjeet Chugh's is in distributed systems and AI agents at Amazon and Adyen. Neither bio explicitly references AP or finance operations experience.
- **ERP integration quality:** Claiming 16+ integrations is easy; the depth and reliability of those integrations — especially for SAP and Dynamics 365, which are notoriously complex — is what matters in practice.
- **Touchless rate on production data:** The "no manual steps required" claim needs validation against actual customer data. What percentage of invoices are processed without human intervention?
- **Competitive win/loss data:** The AP automation market is crowded. Understanding where Mod AI wins relative to Bill.com and other incumbents is critical.
- **Pricing structure:** No public pricing makes competitive positioning analysis difficult.

## 11. Founder Interview Questions

1. What is your current invoice volume processed per month, and what percentage flows through without any human intervention? What are the most common exception types that still require a human touch?

2. You claim to integrate with 16+ ERPs. Walk me through how the NetSuite and SAP integrations specifically work — are these native API integrations or middleware-based, and what happens when the ERP vendor updates their API?

3. Your founders come from LinkedIn, Amazon, and Adyen — strong engineering backgrounds. Who on the team has deep AP operations domain experience, and how are you building that domain knowledge into the product?

4. Bill.com, Tipalti, and Stampli all have multi-year head starts and deep integrations. When you win a deal against one of them, what is the decisive factor? When you lose, what is the reason?

5. How do you handle the GL coding accuracy problem for a new customer with no historical data in your system? What is the accuracy rate in month one versus month six, and how does the agent learn?

6. What is your pricing model — per invoice, per seat, or subscription tiers — and what is an example contract size for a mid-market customer?

7. The fraud detection feature is mentioned prominently. Have you caught a real fraud attempt in production? What does the detection mechanism look like technically, and what is the false-positive rate?

8. Walk me through a deal from first contact to go-live — who initiates, who approves, how long is implementation, and what does the onboarding process require from the customer?

9. You are a team of 4 building across 16+ ERP integrations, a full AI agent stack, and customer support for live financial operations. What is the single biggest operational risk to quality as you scale, and how are you managing it?

10. What does the product look like in three years? Is Mod AI a standalone AP automation product or the beginning of a broader finance operations platform?
