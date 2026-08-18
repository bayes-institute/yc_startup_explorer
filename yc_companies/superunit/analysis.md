# Superunit — VC Investment Memo

**Batch:** S24 | **Status:** Active | **Team:** 5 | **HQ:** Los Angeles, CA | **Founded:** 2024
**Tagline:** Faster, more profitable background checks with AI
**Group Partner:** Gustaf Alstromer

---

## 1. Industry Reality and Underlying Pain

Employment verification is one of the most friction-laden workflows in all of HR and financial services. Background check companies, mortgage lenders, tenant screeners, and banks are legally required to verify that applicants actually worked where they claim, earned what they report, and hold the credentials they list. The requirement is non-negotiable — it is mandated by FCRA, GSE guidelines (Fannie Mae/Freddie Mac for mortgages), FMCSA (for DOT/commercial drivers), and standard fiduciary practice for lending.

The problem is execution. Employment records in the United States are fragmented across millions of employers with no universal database. The Work Number (Equifax Workforce Solutions) covers roughly 50% of the employed workforce — primarily large employers who have consented to automated verification. For the other 50% — smaller employers, government entities, non-profits, and anyone whose records are not in a centralized database — a human must pick up the phone, navigate the employer phone tree, get to HR, wait on hold, and verbally confirm employment details. This process takes days and costs $10-$30 per verification in labor.

At high volume, this becomes a significant cost center. A background check company processing 50,000 verifications per month, with 30-40% requiring direct employer outreach, is paying $150K-$600K per month just for the calling labor. The work itself is repetitive, compliance-sensitive, and offers no intellectual challenge — making it hard to staff with quality employees at scale.

## 2. Why This Problem Deserves a Company Now

Two enabling conditions converged in 2023-2024 that make this problem solvable with AI for the first time.

**Voice AI maturity:** Modern AI voice agents can navigate interactive voice response (IVR) systems, handle hold times, and conduct structured conversations with HR representatives at a quality level sufficient for FCRA-compliant verbal verification. The key requirement — that a human verbally confirm employment details — can now be satisfied by an AI agent when the interaction is recorded, transcribed, and summarized.

**FCRA audit trail requirement as advantage:** The FCRA-compliant documentation requirement that makes this hard for humans actually makes it easier for AI. Every interaction must be recorded, timestamped, and logged. AI agents do this by default — better than most human callers, who may take inconsistent notes or forget to timestamp callbacks. This creates a paradox where AI can be more compliant than human agents.

The regulatory floor (FCRA, GSE requirements, DOT/FMCSA) ensures the verification market does not shrink — it is a legally mandated cost of doing business. This makes demand highly inelastic to technology disruption. The question is only who does the work.

## 3. What Customers Did Before

Background screeners and lenders had three options before Superunit.

**Internal calling teams:** Staff who spend their entire day calling HR departments, navigating holds, and documenting results. High employee turnover due to the monotonous nature of the work, high training costs, and a fixed capacity ceiling that requires headcount additions to scale.

**Offshore call centers:** BPO providers in the Philippines, India, or Eastern Europe processing verification calls at $5-$10/call. Lower cost but with compliance risks (recordings in foreign jurisdictions), language/accent challenges that reduce completion rates, and quality control overhead.

**Waiting:** Simply accepting lower completion rates and returning unverified results after 3-5 business days, accepting the business liability that comes with incomplete verification.

None of these options scale without proportional cost increases. Superunit value proposition is that throughput now scales independently of headcount.

## 4. Product Mechanics

Superunit product is a vertically integrated AI verification pipeline operating across voice, email, and fax simultaneously.

**Submission Layer:** Clients submit verification requests via API, bulk CSV upload, or web portal. Required inputs are minimal: applicant name, employer name, and release form.

**Research Phase:** AI agents determine the optimal contact path, finding the direct HR phone number, email, and fax for the employer (including third-party payroll processors like ADP or Paychex) without requiring manual lookup.

