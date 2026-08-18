# Investment Memo: Simplex

**Batch:** S24 | **Stage:** Early | **Team:** 2 | **Location:** San Francisco, CA

---

## 1. Industry Reality and Underlying Pain

Provider enrollment is the administrative process by which healthcare providers formally apply to participate in insurance networks, enabling them to bill payors for services rendered. It is one of the most universally loathed back-office processes in healthcare. A single enrollment application requires gathering dozens of data fields across CAQH ProView, state licensing boards, DEA records, and the NPI registry, filling out payor-specific forms, and submitting via portals, email, phone, or fax depending on the payor, then following up repeatedly until a determination is made -- a process that takes 90 to 180 days for commercial payors. Healthcare organizations typically employ dedicated credentialing specialists or outsource to medical billing companies. Even with dedicated staff, enrollment queues create direct cash flow problems: a provider who cannot bill because enrollment is pending is an immediate revenue drain for the practice.

The pain compounds in fast-growth healthcare contexts: multi-site group practices expanding into new states, telehealth platforms adding providers at scale, and behavioral health companies whose provider networks turn over frequently. A typical credentialing specialist manages 20-40 active enrollments simultaneously, each requiring ongoing tracking and follow-up. Errors or missed deadlines mean returned applications, restarts, and revenue delays measured in weeks or months.

---

## 2. Why This Problem Deserves a Company Now

Provider enrollment has three characteristics that make it a natural target for AI agents in 2024-2025. First, the process is highly structured and rule-based enough that an AI can learn the workflow for each payor -- yet varied enough across payors, states, and provider types that it has resisted simple RPA automation, which breaks whenever a portal changes. Modern AI agents that can handle visual interfaces, adapt to variation, and recover from unexpected states are meaningfully more capable than earlier automation tools at navigating payor portals.

Second, CAQH -- the central repository of provider data used by most major commercial payors -- has a standardized portal and API, giving AI agents a reliable primary data source. Building against CAQH first and then extending to individual payor portals is a tractable wedge.

Third, the healthcare industry labor shortage has reached credentialing: experienced enrollers are expensive, hard to hire, and in demand from all healthcare organizations simultaneously. The economics of replacing or augmenting them with AI are compelling even at a premium price, given the revenue-recovery value of faster enrollment completion.

---

## 3. What Customers Did Before

Healthcare organizations handled enrollment through one of three approaches. The first is internal credentialing staff who manage applications manually, track status in spreadsheets or credentialing software like Verifiable, and spend significant time on hold with payor provider relations lines. The second is outsourced medical billing and credentialing companies, which offer the same manual labor at lower cost but with longer turnaround times and quality variance. The third is credentialing software platforms like Verifiable, Medallion, Certify, and Assured, which organize workflow and provide status tracking but still require humans to actually submit and follow up on applications. None of these options fully automated the actual submission and follow-up work.

## 4. Product Mechanics

Simplex deploys AI agents that handle the full enrollment workflow end to end. The agent pulls provider data from CAQH using provider-supplied credentials, fills out enrollment applications for specific payors (currently covering traditional Medicare through PECOS and commercial payors via portal, roster, email, and PDF submission), uploads required documentation (licenses, malpractice insurance, DEA certificates), submits applications, monitors for returned-for-corrections notices, makes required fixes, and follows up with payors until a final determination is reached. The system runs real browser sessions with two-factor authentication handled end to end. Each run produces a step-by-step log and a replay video of the agent's actions, giving the customer a complete audit trail tied to the specific provider and payor. Simplex integrates with existing tools (Verifiable, Medallion, Certify, Assured, Airtable, spreadsheets) by writing status back to wherever the customer already tracks enrollment. The company charges a flat fee per completed enrollment plus a per-provider-per-year fee for CAQH profile management.

---

## 5. Key Wedge and Differentiation

The primary wedge is completeness: Simplex handles the full workflow, not just the status tracking or data organization that software platforms provide. The flat-fee-per-completed-enrollment pricing model aligns incentives directly with customer outcomes -- customers pay when enrollment is done, not when the agent starts working. This is a critical trust-builder in a market where outsourced vendors have historically been unreliable.

The audit trail (step-by-step log plus replay video per agent action) is a meaningful differentiator from black-box automation. Healthcare credentialing is a regulated activity where errors can have serious downstream consequences, so buyers need visibility into what happened and why.

The integration-agnostic positioning -- working alongside Verifiable, Medallion, Certify, and Assured rather than competing with them -- is a smart early GTM choice. It reduces the integration objection and positions Simplex as an execution layer on top of whatever workflow system the customer already uses, lowering the switching cost for the buyer.

---

## 6. Customer Profile

