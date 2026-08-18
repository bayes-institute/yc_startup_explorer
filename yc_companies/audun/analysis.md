# Audun — VC Analyst Investment Memo

**YC Batch:** S26 | **Location:** Oslo, Norway | **Category:** AI, Fintech, Finance
**Team:** 4 (Henrik Brun Fevang, Peter Flo, Jacob Hambro, Magnus Vonen) | **Founded:** 2026 | **Website:** getaudun.com
**Data Confidence:** Medium — YC profile provides founder bios; crawled website and news page provide additional product framing. Company is very early stage (S26) with limited public evidence of traction.

---

## Industry Reality and Underlying Pain

Debt collection is a systematically broken process in the global credit ecosystem, characterized by adversarial dynamics, regulatory complexity, poor borrower experience, and suboptimal recovery rates for creditors. The traditional debt collection industry operates through a system of third-party collection agencies that purchase or service delinquent accounts, employing large call center operations to contact borrowers repeatedly via phone, letter, and increasingly SMS. This model is economically inefficient and borrower-hostile in equal measure.

From the creditor's perspective, collection rates on charged-off consumer debt are typically in the range of 30-50 cents on the dollar for fresh debt and much lower for aged debt. The cost structure of traditional collection agencies is high: large call center workforces, supervisory overhead, compliance management, and payment processing all consume margin. The result is that creditors selling charged-off portfolios receive only a fraction of the face value.

From the borrower's perspective, traditional debt collection is a notoriously negative experience. Repeated calls at inconvenient times, aggressive negotiation tactics, and confusing payment processes create stress and resistance. Many borrowers who have the ability to pay prefer to avoid engagement rather than deal with collectors. Research consistently shows that a significant portion of uncollected debt belongs to people who could pay but will not engage with collection agencies — the friction and adversarial dynamic suppresses recovery.

The regulatory environment adds further complexity: the Fair Debt Collection Practices Act (FDCPA) in the US, and equivalent protections in the EU, impose specific restrictions on when and how collectors can contact borrowers, what representations they can make, and how disputes must be handled. Non-compliance creates significant legal exposure. In Norway specifically, where Audun is founded, the regulatory framework for credit recovery (dekningsloven and inkassoloven) creates specific compliance requirements that differ from the US framework but similarly constrain traditional collection practices.

## Why This Problem Deserves a Company Now

The timing argument for Audun is rooted in the combination of conversational AI capabilities and the digitalization of payment infrastructure. Two conditions have changed that make AI-native debt collection viable in 2026 where it was not feasible in 2020.

First, conversational AI models are now sufficiently capable to conduct nuanced financial negotiations with borrowers. Debt collection is not a simple Q&A interaction — it requires understanding the borrower's financial situation, proposing payment plans, handling objections and emotional responses, navigating regulatory requirements in real-time, and guiding the borrower through a payment process. GPT-4 class models, and particularly the fine-tuned, guardrailed versions being built by companies like Audun, are approaching the capability threshold needed for these interactions. Prior generations of chatbots and IVR systems failed at collection because they were too rigid and easily frustrated — modern AI is qualitatively different.

Second, payment infrastructure has digitalized sufficiently that end-to-end collection — from initial contact through payment completion — can happen within a single digital interaction without requiring human handoffs. Embedded payment links, open banking integrations, and digital wallet acceptance mean that a borrower can receive an AI contact, negotiate a payment plan, and complete payment within minutes. This is meaningfully different from the multi-step, multi-day traditional collection process.

Peter Flo's background at Midjourney (redesigning moderation for 50M+ daily images) and his MIT research on LLM steering gives Audun specific AI expertise relevant to building reliable, safe, and effective AI negotiation systems. The McKinsey and Norwegian elite forces backgrounds of the other founders bring business rigor and operational discipline.

## What Customers Did Before

