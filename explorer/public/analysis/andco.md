# Andco -- VC Analyst Investment Memo

**YC Batch:** P26 (Spring 2026) | **Location:** San Francisco, CA | **Category:** Legal Tech, AI Agents
**Team:** 3 | **Founded:** 2026 | **Website:** http://www.useandco.com
**Data Confidence:** Low -- website blocked by Cloudflare; analysis based on YC profile and launch description only

---

## Industry Reality and Underlying Pain

Personal injury law is one of the largest segments of the US legal industry, generating an estimated $40-50 billion in annual attorney fees. The economics of PI law are driven by contingency fee arrangements: the firm earns nothing unless the case settles or wins at trial, and the fee is typically 33-40% of the recovery. This creates a specific incentive structure where the cost of case intake and early-stage workup must be managed carefully -- spending too much time on cases that will not settle favorably destroys economics.

The specific operational pain point Andco targets is case workup: the process of gathering all the records and documents needed to assess a case and begin negotiations. A personal injury case requires, at minimum, a police report (for accident cases), insurance claim information from all parties, medical records from every treating provider (ER, specialists, physical therapists, imaging centers, primary care), and itemized bills from each provider. Collecting these records is intensely manual: paralegals or intake coordinators call providers individually, fill out and submit medical record release forms, follow up repeatedly, wait for records to arrive by fax or mail, and then organize and review everything. Industry estimates suggest that record retrieval alone takes 60-90 days on average and costs law firms $500-2,000+ in staff time and direct record fees per case.

The pain is amplified by scale. A mid-size PI firm handling 200-500 active cases simultaneously has 200-500 cases each at different stages of record collection, requiring constant status tracking and follow-up. Paralegal turnover is high in this work because it is tedious and repetitive. Billing delays occur when medical records are not submitted to insurance companies promptly. Cases that cannot be properly documented have to be settled for less than their fair value.

## Why This Problem Deserves a Company Now

The timing is driven by the convergence of two technologies: large language models capable of understanding and extracting information from unstructured medical documents, and agentic workflow orchestration that can manage multi-step, multi-provider record retrieval processes with minimal human supervision. Prior to 2024, automating record retrieval required rule-based RPA tools that were brittle when providers changed their processes or returned records in non-standard formats. Current LLM capabilities allow the system to handle the variability that previously required human judgment.

The regulatory environment is also favorable: HIPAA-compliant record request processes are well-established, and the proliferation of patient portal systems (Epic MyChart, Cerner, etc.) has made digital record retrieval more feasible than it was even three years ago. The founder team has demonstrated domain knowledge through their prior company Layup (YC W23), and the CEO has McKinsey consulting and Google policy experience alongside a startup operating track record.

## What Customers Did Before

Law firms managed record collection through paralegal teams following manual workflows. The typical process: intake coordinator opens a case and creates a checklist of records needed; paralegal submits signed medical authorization forms to each provider by fax or mail; the paralegal logs the request in a spreadsheet or case management system (Clio, Filevine, MyCase); they follow up by phone or fax every 2-3 weeks until records arrive; records are scanned and filed into the case management system; a nurse paralegal or the attorney reviews records to identify key injuries and calculate damages.

The direct cost of this manual process for a 200-case firm might be 3-4 full-time paralegals dedicated primarily to record retrieval, at $45,000-65,000 per year each, plus direct record fees averaging $50-200 per request. Total annual spend on case workup for a mid-size firm: $500,000-800,000 (inferred). Outsourced record retrieval services like Ciox, MRO, and Datavant exist but charge per-record fees and still require law firm staff to manage the process.

## Product Mechanics

Andco deploys AI agents that autonomously retrieve and synthesize the records law firms need to start a personal injury case. The agents handle: police report retrieval (accessing official law enforcement records systems or submitting public records requests), insurance claim opening (contacting insurance companies on behalf of the firm to open and track claims), medical records retrieval (submitting HIPAA-compliant authorization forms to providers and following up until records are received), and medical bill collection (gathering itemized billing statements from each treating provider).

The output is a synthesized case workup that gives the attorney everything needed to begin negotiations or file suit. The agents framing suggests autonomous multi-step workflows rather than simple task automation: the system follows up on outstanding requests, handles provider-specific record retrieval portals or fax processes, and synthesizes the collected records into a structured case summary. The website was Cloudflare-blocked at time of crawl, so specific product screenshots and workflow details are not available.

## Key Wedge and Differentiation