**Parallel Outreach:** Phone, email, and fax fire simultaneously at order submission. Phone agents navigate IVR systems, handle hold queues, and initiate callbacks. The system operates 24/7 without shift constraints or overtime costs.

**Verbal Confirmation:** When an HR representative answers, the AI agent conducts a structured verbal interview confirming employment status, job title, dates of employment (start/end), employment type (full-time/part-time/contractor), income/salary when disclosed, and rehire eligibility when disclosed. Custom questions can be added.

**Documentation and Delivery:** Every call is recorded and transcribed. Results are delivered via webhook or portal with a full FCRA-compliant audit trail — recording, transcript, summary, and verified data fields.

**Product Suite:** Employment and Income, DOT Verifications (drug/alcohol history, accident records for commercial drivers under FMCSA/PHMSA/FAA), Reference Checks (83% completion rate), Education Verification, Offer Letter Verification (detects AI-generated fraud), and SIU Medical Canvassing.

Pricing is per-result only — no setup fees, no minimums, no lock-in.

## 5. Key Wedge and Differentiation

**Regulatory moat:** FCRA compliance is not a checkbox — it is a legal liability shield that the buyer must document for every verification. Superunit audit trail (recording + transcript + timestamp + summary) is likely superior to what most internal teams produce, reducing the buyer compliance exposure rather than increasing it. This is a genuine moat because compliance infrastructure takes time and legal expertise to build correctly.

**Pay-for-results pricing:** This is a critical structural advantage. Existing BPO vendors charge per attempt, not per completion. Superunit charges per result, meaning the buyer has zero financial exposure to incomplete verifications — a meaningful risk transfer that changes the procurement conversation from cost per call to cost per completion.

**Incumbent relationships already established:** The customer list — Veremark, Verified First, aINSIGHT, InfoMart — represents names in the professional background screening industry. These are not random early adopters; they are businesses whose entire operation is verification. Winning these logos validates the quality and compliance posture of the product.

**Bottoms-up expansion within customers:** Each background screener customer has high and growing verification volume. As Superunit proves itself on employment verifications, it can expand into DOT, reference checks, education, and offer letter verification for the same customer — multiplying revenue without new sales effort.

## 6. Customer Profile

**Primary Buyer (Background Screeners):** Operations directors or VPs at consumer reporting agencies (CRAs) and background check firms. They are measured on order completion time, cost per verification, and compliance audit pass rates. Companies like Veremark, Verified First, Checkr, Sterling, First Advantage.

**Secondary Buyer (Mortgage Lenders):** Loan operations teams at banks, mortgage companies, and credit unions who must complete Verbal Verification of Employment (VVOE) per Fannie Mae/Freddie Mac guidelines. A $1B annual loan origination shop is doing thousands of VVOEs per year.

**Tertiary Buyer (Tenant Screeners):** Property management companies and tenant screening platforms that need employment verification before lease approval.

**Emerging Buyer (Banks):** Credit underwriting teams verifying income as part of loan approval workflows.

The common thread is B2B buyers in regulated industries with non-discretionary verification requirements and volume that makes manual calling economically painful.

## 7. Business Model and Pricing

Superunit uses a per-result consumption model — no setup fees, no monthly minimums, no long-term contracts. Clients pay only when a verification is successfully completed.

This is strategically superior to a subscription model for early-stage adoption because it eliminates procurement friction. A background screener can run a 30-day pilot with zero financial commitment beyond the completed verifications — making the sales cycle short and the ROI calculation simple.

Likely pricing is in the $5-$20 per completed verification range depending on verification type, with DOT and reference checks at the higher end (more complex, longer interactions). At scale, even $8 per verification at 50,000 completions per month is $400K/month per customer — substantial B2B revenue.

The model creates attractive economics: Superunit cost per verification is primarily AI compute and voice API costs (declining curves), while pricing is set against the $15-$30 labor cost of manual calling. This creates room for both competitive pricing and strong gross margins as the business scales.

## 8. Competitive Landscape

