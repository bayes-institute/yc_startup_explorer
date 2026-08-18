# Avelis Health — VC Analyst Investment Memo

**YC Batch:** S25 (Summer 2025) | **Location:** Not specified | **Category:** Healthcare AI / Payment Integrity
**Team:** 3 | **Founded:** 2025 | **Website:** avelishealth.com
**Data Confidence:** Medium — YC description is unusually detailed with founder origin story and market data; website crawled with product flow; no customer names or revenue figures confirmed

---

## Industry Reality and Underlying Pain

The self-insured employer health plan market operates under a structural incentive misalignment that has cost employers an estimated $60 billion or more annually in wrongful or excessive payments. When a large employer self-insures — meaning the company bears the actual financial risk of employee healthcare claims rather than paying fixed premiums to an insurer — they typically contract with a third-party administrator (TPA) to process the claims on their behalf. The TPA is paid a fee to process each claim. They are not paid to find errors in claims. They are not penalized when they pay claims that should have been denied or reduced. The result is a system where the entity with the most visibility into claims data (the TPA) has no financial incentive to police that data for accuracy.

The problem compounds because of the sheer complexity of medical billing. Healthcare claims involve a cascade of codes, modifiers, contractual rate agreements, coordination of benefits rules, bundling and unbundling requirements, and clinical necessity standards. A single inpatient claim might have 50 or 100 line items, each with its own code, each subject to different contractual rules depending on whether the provider is in-network or out-of-network, each potentially affected by coordination with a spouse's health plan or a workers' compensation claim. Existing rule-based audit software, some of which was built in the 1990s and 2000s, catches the most obvious errors — duplicate claims, mathematically impossible codes — but misses the nuanced billing and coding errors that require understanding of both clinical context and contractual specifics simultaneously. Manual auditors can catch these nuanced errors but only have bandwidth to review high-dollar claims, leaving millions of small-to-medium claims untouched.

The founder origin story is compelling evidence of the problem's real-world severity. Angel Onuoha describes having three knee surgeries since his mid-teens and receiving bills exceeding $250,000 for care that should have cost a fraction of that. This is not an outlier experience — hospital billing errors are documented at rates between 30 and 80 percent depending on the study and methodology. The challenge is that fighting those errors is so painful — requiring medical billing expertise, persistence through multiple administrative layers, and time most people do not have — that the vast majority of inflated bills are simply paid.

## Why This Problem Deserves a Company Now

The enabling conditions for Avelis's timing are primarily technological and market structural. The technological enabling condition is that large language models and machine learning classifiers are now sophisticated enough to process complex medical claims documents — EOBs, medical records, itemized bills, remittance advice — and identify billing anomalies that require understanding clinical context, contractual language, and coding standards simultaneously. Rule-based systems can flag codes that don't exist; ML systems can flag codes that exist but are clinically implausible given the other codes on the claim or given the provider's specialty.

The market structural enabling condition is that the self-insured employer market is experiencing cost pressure that is making payment integrity genuinely urgent. Healthcare is explicitly described in the Avelis YC profile as the second-largest company expense after payroll for most mid-to-large employers. At a time when employers are managing through uncertain macroeconomic conditions, a solution that credibly saves 3 to 7 percent on the second-largest line item in the budget is a compelling conversation.

The pivot Avelis made — from consumer-facing medical bill dispute assistance to upstream payment integrity for employers and health plans — is strategically correct. The consumer market is large but fragmented, payment is difficult to collect (most patients cannot afford to pay contingency fees on disputed medical bills), and the regulatory environment around patient advocacy is complex. The B2B market has concentrated buyers (employers, health plans, TPAs themselves) with large, quantifiable budgets and a willingness to pay contingency or subscription fees for demonstrable savings.

## What Customers Did Before

Self-insured employers and health plans have access to several categories of existing payment integrity solutions, all of which have meaningful limitations. Retrospective audit vendors — companies that review claims after payment has been made and attempt to recover overpayments — are the most common solution. These vendors typically review a sample of high-dollar claims, identify errors, and then attempt to collect refunds from providers. The recovery rate is low because providers often dispute the findings, the collection process is slow, and the relationship between the employer's TPA and the provider creates friction for aggressive collection. Industry estimates suggest that for every dollar of overpayment identified retrospectively, employers recover only 50 to 70 cents after vendor fees.

