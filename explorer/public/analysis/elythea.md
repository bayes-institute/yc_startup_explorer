# Elythea — Investment Memo

**Batch:** S23 | **Stage:** Early (seed/pre-seed) | **Location:** San Diego, CA | **Team:** 2

---

## 1. Industry Reality and Underlying Pain

The US Medicaid and Medicare Advantage programs collectively cover over 150 million Americans and are administered through managed care organizations (MCOs) that are contractually obligated to conduct regular member outreach — health risk assessments (HRAs), care gap closures, annual wellness visits, prior authorization follow-ups, and member satisfaction surveys. This outreach is both a regulatory requirement and a quality metric that directly affects an MCO's star ratings, which in turn determine federal payment rates worth billions of dollars annually.

The operational problem is volume. A mid-sized Medicaid plan may have 200,000 members. Reaching them via human call centre agents is prohibitively expensive, and outreach completion rates are typically poor — members screen calls, agents are inefficient, and the work is repetitive. Plans routinely fail to complete HRAs for 30-50% of their membership, leaving money on the table in star ratings and failing to identify members who need care coordination. The status quo is an army of call centre workers doing low-value, high-volume work at enormous cost.

Elythea's current product directly attacks this: AI voice agents that can call 10,000+ members simultaneously, conduct dynamic two-way conversations, complete HRAs, and warm-transfer high-risk members to human care coordinators.

---

## 2. Why This Problem Deserves a Company Now

Two forces have converged. First, conversational AI voice quality has reached a threshold where it can handle the structured-but-dynamic conversations required for HRAs and member outreach — handling interruptions, clarifying questions, capturing accurate responses, and detecting when a member needs escalation. Second, CMS has intensified pressure on plans' star ratings, making the operational efficiency of member outreach a competitive differentiator worth significant investment.

The regulatory backdrop is favorable: HIPAA-compliant AI outreach has legal pathways (explicit consent, proper disclosures), and CMS has become increasingly open to technology-mediated member engagement. The economics also favor AI: a human call centre agent costs $30,000-$50,000 per year in fully-loaded cost and may complete 40-60 outreach calls per day. An AI system that can run 10,000 concurrent calls at a fraction of the cost changes the unit economics of managed care operations entirely.

---

## 3. What Customers Did Before

Managed care plans relied on three primary approaches: (1) in-house call centres staffed with minimum-wage or near-minimum-wage agents using scripted HRA questionnaires — expensive, high-turnover, and inconsistent quality; (2) outsourced BPO vendors (often offshore) who conducted outreach at scale but with poor member experience and data quality; (3) automated robocall/IVR systems that achieved low completion rates because members would not engage with static, non-conversational systems. A fourth category — care coordination platforms like Wellframe or Zoetica — addressed engagement through apps and text, but penetration among Medicaid populations was limited.

None of these approaches combined the scale of automation with the conversational quality required for meaningful HRA completion and member trust.
---

## 4. Product Mechanics

Elythea's current product is a Voice AI platform for Medicare and Medicaid managed care operations with three core capabilities:

- **Concurrent outreach at scale**: The system can conduct 10,000+ simultaneous phone conversations, enabling a plan to run population-level campaigns in hours rather than weeks.
- **Dynamic two-way conversations**: Unlike IVR, the AI conducts genuine dialogue — following up on responses, probing health status, adapting the conversation flow based on member answers. This is essential for HRA completion, which requires nuanced questioning.
- **Warm transfers**: When a member is identified as high-risk, needs care coordination, or requests to speak with a human, the system transfers them live to a care team member with a summary of the conversation already populated.
- **Audit-ready reporting**: Every conversation is logged, transcribed, and reportable — satisfying CMS documentation requirements and enabling quality review.

The company's origins (maternal health ML predictions) give it clinical credibility: the founding team built and validated predictive models for obstetric complications and published in Nature journals. That clinical rigor should translate into higher-quality HRA conversation design and better sensitivity in identifying at-risk members.

---

## 5. Key Wedge and Differentiation

The initial YC positioning was maternal health ML predictions — a compelling but narrow and difficult-to-commercialize market. The pivot to voice AI for managed care outreach is strategically astute: it takes the same clinical credibility into a vastly larger addressable market with immediate, measurable ROI for buyers.

Key differentiators: First, clinical credibility — Reetam Ganguli's medical background (Brown Med School OBGYN track, 20+ publications) gives Elythea standing to design conversations that clinical staff trust. Second, regulatory fluency — the team understands HIPAA, CMS requirements, and how plans think about compliance and audit trails. This reduces the compliance friction that slows AI adoption in healthcare. Third, warm transfer capability — the ability to seamlessly hand off a member mid-call to a human coordinator is technically non-trivial and operationally critical for plans that cannot abandon members who need human support.

The competitive moat is still thin at this stage — the product appears early and the team is tiny (2 people). The moat will be built through clinical outcomes data, star rating impact evidence, and plan-level integrations.

---

## 6. Customer Profile

