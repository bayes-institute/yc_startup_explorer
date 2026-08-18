# Benchify — VC Analyst Investment Memo

**YC Batch:** S24 | **Location:** San Francisco, CA | **Category:** Healthcare / HealthTech / AI / Revenue Cycle Management
**Team:** 4 (Juan Castaño, CEO; Max von Hippel, CTO) | **Founded:** 2024 | **Website:** https://www.benchify.com
**Data Confidence:** Medium-High — website provides clear product description, pricing structure (custom quotes by contract complexity and volume), and specific value propositions; YC launch history reveals a pivot from developer tooling (code review, self-healing codegen) to healthcare contracts, which is the current positioning. No revenue or customer count is publicly disclosed.

---

## Industry Reality and Underlying Pain

Healthcare payments in the United States flow through a contractual layer that is staggeringly complex and systematically exploited by payers at the expense of providers. Every hospital, physician group, and health system that accepts insurance must negotiate and maintain contracts with multiple payers — commercial insurers, Medicare Advantage plans, Medicaid managed care organizations — each specifying the rates, rules, and conditions under which claims will be paid. A large health system may maintain dozens of active payer contracts, each running hundreds of pages and specifying payment rates that vary by procedure code, site of service, patient demographic, diagnosis group, and care setting. A single contract might contain thousands of distinct payment rules, modifier conditions, and carve-outs.

The fundamental dysfunction is that these contracts are written in natural language — dense legal prose that describes payment logic obliquely, references fee schedules by version number, and uses terms that sound precise but are interpreted differently by payer systems and provider systems. When a hospital submits a claim, the payer's adjudication system applies its own interpretation of the contract logic. When that interpretation results in an underpayment or denial, the hospital's revenue cycle team must identify the discrepancy, prove the correct calculation from the contract language, and appeal — a process that can take months and routinely fails because the evidence chain from contract clause to expected payment is difficult to construct from natural language alone.

The scale of the problem is enormous. Healthcare providers in the US collectively leave an estimated $125 billion per year in recoverable underpayments on the table, according to industry estimates. Denial rates have increased materially since 2019 as payers have invested in AI-driven claims adjudication systems that apply more aggressive interpretations of contract language. The payer's AI system adjudicates claims at machine speed using a precise computational model of the contract; the provider's revenue cycle team appeals using human reviewers working from the same PDF contract document the payer supposedly interpreted. The asymmetry is structural and widening.

The prior generation of revenue cycle management (RCM) tools — billing software like Epic, Cerner, Athena, and the stand-alone RCM platforms — captures claims and manages workflow but does not model the contract logic computationally. These systems track whether claims were paid but cannot tell a revenue cycle director whether claims were paid correctly according to the contract. The auditing process is manual: human analysts sample claims, identify potential discrepancies, pull the relevant contract section, and calculate the correct payment by hand. At scale, this approach captures only a fraction of underpayments because manual sampling cannot cover the full claims volume.

## Why This Problem Deserves a Company Now

Three forces converge to make 2024 the right moment for executable contracts. First, large language models are now capable of extracting structured logic from complex natural language documents — turning a paragraph of contract prose describing a payment rule into a formal computational model that can be verified against claims data at scale. The technical capability to convert contracts into executable code has existed in theory for years but has not been practically achievable without LLM-quality language understanding. Second, the payer-provider arms race has reached a tipping point where providers are visibly losing. Payers' claims adjudication AI is now sophisticated enough to apply deny-first strategies at scale (knowing that many denials will never be appealed), and providers need technological parity. Third, CMS and state regulators have been increasing transparency and prior authorization requirements on payers, creating a policy environment favorable to tools that help providers enforce contract compliance — the political will to support provider-side technology is higher than it has been in years.

The founding team's combination of backgrounds is precisely what this problem needs. Juan Castaño's GTM experience at Instawork and Klaviyo, plus his McKinsey due diligence work, gives him the ability to navigate complex enterprise sales cycles in a heavily regulated industry. Max von Hippel's PhD in CS with a focus on security and interactive theorem proving — formal verification of software behavior — is directly applicable to the technical challenge: turning contract language into formal logic that can be mechanically verified against claims. Interactive theorem proving is, in essence, the practice of encoding reasoning as formal logic and proving it correct; healthcare contract modeling is the same problem applied to a different domain.

## What Customers Did Before

