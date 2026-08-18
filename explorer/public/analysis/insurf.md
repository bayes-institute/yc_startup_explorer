# Insurf — Investment Memo

**Batch:** S26 | **Stage:** Early | **Team:** 2 | **Location:** San Francisco, CA
**Tagline:** The AI-Native Decision Infrastructure for Health Insurance
**Website:** https://www.insurf.io

---

## 1. Industry Reality and Underlying Pain

Health insurance denials are one of the most economically destructive and poorly optimized workflows in American healthcare. Medicare Advantage denials alone cost providers billions in unrealized revenue annually; the American Hospital Association estimates providers spend roughly $19.7 billion per year fighting insurer denials. For physician practices and outpatient clinics, denial management is an existential cash flow problem — billing teams are overwhelmed, clinically borderline cases get abandoned, and the appeals that do get filed are often low-quality, under-cited boilerplate that loses on procedural grounds rather than clinical merit.

The statistics are structurally damning: OIG studies show that Medicare Advantage plans deny a substantial fraction of medically necessary care, and that the overwhelming majority of denied authorizations that are appealed are overturned — meaning the denials were often incorrect to begin with. Yet most practices never appeal, because the labor cost exceeds the expected value recovery for anything except their highest-value claims.

This is a textbook information asymmetry market: payers have sophisticated decision systems; providers have billing staff armed with fax machines and generic letter templates. The gap is systematic and persistent.

---

## 2. Why This Problem Deserves a Company Now

**LLMs can now draft clinically coherent, source-cited appeals at near-human quality.** The combination of clinical note comprehension, policy document parsing, and structured medical argumentation is a task where GPT-4 class models have crossed a threshold where the output quality is sufficient for physician review and attestation. This was not true in 2021.

**Medicare Advantage is growing rapidly and denials are rising with it.** MA enrollment has grown from roughly 19 million in 2017 to over 31 million in 2024, and MA plans have well-documented financial incentives to deny prior authorizations and initial claims. The total addressable market for denial management is expanding alongside MA enrollment.

**The regulatory environment is tightening on payers.** CMS issued new rules in 2024 requiring faster prior authorization decisions, more specific denial reasons, and electronic PA submission. This creates both more data (standardized denial reason codes) and more leverage for providers (tighter statutory timelines for appeals).

