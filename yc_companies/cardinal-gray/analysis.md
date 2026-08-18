# Cardinal Gray -- VC Analyst Investment Memo

**YC Batch:** S23 | **Location:** New York City, NY | **Category:** AI / Enterprise Software / Auto Finance / Automation
**Team:** 6 | **Founded:** 2022 | **Website:** cardinalgray.com
**Data Confidence:** Medium -- The $1B+ in loans processed is a meaningful production traction signal; website pages are mostly surface-level headings. No revenue, ACV, or customer count is publicly available. SOC 2 Type II and API documentation are disclosed and informative.

---

## Industry Reality and Underlying Pain

When a lender finances an auto purchase, it must file a lien on the vehicle title with the borrower state DMV to perfect its security interest. This sounds administrative but is operationally brutal: the United States has 50 states, each with its own DMV processes, filing forms, deadlines, fee structures, and submission channels -- some states still require paper submissions or fax. Many counties within states introduce additional procedural variations. The result is a multi-layer, jurisdiction-by-jurisdiction compliance puzzle that auto lenders -- banks, credit unions, captive finance arms, and non-bank lenders -- must solve for every single loan originated.

For a lender originating thousands of loans per month, this creates a dedicated back-office function staffed with title clerks who manually track DMV requirements, fill out forms, submit filings, and follow up on exceptions. Errors lead to imperfect liens, which in a default scenario can mean the lender holds no priority security interest on the vehicle -- a catastrophic outcome for secured lending. Title defects surface in loan pool audits and create problems in securitizations, where even a small percentage of defective liens can affect rating agency treatment of a pool.

## Why This Problem Deserves a Company Now

The fundamental reason this problem has not been solved before is that DMV process variation -- the semi-structured, jurisdiction-specific, constantly-changing procedural knowledge -- was expensive to encode programmatically and impossible to maintain at scale. LLMs and document-understanding AI change the calculus: a model that reads a state DMV manual, parses form field requirements, identifies the correct submission channel, and routes accordingly is now buildable and maintainable. The $1B+ in loans already processed is strong early evidence that the technology works in production environments.

## What Customers Did Before

Lenders managed lien filings in-house with dedicated title clerks, or they outsourced to title service companies such as Dealertrack (a Cox Automotive subsidiary), VINtek, or regional title agents. Dealertrack is the incumbent market leader; it works via integrations with certain state DMV systems but coverage is incomplete, manual workarounds are common for edge cases, and the product is oriented around the dealer ecosystem rather than the lender. Smaller credit unions and regional banks often had no good option outside of fully manual processes.

## Product Mechanics

Cardinal Gray core product is CG AutoLien -- an automated lien filing system that uses LLMs to understand, route, and execute DMV lien filings on behalf of auto lenders. Key mechanics:

- Ingests loan data from the lender loan origination system (LOS) or servicing platform
- Determines the correct filing jurisdiction, form type, required fees, and submission channel for each loan
- Prepares and submits filings, including handling edge cases and exception states
- Provides status tracking, audit trails, and exception alerting
- Available via API with API-key and Clerk session authentication (both documented in public API docs)
- SOC 2 Type II certified -- essential for regulated financial institution buyers

The API-first architecture signals that Cardinal Gray is built for integration into existing lender technology stacks. Both production (api.cardinalgray.com) and staging (api.cardinalzyn.com) environments are documented, indicating active enterprise deployments.

## Key Wedge and Differentiation

The wedge is the underserved mid-market auto lender: credit unions, community banks, and regional banks that originate auto loans but lack the volume to justify Dealertrack enterprise pricing or the IT resources to build and maintain a custom DMV integration. These institutions are systematically underserved by the incumbent stack. Cardinal Gray LLM-based approach to DMV process mapping is defensible because the competitor moat is human-curated state-by-state playbooks -- something a well-trained model can approximate and update faster than manual curation.