| Competitor | Type | Weakness vs. Superunit |
|---|---|---|
| The Work Number (Equifax) | Database verification | Only covers ~50% of workers; cannot do direct employer outreach |
| Internal calling teams | Manual | High cost, capacity-constrained, inconsistent compliance documentation |
| Offshore BPO (Philippines, India) | Outsourced manual | Compliance risk, lower completion rate, per-attempt pricing |
| Hirequest / traditional vendors | Hybrid | Slower, not AI-native, less automation |

The most significant competitive risk is vertical integration by incumbents — specifically, if Veremark, Sterling, or First Advantage decide to build this in-house. However, building voice AI pipelines that are FCRA-compliant and deeply integrated with employer contact research is a 12-18 month engineering investment for a company that has never done it. Superunit head start and customer relationships create meaningful inertia.

The Work Number (TWN) is not a real competitor — it is a database product. When TWN says "not found," that is precisely when Superunit product is needed. The two are complementary, not substitutes.

## 9. Expansion Path

**Verification type expansion (underway):** Already expanded from employment to DOT, reference checks, education, offer letters, and SIU medical canvassing. Each new type adds revenue from existing customers with no new sales cost.

**Buyer type expansion:** Background screeners are the wedge, but mortgage lenders (VVOE) and tenant screeners are adjacent with similar compliance requirements. Banks doing credit underwriting are a third wave.

**Geographic expansion:** Employment verification requirements exist in Canada, UK, and EU (with local compliance variations). International expansion multiplies TAM.

**Platform expansion:** As Superunit accumulates verification history, it builds a proprietary dataset of employer contact information, HR department routing, and completion patterns. This becomes a defensible asset that enables faster completion times and higher success rates — a compounding moat.

**Adjacent compliance workflows:** SIU medical canvassing (already launched) shows appetite to move into insurance fraud investigation. Claimant medical history verification, workers compensation investigations, and other compliance outreach workflows are natural extensions.

## 10. What Is Missing from Public Data

- Completion rates by verification type: What percentage of submitted orders result in a completed verification (vs. timeout/unable to reach)?
- Average turnaround time: The claim is under 24 hours — what is the actual P50 and P95 delivery time?
- Pricing per verification type: Critical for understanding gross margin by product line
- Monthly volume and revenue: Early-stage but growth trajectory is unknown
- Customer retention and expansion: Are background screeners routing increasing percentages of their volume to Superunit over time?
- AI vs. human escalation rate: What fraction of verifications require human intervention, and what does that do to unit economics?
- FCRA legal exposure: Has the audit trail been tested in any regulatory examination or litigation?

## 11. Founder Interview Questions

1. What is your current verification completion rate (order submitted to verified result delivered), and how does it compare to the manual calling teams your customers were using before?

2. Walk me through the unit economics at current scale: what does it cost Superunit to complete a single employment verification (compute, voice API, labor for exceptions), and what is your current gross margin per verification?

3. The biggest risk I see is a large incumbent (Sterling, First Advantage) deciding to build this in-house. Which of your customers are most at risk of vertical integration, and what is your retention strategy?

4. FCRA compliance is your moat, but it is also your liability. Have you had any regulatory scrutiny of your AI-conducted verifications, and what is your legal framework for the recorded-call consent requirements across different states?

5. You list 83% completion rate for reference checks — what is the completion rate for employment verifications, and what happens to the cases you cannot complete?

6. The YC launch title mentions AI accounting agents for companies selling physical products — this seems different from background checks. Have you pivoted or are you running two product lines? Which is the core business?

7. With a 5-person team, how are you handling customer support and exception cases where the AI gets stuck or the employer is uncooperative?

8. What is the current monthly verification volume, and what verification types generate the most revenue?

9. Peter background at Facebook, Quantifind, and Robin Golf, and Zach background at Stripe — how does that combination map to winning in the background screening industry, which is traditionally relationship-driven and compliance-conservative?

10. What would it take to get a top-5 background screening company (Checkr, Sterling, HireRight) to route a meaningful percentage of their volume through Superunit, and what is your current largest customer by monthly volume?