Prospective claim editing software — software that reviews claims before payment is made — exists but is largely built on static rule engines that have not materially advanced since their original development. These systems catch the obvious duplicate claims and impossible code combinations but miss the nuanced billing errors that require clinical or contractual context. More sophisticated programs that add clinical review by nurses or physicians exist but are expensive, slow, and cannot scale to reviewing all claims — they are still deployed as sampling-based audits focused on high-dollar claims.

What no one has done effectively before Avelis (inference) is to combine ML-based pre-payment claim editing that reviews every claim regardless of dollar amount with automated recovery workflows that handle the dispute resolution process without requiring human case managers at each step. The Avelis website describes an "AI Call Center" as part of their product — automated voice AI agents that handle the recovery process end to end, contacting providers to initiate and resolve disputes without requiring a human case manager on each call.

## Product Mechanics

Avelis describes a two-phase process. The first phase is pre-payment auditing: ML models review medical claims before and after payment is issued, identifying nuanced billing, coding, and contract errors. The claim population reviewed is described as 100 percent of claims, not a sample — this is a key differentiator from manual audit processes that can only review high-dollar claims due to human bandwidth constraints.

The second phase is recovery: when an overpayment is identified, Avelis deploys automated recovery workflows including voice AI agents to contact providers and initiate the recovery process. The website describes this as "dispute resolution" and notes that "identifying an error is easy, getting the money back is hard." The voice AI approach to recovery is clever — provider dispute calls are high-volume, low-complexity communications (notifying a billing department that a claim is being disputed and why) that are exactly the type of repetitive outreach that AI voice agents handle well.

The website also mentions "payment reconciliation" as a feature — tracking payments and recoveries to increase visibility into where money is going and whether recovery efforts are succeeding. For an employer or health plan CFO, this visibility layer is important for reporting actual savings realized, not just errors identified.

Avelis also ran an earlier consumer product — an AI agent that helped individual patients dispute inflated medical bills — and claims to have helped 60 patients erase or reduce over $300,000 in medical bills in less than five months. This consumer pilot served as product and market validation before the pivot to the upstream employer and health plan market.

## Key Wedge and Differentiation

The key wedge for Avelis is the combination of ML-based claim audit (not rule-based) plus automated recovery execution (not just identification). Most payment integrity companies do one or the other: audit vendors identify errors but deliver a report for human follow-up; rule-based software edits claims pre-payment but misses nuanced errors. Avelis is attempting to close the loop by combining smarter error detection with automated recovery.

The ML approach to claim review is the more defensible technical wedge because it creates a data advantage over time. Each claim reviewed, each error identified, each recovery attempted and resolved trains the model to better understand the patterns of nuanced billing errors in the specific clinical and contractual context of each customer's health plan. A rule-based competitor does not get smarter with more data; an ML-based competitor does.

The founder background — particularly the co-founders' prior experience building Zuvy, a fintech company acquired by The BAS Group — is relevant evidence of execution capability. The ability to build a B2B financial services company in a complex regulatory environment (Lagos-based invoice factoring) and execute to acquisition suggests operational credibility beyond the technical product.

## Customer Profile

The buyer for Avelis is the CFO, VP of Benefits, or Head of Risk at a mid-to-large self-insured employer, or the Chief Medical Officer or VP of Operations at a health plan. The budget owner is typically the CFO or benefits director, who frames the decision in terms of reduction in annual claims spend. The evaluation process often involves a pilot on a sample of historical claims to demonstrate actual savings before a full deployment.

The user layer is interesting: because Avelis automates the audit and recovery process, the "user" in the traditional sense is minimal — the customer's team primarily interacts with the reporting and reconciliation layer that shows them what was found and what was recovered. This means the product has a low daily-use interface requirement, which simplifies the adoption curve but also means Avelis needs to make the outcome visibility layer compelling enough to retain customers who are not regularly engaging with the software.

## Business Model and Pricing

