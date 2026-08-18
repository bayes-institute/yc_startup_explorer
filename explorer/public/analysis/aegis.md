# Aegis — VC Analyst Investment Memo

**YC Batch:** Spring 2025 | **Location:** San Francisco, CA | **Category:** AI / Healthcare Revenue Cycle
**Team:** 3 | **Founded:** 2025 | **Website:** aegishealth.us
**Data Confidence:** High — website crawled with clear product positioning; YC profile detailed; Business Insider and Economic Times coverage of YC P25 demo day

---

## Industry Reality and Underlying Pain

Healthcare providers in the United States collectively receive approximately 262 billion dollars in insurance claim denials annually, and approximately 59 percent of denied claims are never reworked or resubmitted — meaning nearly 150 billion dollars of legitimate revenue is simply abandoned each year due to the administrative burden of the appeals process. Insurance denial rates have been rising systematically: a 2022 AMA survey found that 35 percent of physicians wait an average of three to six business days for prior authorization decisions, and denial rates for prior authorizations have increased more than 20 percent since 2018. The problem is not simply that insurance companies are being aggressive — though that is part of the story — but that the appeals process is genuinely complex, time-consuming, and requires specialized knowledge that most healthcare billing teams do not have in sufficient depth.

A typical denied claim generates 15 to 45 minutes of biller time to review, document, and resubmit. At billing department hourly rates of 25 to 40 dollars per hour, the labor cost of a single denial can approach or exceed the value of many claims, particularly for lower-complexity outpatient procedures. Hospital systems with high denial rates (10 to 20 percent of submitted claims is not unusual) are spending millions annually on denial management staff while still leaving hundreds of millions in revenue uncollected. For smaller practices and specialty groups, the economics are even worse: they lack dedicated denial management staff, so the physician or office manager handles denials personally, taking time away from clinical care.

## Why This Problem Deserves a Company Now

Three specific enabling conditions make this the right moment for AI-powered denial management. First, large language models have reached the capability level where they can read and interpret the complex, inconsistent language of denial explanation codes (COB codes, CARC codes, RARC codes) and payer-specific denial rationales, and generate clinically accurate and policy-compliant appeal letters without human drafting. This is not a task that earlier rule-based RPA systems could accomplish — it requires genuine natural language understanding of clinical documentation and insurance policy language. Second, the regulatory environment has shifted in favor of providers: CMS's No Surprises Act and enhanced prior authorization transparency requirements have created new grounds for appeals that AI systems can identify and leverage systematically. Third, the healthcare revenue cycle outsourcing market is large, proven, and relationship-driven — meaning an AI-native competitor can undercut incumbents on price and speed while offering demonstrably better outcomes.

The founding team from Carnegie Mellon — Krishang Todi (economics and computational finance), Aarav Bajaj (CS/AI, previously at Palantir), and Dhanya Shah — brings a combination of quantitative analysis and enterprise AI implementation experience. Being featured in Business Insider's list of the 10 most exciting AI agent startups at YC Demo Day Spring 2025 signals early traction and investor attention.
## What Customers Did Before

Healthcare providers before Aegis managed insurance denial appeals through a combination of in-house billing department staff, outsourced revenue cycle management (RCM) companies, and manual processes. In-house billing teams would receive a denial, look up the denial reason code (using internal reference documents or online resources), draft an appeal letter manually (often by copying and modifying a previous appeal), assemble supporting clinical documentation, and resubmit through the payer's portal or by mail. The entire process was highly manual, inconsistent across billers, and not systematically tracked to identify patterns in denials by payer, denial reason, or provider type.

Outsourced RCM companies like Optum360, R1 RCM, and Nthrive offered denial management as a service, charging a percentage of recovered revenue (typically 5 to 10 percent of successfully appealed amounts) or a flat per-account fee. These companies employed large teams of medical billers and coding specialists but operated with significant manual overhead and turnaround times of 5 to 15 business days for complex appeals. The percentage-of-recovery model created misaligned incentives: RCM companies prioritized easy-to-recover high-value claims and often did not pursue small-dollar denials that individually had negative ROI on the manual labor cost.

## Product Mechanics

Aegis is described as an all-in-one platform that helps healthcare providers, hospitals, and billing teams recover lost revenue by automating insurance denial appeals and resubmissions. The website headline promises Aegis resolves denials 90 percent faster and auto-generates appeals, with the platform being HIPAA-compliant. The product appears to work as follows: providers or billing teams upload or integrate denied claims into the Aegis platform; the AI system reads the denial code and reason, cross-references the patient's clinical documentation, and identifies the appropriate appeal basis (clinical necessity, medical record support, coding error, prior authorization dispute); the AI auto-generates a completed appeal letter that is clinically accurate, payer-specific, and compliant with the payer's appeal requirements; the biller reviews and approves the appeal; and Aegis handles submission and tracks response.

The platform handles the full workflow from intake to resolution, which distinguishes it from tools that only assist with one step (e.g., generating appeal letters but not handling submission). The HIPAA compliance mention is important: it signals the platform handles actual Protected Health Information, meaning it is a production-grade healthcare IT product rather than a demo-stage tool.

## Key Wedge and Differentiation

Aegis's primary wedge is the combination of speed and completeness in the appeal workflow. The 90 percent faster claim is significant if accurate — if a process that took 3 to 5 business days now takes hours, that is not just an efficiency gain but a fundamental change in the economics of denial management. When the cost-per-denial falls below the revenue-per-claim for most denial types, the economic incentive to abandon small-dollar denials disappears, and providers can systematically recover revenue that was previously written off.

