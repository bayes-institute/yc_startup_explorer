# Investment Memo: Luca IQ

**Company:** Luca IQ | **Batch:** S26 (Summer 2026) | **Location:** Boston, MA | **Team:** 5
**Tagline:** API First Tax Calculator for CPAs | **Website:** https://lucaiq.com

---

## 1. Industry Reality and Underlying Pain

The U.S. tax preparation industry processes approximately 160 million individual returns annually, with roughly half handled by professional CPA firms. The software infrastructure supporting this volume is among the most calcified in all of enterprise software. Intuit ProConnect, Drake, Thomson Reuters UltraTax, and Wolters Kluwer CCH -- the four firms that dominate CPA-facing tax software -- were all built in the DOS or early Windows era. Their user interfaces, data models, and underlying calculation engines trace their lineage to the 1980s and 1990s. These are not products that have been incrementally modernized; they are legacy codebases patched decade over decade, accumulating technical debt that makes genuine modernization nearly impossible from within.

The operational consequence for CPA firms is severe. A typical tax workflow is not a single application -- it is a Rube Goldberg machine of disconnected tools: generic document-sharing portals, spreadsheets for workpaper organization, legacy software for calculation, a separate e-signature tool for Form 8879, and yet another system for IRS e-filing. Data re-entry between these systems is constant and error-prone. Partners spend meaningful portions of busy season hunting down missing documents and fixing preparation errors caught in review -- symptoms of poor software integration, not poor accountant skill.

For fintechs attempting to embed tax functionality -- payroll software, wealth management platforms, accounting tools -- the situation is worse. There is no modern, clean API for U.S. tax calculation. Building tax logic from scratch requires replicating IRS rules with the determinism that e-filing demands -- an engineering project taking years and specialized domain expertise most fintech teams cannot afford.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this the right moment to attack legacy tax software.

**IRS modernization.** The IRS has been transitioning e-filing infrastructure toward the Modernized e-File (MeF) system. New entrants who build on MeF from day one construct a clean, standards-compliant e-filing engine without inheriting the reverse-engineered schemas that encumber incumbents. Luca IQ has already received IRS authorization for federal 1040 e-filing -- a genuine regulatory milestone requiring considerable time and compliance effort.

**Workforce crisis in accounting.** The profession has lost roughly one-sixth of its practitioners over the last three years, driven by retirements, burnout, and younger workers choosing other careers. Firms are being asked to process the same or greater return volume with fewer people. Software that compresses per-return labor has a clear and urgent value proposition. A firm that handles 20% more returns with the same team is not just more profitable; it survives.

**AI-native document processing maturity.** OCR and document classification have matured to the point where ingesting a W-2, 1099, or 1098 and extracting structured data is now an engineering commodity. What was previously a multi-year integration project can now be assembled in months. A new entrant can credibly build the document intake and workpaper automation layer that legacy software has never had.
---

## 3. What Customers Did Before

CPA firms prior to Luca IQ operated a fragmented, labor-intensive workflow:

- **Client document collection:** Email threads, phone calls, or generic portals like ShareFile or Dropbox. No intelligence about which documents were expected or missing.
- **Workpaper preparation:** Manual review of PDFs, re-entry of figures into tax software. Preparers typed the same numbers printed on source documents.
- **Tax calculation:** Legacy desktop software (Drake, ProSeries, CCH, UltraTax). These products calculate correctly but require manual data entry and lack audit trails to source documents.
- **Review:** Partners reviewed finished returns with limited ability to trace any line back to its supporting document.
- **E-signature and delivery:** A separate tool (DocuSign, Adobe Sign) for Form 8879, followed by manual e-filing through the legacy software.

Fintechs wanting to add tax functionality either licensed expensive enterprise APIs, built their own calculation logic (a multi-year engineering project), or relied on referrals to consumer tax products.

---

## 4. Product Mechanics

Luca IQ operates on two distinct but related rails:

**The Firm Workflow Platform** -- a full-stack end-to-end application covering:

1. *Client portal:* A branded, intelligent document request interface. The system tracks which documents are expected based on the client profile and monitors receipt status in real time. Documents are uploaded directly, eliminating email and generic file transfer.
2. *Workpaper preparation:* Uploaded documents are classified by form type and issuer automatically. The tax engine maps extracted data to the correct return lines. Every field traces to a source document.
3. *Review layer:* The preparer reviews a completed return rather than a blank form. Adjustments are made at the review stage with a full audit trail.
4. *Delivery and e-filing:* Form 8879 e-signature is collected through the same workflow. Once signed, the return is e-filed via Luca IQ IRS-authorized MeF connection.

**The Developer API** -- for fintechs and software vendors. Input is structured tax data; output is a completed return as JSON, PDF, or IRS MeF XML. The engine is deterministic -- identical inputs always produce identical outputs. Pre-filing validation catches errors before submission. Built directly on IRS MeF standards, not a reverse-engineered approximation.

---

## 5. Key Wedge and Differentiation

**IRS Authorization** is the most defensible near-term moat. Authorization for e-filing requires formal application, technical compliance, and ongoing obligations. Luca IQ secured authorization for federal 1040 e-filing in August 2026. State-by-state authorization must follow separately, creating a compounding barrier over time.

**Deterministic calculation engine.** Tax law is not probabilistic -- there is a right answer, and software must produce it consistently. Luca IQ contractual prohibition on using client data for model training directly addresses the professional responsibility concerns CPA firms carry.

**Founder domain fit** is unusually strong. Angelo Policicchio is a practicing CPA who worked forensic accounting at the FBI, public accounting at EY, and equity research at Credit Suisse. He has used every major tax software product professionally. Akash Sadashivapeth brings data science and engineering expertise. Both hold HBS MBAs.

**End-to-end workflow ownership** means Luca IQ captures more value per firm than point solutions. Owning the full return lifecycle from intake to filed creates switching costs and data lock-in that individual tools cannot match.

---

## 6. Customer Profile

**Primary buyers:** Independent and regional CPA firms with 2-50 professionals. Large enough to benefit from software-driven efficiency, too small to demand API access from legacy vendors or build internal tools. Typically handle 200-2,000 individual returns per season.

**Secondary buyers:** Fintech and software companies building products that touch personal finance -- payroll platforms, wealth management tools, robo-advisors -- that want to add tax preparation or estimation without building a compliant calculation engine from scratch.

**Decision maker:** For firms, the managing partner or office administrator. For fintechs, engineering leadership with a tax integration need.

**Trigger event:** Busy season (January-April) creates acute pain that makes firms receptive to switching. The staffing crisis, lost returns, and client complaints concentrate CPA attention on software quality in ways hard to replicate outside this window.

---

## 7. Business Model and Pricing

Luca IQ does not publicly disclose pricing, but the product structure implies two revenue streams:

**Per-return or subscription pricing for firms:** Legacy tax software is typically priced on a per-return basis (Drake charges roughly 30-50 USD per return). A comparable model positions Luca IQ to capture 50-150 USD per return for firms that value the full-workflow integration premium. A 500-return firm at 75 USD per return generates 37,500 USD annually -- defensible if it replaces multiple disconnected tools.

**API access revenue:** For developer-facing use cases, usage-based pricing (per-return API call) is the natural model. This aligns incentives and mirrors how Stripe and similar API businesses have scaled.

The two-sided model is strategically attractive: firm deployments provide testimonials and relationship depth; API customers provide volume scale.
---

## 8. Competitive Landscape

**Legacy tax software (primary competition):** Drake, Intuit ProSeries/ProConnect, Thomson Reuters UltraTax, Wolters Kluwer CCH Axcess. Deep accountant familiarity, state coverage, and 20+ years of edge case handling. Switching costs are real -- accountants have built workflows around these tools over careers.

**AI-native tax startups:** Most target consumer self-preparation or SMB bookkeeping rather than professional tax software. The API-for-developers layer is less crowded and more defensible.