Primary customers are healthcare organizations with high provider enrollment volume: multi-site group practices, behavioral health networks, telehealth platforms, MSOs (management services organizations), and healthcare staffing agencies. The defining characteristic is a provider roster that turns over frequently and a credentialing team that is either understaffed or overwhelmed. Secondary customers are single-specialty practices that need to enroll a small number of providers but lack internal expertise to navigate complex payer mixes. The implicit customer is any healthcare company that has experienced revenue delay because enrollment was stuck.

---

## 7. Business Model and Pricing

Simplex charges a flat fee per completed enrollment and a separate per-provider-per-year fee for ongoing CAQH profile management. This is a consumption-based, outcome-aligned model. The advantage is that it is easy for buyers to calculate ROI: if a provider generates substantial monthly billings, and Simplex completes enrollment in 30 days versus the 90 days internal staff would take, the revenue recovery justifies the fee on the first enrollment alone. The recurring CAQH management fee creates ongoing revenue and stickiness. The risk is that per-enrollment pricing is lumpy and hard to predict -- customers with stable provider rosters will have lower and less predictable spending than those in growth mode.

## 8. Competitive Landscape

Direct competitors are few, because most credentialing software has focused on workflow management rather than automation of the underlying enrollment work. Medical billing and credentialing outsourcing companies (Kareo, AdvancedMD, PMCS, and hundreds of smaller billing companies) are the incumbent alternative but compete on price rather than speed or quality. RPA-based competitors have historically struggled with payor portal variability. The emerging direct competitor is any well-funded AI-native company applying agent technology to healthcare admin -- but the specific focus on enrollment, with CAQH integration and payor portal coverage, is a niche that large horizontal automation companies have not yet addressed specifically. The credentialing software incumbents are potential acquirers or partners but could also build this capability in-house if they perceive the threat.

---

## 9. Expansion Path

The immediate expansion is payor coverage: growing from the current payor mix to full coverage of the major commercial payors (UnitedHealthcare, Cigna, Aetna, Anthem/BCBS, Humana) plus Medicaid managed care organizations in each state. Each new payor integration adds value to existing customers and makes the platform more compelling as a replacement for internal enrollers.

The medium-term expansion is into adjacent credentialing workflows: re-credentialing (recurring every two years with most payors), primary source verification (PSV), and hospital credentialing. The longer-term expansion is into the data layer: Simplex has a unique vantage point on provider data (what CAQH contains, what payors require, what common errors look like) that could support analytics products, benchmarking, or a provider data enrichment service.

---

## 10. What Is Missing from Public Data

Simplex is a 2-person team, suggesting they are at the earliest stage of go-to-market. There is no public information on current customer count, revenue, or which payors they cover today. The phrase on their website indicating they can provide a list of currently covered payers upon request implies coverage is not yet comprehensive, which is a meaningful gap for customers whose providers need enrollment with payors outside the current list. There is no public information on error rates or how the system handles payor portal changes. The founders have strong technical credentials (MIT EECS, experience at Tesla, Waymo, Viam, Bloomberg) but no disclosed direct healthcare or credentialing domain experience, which may affect enterprise sales cycles.

---

## 11. Founder Interview Questions

1. You are a 2-person team in a market where buyers require enterprise contracts, BAAs, and vendor security reviews -- what does your current sales process look like, and how are you navigating procurement without a dedicated sales or compliance team?

2. The flat-fee-per-completed-enrollment model depends on your ability to actually complete enrollments reliably -- what is your current completion rate, and how do you handle the cases where a payor returns an application for corrections that your agent cannot resolve?

3. Which payors are you covering today, and what is the realistic timeline to cover the full commercial payor mix for a mid-size group practice -- and what does it take to add a new payor integration?

4. Your system runs real browser sessions with 2FA handled end to end -- how do you handle payor portals that update their UI or introduce CAPTCHA or other bot-detection measures, and what is your operational overhead when an agent session fails mid-enrollment?

5. You position yourselves as working alongside Verifiable, Medallion, Certify, and Assured rather than competing -- but those companies are well-funded and could build AI automation into their own products; what is your strategy if a credentialing software incumbent replicates your core capability?

6. Provider enrollment in Medicare (PECOS) and Medicaid has specific regulatory requirements and audit implications -- how do you ensure the agent meets the documentation and attestation requirements that payors and CMS impose?

7. What is your approach to data security and HIPAA compliance, specifically regarding storage and handling of provider credentials (CAQH logins, NPI, DEA, SSN) that your agents use to log into payor portals?

8. The founders come from robotics, ML infrastructure, and data engineering at Tesla, Waymo, and Bloomberg -- how did you identify provider enrollment as the specific healthcare workflow to target, and what have you learned about the domain that you did not expect?

9. Your customer description mentions integrating with Airtable and spreadsheets as well as credentialing platforms -- which of these integration points represents the most common customer environment, and what does that tell you about the maturity of your target buyer?

10. If you achieve full payor coverage and reliable completion rates, what prevents a large credentialing software company or medical billing conglomerate from building the same capability and packaging it as a free feature for existing customers?
