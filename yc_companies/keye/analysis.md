# Keye - Investment Memo

**Batch:** F24 (Fall 2024)  **Stage:** Seed ($5M raised)  **Team:** 3 founders - Rohan Parikh (CEO), Conor Brown (COO), Lalit Lal (CTO)  **Location:** New York City, NY  **YC Partner:** Garry Tan  **Investors:** Sorenson Capital (lead), General Catalyst, YC, angels from Shopify COO and InVision former CEO  **Category:** AI, Private Equity, Financial Software

---

## 1. Industry Reality and Underlying Pain

Private equity due diligence is one of the most information-intensive workflows in finance - and one of the least automated. When a PE firm receives access to a data room, it confronts thousands of files: confidential information memorandums (CIMs), financial statements, ERP exports, customer databases, contracts, legal files, and management presentations. The goal is to build conviction on the quality of the business before committing to a transaction that may represent hundreds of millions of dollars and define the fund vintage-year returns.

The core workflow is brutally manual. Analysts spend weeks ingesting raw data - often exported from disparate ERP systems in inconsistent formats - cleaning it in Excel, and building analysis from scratch. Customer cohort analysis, retention curves, pricing versus volume decomposition, gross margin bridge analysis, customer roll-forwards - every one of these must be constructed by hand, often rebuilt across multiple deal team iterations as the raw data changes or errors are discovered. A senior PE professional time is consumed by data transformation tasks that add no analytical judgment. The judgment - the investor insight that determines whether a deal is a great business or a value trap - gets less time than it deserves because so much time is lost to mechanics.

This workflow bottleneck has a direct financial consequence: firms can only fully diligence a fraction of deals they see. Most PE teams miss great opportunities not because they lack capital but because they lack processing capacity. Deal flow throughput is constrained by analyst headcount, not by conviction-building capacity.

## 2. Why This Problem Deserves a Company Now

The combination of reliable structured data extraction from messy documents and the ability to perform real calculations (not just summarization) is new. Prior AI tools in finance could read a document and produce a summary - a capability that is genuinely useful but far from the core PE workflow. What PE actually needs is an AI system that can take a raw export of transaction data, understand the schema, construct a cohort table, compute retention by vintage, decompose revenue into price and volume, and then link those outputs to an Excel model with auditable formulas. This requires both document intelligence and computation - a combination that became tractable only recently.

The timing argument is also macro-driven: dry powder in private equity is at historic highs (estimated at $2T+ globally), but deal activity has been constrained by rate environment and valuation uncertainty. When deal volume normalizes, the pressure to process more opportunities faster will be acute. Firms that can evaluate 10x the number of opportunities with the same team size will have a durable edge in sourcing quality deals and moving from first meeting to term sheet before competitors.

## 3. What Customers Did Before

Before Keye, PE teams did diligence with a combination of Excel, human analysts, and third-party consultants. A typical process: receive data room access, download all files, spend 1-2 weeks cleaning and normalizing data in Excel, assign analysts to build specific analyses from scratch, review with senior team members who identify errors and request revisions, repeat. Specialized data science or accounting consultants were sometimes engaged for specific quantitative analyses.

This process was slow (weeks, not hours), expensive (analyst time is costly; junior talent burns out on mechanical tasks), and error-prone (manual Excel work introduces formula errors that can affect deal decisions). Important details - a retention degradation in a specific customer cohort, a pricing headwind buried in the volume mix - could be missed simply because the analyst ran out of time before getting deep enough into the data. The closest prior solutions were investment banking data room tools (Intralinks, Datasite) that provided organized file access but no analytical intelligence, and basic AI document tools that could describe a file but not perform real financial analysis.

## 4. Product Mechanics

Keye ingests raw deal files from data rooms in any format - CIMs, Excel models, ERP exports, customer databases, PDFs, financial statements. The AI system performs structured extraction and transformation: it understands the schema of the raw data, cleans and normalizes it, and runs a suite of PE-specific analytical routines. Outputs include cohort analysis, retention curves, pricing versus volume decomposition, customer roll-forwards, gross margin analysis, and other standard PE data packs.

Critically, outputs are not just displayed in the interface - they are exported to Excel with fully linked formulas rather than hardcoded values. This means analysts can review the underlying logic, stress-test assumptions, and integrate the outputs into their own models without trusting a black box. Every insight is traced back to its source document, enabling audit and verification. The platform also supports benchmarking against a firm prior deals, allowing investors to instantly compare a new target metrics against portfolio companies they have previously diligenced.

## 5. Key Wedge and Differentiation

Keye core wedge is doing real math, not generating summaries. The company explicitly frames its value proposition as differentiated from document AI tools that summarize and search. The Excel export with linked formulas is a specific product decision that shows deep understanding of how PE firms actually work. Analysts cannot accept opaque AI outputs for work that will go to an investment committee. The ability to show your work, audit every formula, and import into existing models removes the trust barrier that kills adoption of AI tools in high-stakes financial workflows.

