# Clicks Health — VC Analyst Investment Memo

**YC Batch:** F25 | **Location:** San Francisco, CA | **Category:** Healthcare AI / Revenue Cycle Management / Automation
**Team:** 8 | **Founded:** 2025 | **Website:** https://clickshealth.com
**Data Confidence:** Medium — website provides specific use cases (eligibility verification, prior auth, claims, denials, payment posting, refunds, credentialing) and performance claim (60%+ cost reduction); no customer names, ARR, or funding details publicly available as F25 batch company.

---

## Industry Reality and Underlying Pain

Revenue cycle management (RCM) — the end-to-end process of billing and collecting payment for healthcare services — employs over 600,000 workers in the United States and represents approximately $100 billion in annual healthcare administrative spending. These workers perform an extraordinary volume of manual, repetitive work: checking patient insurance eligibility before appointments, preparing prior authorization requests for surgeries and high-cost treatments, posting payments from insurance company remittance files to patient accounts, categorizing and appealing denied claims, issuing patient credit refunds, checking payer portals for claim status updates, and keeping provider credentialing documentation current with insurance networks.

The specific workflows Clicks Health targets share a common structure: they involve logging into multiple systems (electronic health record, practice management system, insurance payer portal, clearinghouse), extracting information from one system, entering or submitting it to another, tracking the result, and documenting the outcome. A prior authorization specialist might log into the EHR to pull chart notes supporting the medical necessity of a procedure, then log into the payer's provider portal to submit the authorization request, then track the portal daily until an authorization number is issued, then enter that number in the practice management system, then document the status in a spreadsheet. This sequence repeats hundreds of times per day across thousands of cases — identical in structure, variable in the specific system screens and data fields involved.

RPA (robotic process automation) was the prior technology wave that promised to automate these workflows. Traditional RPA tools like UiPath and Blue Prism record screen interactions and replay them deterministically. They work well for workflows with perfectly predictable screen layouts and data structures — and fail consistently in healthcare, where payer portals change their UI without notice, patient data has edge cases (multiple insurance plans, hyphenated names, non-standard procedure codes), and the "what to do next" decision depends on the context of what was found on the prior screen. The Clicks Health website explicitly positions against "what RPA promised but never delivered" — a market signal that the target customer has tried and been disappointed by traditional RPA.

## Why This Problem Deserves a Company Now

AI agents — systems that can perceive screen state, make contextual decisions, and take sequences of actions to accomplish a goal — represent a qualitative capability leap over traditional RPA. An AI agent can handle a payer portal that has changed its UI (it looks at the current screen and identifies where to click, rather than replaying a coordinate-based recording). An AI agent can handle edge cases (encountering an unexpected form field and deciding whether to skip it, enter a default value, or flag for human review). An AI agent can follow multi-step conditional logic ("if the claim was denied for reason code CO-4, gather the operative report from the EHR and submit to the specific appeal portal; if it was denied for CO-97, check whether the service was bundled and whether unbundling is appropriate").

The timing is also shaped by healthcare labor market dynamics. RCM is a high-turnover function with chronic staffing shortages — the same workforce dynamics affecting healthcare front offices also affect the back office. Training a claims denial specialist takes 3–6 months; once trained, they leave within 18 months on average. AI agents that can perform these tasks autonomously eliminate the training cost and turnover problem entirely for the covered workflows.

The "60%+ cost reduction" claim — if grounded in actual customer implementations — would be the strongest ROI claim in the RCM software market. RCM outsourcing companies (Ensemble Health Partners, R1 RCM, Optum360) charge 3–7% of net collections, and their primary cost is labor. A solution that reduces that labor cost by 60% while maintaining quality would reshape the economics of the entire RCM industry.

## What Customers Did Before

Healthcare organizations have three primary models for RCM: in-house (hiring billing and collections staff directly), outsourcing (engaging an RCM company that takes over the entire billing function), and hybrid (outsourcing some functions while keeping others in-house). For in-house RCM, the workflows Clicks targets are performed by billing staff using a combination of practice management software and manual portal access. For outsourced RCM, the same workflows are performed by the outsourcer's staff, with the same manual overhead but at scale across many healthcare clients.

The RPA tools that preceded Clicks — UiPath, Blue Prism, Power Automate — were deployed by larger health systems and RCM companies with IT teams capable of building and maintaining automation scripts. These deployments typically automated 30–50% of the targeted workflows successfully (the "happy path" cases) while failing on edge cases and requiring constant maintenance as systems changed. The result was a fragmented automation landscape: some workflows automated, some hybrid, many still manual, with IT teams spending significant time maintaining aging automation scripts.

Clicks Health's target customer — RCM companies, orthopedic practices, and rural hospitals (per the website) — represents organizations that have either tried RPA and been disappointed, or have not been able to invest in RPA at all due to cost or IT resource constraints.

## Product Mechanics

Clicks Health provides AI agents that perform specific RCM workflow categories end-to-end within the customer's existing systems. The agents operate on the same screens that human workers use — they log into EHRs, payer portals, and practice management systems and perform the same actions a human would, driven by AI vision and reasoning rather than programmed scripts.

The specific workflow categories covered: eligibility and benefits verification (checking patient coverage before service), prior authorization (preparing and submitting authorization requests and tracking their status), claim cleanup (fixing rejected claims and resubmitting), denials follow-up (categorizing denial root causes, gathering appeal evidence, preparing appeal submissions), payment posting (processing ERAs and EOBs, reconciling adjustments), patient credit refunds (reviewing credit balances and processing refunds), portal follow-up (monitoring payer portals for status updates), and credentialing follow-up (tracking enrollment applications and updating missing information).

