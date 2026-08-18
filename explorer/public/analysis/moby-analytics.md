# Moby Analytics — VC Investment Memo

**Batch:** YC Spring 2025 (P25)
**Stage:** Pre-seed / Seed
**Location:** Paris, France
**Team Size:** 4
**Tagline:** AI financial auditors
**Website:** mobyanalytics.com

---

## 1. Industry Reality and Underlying Pain

Financial auditing is a document-intensive, rule-bound profession whose core workflow has changed little over decades. Auditors spend the majority of their time on mechanical tasks: reconciling figures across trial balances and financial statements (tie-outs), testing transaction samples, analyzing general ledger entries, and producing workpapers that document every step. These tasks require precision and knowledge of audit standards, not creative judgment — yet they consume the bulk of junior and mid-level auditor hours.

The audit industry faces structural pressure from two directions. On the demand side, regulatory complexity is rising — IFRS 17, ESG reporting requirements, and CSRD in Europe — while quality expectations from regulators and capital markets are tightening. On the supply side, the profession faces persistent talent shortages; Big Four and mid-tier firms struggle to attract staff willing to spend years on repetitive compliance work for modest early-career pay. The result is a profession simultaneously under-resourced and over-burdened.

The specific pain is in the workpaper production loop: an auditor receives client data (usually Excel or PDF), manually ties out figures, documents the testing procedure, notes variances, and produces a workpaper a senior then reviews. This cycle repeats hundreds of times per engagement. Manual error rates are non-trivial, creating review cycles that compound the time burden. For smaller audit firms unable to afford the proprietary workflow tools available to the Big Four, this burden is even heavier.

## 2. Why This Problem Deserves a Company Now

Three forces converge to make this the right moment. First, large language models and document-understanding AI have reached the reliability threshold required for regulated outputs — AI can now read multi-tab Excel files, cross-reference a figure against a GL extract, and produce a documented workpaper with traceable citations without hallucinating numbers. Second, the Microsoft AppSource ecosystem has matured to allow Excel add-ins to be distributed, permissioned, and governed at the enterprise level, removing deployment friction that previously blocked B2B SaaS from entering audit workflows. Third, European regulatory pressure (CSRD, expanded statutory audit requirements for SMEs in France) is forcing audit firms to absorb more volume without proportional headcount growth, creating urgent demand for automation.

The combination of a newly capable underlying technology and a structurally demand-pulled buyer creates a narrow window in which the first credible product earns disproportionate market position.

## 3. What Customers Did Before

Audit teams operated entirely in Excel, building workpaper templates from scratch or using firm-standard templates. Tie-outs were performed manually: auditors pulled figures from financial statements (PDFs or client Excel), typed them into their workpapers, cross-referenced against the trial balance, and color-coded or annotated verified figures by hand. General ledger analysis involved exporting GL data, writing Excel formulas or pivot tables, and documenting findings in separate tabs.

Larger firms deployed point solutions from CaseWare, Wolters Kluwer TeamMate, or AuditBoard — expensive, IT-intensive, and designed for enterprise internal audit departments rather than external audit firms. Mid-tier and boutique firms relied on pure Excel workflows supplemented by shared drives and email. No tool automated the core testing and tie-out step while staying inside Excel.

## 4. Product Mechanics

Moby delivers as a native Excel add-in distributed through Microsoft AppSource. The auditor opens client data in Excel, activates the Moby panel, and instructs it via natural language prompts — no code required. The agent executes three core audit tasks:

- **Audit testing:** Runs sample-based tests on transaction populations, applies the firm's configurable testing methodology, and outputs a documented workpaper tab with the test procedure, items tested, and results.
- **Tie-outs:** Checks financial statement figures against the trial balance, flags discrepancies, and marks each verified figure on the source document — producing a tick-and-tie workpaper following the auditor's conventions.
- **General ledger analysis:** Ingests a GL export, identifies unusual items (round-number entries, after-period postings, unusual counterparties, threshold breaches), and presents findings in a formatted summary tab.

All output remains in Excel with no proprietary format lock-in. Every figure is traced to its source, satisfying audit quality review requirements. The system operates with a document page quota model (approximately 1,500 to 4,500 pages per quota unit depending on complexity), creating a natural usage-based expansion mechanism. The sales motion centers on a 20-minute live demo running a real tie-out and GL analysis on a sample file — demonstrating value before any commitment.

## 5. Key Wedge and Differentiation

The central wedge is Excel-nativity combined with audit domain specificity. Competing AI tools (Microsoft Copilot, generic document AI) can process Excel but do not understand audit methodology — they do not know what a workpaper is supposed to look like, what constitutes an adequate test, or how to format a tick-and-tie for regulatory review. Moby is built by auditors (CEO Dimitri Kassubeck has a decade in financial services) and produces outputs that conform to audit standards rather than generic document summaries.

The Excel add-in delivery model lowers adoption friction dramatically. Auditors do not need to leave their primary work environment, migrate data, or engage IT to provision a new platform. This is the difference between a tool that fits the existing workflow and one that imposes a new one — the former has historically won in professional services.

The no-code but professionally configurable design allows firms to adapt the agent methodology to their house standards without Moby engineering involvement, which is critical for firms with differentiated testing approaches.

## 6. Customer Profile

