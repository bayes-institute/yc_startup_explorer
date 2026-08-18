# Soff -- VC Investment Memo

**Company:** Soff
**Tagline:** AI Agents for Distributors
**Batch:** YC S24
**Location:** San Francisco, CA
**Website:** https://soff.ai
**Status:** Active
**Team Size:** 6
**Founder:** Berni Hausleitner (ex-Tesla Autopilot AI tooling, M.Sc. Robotics/EE TUM, licensed German car mechanic)
**YC Partner:** Nicolas Dessaigne

---

## 1. Industry Reality and Underlying Pain

Industrial distribution is one of the largest and most digitally underserved sectors in the US economy. Distributors -- the intermediaries who buy products from manufacturers and sell them to contractors, industrial buyers, and businesses -- process enormous volumes of quotes, purchase orders, and customer inquiries every day, and the overwhelming majority of this work is handled through phone calls, faxes, emails, and manual ERP entry by inside sales teams.

The structural pain is threefold. First, quote turnaround time is a direct driver of win rate: in industrial distribution, the first distributor to respond with an accurate quote often wins the order regardless of price. Yet the average inside sales rep spends large portions of their day reformatting line-item quote requests from emails into ERP systems, looking up pricing and availability, and following up with suppliers -- highly repetitive work with near-zero strategic value. Second, communication volume exceeds the capacity of human teams during peak demand without proportional headcount investment. Third, the knowledge required to process quotes accurately is largely tacit and locked in the heads of experienced sales reps, making the business fragile against attrition.

Manufacturing and distribution as a combined sector accounts for trillions in annual US economic activity, yet it runs on software stacks that were not designed for conversational, document-heavy, multi-party workflows.

---

## 2. Why This Problem Deserves a Company Now

Two developments make 2024 the right moment. First, LLMs capable of reading unstructured documents (emails, PDFs, scanned purchase orders), understanding product terminology, and drafting accurate responses have crossed a quality threshold that makes AI-driven quote processing commercially viable for the first time. Prior to 2023-quality models, any automation attempt in this space required extensive structured data input and broke on the heterogeneous formats that industrial buyers actually use.

Second, the labor market for inside sales in manufacturing has tightened significantly post-COVID, and the workforce challenge is structural: younger workers do not aspire to repetitive order-processing roles, and experienced industrial sales reps are retiring faster than they are being replaced. Distributors are acutely aware that headcount-as-scaling-mechanism is no longer a reliable strategy.

The combination of model capability and labor scarcity creates a buying environment where the ROI case for AI sales agents is both real and legible to buyers.
---

## 3. What Customers Did Before

Before Soff or equivalent tools, distributors and manufacturers managed quote-to-order workflows through:

- **Inside sales teams processing email/phone requests manually** -- every quote required a human to read the customer request, look up pricing in an ERP or spreadsheet, and compose a response
- **ERP systems (SAP, Oracle, Epicor, Infor)** -- capable of storing and executing orders once entered, but not designed for the conversational intake process; the ERP is the system of record, not the system of engagement
- **Email management and shared inboxes** -- teams developed ad-hoc processes around shared Outlook inboxes with no systematic routing or response quality control
- **EDI (Electronic Data Interchange)** -- works for large, established trading partners with standardized formats but fails for the long tail of small to mid-size buyers who send informal requests
- **Outsourced order entry to lower-cost geographies** -- reduces cost but introduces latency and quality problems
- **Basic automation tools (Zapier, RPA)** -- could route emails but could not understand and respond to their content

All of these solutions share the same constraint: they either require a human in the loop for the actual comprehension and response task, or they require such rigid data formats that they only work for a small fraction of interactions.

---

## 4. Product Mechanics

Soff deploys AI sales agents that sit at the intersection of customer-facing communication and internal operations. Based on the YC launches and company description, the core product processes incoming customer quotes and purchase orders regardless of how they arrive (email, phone transcript, web form), extracts structured information, looks up availability and pricing via ERP integration, drafts responses to customers, and can escalate edge cases to human reps with full context pre-populated.

The Supply Chain Hub framing from the second YC launch suggests the product has expanded beyond outbound quote responses to also cover supplier-facing communication -- managing supply inquiries, tracking order status, and coordinating with upstream vendors. This makes Soff a two-sided orchestration layer sitting between the distributor's customers and their suppliers, with the distributor's internal systems (ERP, CRM) as the data foundation.

The AI agents handle communication volume that would otherwise require additional headcount, and they do so with consistent quality, speed, and 24/7 availability -- meaningful advantages in an industry where response time is a key competitive differentiator.

---

## 5. Key Wedge and Differentiation

Berni Hausleitner's background is a genuine differentiator. He is simultaneously a licensed German car mechanic (domain credibility in manufacturing environments), an M.Sc. in Robotics and Electrical Engineering from TUM (technical depth), and a published AI researcher with hands-on AI tooling experience from Tesla Autopilot (applied AI systems experience). This is an unusually complete profile for a founder in industrial automation software -- most founders either have deep domain credibility or deep AI capability, not both.

The CMTA membership signals deliberate ecosystem access and customer channel development -- industrial companies buy through networks of trust, and association membership is a non-obvious but high-value distribution move.

The product wedge is ease of integration into existing workflows. Distributors will not rip out their ERP systems; a product that enhances existing communication channels (email, phone) without requiring workflow restructuring has a much lower adoption barrier than one that requires behavioral change.
---

## 6. Customer Profile