The AI's ability to generate payer-specific appeals is also a meaningful differentiation from generic templates. Different payers have different medical necessity criteria, different formatting requirements for appeals, and different clinical documentation standards. An AI trained on successful and unsuccessful appeals for specific payers can learn these patterns and generate appeals that are more likely to succeed on the first resubmission, which has compounding economics (each first-pass success avoids a second round of manual review).
## Customer Profile

The primary buyer is the Director of Revenue Cycle, VP of Revenue Cycle Management, or CFO at a hospital, health system, or physician group practice. For smaller practices (5 to 50 physicians), the buyer may be the practice manager or office manager. The economic champion is whoever is measured on net collection rate and days in accounts receivable. Billing companies (third-party RCM organizations) are also a key buyer segment, as they can deploy Aegis across their entire book of business rather than selling to individual practices. The evaluator includes the billing team lead who assesses workflow integration with existing practice management and billing systems (Epic, Cerner, AdvancedMD, Kareo). HIPAA compliance is non-negotiable for any tool that touches patient data, and Aegis explicitly highlights this.

## Business Model and Pricing

Aegis's pricing model is not publicly disclosed. The most natural models for denial management software are: a percentage of recovered revenue (aligning Aegis's revenue with provider success, similar to RCM company models), a per-claim fee for processed denials, or a monthly SaaS subscription per provider or per EHR seat. A percentage-of-recovery model at 3 to 7 percent of successfully appealed amounts would be both easy to sell (zero upfront cost, pure ROI story) and highly scalable as appeal volumes grow. For a hospital system with 10 million dollars in annual denied revenue that Aegis successfully recovers at 50 percent recovery rate, a 5 percent fee would generate 250,000 dollars annually per customer from a single customer. Specific pricing and contract terms are not public.

## Competitive Landscape

The denial management space is occupied by both large RCM companies and emerging AI-native startups. Optum360, R1 RCM, and Nthrive are the large incumbent RCM providers that offer denial management as part of a full-cycle revenue management service. They are expensive, relationship-driven, and slow to adopt technology. In the AI-native space, Cohere Health (prior auth optimization), Olive AI (automation of administrative tasks, now wound down), and Anomaly Squared (denial management automation) represent varying approaches. More directly, startups like Turquoise Health, CodaMetrix, and TrustCo Health have pursued AI-driven revenue cycle solutions. Aegis's differentiation is the end-to-end workflow automation from intake to resolution, specifically positioned for denial appeals rather than the full revenue cycle, with an AI that generates the actual appeal letter rather than just flagging denial patterns.

## Expansion Path

The logical expansion path from denial appeals runs toward the full prior authorization workflow (predictive authorization to prevent denials before they happen), to clinical documentation improvement (CDI tools that help clinicians write notes that support medical necessity at the time of service rather than in the appeal), and to payer contracting analytics (identifying systemic patterns in denials that should be renegotiated in payer contracts). The data asset from thousands of successful and unsuccessful appeals also becomes a proprietary resource for predicting which denials are worth appealing, at what priority, and through which appeal arguments.

## What Is Missing from Public Data

Specific metrics for appeal success rate improvement versus the provider baseline are not publicly documented. Customer count and ARR are not disclosed. The specific EHR integrations (Epic, Cerner, etc.) that Aegis supports are not listed on the website. The technical architecture of the AI — specifically whether it uses a fine-tuned LLM, a retrieval-augmented approach drawing from a database of successful appeals, or a different approach — is not described. With a team of three from YC P25 (2025 founding), the company is very early-stage and the evidence base for the 90 percent faster claim is not publicly documented.

## Founder Interview Questions

1. What is your appeal success rate for AI-generated appeals versus the provider's baseline manual appeal success rate, and what is the measured time-from-denial-to-resolution comparison?

2. How does your AI generate the appeal letter — is it a fine-tuned LLM trained on successful appeals, a retrieval-augmented system drawing from a database of appeals, or a different approach, and how do you ensure clinical accuracy and policy compliance in the output?

3. What EHR and billing system integrations do you currently support, and how do denied claims flow into the Aegis platform from a provider's existing workflow?

4. What is your current customer count, ARR, and pricing model — are you charging a percentage of recovered revenue, per-claim, or subscription?

5. With a team of three, how are you handling the HIPAA compliance requirements, security audits, and BAA (Business Associate Agreement) negotiation that enterprise healthcare customers require?

6. What is the sales motion — are you selling directly to providers, to RCM billing companies as a platform, or to hospital systems through group purchasing organizations (GPOs)?

7. The Business Insider list mentioned Aegis as one of the 10 most exciting AI agent startups at YC P25 — what specific proof points drove that recognition, and what is the state of your pilot customers?

8. How do you handle payer-specific nuances in appeal requirements — different payers have different forms, different appeal deadlines, and different medical necessity criteria, and how does your system learn and maintain these differences across hundreds of payers?

9. What is the risk of payers tightening their policies in response to AI-powered appeals that increase the volume and quality of appeals they receive, and how does your business model hold up if payer denial rates decrease in response to your product's effectiveness?

10. Who are you targeting for a Series A, and what are the specific milestones — ARR, customer count, appeal success rate data — that you need to hit before raising that round?