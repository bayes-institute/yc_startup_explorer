# ProcIndex -- VC Investment Memo

**Batch:** S25 | **Stage:** Early (Seed) | **Team Size:** 4 | **Location:** San Francisco
**Tagline:** AI-powered accounting automation for construction and manufacturing

---

## 1. Industry Reality and Underlying Pain

Construction and manufacturing companies operate in one of the most financially complex
environments in any industry. Projects involve hundreds of subcontractors, purchase orders,
change orders, and invoices that must be reconciled against ERP records continuously.
Accounting teams at these firms are staffed leanly relative to transaction volume -- a mid-size
general contractor doing $200M in annual revenue might have 3-5 AP clerks processing thousands
of invoices per month.

The pain is structural: unlike SaaS billing or e-commerce, construction invoicing is inherently
messy. Line items reference job cost codes, cost centers, phases, and purchase orders that
change over the life of a project. PO matching is non-trivial -- a supplier invoice may partially
match multiple open POs, require split coding across dimensions, or require approval routing to a
project manager at a job site. The result: significant manual labor, invoice backlogs, late
payments to subcontractors (carrying lien risk), and cash-flow uncertainty.

Accounts receivable is equally fractured: retainage, pay-when-paid clauses, billing schedules
tied to completion milestones, and slow-paying GCs mean AR collections require active follow-up
by humans who understand project context. Reconciliation closes are regularly delayed weeks due
to discrepancies between field-reported progress and ERP cost postings.

---

## 2. Why This Problem Deserves a Company Now

Three factors converge in 2025:

**LLM document intelligence has reached practical accuracy.** Reading unstructured PDF invoices,
extracting line items, and matching them to structured ERP purchase order data is now achievable
at commercially viable accuracy rates. This was not true in 2020; hallucination rates and
extraction failures would have made autonomous posting too risky.

**ERP API connectivity has matured.** Major platforms used in construction and manufacturing
(Procore, Vista by Viewpoint, Sage 300 CRE, Foundation, Spectrum, Oracle) have opened APIs over
the last 3-5 years, enabling a software layer that reads ERP state and writes back transactions
without requiring a full rip-and-replace.

**Labor market pressure on accounting is acute.** The accounting profession faces a
well-documented talent shortage -- the number of CPAs sitting for the exam has dropped sharply
since 2019. Construction firms compete for accounting talent against tech and finance, and losing.
Automating the mechanical portions of AP/AR is no longer optional -- it is necessary.

---

## 3. What Customers Did Before

Before ProcIndex, accounting teams at construction and manufacturing companies relied on:

- **Manual invoice entry:** AP clerks received invoices by email, keyed line items into ERP, and
  matched against POs in the ERP UI -- a process taking 10-20 minutes per complex invoice.
- **Outsourced AP processing:** Some mid-market firms outsourced to bookkeeping services that
  performed the same manual steps at lower hourly cost but with less project context.
- **ERP-native OCR add-ons:** Products like Sage AP Automation or Oracle Invoice Processing
  perform OCR-to-entry but do not apply construction-specific matching logic (job codes, phases,
  retainage) and require significant manual correction.
- **Point OCR/EDI solutions:** Tools like BILL (formerly Bill.com), Tipalti, or AvidXchange
  serve general AP automation but lack construction-specific data models -- they do not understand
  cost codes, subcontract schedules of values, or certified payroll workflows.
- **Spreadsheet-and-email AR follow-up:** AR collections in construction is almost universally
  managed via Excel aging reports and manual email follow-up under project manager supervision.

---

## 4. Product Mechanics

ProcIndex positions itself as a background AI agent layer that connects to existing ERPs without
displacing them. The core workflow:

**Accounts Payable:**
1. Invoice intake -- reads inbound invoices via email, portal uploads, or API feeds.
2. Two-way PO matching -- maps invoice line items to open purchase orders using AI to handle
   partial matches, unit-of-measure conversion, and line item consolidation.
3. Dimension coding -- applies GL account, job code, phase, and cost type coding based on PO
   data and learned patterns.
4. Approval routing -- routes exceptions and approvals to the correct project manager or
   controller based on configured policies.
5. Posting -- writes approved invoices back to the ERP as vendor bills.

**Accounts Receivable:** Automates follow-up outreach on outstanding invoices, tracks aging,
and applies approval policies before escalation.

**Reconciliation and vendor management** are also in scope per the product description.

The claimed efficiency improvement is 33% for accounting teams. Specific throughput benchmarks
are not publicly disclosed.

---

## 5. Key Wedge and Differentiation

The wedge is vertical specificity. General AP automation tools fail in construction because:

- **Job costing complexity:** Invoices must be coded to job + phase + cost type, not just a GL
  account. Generic tools cannot apply this logic without significant configuration.
- **Schedule of values matching:** Subcontractor invoices reference a schedule of values that
  may have been negotiated months prior -- requiring document-to-document matching, not PO
  matching alone.
- **Retainage handling:** Construction invoices systematically withhold 5-10% as retainage,
  tracked separately and released on project completion milestones.
- **Lien waiver workflows:** Payment often requires receiving a conditional lien waiver before
  posting -- a document workflow general AP tools do not support.

ProcIndex builds a data model and matching engine that natively understands these constructs.