The founders personal experience - Rohan Parikh from investment banking and Standard and Poor credit division, Conor Brown from Vista Equity Partners and Goldman Sachs - is a genuine moat in building domain-specific intelligence. The customer quote from Sorenson Capital VP directly validates the workflow integration: the firm has automated its data ingestion process and can get from first meeting to extending a term sheet much more quickly. Keye gives them the data needed to focus on the core questions of a business.

## 6. Customer Profile

The initial customers are private equity investment teams, ranging from mid-market to large-cap buyout funds. The pain is sharpest at mid-market funds ($500M-$5B AUM) that have the deal volume and analytical intensity of large-cap shops but lack the headcount of a Goldman Sachs or Blackstone back-office. These firms have fewer analysts to assign to a deal and therefore feel the throughput constraint most acutely. Secondary customers include growth equity funds, credit funds performing covenant analysis, and M&A advisory firms building data packs for sell-side processes. The Sorenson Capital reference customer and investor relationship is illustrative: a mid-market buyout fund that processes many proprietary deals per year and has institutionalized Keye into their workflow.

## 7. Business Model and Pricing

Keye has not disclosed specific pricing publicly. The natural model for this category is enterprise SaaS with annual contracts, likely priced per seat (analyst or partner) or per deal processed. A deal-based model (per diligence engagement) aligns incentives with value delivery but creates lumpy revenue tied to deal volume fluctuations. Given that the firm raised $5M seed and has institutional PE firms as customers, pricing is almost certainly at the enterprise tier (likely $50K-$200K+ per fund per year). The strategic investor relationship with Sorenson Capital (a lead investor who is also a customer) suggests deal-level pricing or annual platform access has been negotiated and is generating real revenue.

## 8. Competitive Landscape

The direct competitive set includes other AI-native PE due diligence tools such as Dili and similar YC-vintage companies, plus larger players adding AI features to data room software (Datasite, Intralinks, and advisory firm due diligence products). Indirect competition comes from general-purpose AI tools (ChatGPT, Claude with document upload) that PE analysts use ad hoc, and from specialized financial data tools (Visible Alpha, PitchBook data analytics) that serve adjacent needs.

Keye differentiation from the general-purpose AI tools is clear - they hallucinate on quantitative tasks and lack audit trails. The differentiation from other PE-specific AI startups is less obvious without deeper product access; the key question is whether Keye computational rigor (real math, linked Excel formulas) is truly better executed than the competition or whether this is a feature all competitors claim. The largest long-term risk is from data room providers themselves (Datasite, Intralinks) who have direct access to deal data and could add AI analysis layers to their platforms.

## 9. Expansion Path

The natural product expansion is from initial data processing into the full investment lifecycle. Currently Keye addresses diligence (pre-LOI and post-LOI analysis). The subsequent steps are: portfolio monitoring (ongoing analysis of portfolio company performance against initial underwriting), exit preparation (building the sell-side data pack and CIM), and LP reporting (synthesizing fund-level performance). Each stage involves similar data transformation tasks and would deepen platform stickiness.

A network-based expansion is also possible: if Keye accumulates benchmarking data across thousands of deals, it could offer an anonymized benchmark database - knowing how a target retention compares to similar businesses in the same sector - that is uniquely valuable and not replicable by any single firm. Expansion into adjacent verticals (venture capital diligence, M&A advisory, corporate development) would broaden the addressable market without requiring significant product changes.

## 10. What Is Missing from Public Data

Revenue figures and customer count are not disclosed. It is unclear how many PE funds are paying customers versus pilot/trial relationships. The depth of the AI actual computational accuracy - how often does it get the math right on complex ERP exports with inconsistent schemas - is not verifiable from public information. Churn data, expansion rates, and net revenue retention are unknown. It is also not clear how the platform handles truly novel data structures (a portfolio company with an unusual revenue model) versus standard scenarios the AI was trained on. The competitive differentiation from direct AI-native competitors deserves scrutiny - both claim to do real analysis not just summarization, and understanding who actually executes better requires product access.

## 11. Founder Interview Questions

1. Walk me through the most complex financial data set you have successfully processed - what was the source format, what analysis did Keye run, and what would a human analyst have missed?
2. What is your current ARR, how many paying PE funds are on the platform, and what is the range of contract values?
3. How does Keye handle situations where the raw data is genuinely ambiguous or inconsistent - what happens to the output, and how does the analyst know when to trust versus verify?
4. Datasite and Intralinks have direct access to data room files and relationships with every major PE fund - what prevents them from adding an AI analysis layer and displacing you?
5. How does your accuracy on quantitative analysis (cohort math, retention, revenue decomposition) compare to what a skilled analyst would produce manually - do you have internal error rate metrics?
6. What does net revenue retention look like for your earliest customers - are funds expanding usage across more deals or more team members?
7. How do you think about the benchmarking opportunity - building an anonymized dataset across thousands of deals that no single firm could replicate - and what is the timeline and monetization model for that?
8. Conor was at Vista Equity Partners - is Vista a customer, and if not, why not?
9. What is the average deal processing time (from data room access to completed analysis package) with Keye versus without, and how have customers measured that improvement?
10. Where does the product fail today - what types of data, deal structures, or analytical tasks are still better done by a human analyst than by Keye?
