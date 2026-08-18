# Inscribe -- VC Investment Memo

**Batch:** S18 | **Founded:** 2017 | **Location:** San Francisco, CA | **Team:** 35 | **Stage:** Series B ($25M, Jan 2023)
**Website:** https://www.inscribe.ai | **YC Profile:** https://www.ycombinator.com/companies/inscribe

---

## 1. Industry Reality and Underlying Pain

Financial institutions -- banks, credit unions, fintechs, and non-bank lenders -- make high-stakes credit and identity decisions based on documents they cannot independently verify. An applicant submitting a bank statement, pay stub, or tax form is submitting a file the institution has to take largely on faith, then attempt to validate through manual review, third-party data sources, and heuristics. This is a structurally broken process because the tools to fabricate convincing financial documents have always existed, and generative AI has now made them accessible to anyone with a laptop.

The scale of the problem is severe. Inscribe's own 2026 State of Document Fraud Report finds that 1 in 16 documents submitted to financial institutions shows signs of fraud -- and that AI-generated document fraud grew 5x from April to December 2025 alone. For a mid-sized lender processing 50,000 applications per year, this implies roughly 3,125 fraudulent document submissions annually. At average loan sizes of $20,000-$50,000, the exposure is material.

Manual document review -- the incumbent approach -- scales linearly with application volume, introduces significant human error, and cannot keep pace with the quality and volume of AI-generated fakes. Fraud teams are structurally outgunned by a technology shift they did not initiate.

---

## 2. Why This Problem Deserves a Company Now

The problem existed before generative AI but was manageable. What changed in 2023-2025 is that the fraud surface expanded by an order of magnitude in two ways simultaneously.

**Volume:** The barrier to creating a fraudulent document has collapsed. Anyone can now generate a convincing fake pay stub, bank statement, or tax form using off-the-shelf AI tools. Fraud operations that previously required a skilled graphic designer can now be run by non-technical actors.

**Quality:** Pre-AI fraudulent documents had detectable artifacts -- wrong fonts, inconsistent spacing, metadata anomalies, unrealistic transaction patterns. Generative AI produces documents that pass most visual checks and many automated heuristic checks. The quality of the forgery has outpaced the quality of incumbent detection.

Inscribe entered the market in 2017 -- ahead of the AI fraud wave -- and has spent eight years building training data, detection models, and institutional relationships. That head start is meaningful because the underlying defense technology (multi-layered detection, network effects from seeing millions of real applications) compounds over time.

---

## 3. What Customers Did Before

Before purpose-built AI document fraud detection, financial institutions relied on:

- **Manual review by trained analysts:** Loan processors inspecting documents visually. Catches unsophisticated fraud but fails against high-quality fakes and does not scale.
- **Third-party income/bank verification (Plaid, Argyle, Pinwheel):** Direct-from-source verification bypasses the document entirely. Excellent when available but dependent on applicant cooperation, data source coverage, and willingness to grant access -- particularly in commercial lending or non-standard income situations.
- **Rules-based fraud systems:** Threshold-based rules catch obvious inconsistencies but miss sophisticated fraud and generate excessive false positives.
- **Credit bureau data cross-referencing:** Validates identity and credit history but does not validate the contents of a submitted document.
- **Document scanning tools (generic OCR):** Extract data from documents but do not assess authenticity or detect manipulation.

None of these approaches combines multi-layered fraud signal detection, cross-document consistency reasoning, and AI-generation detection in a purpose-built financial services workflow.

---

## 4. Product Mechanics

Inscribe is a multi-layered agentic document fraud detection platform. When a document is submitted (via API, the Collect document-gathering tool, or LOS integration), Inscribe runs it through six simultaneous detection layers:

1. **Forensic analysis:** Examines fonts, metadata, file history, digital signatures, and structural document properties. Detects manipulation artifacts invisible to human reviewers.
2. **Network pattern matching:** Compares submitted documents against millions of real-world applications in Inscribe's training corpus. Identifies templates, formatting patterns, and entity combinations associated with known fraud.
3. **Semantic analysis:** Checks internal consistency -- do stated income figures align with transaction patterns? Do employer addresses and deduction structures match expected patterns?
4. **Perceptual analysis:** Pixel-level image analysis to detect visual inconsistencies, cloning artifacts, and AI-generation signatures.
5. **Public data verification:** Cross-references entities, employers, addresses, and financial institutions against public records.
6. **Custom insights:** Institution-defined rules built in the Decision Engine -- e.g., flag gambling transactions over $500 in 30 days, detect unusual balance volatility.

