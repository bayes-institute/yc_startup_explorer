# Cedalio - VC Analyst Investment Memo

**YC Batch:** S23 | **Location:** San Francisco, CA (engineering in Patagonia, Argentina) | **Category:** Fintech / AI / Enterprise SaaS / Accounts Payable
**Team:** 6 (3 co-founders + 3) | **Founded:** 2022 | **Website:** https://cedalio.com
**Data Confidence:** Medium - Live website with specific ROI claims and named enterprise customers (Ambev, Galicia, Falabella). Metrics are marketing-stated, not independently verified. Pivot history from blockchain/sustainability adds interpretive complexity. SAP S/4HANA integration signals real enterprise penetration.

---

## Industry Reality and Underlying Pain

Accounts payable is one of the most labor-intensive and error-prone functions in corporate finance. A mid-market company processing 50,000 invoices annually at the industry average cost of $10-$15 per invoice spends $500K-$750K on AP labor alone - before accounting for late payment penalties, duplicate payments, or fraudulent invoices that slip through.

The AP workflow involves sequential steps that are each manually intensive: receiving and parsing invoices (which arrive via PDF, email, EDI, paper, and portal); validating header data; performing 2-way or 3-way matching against purchase orders and goods receipts; resolving exceptions; routing for approval; and posting to the ERP and scheduling payment.

LATAM specifically adds fiscal complexity. Countries like Brazil require nota fiscal compliance with real-time government invoice validation via SEFAZ; Argentina has AFIP-mandated electronic invoicing; Mexico uses CFDI. Finance teams operating across these jurisdictions maintain separate compliance workflows per country, often manually re-keying data between local fiscal systems and the ERP. This is the "LATAM fiscal cycle" Cedalio references explicitly in their website copy, and it is a workflow that large enterprise software vendors have historically served poorly.

## Why This Problem Deserves a Company Now

Three shifts make 2023-2025 the right window. First, LLM-based document understanding crossed enterprise viability: GPT-4 class models can extract structured data from unstructured invoices - including handwritten fields, non-standard formats, and multi-language documents - with accuracy that meets or exceeds human operators. Second, ERP API ecosystems matured: SAP S/4HANA, Oracle NetSuite, and Microsoft Dynamics now publish documented APIs that allow real-time 2-way sync. Third, rising labor costs in LATAM, where much of the enterprise AP workforce was historically cheap, eroded the "offshore it" solution - making automation economics attractive even in markets where labor had been inexpensive.

## What Customers Did Before

Enterprise AP departments historically relied on: (1) OCR-based invoice capture tools (Kofax, ABBYY, Rossum) that extract structured data but still require human review of exceptions; (2) ERP-native AP modules (SAP FI, Oracle Fusion) that handle posting and payment but are blind to incoming document complexity; (3) AP automation platforms (Tipalti, Coupa, Basware, Medius) that automate workflow routing but remain rules-based and struggle with non-standard invoice formats; and (4) manual keying by AP clerks, particularly in LATAM subsidiaries. The typical total cost before AI was $10+ per invoice fully loaded (labor, software, error correction). For large enterprises with hundreds of thousands of invoices per year, the cost base is enormous and the error rate on matching still runs 5-15%.

## Product Mechanics

Cedalio operates as the AI layer between incoming invoices and the ERP. The core workflow: (1) invoices arrive in the Cedalio inbox via email, upload, or automated capture; (2) AI agents parse and extract all relevant fields - vendor, line items, amounts, tax codes, PO references; (3) agents perform automated 2-way or 3-way matching against POs and GRs pulled from the ERP in real time; (4) agents validate tariff codes, flag billing errors, check for duplicates, and apply country-specific fiscal rules (particularly LATAM compliance requirements); (5) clean, validated invoices are pushed to the ERP (SAP S/4HANA with 2-way sync confirmed on the live demo) for posting and payment; (6) exceptions are escalated to human reviewers with context and recommended actions.

The product is structured around a live inbox UI visible in their demo, suggesting a SaaS application rather than pure API. The "start with one workflow" messaging implies a land-and-expand motion: enter via a single use case (e.g., Brazilian nota fiscal validation) and expand to full AP automation.

Note on pivot history: the earlier YC launch iterations - "blockchain alternative to Firebase" and "sustainability meets data" - suggest significant product pivoting before landing on the current AP AI thesis. The current product may share technology lineage (verifiable data audit trails, immutable records) with the earlier blockchain-oriented vision, but the go-to-market and customer base are entirely new.

## Key Wedge and Differentiation

The primary wedge is LATAM fiscal compliance complexity - a workflow where incumbent solutions are weakest and where the pain of manual processing is highest for multinationals with LATAM subsidiaries. Ambev, Galicia, and Falabella are all large LATAM-headquartered enterprises that process enormous invoice volumes across complex regulatory environments. Winning these customers as reference accounts positions Cedalio as the expert on LATAM AP compliance - a durable differentiation relative to US-centric AP automation vendors.

