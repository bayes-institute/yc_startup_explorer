# Investment Memo: Lighthouz AI

**Batch:** S24 | **Status:** Active | **Team Size:** 8 | **Location:** Atlanta, GA
**Website:** lighthouz.ai | **Founders:** Srijan Kumar (CEO), Sonali Pattnaik (COO)
**YC Partner:** Tom Blomfield | **Open Roles:** 3

---

## 1. Industry Reality and Underlying Pain

Freight brokerage is a multi-hundred-billion-dollar industry built on a back-office that runs on email, PDF attachments, manual data entry, and human judgment applied to repetitive document workflows. When a freight broker moves a truckload shipment from a shipper to a carrier, every step in the financial settlement process - auditing the carrier's invoice against the load data, invoicing the shipper, collecting payment, and chasing overdue accounts - requires someone to open a document, compare numbers, catch discrepancies, file disputes, send emails, and follow up.

The operational reality is brutal. A mid-sized freight brokerage moving thousands of shipments monthly receives thousands of carrier bills - PDF or EDI - each of which must be validated against the TMS (transportation management system) load data across dozens of audit points: linehaul rate, accessorial charges, fuel surcharges, weight, reclassifications, detention. LTL (less-than-truckload) billing is especially complex, with reweighs, reclasses, and accessorial disputes layered on top of base rate validation. For FTL, the audit is simpler but the volume is unrelenting.

On the AR side, brokers must invoice shippers promptly, manage payment terms, and run collections processes against overdue accounts. Every day of delay in invoicing is a day of delayed cash receipt - directly impacting working capital in a business where cash flow timing is existentially important. The average freight broker carries net terms of 30-45 days; delays in AP processing or AR invoicing compound into cash flow gaps that require expensive credit facilities to bridge.

Human back-office teams handling this work are expensive, error-prone, and do not scale cleanly with shipment volume. High turnover in this role creates constant retraining costs. And critically, manual processes introduce both errors (missed disputes, incorrect invoice amounts) and delays (invoicing taking days rather than hours) that cost brokers measurable revenue.

---

## 2. Why This Problem Deserves a Company Now

Two structural changes make 2023-2024 the right window for an AI back-office company in freight brokerage:

**Document AI maturity:** Parsing unstructured documents - PDFs, EDI files, portal screenshots, email attachments - at production quality with low error rates became commercially viable only recently. Freight billing documents have complex structures, non-standard formats, and carrier-specific layouts. Earlier OCR and document extraction tools produced too many errors to be trusted without 100% human review, negating the automation value. Modern document AI models have crossed the accuracy threshold where 70-85% of bills can clear without human touch - Lighthouz's stated metric.

**LLM-powered audit reasoning:** Beyond document extraction, auditing a freight bill against TMS data requires reasoning about business rules - fuel surcharge calculations, accessorial validity, rate confirmation terms, weight thresholds. Earlier automation required explicit rule engineering for each carrier and each shipment type. LLM-based reasoning can generalize across the diversity of carrier billing formats and freight terms in a way that brittle rule-based systems cannot.

**Founder timing:** Srijan Kumar brings an unusual combination of academic AI expertise (Georgia Tech professor, 60+ publications, 6000+ citations, dynamic graph neural nets) and supply chain/logistics domain knowledge (25+ years across the team). This founder profile - serious technical depth in a traditionally non-technical buyer market - is rare and potentially decisive.

---

## 3. What Customers Did Before

Before Lighthouz, freight broker back-office operations relied on:

- **Human billing teams:** Staff manually reviewing carrier invoices line by line against TMS data; filing disputes via carrier portals or email; sending invoices to shippers manually; making collection calls to overdue accounts. High labor cost, high error rate, slow cycle time.
- **Basic OCR / document processing tools:** Partially automated document ingestion but required human review of every extracted field; did not include audit logic or dispute filing
- **TMS-native billing modules:** Most TMS platforms include some billing functionality but their audit capabilities are limited and they were not designed to automate the multi-step validation, dispute, and collection workflows
- **Outsourced billing BPOs:** Some brokers outsource billing to offshore teams; lower cost than domestic staff but still high labor content and quality variability
- **Manual AR aging and collections:** Excel-based aging reports, manual follow-up calls and emails; no automation of dunning sequences or portal-based payment monitoring

The Lighthouz claim - 70-85% of bills clear with zero human touch - represents a step-change from the pre-existing world where essentially 0% of bills cleared without at least some human review.

---

## 4. Product Mechanics

Lighthouz deploys AI agents across three interconnected back-office workflows:

**Freight Bill Audit (AP):**
- Ingests carrier bills in any format: PDF, EDI, email, portal screenshots
- Parses documents against TMS load data automatically
- Runs 45+ audit checks per bill: linehaul rate validation, accessorial validity, fuel surcharge calculation, weight checks, detention rules, reclassification disputes
- For FTL: audits linehaul, accessorials, and fuel surcharges
- For LTL: handles complexity of reweighs, reclasses, and accessorial validation specific to LTL billing
- Automatically files disputes with carriers for identified discrepancies
- Routes edge cases to human reviewers with relevant context pre-populated

**AR Invoicing:**
- Generates shipper invoices automatically upon delivery confirmation
- Sends invoices without human touch
- Integrates with shipper payment portals for automated status monitoring
- Result: invoicing within hours of delivery versus days with manual process; 36% faster invoicing on average

**Collections:**
- Monitors AR aging in real time across the broker's customer portfolio
- Executes personalized dunning sequences based on the broker's own SOP (standard operating procedure)
- Prioritizes collections queue by amount, aging bucket, and relationship history
- Portal monitoring to detect payments as they clear

**Integration model:** Plugs into existing TMS, ERP, accounting, and email systems without requiring a rip-and-replace of existing infrastructure.

**Reported outcomes:** Invoicing customers 36% faster, getting paid 5 days sooner, reducing back-office costs by 40%.

---

## 5. Key Wedge and Differentiation

Lighthouz's wedge is domain-specific AI built by founders with genuine freight logistics expertise applied to a workflow that is structurally ignored by horizontal automation tools.

**Differentiation factors:**

- **Freight-specific audit logic:** 45+ audit checks per bill is not a generic document processing capability - it requires deep knowledge of freight industry billing rules, carrier contract terms, accessorial fee structures, and LTL-specific complexity. Building this correctly requires freight domain expertise, not just AI engineering.
- **LTL coverage:** Most automation attempts focus on FTL because it is simpler. LTL billing - with reweighs, reclasses, and complex accessorial structures - is the harder problem. Solving LTL is a meaningful barrier to entry.
- **No rip-and-replace:** Integration into existing TMS/ERP/accounting tools rather than requiring platform replacement dramatically lowers the barrier to adoption for established brokers with legacy systems
- **Founder pedigree:** Srijan Kumar's academic AI credentials (NSF CAREER, Forbes 30u30, Kavli Fellow, dynamic graph neural nets) are highly legible to enterprise procurement and technical decision-makers at larger brokerages
- **Collections SOP training:** Training the collections agent on the broker's own SOP creates a personalized collections capability that matches the quality of a trained human collector - and creates switching cost as the model learns the broker's customer relationships over time
- **Atlanta location:** The freight/logistics industry has significant operational concentration in Atlanta (home to UPS, large 3PL operations, logistics tech community); local market knowledge and proximity to target customers matters in enterprise sales

---

## 6. Customer Profile

**Primary buyers:** CFO, VP of Finance, VP of Operations, or Director of Accounting at freight brokers and 3PLs (third-party logistics providers).

**Target company profile:**
- Mid-market freight brokers: likely $50M-$500M in gross revenue (load counts in the thousands to tens of thousands per month)
- Companies with back-office teams of 5-50 people handling AP/AR/collections
- Brokers running FTL, LTL, or mixed freight books
- Companies on major TMS platforms (McLeod, MoLo, Profit Tools)

**Buyer motivation is financial and immediate:** The ROI of Lighthouz is measurable in concrete cash flow terms - being paid 5 days sooner on a broker moving $100M in freight represents significant working capital improvement. Back-office cost reduction of 40% is a direct P&L impact. These are CFO-legible outcomes, not aspirational efficiency narratives.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed, but the model is almost certainly structured around one or more of:

- **Per-document/per-bill pricing:** A per-transaction model that aligns cost to the volume of freight bills processed - directly ties Lighthouz revenue to broker load volume
- **Platform subscription + usage:** Annual or monthly platform fee plus per-transaction charges above a base volume tier
- **Module-based pricing:** AP, AR, and Collections as separately purchasable modules

At 8 people (S24 batch), the company is likely in the $500K-$2M ARR range, with deals at mid-market freight brokers. Enterprise contracts for larger brokers would represent significant ACV step-ups. Tom Blomfield (Monzo founder) as YC group partner suggests familiarity with financial services workflow automation.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Cass Information Systems:** Legacy freight bill audit and payment company; large, slow, incumbent; serves enterprise shippers rather than brokers primarily; expensive and not AI-native
- **nVision Global / Audit Trail:** Traditional freight audit companies; labor-intensive; compete on price in commoditized segments
- **Horizontal workflow automation (Zapier, Make, UiPath):** General automation tools that some brokers attempt to use for document processing; not freight-specific; high implementation burden

**Adjacent platforms becoming competitive:**
- **McLeod Software:** Leading freight TMS with growing automation ambitions; if they build or acquire AP/AR automation capabilities, they have distribution advantages with existing customers
- **TriumphPay:** Freight payment processing platform that could expand into audit and AP automation