The founding team adds credibility: Neha Suresh led engineering at Zoho Books for Middle Eastern
markets (where construction-heavy economies drive high accounting complexity), and Akash Thakur
previously worked at Apple on enterprise software.

---

## 6. Customer Profile

**Primary buyers:** Controllers, VPs of Finance, and CFOs at mid-market construction general
contractors and specialty subcontractors, and manufacturing companies with $20M-$500M in annual
revenue.

**Secondary buyers/influencers:** AP supervisors and accounting managers who champion the tool
to finance leadership.

**Firmographics:** Companies running ERPs (Procore, Sage, Vista, Oracle JDE, SAP) with invoice
volumes of 500-5,000 per month -- large enough to have real pain but small enough that a
dedicated AP automation platform was previously out of reach economically.

**Signals:** Forbes mention as one of the most promising S25 startups and active job postings
(2 open roles) suggest early traction and hiring momentum. Gustaf Alstromer is primary group
partner.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The expected model for this category:

- **Per-seat SaaS:** Monthly fee per accounting user or per AP/AR clerk.
- **Per-transaction pricing:** Fee per invoice processed, aligning incentives with value
  delivered and scaling with customer growth.
- **Hybrid:** Platform fee plus per-transaction overage.

Comparable products in adjacent verticals (general AP automation) price between $500-$5,000/month
for mid-market customers. Construction-specific depth justifies premium pricing. Given the 33%
efficiency improvement claim, the ROI case for a $2,000/month subscription replacing one-third
of a $60,000/year accounting role is straightforward.

---

## 8. Competitive Landscape

| Competitor | Positioning | Gap vs. ProcIndex |
|---|---|---|
| BILL / Bill.com | General SMB AP automation | No construction-specific data model; no job costing |
| Tipalti | Enterprise AP, global payments | No vertical specialization for construction |
| AvidXchange | Construction-adjacent AP | Manual configuration heavy; older OCR technology |
| Procore Financials | ERP-native financial module | Broad workflow tool, not AI-first automation |
| Sage AP Automation | ERP-native add-on | OCR only; no intelligent matching or approval routing |
| Stampli | AI-native AP automation | General purpose; no construction dimension model |

The primary moat is vertical data depth -- training its matching and coding models on
construction/manufacturing-specific invoice and PO patterns. Proprietary data on approval
patterns, exception rates, and coding corrections becomes a competitive barrier over time.

---

## 9. Expansion Path

1. **Deeper construction workflows:** Certified payroll compliance, lien waiver management,
   owner billing (AIA billing forms), subcontract buyout management.
2. **Cash flow forecasting:** Using AP/AR data to model project-level and company-level cash
   flow -- a high-value CFO use case.
3. **Manufacturing-specific modules:** Purchase order management, goods receipt matching,
   multi-plant cost allocation.
4. **Vendor management:** Supplier portal, W-9/insurance certificate collection, vendor
   onboarding automation.
5. **Adjacent verticals:** Real estate development and engineering infrastructure have similar
   project accounting complexity.

The data assets built from processing real transactions also create potential benchmarking and
analytics products highly valuable to CFOs.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No ARR, customer count, or named customers publicly disclosed.
  Very early stage (founded 2025, YC S25).
- **ERP integration depth:** Which specific ERPs are live and what is the depth of integration
  (read-only vs. bidirectional write)?
- **Accuracy and exception rates:** What percentage of invoices does the AI handle without human
  intervention? This is the key product metric.
- **Pricing model:** No pricing disclosed. Go-to-market approach (self-serve vs. sales-led) is
  unclear for a specialized vertical.
- **Competitive differentiation from AvidXchange:** AvidXchange specifically targets construction
  AP; specific technical or UX differentiation deserves scrutiny.
- **Lien waiver and compliance features:** Whether the product handles compliance-heavy elements
  of construction payment or focuses only on upstream AP matching.

---

## 11. Founder Interview Questions

1. What is your current invoice processing accuracy rate -- what percentage of invoices flow
   through to posting without any human intervention, and what is your false positive rate on
   PO matching for construction-specific invoices?

2. Which ERPs are you integrated with today, and are those integrations read-write (can you
   post approved transactions back to the ERP) or read-only with export?

3. How do you handle retainage, schedule of values matching, and lien waiver workflows -- are
   those in the product today or on the roadmap?

4. What is your current customer count and ARR, and what is the profile of your best current
   customer in terms of revenue size and invoice volume?

5. Neha, given your time at Zoho Books in Middle Eastern markets -- how much of what you built
   there is directly applicable to US construction accounting, given the very different regulatory
   environment (AIA billing, lien law, Davis-Bacon compliance)?

6. AvidXchange has been serving construction AP for over a decade -- what specific pain points
   of theirs have your early customers cited as the reason they evaluated ProcIndex instead?

7. How do you handle the approval routing challenge where project managers are often in the
   field with limited ERP access -- do you have a mobile or lightweight approval flow?

8. What is your go-to-market motion -- are you selling direct to CFOs/controllers, going through
   accounting software resellers, or partnering with ERPs like Procore directly?

9. What does your data flywheel look like -- as you process more invoices across more customers,
   how does that data improve the matching and coding models, and how defensible is that advantage
   against a well-resourced competitor?

10. What does the unit economics look like -- what is your CAC today, what is your average
    contract value, and given the specificity of the construction vertical, what is your sense
    of the total addressable number of companies in your sweet spot?