**Tax calculation API providers:** Thomson Reuters ONESOURCE and Vertex cover sales tax and enterprise scenarios. There is limited competition in the individual income tax API space precisely because of the IRS authorization barrier.

**Accountant inertia:** The biggest competitive factor is CPA firm inertia itself. Winning requires either dramatically superior economics or a pain point severe enough -- staffing crisis, busy season breakdown -- to overwhelm that inertia.

---

## 9. Expansion Path

**Near term (Year 1-2):** Build state-by-state e-filing authorization. Deepen the 1040 product to cover Schedule C (self-employed), Schedule E (rental income), and basic investment income scenarios representing the bulk of small-firm volume.

**Medium term (Year 2-4):** Expand to business returns (1120S for S-corps, 1065 for partnerships, 1120 for C-corps) -- the logical upsell for any CPA firm that also does business tax.

**API expansion:** Pursue embedded partnerships with payroll software (Gusto, Rippling, Justworks), SMB accounting platforms (QuickBooks, Bench, Pilot), and wealth management firms. The API product scales to millions of users without proportional direct sales headcount.

**International (long-dated option):** The same architecture is portable to other jurisdictions with complex individual income tax -- UK, Canada, Australia.

---

## 10. What Is Missing from Public Data

- **Revenue and paying customer count:** No customer or revenue figures disclosed publicly. The IRS authorization and Accounting Today coverage establish technical credibility but not commercial traction.
- **State coverage:** Federal 1040 authorization is in hand; how many states are currently supported is not disclosed. State coverage is essential for firms with multi-state client bases.
- **Return complexity ceiling:** Which schedules are supported (C, D, E, SE, K-1 passthroughs) is not specified, which matters enormously for firm adoption beyond the simplest returns.
- **API pricing and developer customers:** Whether any fintechs are paying API customers is unknown.
- **Competitive win rate:** With 5 employees, the team is in early validation. Whether they are converting firms from Drake or capturing firms new to professional software is unknown.

---

## 11. Founder Interview Questions

1. You secured IRS MeF authorization for federal 1040 e-filing -- what does the state-by-state authorization roadmap look like, and what is the primary gating factor: legal resources, technical buildout, or IRS application processing time?

2. Angelo, you worked forensic accounting at the FBI and public accounting at EY. Walk us through the specific moments in that career where legacy software created the most acute operational pain -- and what those observations taught you about where to build first.

3. You spoke with 300+ firm owners before starting. What percentage were genuinely willing to switch their current tax software, and what did you learn about the actual switching barrier -- is it fear of losing historical client data, retraining staff, or something else?

4. The firm workflow platform and the developer API are two distinct go-to-market motions. Which do you see as the primary revenue engine at Series A scale, and how does each feed the other?

5. Determinism is a core promise -- every identical input produces an identical return. How do you handle edge cases where IRS guidance is genuinely ambiguous, and what is the fallback when a taxpayer situation falls outside your supported scope?

6. Legacy providers have 20+ years of edge case handling. What is the specific firm profile where Luca IQ wins definitively today -- are there firm sizes, geographies, or specializations where your product is clearly superior even at this early stage?

7. Your contractual prohibition on using client data for model training is a meaningful professional responsibility commitment. Does that constraint affect how you plan to use AI in the calculation engine and document extraction layers?

8. The accounting profession is shrinking structurally. Does that compress your total addressable market if the number of CPA firms declines, or does it accelerate adoption because firms under staffing pressure are more willing to pay for productivity software?

9. What does the sales motion look like for a 30-person regional firm? Who evaluates the software, who approves the budget, and what does a proof-of-concept look like -- can a firm try Luca IQ on a handful of returns before committing?

10. If a well-funded incumbent like Intuit or Thomson Reuters decided to rebuild their firm-facing product from scratch on MeF and modern cloud infrastructure, how many years would that take, and what is Luca IQ durable moat at that point?