Before tools like Benchify, healthcare revenue cycle departments attacked the underpayment and denial problem through manual processes and third-party auditing firms. Large health systems employed full departments of denial management specialists — experienced coders and contract analysts who reviewed denied and underpaid claims and filed appeals. These teams were expensive (salary + benefits for clinical and billing expertise), slow (working through backlogs rather than catching issues before submission), and incomplete (sampling rather than comprehensive review). External RCM vendors (Change Healthcare, nThrive, Optum Advisory) offered revenue recovery services on a contingency basis — typically 30–35% of recovered amounts — making them expensive as a percentage of recovered revenue and uninterested in the smallest underpayments.

The alternative that a few larger health systems attempted was building internal contract modeling tools — creating Excel or Access database models of their payer contracts so that analysts could calculate expected payments without reading the contract prose each time. These tools required months of initial build, constant maintenance as contract terms changed, and significant analyst expertise to operate. They were not scalable, not real-time, and not generalizable across the diversity of payer contract structures.

## Product Mechanics

Benchify's core product is an execution layer for healthcare contracts — a system that turns payer contract documents into formal, executable logic and then applies that logic across the full claims volume to identify discrepancies between what was paid and what the contract specifies. The product operates in three modes described on the website: Audit (retrospective review of historical claims), Monitor (real-time verification of new claims as they process), and Optimize (analysis of contract terms to identify improvement opportunities in renegotiation).

The technical process begins with contract ingestion: Benchify's system reads the payer contract documents and converts the natural language payment rules into a formal logic representation — a computational model of the contract's decision tree. This modeled logic is then applied to claims data: for each processed claim, the system calculates the expected payment according to the contract and compares it to the actual payment received. Discrepancies surface as findings with a traceable audit trail: "This claim was underpaid by $847 because the payer applied CPT modifier 59 incorrectly per Section 4.2.1 of the contract dated January 1, 2024." The finding cites the specific contract clause, enabling an appeal that the payer's denial management team can act on immediately without re-reading the contract.

The "Predict" capability — knowing how a claim will process before it is submitted — represents a pre-submission intervention layer that prevents denials rather than just recovering them retrospectively. This shifts the value proposition from recovery (reactive) to prevention (proactive), which is more compelling to CFOs who prefer to not lose the money in the first place.

## Key Wedge and Differentiation

The core technical differentiation is the formal logic representation of contract terms — not a natural language search over contract documents, and not a rules database maintained by hand, but an automatically derived executable model that is demonstrably equivalent to the contract language. Max von Hippel's theorem proving background is directly relevant here: formal verification of the contract model against the source document would provide a mathematical guarantee of correctness that no manually maintained rules database can offer.

This is a genuine technical moat. The dominant alternative — manual auditing — cannot scale to comprehensive claims review. The common software alternative — contract management platforms like Icertis or Ironclad — manages contract lifecycle but does not model and execute the payment logic computationally. Dedicated RCM vendors apply general-purpose denial management workflows, not contract-specific logic. No existing tool in the healthcare revenue cycle ecosystem has taken the approach of treating the contract itself as a program to be executed.

The traceability of findings to specific contract clauses is the second critical differentiator. A finding that says "this claim was underpaid" without a citable clause is worthless in the appeal process. A finding that says "this claim was underpaid and here is the exact language that specifies the correct payment" is actionable without additional research.

## Customer Profile

Benchify's primary buyer is the CFO or VP of Revenue Cycle at a hospital, health system, or large physician group. The pain is felt most acutely at organizations with high claims volumes and multiple complex payer contracts — community hospitals with $100M–$1B annual net patient revenue, health systems with multiple facilities, and multispecialty physician practices. Secondary buyers include payers (health plans, TPAs, employers) that want to audit their own payment operations for internal compliance, and value-based care organizations (ACOs, capitated groups) whose contracts involve complex performance payment calculations.

The user — the revenue cycle analyst or denials manager — is the person who actually works the findings. Benchify's product needs to fit into their workflow: receiving findings with actionable appeal letters or supporting documentation, not raw data requiring additional analysis.

## Business Model and Pricing

Benchify uses custom-quote pricing based on contract complexity (number and complexity of contracts modeled), verification volume (number of claims or transactions verified), and user count. The pricing page explicitly states outcomes alignment: "pricing aligned to outcomes delivered," which suggests a contingency or hybrid model where fees partially track recovered revenue or verified payment value. (Inference.) This model is well-suited to RCM software because it aligns Benchify's incentives with customer value and reduces the friction of an upfront commitment before results are demonstrated.