**No AI-native incumbent holds this market.** Existing denial management software (Waystar, Optum's ClaimRemedi, Zelis) is rules-based, not AI-native, and does not produce clinically argued appeal letters with source citations.

---

## 3. What Customers Did Before

Healthcare providers managed denials through a painful manual workflow:
- **Billing staff** reviewed denial letters, identified the stated reason, and drafted form appeal letters from templates — typically thin on clinical substance.
- **External billing services** (RCM companies) handled overflow but charged 4–8% of recovered revenue and provided no transparency into appeal quality or pipeline status.
- **Write-offs** for anything below a threshold value — often $500–$2,000 — were routine. The denominator of abandoned revenue is enormous.
- **Physician involvement** was minimal and reactive — doctors were rarely engaged in the appeal drafting process despite their attestation being the most clinically powerful element of a strong appeal.

Insurf's Inveto directly attacks this workflow by generating source-cited draft appeals (referencing plan policy documents, clinical notes, and relevant literature), routing them for physician review, and managing the filing and follow-up process.

---

## 4. Product Mechanics

Insurf operates two linked products under a single data strategy:

**Inveto (denial appeals and prior authorizations):**
- Takes denied claim data, clinical notes, and plan policy documents as inputs.
- Generates a structured, source-cited appeal packet — every factual and clinical assertion is referenced to source documents.
- Routes the draft to the treating physician for review and attestation before filing; physician approval is required before submission, preserving clinical oversight.
- Manages filing through the provider's existing submission process (no EMR integration required to start).
- Tracks payer outcomes, follow-up deadlines, and payment separately from the authorization decision.
- Contractual SLA: a missed in-scope deadline triggers a fee credit — a meaningful accountability guarantee that RCM services typically avoid.

**Commitment structure:** The "worked or explained" guarantee — every eligible case is either worked or carries a documented reason why it was not — addresses a core failure mode of outsourced denial management, where difficult cases quietly disappear.

**Surely (forthcoming — plan pricing for employers/brokers):**
- Draws on the coverage-decision graph built by processing Inveto cases — a proprietary dataset of actual payer decisions correlated with plan policies, procedure codes, and clinical contexts.
- Uses this dataset to price the true cost of a health plan, not just the premium — accounting for denial rates, appeal success rates, and out-of-pocket exposure by procedure category.
- Serves employers selecting plans and brokers advising them — a market that currently makes decisions based on premium, network breadth, and HEDIS scores, but has no visibility into actual denial behavior.

**Data strategy:** Each resolved Inveto case adds a node to the coverage-decision graph — what the payer actually did, under what policy, for what clinical presentation. This proprietary dataset is the long-term moat; no competitor has an equivalent.

---

## 5. Key Wedge and Differentiation

**Source-cited AI appeals are structurally superior to template letters.** A well-cited appeal that references specific plan policy language ("prior platinum therapy intolerance may satisfy the step requirement") plus clinical note documentation is meaningfully more likely to succeed than a generic letter. If Insurf can demonstrate higher overturn rates than the industry baseline, the ROI case is simple: the service pays for itself on the first recovered claim.

**Physician attestation as a product feature, not an obstacle.** Many AI medical tools try to minimize physician involvement. Insurf requires it — the physician reviews and attests before filing. This is both a regulatory smart move (maintains physician accountability) and a quality signal to payers (an attested appeal carries more weight than a billing staff submission).

**The coverage-decision graph as a second moat.** Inveto's value is immediate (recover denied revenue). The graph's value is deferred but potentially transformative — being the entity that knows how every major MA plan actually behaves on every major procedure code is a position that no insurance company, broker, or employer has access to today.

---

## 6. Customer Profile

**Primary customer for Inveto:** Independent physician practices, specialty clinics (oncology, GI, cardiology, imaging), and hospital outpatient departments with high denial rates on prior authorizations and specialty procedures. The demo scenarios (oncology buy-and-bill, GI biologics, imaging) indicate a deliberate focus on high-value specialty claims where the revenue at stake per appeal justifies the workflow.

**Secondary customer for Inveto:** Health systems and hospital networks processing high volumes of complex surgical, inpatient, and post-acute denials.

**Customer for Surely:** Employer HR/benefits teams selecting MA or commercial plans, and benefits brokers advising employer clients. This is a later-stage product that requires the graph to be populated.

---

## 7. Business Model and Pricing

No explicit pricing is disclosed, but the model is strongly implied:

**Inveto pricing:** Likely a per-case fee or a percentage of recovered revenue, with a monthly minimum for committed case volume. The contractual fee credit for missed deadlines implies a performance-based component. Outsourced denial management typically charges 3–8% of recovered revenue, so Insurf needs to price competitively while capturing the premium its AI-driven quality justifies.

**Surely pricing:** Likely a SaaS subscription per employer seat or a per-broker/per-plan analysis fee. Comparable actuarial and plan analytics tools (Innovalon, Cotiviti) charge in the six-to-seven figure range for enterprise contracts.

**Unit economics favorable:** The cost to generate an AI-drafted appeal is low and falls with scale; the recovered revenue per successful appeal can range from hundreds to tens of thousands of dollars depending on the procedure. A 2-person team serving specialty practices can generate meaningful revenue per case with a high gross margin structure.

---

## 8. Competitive Landscape

**Traditional RCM and denial management:** Waystar, Zelis, Optum360, Conifer Health — legacy players with rules-based systems, human-driven workflows, and no AI-generated appeal drafting. Their advantage is existing EMR integrations and enterprise relationships; their vulnerability is unit economics and appeal quality.

**AI-adjacent medical coding/billing:** Cohere Health (prior auth intelligence for health plans, not providers), Veda Data Solutions (payer-side AI), Olive AI (broader hospital automation, now restructured). None of these target the provider-side denial appeal workflow with the same specificity.

**Manual offshore billing services:** Many practices use offshore RCM firms; low cost but low quality on complex clinical appeals. Insurf competes on quality-adjusted outcomes, not price.

**Direct competitive risk:** Well-funded AI health startups (Abridge, Nabla, Suki) are building in adjacent clinical AI spaces and could expand into revenue cycle. Microsoft (Nuance), Oracle (Cerner), and Epic have RCM modules that could acquire or build denial management AI, though their sales cycles and integration complexity make near-term competitive entry slow.

---

## 9. Expansion Path

**Phase 1 (current):** Demonstrate Inveto ROI in specialty practices — oncology, GI, imaging. Build the coverage-decision graph by processing real cases.

**Phase 2:** Scale Inveto to hospital systems and health networks. Develop payer-specific playbooks based on graph data (a given plan denies pembrolizumab for step therapy — here is how to cite intolerance effectively).

**Phase 3:** Launch Surely as a plan-selection analytics product for employers and brokers. The graph makes Surely's pricing meaningfully more accurate than actuarial models based on claims history alone.

**Phase 4:** Become the industry standard for healthcare coverage intelligence — a data and decision layer that payers, providers, employers, and regulators all rely on. The coverage-decision graph, if populated across major payers and procedure categories, is the kind of dataset that justifies a significant standalone enterprise.

---

## 10. What Is Missing from Public Data

- **Inveto appeal overturn rates:** The most important validation metric — what percentage of Insurf-drafted appeals are overturned, and how does that compare to industry baseline and to the practices' prior performance?
- **Customer count and revenue:** The company is at 2 people and S26 stage; how many practices are actively using Inveto, and what is their monthly recurring revenue?
- **Graph size:** How many cases have been processed, and how many payer-procedure data points does the coverage-decision graph contain? The Surely product's feasibility depends on graph completeness.
- **Physician review adoption:** Requiring physician attestation is a quality decision but also a workflow friction point. What percentage of drafted appeals get reviewed and filed vs. abandoned at the physician review stage?
- **AI architecture:** The bio mentions physics competitions and IEEE publications; it is not clear whether the AI/ML architecture was built by the founding team or is primarily API-driven. This matters for moat assessment.

---

## 11. Founder Interview Questions

1. What is your current Inveto appeal overturn rate on filed appeals, and how does it compare to the practices' historical baseline before working with you?

2. The coverage-decision graph is the strategic asset that connects Inveto to Surely — how many unique payer-procedure data points have you collected, and what is the minimum graph density you need before Surely produces actuarially meaningful output?

3. You require physician attestation before filing. In practice, how long does physician review take, and what percentage of drafted appeals die at that stage because the physician does not engage?

4. Your "worked or explained" and deadline-credit commitments are strong accountability guarantees. How do you operationally ensure these at scale when your team is 2 people?

5. Chang Lu's background in neuroscience and zero-shot modeling research at Emory Winship Cancer Institute is unusual for a CEO — how does that background shape your product decisions and your credibility with clinical buyers?

6. Are you using a proprietary model, fine-tuned base models, or primarily prompt-engineering on top of a frontier model for appeal drafting? How does your AI architecture change the answer to "what happens when a frontier model releases with better medical reasoning?"

7. What is the economics of a single Inveto case — what do you charge per worked case, what is your cost to generate and manage it, and what is the gross margin at current volume?

8. Prior auth is politically controversial — CMS and Congress are actively working to limit it. How does your business model evolve if significant legislation substantially curtails prior authorization requirements?

9. Surely's value proposition assumes employers and brokers can act on plan-level denial rate data. Have you validated that employers can actually switch plans based on this information, or does their annual enrollment cycle and broker relationship make this data useful but not decision-driving?

10. Who is your highest-credibility early champion in the provider market — a named oncology group, health system, or specialty network — and what would it take to get a public case study that validates your overturn rates?