The Avelis website's FAQ notes that the company has zero implementation fees, suggesting the sales motion is designed to eliminate friction in the first engagement. The business model for payment integrity companies typically follows one of two structures: a percentage-of-savings model (the vendor keeps 20 to 35 percent of recoveries as their fee) or a subscription model (the employer pays a flat fee per member per year and keeps all recoveries). Avelis has not publicly confirmed their specific model, but the "unlock hidden savings" positioning and the "recovery on autopilot" language is most consistent with a percentage-of-savings or contingency-based model (inference). The described savings target of 3 to 7 percent on annual claims spend creates meaningful unit economics — for an employer with $10 million in annual claims, 3 percent savings is $300,000, of which a 25 percent contingency fee would generate $75,000 in revenue.

## Competitive Landscape

The payment integrity market has several established players. Cotiviti, Optum (a UnitedHealth subsidiary), and HMS Holdings (now part of Gainwell Technologies) are the largest retrospective audit vendors in the market. They process enormous claim volumes but compete on breadth and scale rather than ML sophistication. HealthSmart, MultiPlan, and Zelis focus on network-based cost containment and out-of-network repricing rather than coding accuracy. ClaimLogiq and Sapphire Digital focus on pre-payment claim editing using rule-based engines.

The gap that Avelis is targeting is ML-based claim editing that catches nuanced coding and billing errors that static rules miss, combined with automated recovery workflows that reduce the labor intensity of the collections process. No existing large vendor has publicly demonstrated ML-based claim audit at this level of sophistication for the SME employer market. The large vendors serve large health plans and government programs (Medicare, Medicaid) and are slow to serve the self-insured employer segment with modern technology.

## Expansion Path

The most natural expansion from the self-insured employer market is to health plans — regional Blue Cross plans, large employer group health plans, and ultimately government health programs (Medicare Advantage, Medicaid managed care). Health plans have the same problem at larger scale. The expansion to health plans would require deeper clinical review capabilities and regulatory compliance infrastructure, but the core ML audit technology is directly applicable.

A second expansion path is pharmacy benefits auditing — a parallel problem where PBM billing errors and drug pricing anomalies create significant overpayment risk for health plans and employers. The ML approach to identifying patterns in complex, code-rich billing data applies directly to pharmacy claims.

## What Is Missing from Public Data

No named customers are identified in public data, so the commercial traction beyond the consumer pilot is not confirmed. The specific ML models used for claim audit — what type of model, what training data, what accuracy benchmarks — are not described. The size of the customer target (what is the minimum claims spend to make Avelis economically interesting) is not specified, which makes market sizing estimation difficult. The team of three people is very small for a company doing both ML model development and automated recovery operations — how that headcount is allocated and what the hiring plan looks like is unknown.

## Founder Interview Questions

1. Your consumer product helped 60 patients reduce or eliminate $300,000 in medical bills in five months. What was the conversion rate from contact to successful dispute resolution, and what were the most common error types you found?

2. You describe ML models that audit every claim. What is the training dataset for those models, and how did you acquire claims data to train on before you had paying customers?

3. What is the false positive rate on your claim audit — how often does your system flag an error that turns out to be correct billing, and what does provider abrasion from incorrect disputes cost you in terms of customer relationships?

4. The Avelis website mentions an AI Call Center for recovery. What is the completion rate and average resolution time on automated recovery calls, and what percentage of disputes require escalation to human negotiators?

5. What is your current pricing model — percentage of savings, per-member-per-month subscription, or something else — and what does that imply for ACV at your target customer size?

6. Self-insured employers typically contract with TPAs, and TPAs have weak incentives to flag their own billing accuracy problems. Is your primary sales motion employer-direct, or are you working through TPAs and brokers, and how does TPA channel conflict affect your sales conversations?

7. Cotiviti and Optum have massive sales forces and existing relationships with large health plans. What is your strategy for avoiding direct competition with them while you are small, and what market segments are you deliberately ignoring for now?

8. You had a prior company (Zuvy) acquired by The BAS Group in 2025. How did that experience specifically prepare you for the payment integrity market, and are there any lessons from the acquisition process that are shaping how you are building Avelis?

9. What is your current ARR, and how many employer or health plan customers have signed contracts?

10. The 3 to 7 percent savings estimate is compelling, but it requires a benchmark. How do you establish the baseline claims spend against which savings are measured, and how do you handle situations where savings are lower than projected in your first customer contract?
