# Basepilot — VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** AI Agents / InsurTech / Claims Operations Automation
**Team:** 2 | **Founded:** 2024 | **Website:** https://www.basepilot.com
**Data Confidence:** Low — website crawl captured only a single sparse page; product depth, pricing, and go-to-market details are not publicly disclosed. Customer names (Old Republic International, Zurich) are referenced in the YC company description. Assessment relies heavily on the YC profile, founder bios, and industry context.

---

## Industry Reality and Underlying Pain

Insurance claims processing is one of the largest concentrations of knowledge-work labor in the financial services sector. In the United States alone, insurers, third-party administrators (TPAs), and managing general agents (MGAs) employ over 300,000 claims adjusters, and the global claims management market represents hundreds of billions in annual operational spend. Despite decades of investment in core systems — Guidewire, Duck Creek, Majesco — the actual workflow of a claims adjuster remains stubbornly manual: pulling documents from email, logging data into core systems, chasing medical records or police reports, reviewing coverage terms, calculating reserves, and writing decisions. The software gave adjusters a system of record; it did not automate their judgment or their data gathering.

The structural problem is that claims are highly heterogeneous. A property claim looks nothing like a general liability claim. Each line of business has its own documentation requirements, coverage interpretations, regulatory obligations, and fraud patterns. Generic automation tools — RPA bots, workflow engines — have been applied to claims for twenty years with limited success because they break the moment a document format changes, a state regulation shifts, or an unusual coverage situation requires a judgment call. The industry has responded by hiring more adjusters to handle exceptions, which has kept headcount high even as digital transaction volumes grow.

Leakage — the gap between what should be paid and what is actually paid — is the other defining pain. Industry estimates place average claims leakage at 5 to 10 percent of incurred losses. For a large carrier, that is tens of millions of dollars annually leaving through process failures: missed subrogation opportunities, overpayments due to inadequate documentation review, delayed closures that drive up loss adjustment expenses. The leakage problem is fundamentally an information problem — adjusters processing high volumes cannot read every document with full attention.

What makes the current moment different from prior automation attempts is that large language models can read, interpret, and reason over unstructured documents — the bread and butter of claims processing. A policy document, a medical report, a contractor estimate, a police record — these are exactly the input types where LLMs perform well and rules-based systems fail. Basepilot is betting that line-of-business-specific AI agents can now genuinely replace or augment the repetitive information-processing work that makes up the majority of an adjuster's day.

## Why This Problem Deserves a Company Now

The foundational capability — document-reading, information extraction, and structured decision support from LLMs — has crossed a quality threshold in the past 18 months that makes production deployment in claims realistic for the first time. Prior AI deployments in insurance were largely supervised ML for fraud scoring or OCR for document ingestion; they helped at the margins. The current generation of LLMs can read a 40-page medical record, extract the relevant diagnosis codes, cross-reference them against a coverage schedule, flag a potential pre-existing condition exclusion, and draft a reserve recommendation — all in seconds.

The competitive dynamics of the insurance market also create urgency. MGAs and TPAs operate on thin margins and compete partly on claims handling speed and accuracy. Carriers are under pressure from inflation in loss costs and rising reinsurance premiums, making operational efficiency a survival question rather than a nice-to-have. The buyer has a clear P&L reason to act now, which is different from selling automation to a company that is growing comfortably and can defer the decision.

## What Customers Did Before

Before AI agents, claims operations ran on a combination of core system workflows and human judgment at every decision point. An adjuster receiving a new claim would manually review the first notice of loss, open a claim file in the core system, identify missing documentation, send a series of templated letters or emails to request that documentation, wait days or weeks for responses, re-review once documents arrived, update reserves, escalate to supervisors for coverage decisions above a threshold, and eventually close the file. This process for a straightforward claim took days; for a complex one, weeks or months.

For TPAs and MGAs specifically, the challenge was compounded by the need to handle claims across multiple carriers, each with different coverage terms and reporting requirements, using the same staff. A TPA adjuster might work files for five different carrier clients in a single day, each requiring a different mental model of coverage and a different set of compliance obligations. There was no software tool that could hold that carrier-specific context and apply it consistently; adjusters carried it in their heads and in binders of guidelines, which meant quality was personnel-dependent and training costs were high.

## Product Mechanics

Basepilot's positioning as a provider of line-of-business-specific AI agents is the critical architectural choice. Rather than a generic AI layer applied over any claims workflow, the product appears to be structured around agents configured for specific coverage types — property, casualty, workers comp, general liability. This specificity matters because the documents, decision logic, and compliance requirements differ dramatically by line of business, and an agent optimized for each can be prompted with the right domain knowledge from the start.

The YC launch description from early 2024 positioned Basepilot as an AI employee to automate repetitive browser work — a broader positioning that has since been narrowed to insurance claims specifically. This kind of vertical focus sharpening is typically a positive signal; it usually reflects early customer feedback that the generic product was not compelling but a domain-specific version was. The current positioning — faster decisions, lower leakage, less manual work — maps directly to the three metrics claims leadership cares about: cycle time, loss ratio, and loss adjustment expense.

