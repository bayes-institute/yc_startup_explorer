# Two Dots — Investment Memo

**Batch:** S22 | **Stage:** Series A/B | **Team:** 28 | **Location:** San Francisco, CA
**Tagline:** AI fraud prevention and underwriting agent
**Website:** https://www.twodots.com

---

## 1. Industry Reality and Underlying Pain

Consumer underwriting and tenant screening are information problems masquerading as human judgment problems. The core task — determine whether a person can and will pay their obligations — requires gathering documents, verifying their authenticity, cross-referencing claims against third-party data, and making a structured decision within a defined risk tolerance. For decades, the industry has solved this problem by hiring humans: underwriters, fraud analysts, screening specialists, and income verification teams. This is expensive, slow, inconsistent, and increasingly inadequate.

The problem is acute in two verticals where Two Dots has planted its flag:

**Multifamily residential leasing:** Property management companies face a document fraud epidemic. Credit file number (CPN) fraud — where applicants substitute fraudulent Social Security numbers to bypass negative credit history — has become mainstream. Offer letter fraud is rampant. Income verification via pay stubs is trivially gamed with consumer tools. Meanwhile, the screening process is slow: a typical application takes 2-5 business days, during which a qualified applicant may accept a competing offer. The cost of a single bad tenant placement runs $5,000 to $20,000+ depending on the market.

**Consumer lending:** Mortgage, personal loan, and buy-now-pay-later underwriting faces analogous document fraud and income verification challenges. The shift toward digital-first lending has expanded the attack surface. Manual underwriting teams create bottlenecks that stretch approval timelines from hours to days, driving borrower abandonment.

The economic scale is significant. Multifamily alone represents roughly 20 million rental units in professionally managed properties in the US. The fraud cost layer dwarfs the screening budget.

---

## 2. Why This Problem Deserves a Company Now

Three structural developments created the opportunity window:

First, large language models and computer vision have reached the quality threshold needed to extract and cross-reference structured financial data from unstructured documents with high accuracy. Parsing a pay stub, identifying the employer, cross-referencing stated income with IRS wage databases, and flagging inconsistencies is now automatable in a way it was not in 2018.

Second, document fraud tooling available to bad actors has become commoditized. Consumer-grade apps for fabricating pay stubs and offer letters are sold openly on social media. The fraud signal has shifted from document aesthetics to metadata and cross-reference signals.

Third, the rental market post-COVID created acute economic pressure on property managers to both move faster (to capture the best applicants) and more accurately (to avoid bad debt). Both speed and accuracy point toward automation.

---

## 3. What Customers Did Before

The pre-Two Dots screening and underwriting workflow for multifamily operators:

- **Credit bureau pulls** via TransUnion, Equifax, or Experian — fast but covers only credit history, not income verification or fraud
- **Manual income verification:** Leasing agents asking applicants to email pay stubs, then eyeballing them for obvious fakes
- **Employment verification services** (The Work Number, Truework, Argyle) — cover W-2 employees at larger employers but miss gig workers and self-employed applicants
- **Physical document review** by property managers — slow, expensive, inconsistent, unable to detect sophisticated digital fabrications
- **Human underwriting teams** in lending — most accurate but slowest and most expensive

The aggregate result: 2-5 business day timelines, $50 to $200 per application in combined labor and data costs, and fraud rates that remain stubbornly high.

---

## 4. Product Mechanics

Two Dots has built Eve, an AI underwriting agent that handles the full application lifecycle without human handoffs for standard cases:

- **Document collection:** Eve conducts a real-time conversational application session — via chat or SMS — guiding the applicant through submitting income documents, ID, and supplementary materials. Automated follow-up handles incomplete submissions.
- **Document extraction and fraud analysis:** Submitted documents are parsed for structured data and simultaneously analyzed for fraud signals — metadata inconsistencies, pixel-level modifications, cross-reference failures, CPN fraud indicators, and institution-specific anomalies.
- **Decisioning:** Eve synthesizes the document analysis with credit, criminal, and eviction data (in the 360 tier) and delivers a structured approval or denial recommendation within minutes.
- **Edge case escalation:** Complex cases are routed to Two Dots' US-based human analysts rather than back to the customer team.
- **API layer:** A document extraction API allows lenders and other platforms to embed Two Dots capabilities into their own workflows.
- **PMS integration:** Connects directly to Yardi and Entrata, so recommendations flow into the existing workflow without a separate login.

Stated metrics: 1M+ applications processed, 7M+ documents processed, 70%+ reduction in bad debt, $25M saved by clients, 99% automated decisioning.

---

## 5. Key Wedge and Differentiation

The initial wedge was income verification — a problem where the incumbents (The Work Number, manual review) were clearly inadequate for the fraud environment. Two Dots built proprietary models trained on millions of real and fraudulent documents, creating a dataset advantage.

Differentiation against the field:

- **End-to-end agent versus point solution:** Most competitors offer either a credit report, or income verification, or fraud detection — not a unified agent handling the full flow.
- **Conversational collection:** Eve's ability to conduct a structured document collection session reduces manual follow-up labor in ways that a static form submission cannot.
- **Fraud model depth:** Institution-specific metadata analysis requires a large document corpus. At 7M+ documents processed, Two Dots has a meaningful dataset moat.
- **Zero-handoff for standard cases:** Complex cases go to Two Dots' analysts, not back to the customer.
- **Compliance infrastructure:** FCRA and FHA regulation, SOC 2 Type II certification — essential table stakes that take 12-18 months to acquire.