The "one agent layer for the queues your team still works by hand" positioning suggests Clicks agents slot into existing workflow queues — they take work items from the same queue as human workers, process them autonomously, and return completed work back to the queue or flag exceptions for human review. This integration model minimizes workflow change management: the human team's workflow doesn't change, Clicks simply accelerates the processing.

## Key Wedge and Differentiation

The key differentiation from traditional RPA is AI-native adaptability — the ability to handle variable screen states, make contextual decisions, and process edge cases without falling back to error states. In healthcare RCM, this adaptability is not a nice-to-have but a requirement: every payer portal is different, every claim type has its own rules, and the "exception" cases that RPA fails on represent 30–50% of the actual work volume.

The "does what RPA promised but never delivered" positioning is aggressive and clear — it identifies the prior failed attempt and promises success. For an RCM director who spent $200,000 on an RPA implementation that now requires 2 FTEs to maintain, this positioning resonates deeply. The AI agent approach — training on the actual workflow rather than recording specific screen interactions — is the technical explanation for why the outcome is different.

The rural hospital and independent practice positioning is also differentiating: RPA solutions required IT expertise that rural hospitals typically lack. An AI agent product that can be deployed without IT involvement addresses a customer segment that traditional automation could not reach.

## Customer Profile

Clicks Health serves three identified customer types: RCM companies (outsourcers that manage billing for multiple healthcare clients), orthopedic practices (high-volume surgical practices with complex prior authorization and billing requirements), and rural hospitals (independent hospitals with limited administrative staff).

For RCM companies, Clicks acts as a labor augmentation tool — enabling the RCM company to handle more clients with the same headcount. The buyer is the COO or VP of Operations who owns productivity and margin targets. For practices and hospitals, the buyer is the Practice Manager, Revenue Cycle Director, or CFO who owns billing operations.

## Business Model and Pricing

Clicks Health likely prices on a per-task or per-volume basis — charging for the number of claims processed, prior authorizations submitted, or workflow items completed per month. (Inference — no pricing publicly available.) A per-task pricing model aligns Clicks' revenue with customer value and scales naturally as customers expand usage. For a hypothetical RCM company processing 50,000 workflow tasks per month, at $0.50–$2.00 per task, revenue to Clicks would be $25,000–$100,000/month per customer.

The 60%+ cost reduction claim suggests Clicks can price at a significant discount to human labor cost (typically $15–$25/hour for RCM workers at $2,500–$4,000/month fully loaded) while still generating meaningful revenue per task processed.

## Competitive Landscape

The healthcare RCM automation market has multiple competitors at different technology generations. Traditional RPA players (UiPath, Blue Prism, Power Automate) have existing installed base but are losing to AI-native approaches in new deployments. AI-native RCM competitors include Thoughtful AI (AI agents for RCM, focused on denials and eligibility), Infinx (prior authorization automation), and Akuity Care (automated prior auth). Larger RCM technology platforms (Waystar, Change Healthcare) are adding AI features to existing workflows.

The Clicks Health differentiation against Thoughtful AI and similar AI-native RCM companies would be breadth of workflow coverage (8 specific categories versus focused solutions) and the generality of the AI agent approach (capable of handling any screen-based healthcare workflow versus pre-trained on specific tasks).

## Expansion Path

The natural expansion from the 8 listed workflow categories is to any additional repetitive, screen-based healthcare administrative workflow — the "something else?" CTA on the website reflects this open expansion posture. Beyond RCM, healthcare operations include other back-office workflows with similar automation potential: supply chain management (checking inventory and ordering), human resources (managing staff credentialing and compliance documentation), and quality reporting (extracting data for regulatory reports).

A platform play where Clicks becomes the AI agent infrastructure layer for all healthcare administrative work — rather than a point solution for specific workflows — would represent a significantly larger market opportunity than any single workflow category.

## What Is Missing from Public Data

As an F25 company, essentially all operational metrics are unavailable. The 60%+ cost reduction claim needs context: measured against what baseline, for which workflow type, over what time period? Customer names and ARR are not disclosed. The specific EHR and payer portal integrations currently supported are not listed (a critical buying consideration for healthcare operators who need to know their specific system is compatible). The technology approach to agent training (how Clicks teaches an agent a new workflow) is not described publicly.

## Founder Interview Questions

1. What is your current ARR and how many customers are live in production, across what workflow categories?

2. The "60%+ cost reduction" claim — measured against what baseline (human labor cost, prior RPA deployment), for which specific workflow type, and verified by customer financial data?

3. Your website targets RCM companies, orthopedic practices, and rural hospitals — which of these three customer types has been easiest to sell and deploy, and which has had the longest sales cycle?

4. Which EHR systems and payer portals are currently supported, and how long does it take to add support for a new system your customer uses?

5. Healthcare data requires HIPAA compliance — what is your BAA posture, where does PHI live in your system, and how do you handle audit trail requirements for regulatory purposes?

6. AI agents that take actions in production systems can cause real harm if they make errors — what is your error rate, how do you detect when an agent makes a mistake, and what is your rollback or correction process?

7. The prior authorization workflow is notoriously complex and payer-specific — how does your agent handle the edge cases (appeal letters required for specific procedures, peer-to-peer review requests, state-specific rules for Medicaid)?

8. Traditional RPA vendors have existing relationships with the same buyers you're targeting — how do you displace a UiPath deployment that's "good enough" versus winning a greenfield account?

9. RCM companies are your largest potential customers (they process millions of claims per month) — are you in active conversations or contracts with any established RCM companies, and what has been the main objection or hesitation?

10. The "something else?" CTA suggests you'll take on any repetitive healthcare back-office workflow — how do you evaluate which new workflows to train agents on, and what is the process for deploying a new workflow type for a customer?