Creditors (banks, fintechs, buy-now-pay-later companies, telecom providers, utilities) have historically managed delinquent accounts through internal collections teams for early-stage delinquency and third-party collection agencies for later-stage charged-off debt. Internal teams use CRM and collections workflow software (Symitar, FICO Debt Manager, CGI's CACS, or bespoke systems) to manage outreach, and follow structured calling scripts and workflows. Third-party agencies are compensated either on contingency (a percentage of amounts collected) or through portfolio purchase (buying charged-off debt at a discount).

The alternative for borrowers who want to resolve debt without engaging with collectors is often to wait it out — statute of limitations on debt collection varies by jurisdiction, and some borrowers deliberately avoid engagement until the legal time limit expires. This represents permanent loss for creditors that better borrower experience could prevent.

## Product Mechanics

Audun's website describes itself as a "new kind of debt collection company" that "handles the full cycle of outreach, negotiation, plans and payouts with the transparency of a modern tool and the recovery rate of a team that never sleeps." The tagline "A calmer way to settle things" positions Audun explicitly as a borrower-friendly alternative to traditional collections.

The product appears to function as follows: Audun receives a portfolio of delinquent accounts from a creditor (via API or file transfer), conducts automated outreach to borrowers through digital channels (email, SMS, potentially WhatsApp), conducts AI-powered negotiation conversations to understand the borrower's situation and propose appropriate payment plans, and processes payments through integrated payment infrastructure. The "full cycle" claim suggests the system handles everything from first contact to final payment without requiring human escalation for standard cases.

The news page content reveals an intellectually sophisticated approach: a post titled "Your credit model has a collections dependency" discusses the interaction between credit scoring models and collections policy, suggesting the team thinks deeply about the systemic role of collections in the credit ecosystem. This level of analytical depth in their blog content is consistent with the McKinsey and quant finance backgrounds of the founding team.

## Key Wedge and Differentiation

Audun's stated differentiation is the combination of recovery rate and borrower experience — "the recovery rate of a team that never sleeps" and "the transparency of a modern tool." The 24/7 availability is meaningful: borrowers who want to resolve debt often attempt to do so at non-business hours, and the inability to reach a payment portal or agent at those times creates friction that results in lost revenue for creditors.

The borrower-friendly positioning is potentially the more interesting strategic insight. If Audun can demonstrably show higher engagement rates from borrowers who actively avoid traditional collectors — and there is reason to believe this is achievable — then Audun can deliver superior recovery rates not by being more aggressive but by being more approachable. This is a fundamentally different model from traditional collection, and it aligns the incentives of borrowers and creditors in a way that the traditional adversarial model does not.

The Norway-specific launch also suggests geographic regulatory expertise as an initial wedge, with the intention (inference) to expand to broader European markets where digital identity and payment infrastructure is advanced.

## Customer Profile

The primary buyer is the credit risk or collections leader at a bank, fintech, BNPL company, telecom provider, or utility — any organization that has meaningful volumes of delinquent accounts to resolve. The evaluation criterion is recovery rate relative to existing alternatives and cost per dollar recovered. Secondary buyers are collection agencies that want to automate their operations rather than compete with Audun.

The ideal customer profile for an early-stage AI collections company is a medium-sized fintech or specialty lender that: has digital-native borrowers who are comfortable with digital communication channels, has relatively standardized debt types (personal loans, BNPL, credit cards) rather than complex secured debt, and has sufficient volume to generate meaningful signal for AI model improvement.

## Business Model and Pricing

Debt collection services are typically priced on a contingency basis (15-40% of amounts collected, depending on debt age and type) or through portfolio purchase (buying charged-off portfolios at a discount to face value). An AI-native collection company could use either model. The contingency model aligns Audun's incentives directly with creditor outcomes. The portfolio purchase model requires significant capital but allows higher margin capture if recovery rates exceed the purchase discount. (Inference: given the team's size and stage, the contingency model is more likely at current scale.)

## Competitive Landscape

AI-native debt collection is an emerging category. In the US, companies like Prodigal (AI for collections analytics) and Skit.ai (voice AI for collections) address pieces of the problem. Collectly targets healthcare billing rather than consumer finance. Traditional collection agencies (Encore Capital, Portfolio Recovery Associates, Alorica) are large incumbents with established creditor relationships but legacy operational models.

In Norway and Europe, the regulatory environment creates both barriers and opportunities: compliance requirements are a moat for incumbents but also an obligation that new entrants must navigate carefully. The European GDPR and local consumer credit regulations create specific constraints on how contact can be conducted.

## Expansion Path

The expansion path from Norway runs through Nordic markets (Denmark, Sweden, Finland share similar regulatory frameworks and payment infrastructure), then broader EU, then potentially UK and US. Each market requires regulatory compliance work and potentially local entity establishment. The product expansion path runs from standard consumer credit delinquency into more complex debt types: SME lending, installment plans, and potentially secured debt resolution.

## What Is Missing from Public Data

No customer information, recovery rate benchmarks, or traction metrics are publicly available for Audun. The product is not described in sufficient detail to understand the specific AI interaction design or the payment processing infrastructure. The regulatory compliance approach for Norwegian inkassolov requirements is not described. Audun's position on whether it acts as a principal (buying debt portfolios) or an agent (collecting on behalf of creditors) is unclear.

## Founder Interview Questions

1. Are you operating on a contingency fee model, a portfolio purchase model, or some hybrid — and what is your current pricing for a typical creditor engagement?
2. What recovery rates are you achieving relative to the creditors' previous experience with traditional collection agencies?
3. What is the primary channel through which you contact borrowers — SMS, email, WhatsApp, or something else — and what are the response rates by channel?
4. Peter Flo's background is in LLM steering research — how does that specific expertise translate to the debt collection conversation design?
5. How do you handle borrowers who are in genuine financial hardship and cannot pay, versus those who are avoiding payment but have the ability to pay?
6. How do you ensure your AI interactions comply with Norwegian inkassolov requirements, particularly around contact frequency and representation rules?
7. What is the current scale — how many accounts are you processing per month, and what is the total outstanding debt value under management?
8. Have you received any regulatory guidance from Finanstilsynet (Norway's financial supervisory authority) on the use of AI in debt collection?
9. Magnus Vonen has four years of experience in Norwegian elite forces — how does that background contribute to the company beyond general leadership qualities?
10. What is your geographic expansion plan — which markets are next after Norway, and what triggers the decision to expand?