**Lighthouz's defensibility** comes from the combination of freight-specific audit logic depth (45+ audit checks, LTL complexity) and the learning moat built as agent models train on broker-specific SOP data. Generic platforms cannot replicate this without years of freight domain investment.

---

## 9. Expansion Path

**Horizontal within freight brokers:** Expanding from FTL to LTL to Intermodal to Parcel billing automation covers progressively more complex freight types; already partially done with FTL+LTL coverage.

**3PL expansion:** Third-party logistics providers have similar AP/AR complexity; many 3PLs also broker freight and have overlapping workflows.

**Shipper-side:** Large shippers have their own freight bill audit requirements (validating that carriers are billing correctly against routing guides). The same document AI and audit logic applied to broker workflows can be repositioned for shipper freight audit - a large, adjacent market.

**Collections intelligence product:** As Lighthouz's collections agent accumulates data on broker customer payment behavior, there is an opportunity to build credit risk scoring and customer financial health indicators - a data product layered on top of the workflow automation.

**Geographic expansion:** Cross-border freight (US-Mexico, US-Canada) introduces international billing complexity that Lighthouz's AI can potentially address better than domestic-focused incumbents.

**Vertical depth (freight to logistics to supply chain):** Lighthouz's positioning around 25+ years of supply chain experience suggests awareness of eventual expansion across the broader supply chain finance category - factoring, insurance, customs, and trade finance workflows all share document-intensive complexity.

---

## 10. What Is Missing from Public Data

- **ARR and customer count:** No revenue metrics or customer count disclosed; essential for understanding commercial traction 18 months post-S24 batch
- **Named customer references:** Unlike Leaping AI, Lighthouz has no publicly named customers - inability to reference customers may indicate early commercial stage or enterprise NDA constraints
- **Audit accuracy rate:** The 70-85% bills clear with zero human touch metric is compelling but requires context - what is the error rate on that 70-85%, and what does an error cost the broker in downstream disputes or shipper relationship damage?
- **TMS integration depth:** Which specific TMS platforms are fully integrated versus partially integrated versus on the roadmap; McLeod integration depth is particularly important given its market share
- **Srijan's operational involvement:** As a recent Georgia Tech professor transitioning to startup CEO, the degree to which Srijan has made the operational shift from academic to sales-and-execution-focused leader is a key diligence question
- **Gross margins:** The AI inference cost at scale (thousands of bills processed per customer per month) plus the human review cost for the 15-30% of bills that do not auto-clear determines unit economics
- **Churn rate:** In workflow automation, switching cost should be high once integrated; actual retention data would confirm this

---

## 11. Founder Interview Questions

1. You claim 70-85% of bills clear with zero human touch. What is the error rate on those auto-cleared bills - how often does an auto-approved bill turn out to be wrong when audited by a human spot check, and what does a false negative cost the broker?

2. LTL billing is famously complex - reweighs, reclasses, accessorial disputes, density calculations. Walk me through how your system handles a specific LTL dispute scenario - say, a carrier reclassifying a shipment and issuing a corrected invoice 60 days after delivery - from document ingestion through dispute resolution.

3. Srijan, you are an award-winning AI professor who built systems used at Meta and Google. What is the gap between academic AI and production AI for freight billing, and what has been the hardest engineering problem you have encountered that did not exist in your academic work?

4. Tom Blomfield is your YC partner - he built Monzo, a consumer fintech, not a logistics company. What has he brought to the table that is specifically useful for your go-to-market in freight brokerage, and where has the YC framework been least applicable to your context?

5. Your integration model requires plugging into TMS, ERP, and accounting systems without rip-and-replace. Which TMS platforms are you fully integrated with today, how long does a typical integration implementation take, and what is the most common integration blocker that delays customer go-live?

6. You have 8 people and 3 open roles. What are those roles, what do they tell us about your near-term priorities, and how are you thinking about the balance between engineering (improving the AI) and sales (growing the customer base)?

7. The freight brokerage industry has consolidation risk - large brokers have deep internal IT resources and could build some of this capability in-house. How do you think about the build-vs-buy dynamic for your target customer segments, and at what broker size does the conversation shift from buy Lighthouz to build internally?

8. Your team brings 25+ years of supply chain, logistics, and AI experience. Can you map those years concretely - who has the deepest freight brokerage operational experience, and how does that translate into knowing which 45 audit checks matter most versus which are edge cases that waste engineering time?

9. What does the competitive evaluation process look like when a mid-sized broker is comparing Lighthouz to a manual back-office team or an offshore BPO - what are the top two objections you hear, and what is your best answer to each?

10. If everything goes right in the next 18 months, what does Lighthouz look like - how many freight brokers are live, what is the ARR, and what is the specific product or capability milestone that you believe would justify a Series A at a meaningful valuation?