SOC 2 Type II certification is meaningful for selling into regulated financial institutions that require vendor security attestation in procurement, and it signals operational maturity relative to a small team.

## Customer Profile

Primary ICP: auto lenders -- banks, credit unions, non-bank lenders, and auto dealer financing arms -- originating secured auto loans in the United States and requiring lien filing across multiple states. The $1B+ loan volume figure suggests either a few large customers or a moderate number of mid-sized lenders. Secondary opportunity: title companies and auto dealers managing financing on behalf of buyers who want to offload lien filing administration entirely.

## Business Model and Pricing

Not publicly disclosed. Transaction-based pricing (per lien filing submitted) is the most logical structure, as it aligns directly with lender origination volume and mirrors how Dealertrack prices. A subscription-plus-per-transaction hybrid is also common in fintech infrastructure. Given the API-first architecture and enterprise buyer profile, volume-tiered API pricing with minimum commitments is plausible.

## Competitive Landscape

- **Dealertrack** (Cox Automotive) -- the incumbent DMS and title/lien management platform; massive, deeply integrated into dealerships, expensive, and oriented around dealers rather than lenders
- **RouteOne** -- F&I and financing platform primarily serving dealers; lender-side lien management is not its focus
- **VINtek** -- title management solutions for auto lenders; legacy, not AI-native
- **Statebridge and other servicers** -- sometimes bundle title management into servicing agreements, but not a dedicated product
- **Regional title agents** -- manual outsourcing option for smaller lenders; expensive and slow

The incumbent (Dealertrack) is structurally oriented around the dealer ecosystem; lenders are a secondary buyer and often bear the cost of workarounds. Cardinal Gray has the opportunity to build a lender-first product that Dealertrack cannot easily replicate without restructuring its dealer-centric business model.

## Expansion Path

1. **State coverage completion** -- ensure all 50 states and material county-level variations are fully automated without human touchpoints
2. **Lien lifecycle expansion** -- from initial lien filing to lien release, title transfer, and repossession/auction title handling; each step is a discrete revenue opportunity
3. **Asset class expansion** -- from auto to motorcycle, RV, boat, equipment finance; any secured lending requiring government lien registration shares the same structural problem
4. **International** -- Canada (provincial PPSR equivalents), UK (DVLA), Australia (PPSR); analogous government registration requirements for secured lending
5. **Become lender infrastructure** -- embed Cardinal Gray as the default lien management layer for loan origination systems and auto-finance-focused core banking platforms

## What Is Missing from Public Data

- Revenue or ARR
- Number and identity of lender customers
- State coverage breadth -- which states are fully automated vs. requiring human exception handling
- Filing accuracy rates and error rates compared to manual processes
- How lien defects are remediated and who bears liability
- Customer acquisition channel (warm introductions, outbound, LOS vendor partnerships)
- Pricing structure and median ACV

## Founder Interview Questions (10 questions)

1. What is your current state coverage -- how many of the 50 states are fully automated, and which states require human touchpoints and why?
2. Walk me through a specific filing exception -- when the automated process produces an error or rejection, what happens operationally, and who resolves it?
3. How did you acquire your first lender customers -- warm introductions, outbound, or channel partnerships?
4. What is the median ACV of a lender customer today, and how does it vary by origination volume?
5. How do you stay current with DMV process changes -- state legislatures and DMV administrative rules update constantly, often without advance notice?
6. Why has Dealertrack not replicated what you are building? What is their structural constraint?
7. What is the liability structure when an AI-generated filing contains an error resulting in a lien defect -- who bears responsibility to the lender, and do you carry errors and omissions insurance?
8. What does your enterprise sales cycle look like -- how long from first meeting to signed contract for a credit union vs. a regional bank?
9. What would expanding from lien filing into the broader title management lifecycle (lien release, title transfer, repossession) require in terms of product, regulatory, and operational investment?
10. The S23 batch was nearly three years ago -- what has changed most materially about your strategy, product, or customer understanding since then?