Primary customer: Medicaid managed care organizations (MCOs) and Medicare Advantage plans. These are health insurance plans that contract with CMS to administer benefits. The buyers are typically the VP of Care Management, VP of Quality, or Chief Medical Officer at a regional or national plan. Decision cycles can be long (3-12 months) due to procurement complexity, but contract values are large ($200K-$2M+ annually depending on membership size).

Secondary customer: State Medicaid agencies that run fee-for-service programs and need member outreach infrastructure. Public sector sales are slower but contracts can be very large.

The most accessible early customers are likely smaller regional Medicaid plans (100K-500K members) where a VP of Quality can make a faster decision and the ROI impact of improved HRA completion rates is immediately visible.

---

## 7. Business Model and Pricing

Usage-based pricing is the most natural model: price per completed outreach call or per completed HRA, with volume tiers that reward larger plans. A per-member-per-month (PMPM) model is also plausible, aligning with how plans think about per-member costs. A completed HRA that a plan would otherwise pay a BPO vendor $15-$25 to conduct could plausibly be delivered by Elythea at $3-$8, with significant margin for the company and significant savings for the plan.

Platform subscription fees may also apply for access to the reporting and audit infrastructure. Warm transfer services that require integration with the plan's care coordination team may carry additional fees.

---

## 8. Competitive Landscape

The managed care voice AI space is nascent but moving fast. Key competitors include: Syllable (voice AI for healthcare administrative tasks and patient outreach — a direct analogue); Notable Health (automation for health system administrative workflows, more hospital-focused); Curai Health and Included Health (AI-augmented care navigation for employers and health plans, but text/app-based rather than voice-first). Horizontal voice AI platforms (Bland, Synthflow, Retell AI) could be used by plans to build their own outreach, but require significant configuration and lack the clinical domain layer.

The most dangerous competitor is a large BPO vendor (Conduent, Maximus) adding AI to their existing outreach operations — they have the plan relationships but lack the technology agility. The second risk is a health-focused AI platform (Salesforce Health Cloud with AI, or Epic-adjacent tools) building outreach capabilities.
---

## 9. Expansion Path

The natural expansion from managed care outreach includes: (1) chronic disease management programs — proactive outreach to members with diabetes, hypertension, or CHF who need regular check-ins; (2) care gap closure — identifying members who are overdue for screenings, vaccinations, or specialist visits; (3) post-discharge follow-up — the high-risk transition period after a hospital discharge where readmission prevention is both clinically important and financially incentivized for plans; (4) pharmacy adherence outreach — a large, well-funded category where medication non-adherence costs the US healthcare system over $100B annually.

A longer-term vision could return to the company's origins: using the clinical data captured through millions of outreach conversations to train predictive models for risk stratification — identifying which members will have expensive events and enabling earlier intervention. This would close the loop between the original maternal health ML work and the current voice AI platform.

---

## 10. What Is Missing from Public Data

- Revenue or customer count — the company is very early (team of 2) and it is unclear whether any managed care plans are paying customers or whether the company is still in pilot/POC stage.
- The nature of the pivot from maternal health to managed care outreach — when did this happen, what triggered it, and what intellectual property or technical assets from the original business carry forward?
- Whether the maternal health clinical study results (3x more complications caught, 10x sooner) are being applied in the current product or are artifacts of the prior business direction.
- Regulatory status — has Elythea obtained any HIPAA Business Associate Agreements with actual plan customers? Are there TCPA compliance frameworks in place for outbound calling?
- Fundraising history and burn rate — a team of 2 has very low burn, which is capital-efficient, but also raises questions about go-to-market capacity.
- Whether the warm transfer capability is technically implemented or a roadmap item.

---

## 11. Founder Interview Questions

1. You have pivoted from maternal health ML predictions to voice AI for managed care outreach — walk me through the precise moment that pivot happened, what you learned from early customers that drove the change, and what technical assets from the original direction carry forward.
2. Do you have paying managed care customers today, or are you in pilot/POC stage? What does the sales cycle look like and who are the decision-makers you are navigating?
3. Your clinical studies showed 3x complication catch rate and 10x earlier detection — are those results being applied in the current product, or were they specific to the maternal health screening model?
4. How do you handle HIPAA compliance and TCPA compliance for outbound AI calling at scale? Do you have formal Business Associate Agreements in place?
5. A team of 2 is very lean for a regulated healthcare sales cycle. What is your plan for building out go-to-market capacity, and what does your fundraising timeline and target look like?
6. HRA completion rates are a star rating metric for Medicare Advantage plans. Can you quantify what improvement in completion rate a plan can expect with Elythea versus their current vendor, and do you have any outcome data to support that claim?
7. How does your warm transfer capability work technically — what happens to the conversation context when a member is handed off to a human care coordinator?
8. The managed care procurement process typically involves vendor credentialing, security assessments, and multi-stakeholder sign-off. Have you navigated a full procurement cycle to a signed contract? If so, how long did it take?
9. What is your pricing model, and how does your per-completed-outreach cost compare to what plans are currently paying BPO vendors for the same work?
10. Are there any clinical or regulatory boundaries you will not cross with AI voice — conditions or conversations you believe should always involve a licensed clinician rather than an AI agent?