The key wedge is end-to-end autonomy on the specific record retrieval workflow. Most existing legal tech tools (Clio, Filevine, MyCase) are case management systems that give paralegals a better place to track their manual work but do not automate the work itself. Record retrieval outsourcing services like Ciox and MRO charge per-document fees and still require law firm staff to manage the relationship and follow up on exceptions. Andco is positioned as the agent that actually does the retrieval work, not a better tracking tool for humans doing the retrieval.

The differentiation is further sharpened by the synthesis component: not just collecting records but organizing and summarizing them in a format immediately useful to the attorney. An attorney reviewing a 400-page medical record to find key diagnoses and the treatment timeline is a significant time cost; an AI-generated summary with cited excerpts reduces this to minutes.

## Customer Profile

The buyer is a law firm owner or managing partner at a personal injury practice with 5-50 attorneys. The user is initially the intake coordinator or paralegal team lead who interacts with the agent on a per-case basis. The evaluation involves a pilot on a set of real cases: the firm would need to verify that the agents retrieve records accurately, handle provider-specific quirks, and produce usable summaries before committing to a full deployment.

The sweet spot is likely a firm with 50-200 active cases simultaneously, large enough to have clear operational bottlenecks in record retrieval but small enough that the founders can provide white-glove onboarding. Very large firms (500+ cases) may have more complex needs around integration with existing case management systems.

## Business Model and Pricing

Specific pricing is not available from public data (website was blocked). The most logical pricing model for this type of service is per-case or per-workup (inferred): the firm pays a flat fee for each case workup completed by the agents, likely in the range of $200-800 per case depending on the complexity and number of providers involved (inferred). This represents meaningful savings versus the $500-2,000 cost of manual workup, creating clear ROI. An alternative model is per-seat monthly subscription with unlimited workups. Revenue at a mid-size firm: if they handle 200 cases per year and pay $400 per workup, that is $80,000 per year per customer.

## Competitive Landscape

Direct competitors in the AI legal automation space include Paradigm, Casetext, and Harvey.ai. The most relevant comparison is with companies specifically targeting PI intake and records like Prevail, CloudLex, and the records retrieval functionality within Filevine. None of these are running fully autonomous retrieval agents -- most require significant human involvement. Traditional outsourced record retrieval services (Ciox, MRO, Datavant) charge per-document fees but lack the AI synthesis component. The founders have B2B SaaS selling experience from their prior Layup company (YC W23) and domain knowledge of the legal workflow problem.

## Expansion Path

From personal injury, the logical expansion is other case types requiring intensive record retrieval: workers compensation, medical malpractice, and mass tort cases (pharmaceutical injuries, environmental claims) all require similar documentation workflows but with higher case values and more complex medical records. Mass tort specifically is attractive because case volumes are enormous -- thousands of individual claimants in a single mass tort action -- and the record retrieval bottleneck is a major limiting factor on law firm economics. Beyond legal, the same agent architecture could apply to insurance claims adjustment, workers compensation adjudication, and disability determination processes.

## What Is Missing from Public Data

The website was blocked at time of crawl, providing no product details, screenshots, or pricing. It is unknown whether Andco has paying customers or is pre-revenue at the time of writing. The specific technical approach to record retrieval -- whether they use APIs to patient portals, automated fax workflows, or human-in-the-loop for complex providers -- is not described. The pivot from Layup (YC W23) to Andco is not explained publicly.

## Founder Interview Questions

1. The website is currently blocked -- what is the current product status, and do you have paying customers? If so, how many law firms and what is MRR?

2. What happened with Layup (YC W23)? Is Andco a pivot or new company? What did you learn from Layup that informed the Andco product strategy?

3. How do you handle the variability in record retrieval across different healthcare providers -- some have electronic portals, some require physical fax, some require in-person pickup? At what percentage can the agent operate fully autonomously?

4. What is your pricing model -- per-case flat fee, per-document, or subscription? What is the typical cost per case workup?

5. Medical records retrieval involves HIPAA-sensitive data. What is your data handling architecture, and how do you address law firm concerns about confidentiality?

6. What is the typical time from case intake to complete workup using Andco, versus the manual process? What is the primary bottleneck limiting speed?

7. How do you handle disputes where a provider sends incorrect or incomplete records, or where there are discrepancies between records from different providers?

8. Who are the 2-3 law firm customers you are most proud of winning, and what specific pain point drove them to try Andco?

9. Personal injury law has a small number of very large national firms and a long tail of smaller practices -- which segment are you targeting first and why?

10. Are you actually opening claims with insurance companies on behalf of the law firm, or just tracking existing claims? How does the insurance company relationship work?