With two founders building a product used by Old Republic International (one of the largest specialty insurers in the US by premium) and Zurich (one of the largest global carriers), the product has evidently passed enterprise security and compliance review. This is non-trivial for a two-person team and suggests the product is robust enough for production claims environments, which are subject to state insurance department oversight and strict data handling requirements.

## Key Wedge and Differentiation

The named enterprise customers at company founding are the single most important signal in this profile. Old Republic International manages roughly 7 billion dollars in annual premiums across specialty lines; Zurich is a top-five global insurer. Getting named in a company description by customers of this scale at the two-founder stage implies that Basepilot has found a specific workflow within those organizations where the ROI is demonstrable and the implementation friction was low enough to deploy. That wedge — a specific, measurable, high-value workflow in large carriers — is the foundation for expansion.

The differentiation from prior insurance technology is the absence of an integration-heavy implementation. Traditional insurtech automation (Guidewire extensions, Duck Creek plugins) required months of professional services, custom code, and IT department involvement. If Basepilot can deploy agents that sit above the core system layer — reading documents, taking actions via UI automation or APIs — without requiring core system modification, the sales cycle compresses dramatically. This is likely why a two-person team is already in production at large enterprises.

## Customer Profile

The current customer profile is large carriers, TPAs, and MGAs with high claims volume in specific lines of business. These organizations have enough volume that automation ROI is measurable within weeks, and enough organizational complexity that manual processes are visibly breaking down. The MGA and TPA market is particularly interesting because margins are thin and the ability to process claims faster and more accurately than competitors is a direct revenue and margin driver.

## Business Model and Pricing

No pricing is publicly disclosed. The most likely model is a SaaS subscription with a usage-based component tied to claims volume — a per-claim or per-decision fee layered over a base platform subscription. This aligns incentives: Basepilot earns more as customers process more claims through the platform, which is correlated with the value delivered. Enterprise software agreements with carriers of Zurich's scale likely involve multi-year contracts with guaranteed minimums, creating revenue predictability even with a small customer count.

## Competitive Landscape

The competitive field includes: legacy claims management vendors (Guidewire, Duck Creek) adding AI features to existing products but constrained by architectural debt; vertical AI startups targeting adjacent insurance workflows (Shift Technology for fraud, Gradient AI for underwriting, CCC for auto claims); horizontal AI agent platforms (UiPath, Automation Anywhere) that lack insurance domain specificity; and internal AI teams at large carriers building proprietary solutions. The risk from internal build is real — carriers have data, distribution, and budget — but internal AI projects in enterprises typically struggle with talent and speed, which creates a window for specialized vendors.

## Expansion Path

The natural path is expansion across lines of business within existing customers. A carrier that uses Basepilot for one coverage type will, if satisfied, ask whether the same agents can handle other lines — creating a land-and-expand motion where the initial deployment funds the build of the next line-of-business agent. Geographic expansion into European insurance markets (where Zurich's parent is headquartered) is a natural extension of the existing customer relationship. The longer-term platform play is a network-level data advantage: if Basepilot processes enough claims across enough carriers, it accumulates proprietary signal about claims patterns and fraud indicators that cannot be replicated by a new entrant.

## What Is Missing from Public Data

Essentially all commercial details are missing: ARR, number of active clients, claims volume processed, agent accuracy metrics, implementation timeline and cost, and competitive win rates. It is unclear whether the product is fully autonomous in claims handling or primarily decision-support requiring adjuster sign-off — a critical distinction for regulatory compliance, since many jurisdictions require human adjuster licensure for coverage decisions. The team size of two raises questions about implementation support and customer success capacity for enterprise accounts.

## Founder Interview Questions

1. Old Republic and Zurich are named in your YC profile — are these production deployments handling live claims, or pilot programs? What is the claims volume being processed monthly through Basepilot today?
2. You originally launched as a general browser automation AI employee. What specific customer signal caused you to narrow to insurance claims, and what did you learn in that pivot about what enterprise buyers actually needed?
3. How does Basepilot handle regulatory compliance for claims decisions — specifically, in jurisdictions that require a licensed adjuster to make coverage determinations, what is the human-in-the-loop design?
4. Your agents are line-of-business specific — how many lines have you built agents for today, and what is the build time for a new line from zero to production?
5. What does a typical implementation look like for a carrier the size of Old Republic — how many weeks from signed contract to first live claims, and how many people from the customer's side are required?
6. Guidewire and Duck Creek are likely already embedded in your customers' core operations. Is Basepilot reading from and writing to those systems, or operating around them? What happens when a customer switches core systems?
7. How do you measure accuracy — what is your adjuster-agreement rate on coverage decisions, and how does that compare to the adjuster-to-adjuster agreement rate on the same files?
8. Two people building for carriers at the scale of Zurich implies you have found a very specific, contained workflow to automate first. What is that workflow, and what does the expansion roadmap into broader claims handling look like?
9. What does the competitive displacement look like in each deal — are you replacing a prior vendor, augmenting existing tools, or filling a gap where nothing existed?
10. Insurance data is highly sensitive and subject to state-level regulatory oversight. How are you handling data residency, access controls, and audit logging, and have you undergone any formal security assessments with carrier customers?