The technical differentiation is AI-native design rather than OCR+rules-engine legacy architecture. If Cedalio's models handle novel invoice formats, foreign languages, and edge-case exceptions without requiring manual exception handling at the same rate as incumbents, unit economics are structurally better.

## Customer Profile

Current customers appear to be large enterprises in LATAM - Ambev (brewing conglomerate, ~$15B revenue), Galicia (major Argentine bank), Falabella (Chilean retail/financial conglomerate). These are sophisticated enterprises with large AP volumes, existing ERP infrastructure, and finance teams under cost pressure. The SAP S/4HANA integration suggests the primary ICP is SAP-heavy enterprises, which skews toward large mid-market and enterprise. This is a long-cycle, high-ACV sales motion - likely $50K-$500K+ annual contracts - that requires navigating IT, finance, and procurement stakeholders.

## Business Model and Pricing

No pricing is publicly disclosed. The most natural model is annual SaaS subscription priced per invoice processed or per seat, potentially with a platform fee plus consumption component. Comparable enterprise AP automation platforms (Tipalti, Coupa, Basware) price from $20K to several hundred thousand dollars annually for large enterprise deployments. Given the LATAM enterprise customer base and SAP integration depth, Cedalio's ACV likely falls in the $50K-$200K range. The 12x ROI claim implies aggressive pricing headroom - at $1/invoice for the customer (down from $10), there is room to charge $2-3/invoice and still deliver substantial savings.

## Competitive Landscape

Direct competitors: Tipalti (unicorn, US-centric, strong in mid-market), Coupa (enterprise spend management, acquired by Thoma Bravo), Basware (European AP, strong in Nordics/LATAM), Medius (AP automation), and SAP's own Concur/Ariba (native but often poorly integrated). AI-native newcomers include Stampli, AppZen, and Glean. The LATAM-specific fiscal compliance gap is where Cedalio has the clearest white space - incumbents either lack LATAM-specific models or handle compliance via manual review teams.

The most significant risk is that SAP builds native AI invoice understanding into S/4HANA, commoditizing the extraction layer. Cedalio needs to build durable value in the matching logic, exception handling intelligence, and LATAM fiscal expertise - capabilities harder to replicate with a generic LLM.

## Expansion Path

Natural expansion vectors: (1) geographic - from LATAM into Europe (where similar fiscal complexity exists in France, Germany, Italy) and then North America; (2) workflow depth - from AP processing into procurement automation (PO creation, vendor management, contract matching); (3) treasury - payment scheduling, FX optimization, and working capital insights layered on top of the AP data already processed; (4) spend analytics - the invoice data Cedalio processes is a rich dataset for CFO reporting and vendor benchmark analysis; (5) vertical depth - financial services (Galicia) may require specific workflows around regulatory capital, creating a vertically specialized product.

## What Is Missing from Public Data

- ARR, growth rate, or number of paying customers
- Whether the $10 to $1/invoice and 12x ROI metrics are independently verified or marketing claims
- Whether Ambev, Galicia, and Falabella are live paying customers, pilots, or references
- The full extent of the product pivot from blockchain/sustainability and whether any legacy technology or relationships survived
- Team composition beyond the 3 founders (who are the 3 additional team members)
- The sales cycle length and deal structure for enterprise LATAM customers
- Integration depth beyond SAP (Oracle, Microsoft Dynamics coverage)

## Founder Interview Questions

1. You launched at YC as a "blockchain alternative to Firebase" and then as a sustainability data product - walk us through the decision to pivot to AP automation, and what customer or market signal drove that choice?
2. Are Ambev, Galicia, and Falabella paying customers today, and if so, what are the approximate contract values and invoice volumes they are processing on your platform?
3. The "$10 to $1 per invoice" and "12x ROI" claims are bold - walk us through the methodology: what does $10/invoice include in the baseline, and how are you calculating the $1 figure for your customers?
4. LATAM fiscal compliance (SEFAZ in Brazil, AFIP in Argentina, CFDI in Mexico) changes frequently - what is your approach to staying current with regulatory changes, and how do you handle a rule change that breaks an existing customer's workflow?
5. Your primary ERP integration is SAP S/4HANA. What is your Oracle and Microsoft Dynamics coverage, and what is the estimated effort to add a new ERP connector for a customer who is not on SAP?
6. How does the sales cycle typically work - who is the economic buyer (CFO, VP Finance, IT), how long does a deal take from first demo to signed contract, and what is the primary objection?
7. Given that SAP is actively building Joule (their AI copilot) and AI-native AP features into S/4HANA directly, what is your strategy to stay differentiated as SAP closes the AI gap?
8. You have 6 people and named enterprise customers in LATAM - are you capital-efficient today, or do you need to raise to fund the implementation and customer success overhead that large enterprise deals require?
9. What is the exception rate in your processing - what percentage of invoices require human review, and how has that rate trended as you have processed more data?
10. Luciana and Guido previously built and sold Wolox to Accenture. What did you learn from the Wolox exit about how to build a company that becomes strategically acquirable, and is M&A a meaningful part of your long-run strategy here?