**Primary buyer:** Audit partners and managers at mid-tier firms (10 to 200 staff auditors), boutique financial audit practices, and internal audit departments. In France, the target is commissaires aux comptes and cabinet d'audit serving SME clients. In broader markets, the equivalent mid-market audit firms.

**Secondary buyer:** Enterprise internal audit departments seeking to automate repetitive testing while maintaining existing Excel-based workpaper standards.

**Decision-maker dynamics:** The partner or manager controls the technology purchase. The front-line auditor is the daily user and key adoption influencer. Both must be satisfied — partners care about liability and regulatory compliance; auditors care about whether the tool reduces their workload without creating new review burdens.

## 7. Business Model and Pricing

Moby offers a single all-inclusive plan, suggesting a per-firm or per-team SaaS subscription. At typical audit firm billing rates, even a 20% reduction in senior associate time on a mid-size engagement ($50K to $150K) represents substantial savings, supporting meaningful annual contract values. The page quota model introduces a usage-based expansion mechanism: as firms process more client files, they consume more quota and either upgrade or purchase additional quota packs — growing revenue with client workload rather than just headcount. AppSource distribution may reduce CAC for the SMB segment while providing enterprise-grade governance for larger firm buyers.

## 8. Competitive Landscape

**Direct competitors:**
- **AuditBoard, Workiva, Wolters Kluwer TeamMate:** Enterprise audit management platforms — expensive, require platform migration, not AI-native, target large internal audit departments rather than external audit firms.
- **CaseWare:** Long-established workpaper platform for mid-tier firms — strong workflow management but not AI-native and not Excel-based.
- **Generic AI tools (Microsoft Copilot, ChatGPT):** Can process Excel but lack audit methodology specificity and will not produce compliant workpapers without significant domain-specific prompt engineering by the user.

**Indirect threats:** The Big Four build proprietary internal AI tools (KPMG KymChat, Deloitte DARe, PwC ChatPwC) that are unlikely to be licensed externally, preserving the mid-market opportunity. The clearest risk is Microsoft extending Copilot with audit-specific templates, though methodology depth and firm customization requirements would make this difficult without deep domain investment.

## 9. Expansion Path

1. **Horizontal within audit workflow:** Disclosure checklists, subsequent events testing, related-party transaction review, and audit opinion drafting support — each adds revenue without requiring new customers.
2. **Geographic expansion:** France is the launch market; natural progression covers UK, Germany, Benelux, and eventually North America, following the statutory audit requirement landscape.
3. **Firm-level platform:** As individual auditors become power users, Moby can move up to firm-level workflow management — assigning agents to specific engagements, tracking completion across the portfolio, generating firm-level QC metrics.
4. **Tax and advisory adjacency:** The same document-analysis and workpaper-production capability applies directly to tax compliance and transaction advisory due diligence.
5. **Data network effects:** Aggregated and anonymized benchmarks from engagements across clients — common GL anomalies by industry, average testing rates — could become a proprietary data asset that strengthens recommendations over time.

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No public figures on ARR, number of paying firms, or engagement volume processed — essential for assessing commercial traction.
- **Accuracy and error rates:** Audit is a regulated profession. The critical question is the false-positive/false-negative rate on tie-outs and GL anomaly detection. No performance claims are made publicly.
- **Regulatory positioning:** Whether Moby has obtained formal guidance from the CNCC (France's audit regulator) or equivalent bodies on AI-generated workpapers in statutory audits is unknown and is a material risk.
- **Data residency and privacy architecture:** Audit data is among the most sensitive in financial services. Enterprise-grade security is cited without specifics on EU GDPR compliance or data processing location.
- **Microsoft partnership status:** AppSource listing is confirmed; the nature of any co-sell or referral arrangement with Microsoft could significantly affect distribution economics.
- **Founding team depth:** With a team of 4, the audit methodology depth beyond the CEO is not publicly documented.

## 11. Founder Interview Questions

1. What is your current ARR and how many audit firms are paying customers? What does the average contract look like in annual value?

2. When you say no code, just prompts — how does the system handle non-standard firm testing methodologies? Can firms configure agent behavior without your help, and how does that configuration persist across engagements?

3. Have you received formal guidance from the CNCC or equivalent audit regulators on whether AI-generated workpapers satisfy statutory documentation requirements? What is your liability position if an AI-generated workpaper contains an error that leads to a regulatory finding?

4. Where is client financial data processed — on the client machine, in your cloud, or passed to a third-party LLM provider? What data retention and residency guarantees do you offer enterprise buyers under EU GDPR?

5. What is the measured accuracy of your tie-out function on real client data? Can you share benchmark figures on false-positive rates for GL anomaly detection?

6. The Big Four are building proprietary internal AI tools. Is your go-to-market deliberately avoiding them, or do you see a path to the largest firms? What is your actual ICP by firm size and geography today?

7. Describe the deal cycle: who initiates contact, who approves the purchase, and how long from first demo to signed contract? What has been the most common objection in lost deals?

8. You offer a single all-inclusive plan — what is the price point, and how do you think about expanding revenue within an existing firm account as they process more engagements?

9. Microsoft AppSource listing makes you visible to a large ecosystem. Has Microsoft shown interest in partnering or co-selling — or alternatively in competing by embedding audit capabilities natively in Copilot?

10. What is the single failure mode in the product that, if it occurred in a live client engagement, would end your relationship with that customer — and how are you monitoring for and mitigating it?