For a health system processing 500,000 claims per year against 5 complex payer contracts, the annual contract value could plausibly range from $50,000 to $500,000 depending on findings volume and pricing structure. At 30–35% contingency on recovered underpayments (the standard for manual audit firms), recovery of even 0.5% of net patient revenue for a $300M hospital ($1.5M annually) would justify significant software spend. Benchify's software model should be able to capture similar recovery economics at lower cost than manual auditors, making the ROI case straightforward. (All figures inferred.)

## Competitive Landscape

The direct competitive landscape for contract-specific payment verification is sparse because the market has not previously had a technology-native solution. The primary competition comes from three directions. First, manual auditing firms and RCM services (Ensemble Health Partners, Conifer Health, R1 RCM) that offer denial management as a service — Benchify competes with these on cost efficiency and comprehensiveness. Second, contract management platforms (Nuna, Lightbeam Health, HealthEC) that manage payer-provider data but do not execute contract logic computationally. Third, general-purpose claims scrubbing software built into existing RCM platforms (Epic, Cerner, Waystar) that applies coding edits and basic eligibility checks but not contract-specific payment verification.

The YC launches reveal an interesting history: Benchify originally launched as a developer tools company (self-healing codegen, automatic code reviews), then pivoted to healthcare contracts. This suggests the core technology — formal logic extraction and verification — was built for software, and the founders identified healthcare contracts as a higher-value application. The pivot is credible given Max von Hippel's formal verification background.

## Expansion Path

The natural expansion from hospital payer contracts is into adjacent healthcare contract types that share the same formal logic modeling approach: value-based care contracts (where payment depends on quality metrics and cost benchmarks), pharmaceutical manufacturer rebate contracts (complex conditional payment logic), and self-insured employer plan agreements (which operate similarly to commercial payer contracts but with different regulatory requirements). Each adjacent market is large and similarly underserved by computational modeling.

Geographically, international expansion to markets with negotiated healthcare pricing — the UK's NHS supplementary contracts, Germany's regulated hospital payment system, Canada's provincial agreements — could follow once the US market is established. The long-term platform opportunity is a contracting infrastructure layer: not just auditing existing contracts but powering the negotiation and execution of new contracts in a machine-readable format from the start, eliminating the natural language ambiguity problem at its source.

## What Is Missing from Public Data

Revenue and customer count are not disclosed. The specific technical implementation of the contract modeling — whether it uses LLMs for extraction, formal methods for verification, or a combination — is not described publicly. The company's prior pivots (from code review to healthcare) raise the question of why healthcare was chosen over other industries with complex contract payment logic (insurance, financial services, construction). Case studies or customer references are not available. The YC partner (Nicolas Dessaigne, Algolia co-founder) suggests strong technical founder credibility but gives no insight into traction.

## Founder Interview Questions

1. How do you technically convert payer contract natural language into executable formal logic — what is the process, how long does it take for a new contract, and how do you validate that the model is correct?

2. What is your current revenue and how many health system or payer customers are in production, versus in pilot or evaluation?

3. The YC launches reveal you started as a developer tooling company (code review, self-healing codegen) before pivoting to healthcare contracts — what did you learn from those products, and how did you identify healthcare contracts as the right application for the underlying technology?

4. Pricing is listed as custom-quote and outcomes-aligned — what does a typical contract structure look like in terms of upfront fees versus contingency, and what is your average contract value?

5. Healthcare enterprise sales are notoriously slow and compliance-heavy — what is your typical sales cycle from first contact to production deployment, and who at health systems are your champions and blockers?

6. The Predict capability (knowing how a claim will process before submission) is the most operationally valuable product if it works — how accurate is the prediction in practice, and what false positive or false negative rate have you observed?

7. RCM vendors like Ensemble Health and R1 RCM will view this as competitive to their denial management services — how do they respond when Benchify is evaluated, and do you find yourself competing against them or complementing them?

8. Health systems change payer contract terms annually — what is your contract update process, how long does it take to re-model an updated contract, and how do you handle retroactive contract changes that affect historical claims?

9. Max von Hippel's background is in security and interactive theorem proving — what specifically does formal verification contribute to the product that an LLM-only extraction approach would not?

10. What is the use case where Benchify's modeling has found the most significant underpayments or denials in pilot deployments, and what was the dollar recovery from a representative health system engagement?