Results are aggregated into a single risk score with ranked findings by severity. The Inscribe Assistant (agentic AI co-pilot) allows analysts to ask natural-language questions across all documents in an application, reasoning the way an experienced analyst would.

---

## 5. Key Wedge and Differentiation

**Category creation and time-in-market:** Inscribe claims to have created the document fraud detection category. Founded in 2017 (S18 batch), the company has 8+ years of real-world application data -- millions of documents, labeled fraud instances, and multi-institution fraud patterns. This corpus is the primary moat: it cannot be replicated by a new entrant without years of deployment and institutional relationships.

**Multi-layered detection architecture:** No single detection method catches all fraud types. Inscribe's simultaneous six-layer approach produces higher recall and lower false positive rates than single-method competitors. This architecture also future-proofs against fraud technique evolution.

**Agentic reasoning across the full application:** Most document fraud tools analyze documents in isolation. Inscribe reasons across an entire application -- connecting signals across multiple documents the way an analyst would. This cross-document correlation catches sophisticated organized fraud rings.

**Financial services specificity:** Inscribe's detectors are purpose-built for financial documents (bank statements, pay stubs, tax forms, financial statements), not adapted from generic document AI. This domain specificity translates to more relevant signals and fewer false positives in financial services workflows.

---

## 6. Customer Profile

**Primary buyer:** VP of Risk, Head of Fraud, Chief Risk Officer, and COO at banks, credit unions, fintechs, and non-bank lenders.

**Target institutions:** Banks and credit unions ($500M-$50B in assets), consumer lenders, mortgage originators, fintech lenders, and business banking platforms. The sweet spot is institutions with meaningful loan or account opening volume that are too large for pure manual review but lack the internal data science capacity to build detection in-house.

**Named customers and outcomes:**
- **BCU Credit Union:** $5.6M in prevented fraud losses
- **Logix Federal Credit Union:** $3M in losses prevented in 8 months
- **Ramp:** 30-minute reduction in application processing time

The BCU and Logix cases illustrate the primary value proposition (fraud prevention); Ramp illustrates the secondary value proposition (speed without added risk). Both buyer motions are valid -- fraud prevention resonates with credit unions; speed resonates with fintechs where application conversion is a growth metric.

---

## 7. Business Model and Pricing

Inscribe sells SaaS subscriptions to financial institutions, likely structured as a combination of base platform fee plus per-document or per-decision pricing. Public pricing is not disclosed. Given named customers range from credit unions in the $5B asset range through to fintechs like Ramp, the range of ACV likely spans $50K to $500K+ depending on document volume and workflow complexity.

The business model benefits from: volume-based expansion as institutions process more applications; workflow expansion from underwriting into onboarding, KYC/KYB, and bank account verification; high switching costs from workflow embedding and LOS integration; and regulatory alignment (SOC 2 Type II and ISO 27001 certifications lower procurement friction with compliance-sensitive financial institutions).

The $25M Series B (Jan 2023) at a 35-person team implies a SaaS-oriented growth-stage company. Investor roster (Threshold Ventures, Uncork Capital, Crosslink Capital, Foundry, plus YC) is credible.

---

## 8. Competitive Landscape

**Identity and fraud platforms (Socure, Sardine, Alloy, Persona):** Address identity verification, KYC/KYB orchestration, and transaction fraud -- adjacent but not directly competitive. They may offer some document verification features but are not purpose-built for financial document fraud detection at Inscribe's depth.

**Income verification (Plaid Income, Argyle, Pinwheel, The Work Number):** Direct-from-source income verification is superior to document review when available, but coverage is limited and applicant cooperation is required. Inscribe and direct verification are complementary, not substitutes.

**Generic OCR and document AI (AWS Textract, Azure Form Recognizer, Google Document AI):** Extract data from documents; do not detect fraud. Not competitive.

**Specialized document fraud startups (Resistant AI):** Eastern European market incumbents with different go-to-market; Resistant AI appears primarily focused on AML/KYC document fraud in European markets.

**Internal build:** Large banks will build internally. Inscribe's market is the middle tier of financial institutions (credit unions, regional banks, fintechs) that cannot justify internal data science teams building and maintaining fraud detection models.