---

## 6. Customer Profile

**Primary (multifamily):** Professional property management companies operating 500+ units. A 5,000-unit operator saving $25 to $50 per screen versus manual alternatives saves $125K to $250K annually in screening costs alone, with fraud reduction worth potentially multiples more.

**Secondary (lending):** Consumer lenders, personal loan platforms, BNPL providers, and mortgage originators whose underwriting involves document-heavy income verification.

**Tertiary (API customers):** PropTech platforms and lending software providers embedding Two Dots document intelligence as a layer in their own products.

---

## 7. Business Model and Pricing

The pricing tiers disclosed on the website reveal a tiered SaaS plus usage model:

**Multifamily tiers:**
- **Core:** Eve conversational screening, identity verification, income verification, advanced fraud prevention, human analyst backup, dashboards, Yardi/Entrata integration
- **360 (Most Popular):** Everything in Core plus credit, criminal, and eviction screening
- **NOI Max (Enterprise):** Everything above plus AI rent pricing and underwriting optimization, dynamic leasing criteria optimization, Two Dots Acquisition Intelligence, portfolio and geo-level benchmarking

The NOI Max tier's inclusion of acquisition intelligence and geo-level benchmarking suggests a move toward becoming a portfolio analytics platform for institutional operators — a significantly higher-value positioning. With 28 employees, ACV is high enough to justify human sales.

---

## 8. Competitive Landscape

**Income verification specialists:**
- The Work Number (Equifax): Only covers W-2 employees at large employers; misses roughly 40% of applicants
- Truework, Argyle, Pinwheel: Payroll data aggregators missing self-employed and small employer workers

**Credit and screening bureaus:**
- TransUnion SmartMove, Experian Connect: Credit plus limited screening; no document fraud analysis
- RentSpree, AppFolio screening: Point solutions in PMS workflows; weaker fraud detection

**Document fraud point solutions:**
- Inscribe, Sensible: Document fraud detection APIs but no end-to-end underwriting experience
- Snappt: Fraud detection only, no income verification or decisioning

The competitive gap is the integration of fraud detection, income verification, conversational collection, and decisioning in a single agent. The risk is that Equifax or another incumbent acquires point solutions and assembles a competitive bundle.

---

## 9. Expansion Path

**Phase 1 (current):** Dominate multifamily tenant screening; build lending as a second vertical.

**Phase 2:** Expand the NOI Max tier analytics capabilities into a portfolio optimization platform — acquisition intelligence, market benchmarking, rent pricing — transforming Two Dots from a screening vendor into a strategic analytics platform for institutional operators.

**Phase 3:** Use the document intelligence API to embed in adjacent markets — mortgage origination, auto lending, small business lending.

**Phase 4:** International expansion into English-speaking markets (UK, Australia, Canada).

---

## 10. What Is Missing from Public Data

- No revenue figures, ARR, or growth rate disclosed — at 28 employees and S22 vintage, understanding the revenue trajectory is essential
- No named investor list or post-YC financing disclosed
- The co-founder structure has a discrepancy: company.yaml lists only Henson Orser, but about.md mentions co-founder Max Ponte — the role split and whether both are still active is unclear
- The 99% automated decisioning claim and 70%+ reduction in bad debt metrics lack methodology
- No information on how Two Dots handles FCRA adverse action requirements in practice
- Pricing is not disclosed publicly, making ACV estimation difficult

---

## 11. Founder Interview Questions

1. You state 1M+ applications processed and $25M saved for clients — can you walk me through how you calculate that figure, what the comparison baseline is, and whether this is across all customers or a specific cohort?

2. The company.yaml lists only Henson Orser as founder but your about page references co-founder Max Ponte — what is the current founding team structure, equity split, and how are responsibilities divided?

3. You are S22 vintage with 28 employees — what is your current ARR and growth rate over the last four quarters, and how does that compare to your Series A milestones?

4. The 99% automated decisioning claim is striking — what happens to the 1% that goes to human analysts, what is the error rate on the automated 99%, and what does an adverse outcome cost you in terms of customer relationship and legal exposure?

5. Equifax owns The Work Number and could theoretically bundle a competitive product with their existing credit bureau relationships. What is your defense against their distribution advantage?

6. FCRA compliance for automated adverse action is legally complex — if Eve denies a rental application, what is the specific process for providing the required adverse action notice, and have you faced any regulatory scrutiny from applicants who were denied?

7. Your NOI Max tier includes AI rent pricing and acquisition intelligence — is becoming a portfolio analytics platform the intended evolution, and what portion of current revenue comes from that tier versus Core and 360?

8. What is your net dollar retention, and what does expansion look like within an existing account — is it primarily adding units, upgrading tiers, or adding the lending vertical?

9. How much of your current revenue comes from lending versus multifamily, and what has been the biggest challenge in translating the multifamily product to the lending workflow?

10. CPN fraud detection is specifically called out as a capability — how does your model detect CPN fraud at the application stage, and what is your false positive rate on CPN flagging?