**Primary buyer:** Mid-market industrial distributors and manufacturers -- companies with 20-500 inside sales and customer service employees, 10M-500M in annual revenue, who receive high volumes of quote requests and purchase orders via email. These companies are large enough to afford software investment but too small to have built internal AI capabilities.

**Ideal customer characteristics:**
- High SKU complexity (many product variants with frequent pricing changes)
- Many small-to-mid-size customer accounts generating quote volume that is hard to staff around
- Existing ERP (SAP Business One, Epicor, NetSuite, or similar) that can be integrated
- Pain around quote turnaround time as a known business problem

**Secondary buyers:** Manufacturers who sell direct and manage their own inside sales process -- similar workflow but the relationship is with distribution partners rather than end buyers.

---

## 7. Business Model and Pricing

No pricing is disclosed publicly. The most likely model is usage-based or seat-based SaaS:

- **Per-agent or per-seat pricing:** Charge based on the number of AI agents deployed or the volume of interactions processed -- aligns cost with the number of human equivalent roles being replaced
- **Platform fee plus usage:** Monthly base fee for platform access, plus per-transaction or per-quote pricing for volume above a threshold
- **Revenue share or outcome-based:** A percentage of incremental revenue generated -- aspirationally appealing but difficult to attribute cleanly

The CMTA membership and the existence of two job postings (likely sales/GTM hires) suggest the company is in active sales motion and pricing is being validated with real customer contracts. At a team of 6 in S24, they are likely in the 100K-500K ARR range with a handful of pilot or early production customers.

---

## 8. Competitive Landscape

- **Generalist AI workflow tools (Zapier AI, Make, Microsoft Copilot):** Can automate email routing and some classification but lack domain-specific understanding of industrial product catalogs and quote formats
- **ERP vendors adding AI (SAP, Oracle, Epicor):** Have deep data access but AI features are slow to ship, often bolt-on, and not focused on the customer-facing communication layer
- **Competitive supply chain AI startups:** A number of YC and non-YC companies are attacking adjacent parts of the supply chain -- procurement, logistics visibility, demand forecasting -- but the specific wedge of inside sales agent automation for distributors is not heavily crowded
- **Offshore BPO providers:** Cheaper than Soff in the short term, but cannot match response speed and increasingly face quality scrutiny
- **Custom-built internal solutions:** Larger distributors may attempt to build; most lack the AI engineering talent

The key competitive risk is that generalist agent platforms (from incumbents like Salesforce, Microsoft, or ServiceNow) eventually commoditize the email-to-quote workflow. Soff's defense must come from depth of ERP integration, domain-specific training data on industrial products, and switching costs built through deep customer workflow integration.
---

## 9. Expansion Path

1. **Broaden ERP coverage:** Start with the most common mid-market ERPs, then expand to the long tail of industrial-specific systems -- more integrations unlock larger addressable market
2. **Expand from quote processing to full order lifecycle:** Handle order confirmations, shipping updates, exception management, and returns -- increasing value-per-customer and deepening workflow integration
3. **Move upmarket to enterprise distributors:** Larger companies (Fortune 1000 industrials like Grainger, Fastenal, MSC) have proportionally larger pain and larger budgets
4. **Supplier-side agents:** Manage outbound communication to suppliers (RFQs, order follow-ups, lead time inquiries) -- turns the AI agent into a two-sided supply chain communication platform
5. **Industry expansion:** The same quote-to-order workflow problem exists in specialty chemicals, building materials, electrical distribution, and food service distribution

---

## 10. What Is Missing from Public Data

- Current ARR and number of production customers
- Which ERP systems have been integrated and depth of integration
- Average contract value and sales cycle length
- Whether the product handles phone call transcription/response in addition to email
- Specific accuracy and throughput metrics (quotes processed per hour, error rates)
- Whether the founders have raised additional capital beyond the YC batch
- The split between distributor customers and manufacturer customers
- Churn data and expansion revenue from existing accounts

---

## 11. Founder Interview Questions

1. What is the one operational metric that your best customer tracks to measure Soff's impact, and what number have you hit versus their baseline before deployment?

2. Industrial buyers send quotes in wildly heterogeneous formats -- PDFs, Excel attachments, faxed documents, informal email descriptions. What is the hardest format challenge you have solved, and where does the current system still require human intervention?

3. You built AI tooling at Tesla Autopilot, which is a systems-of-record environment with very high accuracy requirements. How does your thinking about acceptable error rates in autonomous quote responses differ from what you learned there?

4. ERP integration is typically the longest part of any enterprise software sales cycle. What is your current integration approach, and how have you compressed that timeline?

5. Your two YC launches frame the product as both a Supply Chain Hub and an AI agent for specific tasks. Are you building a platform or a point solution, and how do you think about that strategic tension?

6. The CMTA membership suggests you are building channel through industry associations. What does your go-to-market motion look like -- direct sales, channel partners, association-driven referrals -- and which has yielded the best pipeline quality?

7. A licensed car mechanic and robotics engineer building distribution software is an unusual background. How specifically has the car mechanic credential opened doors with manufacturing customers that a pure software background would not have?

8. What happens when a customer sends a quote that the AI agent cannot handle confidently -- what is the escalation path, and how do you prevent the human fallback from undermining the value proposition?

9. Who is your most common economic buyer in a distributor organization -- the VP of Sales, the VP of Operations, the CTO -- and how does the internal champion change the sales motion?

10. If a large ERP vendor like Epicor or SAP decided to build this feature natively into their platform, what is the Soff capability that they could not replicate in 18 months, and how are you building toward that?