---

## 9. Expansion Path

1. **Workflow expansion within existing customers:** Inscribe enters via underwriting fraud detection, then expands to onboarding, KYC/KYB, bank account verification, and commercial lending document review -- multiplying document volume and ACV per institution.
2. **Commercial lending:** Business document fraud (fabricated financial statements, manipulated tax returns, synthetic business bank statements) is the next frontier. Commercial loans are larger and detection tooling is more immature than consumer lending.
3. **Insurance:** Property and casualty, life, and health insurance underwriting all depend on document review. Insurance fraud shares structural similarities with lending fraud.
4. **International expansion:** European financial institutions face similar document fraud challenges. GDPR compliance is manageable given SOC 2/ISO 27001 posture.
5. **Fraud intelligence network:** As document submission volume scales across institutions, Inscribe sees fraud patterns that individual institutions cannot. A fraud intelligence network product creates a network effect moat and a new revenue layer.
6. **Decision platform:** The Taktile integration signals a longer-term direction: becoming a core component of automated underwriting decisioning, not just a fraud flag. If Inscribe owns the document fraud detection layer of a decisioning platform, it becomes infrastructure rather than a point solution.

---

## 10. What Is Missing from Public Data

- **ARR and growth rate:** Post-Series B ARR and year-over-year growth are not disclosed. Understanding the revenue trajectory between the Jan 2023 raise and today is essential to evaluating whether the company is on track for Series C.
- **False positive rate:** The claimed fraud detection capability is compelling, but false positive rates (legitimate applications flagged as fraudulent) are equally important -- high false positive rates create customer attrition and reputational risk.
- **Net revenue retention:** What does expansion revenue look like within existing accounts? Given the workflow expansion story, NRR above 120% would validate the land-and-expand thesis.
- **Competitive win/loss data:** Inscribe claims category creation, but the document fraud detection space has multiple entrants. What are the win rates against specific competitors in recent procurement processes?
- **AI-generated document detection accuracy:** AI-generated document fraud grew 5x in 2025 by Inscribe's own report. What is the precision and recall of their AI-generation-specific detection layer?
- **Customer concentration:** What percentage of revenue comes from the top 5 customers?
- **Unit economics:** Customer acquisition cost, payback period, and gross margin breakdown are not public.

---

## 11. Founder Interview Questions

1. You raised $25M at Series B in January 2023. Where are you in that capital deployment, and what are the ARR and growth rate metrics that determine your Series C timing and target valuation?

2. Your 2026 report shows AI-generated document fraud grew 5x in 2025. Walk me through your detection approach for generative AI fakes specifically -- what are the signals you are looking for, and what is your precision/recall on AI-generated documents vs. traditional manipulation?

3. BCU prevented $5.6M in fraud losses and Logix prevented $3M in 8 months. These are compelling outcomes -- what is your win rate in competitive procurement processes where these case studies are presented, and what are the most common objections you lose on?

4. Where does Inscribe lose to direct-from-source income verification (Plaid, Argyle, The Work Number)? What percentage of your customers use both, and do you view these as competitive or complementary?

5. Your multi-layered detection architecture is a core differentiator. Which of the six detection layers is the highest performer by fraud catch rate, and which has the highest false positive rate? How do you tune the ensemble against the institution's specific tolerance for each?

6. The Taktile integration signals an ambition to become part of decisioning infrastructure. Is the long-term vision a standalone fraud detection tool, or a decisioning platform that includes fraud detection? How does that strategic choice affect your product roadmap and positioning against Alloy or Sardine?

7. Commercial lending document fraud seems like a natural expansion. What have your pilots in commercial lending shown, and how different are the detection challenges from consumer lending?

8. At 35 people and a $25M Series B, you are building a significant go-to-market organization. What is your current distribution between sales, engineering, and data science? And what is the fully-loaded cost of a new enterprise customer acquisition vs. the ACV they represent?

9. Fraud patterns evolve rapidly. What is your model retraining cadence, and how do you operationalize new fraud technique detection before it reaches meaningful scale in your customers' queues?

10. You have three named customer outcomes (BCU, Logix, Ramp) and claim 30+ customers. Can you describe the profile of the bulk of your customer base -- average ARR, institution size, use case -- and what the cohort retention looks like for the earliest customers?
