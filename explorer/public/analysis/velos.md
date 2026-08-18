# Velos – Investment Memo

**Batch:** W23 (Winter 2023)
**Stage:** Seed
**Location:** San Francisco
**Team Size:** 3
**Website:** https://www.tryvelos.com
**YC URL:** https://www.ycombinator.com/companies/velos
**Primary Partner:** Nicolas Dessaigne

---

## 1. Industry Reality and Underlying Pain

Commercial insurance — the segment covering P&C carriers, wholesalers, and managing general agents (MGAs) — is among the most document-intensive, operationally complex, and labor-dependent industries in financial services. The back-office operations of a mid-size carrier or MGA involve dozens of processes that have changed little in decades: bordereaux processing (the aggregated account-level reports that MGAs submit to carriers), policy checking and servicing, premium reconciliation, FNOL (First Notice of Loss) intake, statutory filings, billing and invoicing, and month-end close. Each of these processes involves extracting structured data from semi-structured or unstructured documents — PDFs, Excel files, fax transmissions, and proprietary system exports — applying rule-based logic to classify and route that data, and generating standardized outputs for internal systems or regulatory reporting.

For decades, the solution to this operational complexity was outsourcing to Business Process Outsourcing (BPO) providers, predominantly offshore teams in India, the Philippines, and Eastern Europe. BPO arrangements gave carriers and MGAs a way to handle volume spikes without growing headcount, but at significant cost and with persistent quality and control issues. The BPO model is inherently capacity-constrained: it scales with humans, not software.

The pain is acute at several levels simultaneously. BPO costs are rising as wage arbitrage narrows. Quality control requires its own overhead (QA teams, re-work cycles, exception handling). The turnaround time on BPO processes is measured in days or weeks, not hours, which slows down policy issuance and creates cash flow delays. And critically, BPO providers have repeatedly overpromised on AI-augmented capabilities — 75% of companies report that their BPO's AI efforts fell short — leaving operators skeptical but increasingly desperate for a credible alternative.

## 2. Why This Problem Deserves a Company Now

The specific combination of capabilities that makes Velos's approach viable has only recently emerged. Traditional Robotic Process Automation (RPA) tools like UiPath and Automation Anywhere have been applied to insurance back-office for years, but they break on the inherent variability in insurance documents: a bordereaux from one MGA looks different from another's, policy documents vary across admitted and non-admitted markets, and exception handling in RPA requires manual programming of every edge case. The result is that RPA deployments in insurance operations require large teams of developers and maintenance engineers to stay functional — which does not actually reduce headcount, it just recomposes it.

Modern machine learning, specifically document understanding models (LayoutLM variants, vision-language models) combined with LLM-based reasoning for exception handling, now makes it possible to build automations that are genuinely tolerant of document variability without requiring an enumerated exception library. Velos's pitch — "unlike traditional RPA platforms like UiPath, Velos automations use machine learning to reliably handle ambiguities" — is technically credible in a way it was not two years ago.

The founder background is directly relevant: the team includes a former P&C insurance data scientist and a distributed systems PhD engineer. The insurance domain expertise is a genuine moat for early market entry and product credibility.

## 3. What Customers Did Before

The status quo was BPO dependency or internal headcount. A typical carrier or MGA handling bordereaux processing employed either an offshore team (2-10 people per complex process) or a small internal operations team that spent 60-80% of their time on manual data extraction and entry. The MRI case study on Velos's website illustrates the pre-Velos reality: a municipal consulting firm was spending 50+ hours per month on month-end reconciliation, performed manually across dozens of client files. At a blended cost of $40-80/hour for internal operations staff, that represents $24,000-$48,000 per year in direct labor cost on a single process — before accounting for error rates and rework.

For insurance specifically, bordereaux processing is even more complex: MGAs typically submit bordereaux monthly in Excel or PDF formats that vary significantly across accounts, and the carrier's operations team must ingest, validate, and reconcile these against internal policy systems. An MGA with 500 policies per month might generate a bordereaux process that takes 20-40 person-hours to complete manually, repeated monthly, with peak loads at quarter-end.

## 4. Product Mechanics

Velos builds "AI workers" — automated workflows that are trained on a company's specific documents and rules, then deployed to run the target process end to end. The system ingests the relevant documents (bordereaux files, policy documents, invoices, loss reports), applies ML-based extraction to pull the relevant structured data, applies the company's business rules to validate and route the data, and generates the required outputs (reconciled records, exception reports, regulatory filings). The key architectural claim is that the automations use machine learning to reliably handle ambiguities — meaning the system does not fail when it encounters a document format it has not seen before, but instead applies learned reasoning to interpret it correctly.

The product delivery model appears to be outcome-based and managed: Velos builds and configures the automations for each customer rather than offering a self-serve platform. This is appropriate for the early market but raises questions about scalability and gross margin as the company grows. The "AI that follows your rules" framing emphasizes compliance and auditability — critical requirements in regulated industries where an automation cannot make decisions that violate underwriting guidelines or regulatory constraints.

## 5. Key Wedge and Differentiation

Velos's wedge into the market is via the commercial insurance vertical, where the combination of document complexity, regulatory scrutiny, and BPO dissatisfaction creates concentrated pain and willingness to pay. By targeting carriers, wholesalers, and MGAs specifically, Velos can build deep product specialization around insurance-specific document formats (ISO policy forms, ACORD certificates, Lloyd's slip formats, state filings) that a horizontal automation platform would require significant customization to handle.

The differentiation from traditional RPA is technical: ML-based document understanding vs. template-based extraction, which means Velos automations do not break when a document format changes or a new source is added. The differentiation from offshore BPO is economic and operational: software is cheaper per unit at scale, faster in execution, and generates a complete audit trail that BPO manual processes do not.

The differentiation from emerging AI automation platforms (Zapier AI, Make, UiPath's AI extensions) is domain depth: Velos's team understands the specific data structures, exception types, and regulatory requirements of P&C insurance in a way that a general-purpose automation platform cannot replicate quickly.

## 6. Customer Profile

Velos targets three customer segments within commercial insurance: carriers (primary market for bordereaux, policy checking, FNOL), wholesalers and MGAs (bordereaux submission on the outbound side, premium reconciliation), and the secondary market of financial services and professional services firms (private equity operations, fractional CFOs) who have manual data aggregation workflows. The website explicitly calls out MRI, a municipal consulting firm, as a case study — suggesting willingness to serve adjacent verticals even as the primary focus remains insurance.

The champion within each account is the VP of Operations or Head of Insurance Operations — someone who owns the BPO relationship, knows its costs and failure modes intimately, and has the authority to pilot an alternative. The IT organization is typically not the buyer for this type of automation, which reduces the procurement complexity relative to enterprise software deals. Deal size is likely $50K-$250K ARR for mid-size carriers and MGAs, with larger carriers potentially representing $500K+ ARR as process scope expands.

## 7. Business Model and Pricing

Pricing details are not publicly disclosed. The delivery model (building and configuring automations rather than offering a self-serve platform) suggests a combination of implementation fees (or managed services fees) plus ongoing SaaS-equivalent subscription for the running automations. An outcome-based component — pricing per document processed or per hour of labor replaced — would align incentives and create a natural growth lever as customer volume increases.

The key gross margin risk is the labor intensity of the implementation phase: if each new customer requires 4-8 weeks of professional services work to configure and validate the automations, the gross margin profile looks more like a services business (30-50% gross margin) than a software business (70-80%), at least in early growth stages. The long-term margin expansion hypothesis requires the implementation process to become increasingly systematized and abbreviated as Velos builds pre-built modules for common insurance workflows.

## 8. Competitive Landscape

Velos operates in a space with multiple layers of competition. In the RPA layer: UiPath, Automation Anywhere, and Blue Prism are established players with large enterprise deployments but known brittleness on document variability. In the AI document processing layer: Hyperscience, Indico, and Instabase offer ML-based document extraction with insurance-specific configurations. In the insurance-specific operations layer: insurer-focused platforms like Majesco, Guidewire (which has its own automation layer), and Duck Creek provide comprehensive insurance platform solutions that include operational workflow tools.

The most direct competitive pressure comes from AI-enhanced BPO offerings — several BPO providers are aggressively integrating AI tools into their service delivery, which could reduce the cost gap between BPO and Velos's approach. The risk is that BPOs with scale and existing client relationships can close the quality gap faster than Velos can build enterprise sales capacity.

The emerging category of AI agent platforms (Relay.app, Lindy, Sierra) are also moving toward industry-specific automation but lack the deep insurance domain knowledge that Velos has built.

## 9. Expansion Path

The natural expansion paths are both vertical and process-adjacent. Within insurance: Velos is currently focused on carriers, MGAs, and wholesalers, but the admitted market (state-regulated carriers with statutory filing requirements) and the Lloyd's market (with its own documentation standards) both represent significant additional TAM with acute document processing pain. Across processes: bordereaux and month-end close are the stated entry points, but loss reserving (IBNR calculations), claims handling documentation, reinsurance bordereau, and compliance reporting are all adjacent processes with comparable complexity.

Beyond insurance, the financial services adjacency (private equity operations, fund accounting, loan servicing, mortgage back-office) represents a large expansion market where the same ML-based document understanding capability applies to different document types. The MRI case study signals that Velos is already pursuing this adjacent market.

A productized platform — where insurance operators can configure and deploy their own automations without Velos professional services — would be a significant expansion of addressable market and the key lever for gross margin improvement.

## 10. What Is Missing from Public Data

The public information on Velos is thin. Key missing data includes: (a) founder identities — the website references "a former P&C insurance data scientist and a distributed systems PhD engineer" but the YC database shows no founder information in the company record, which is unusual and possibly indicates a stealth posture; (b) current customer count and ARR — the MRI case study and the carrier/MGA targeting are clear, but no customer count or revenue figures are available; (c) the technical architecture in detail — specifically how the ML models are trained, whether they use proprietary training data or fine-tuned open models, and how the system handles novel document formats in production; (d) the current implementation timeline and professional services intensity per customer; (e) whether the company has moved beyond insurance into other verticals in any material way; (f) any information about capital raised beyond the YC batch. The 3-person team size is an important constraint — it suggests the company is still very early, possibly pre-product-market-fit in a rigorous sense.

## 11. Founder Interview Questions

1. Your website references founding by "a former P&C insurance data scientist and a distributed systems PhD engineer" but your YC profile lists no founders — can you describe your backgrounds and how the insurance domain expertise in your team specifically shapes your product decisions and customer conversations?

2. The core technical claim is that your ML-based automations handle document variability better than RPA — can you describe a specific real customer scenario where your system encountered a novel document format and processed it correctly without retraining, and how the system's performance is measured against ground truth?

3. BPO providers are aggressively marketing AI-augmented services — what is your specific pitch to a carrier or MGA operations VP who is considering an AI upgrade to their existing BPO relationship rather than switching to a software-first approach?

4. The MRI case study involves municipal consulting, not insurance — how much of your current revenue comes from insurance specifically versus adjacent verticals, and is that mix intentional or opportunistic?

5. Your current team is 3 people — what does the implementation and onboarding process look like for a new customer, and how many customers can you serve simultaneously given the current headcount?

6. Bordereaux processing is your stated entry point for insurance — what is the typical volume of bordereaux transactions per customer per month, and how does your pricing structure reflect that volume?

7. Traditional RPA players like UiPath have heavily marketed AI-enhanced versions of their platforms — for a carrier that already has a UiPath deployment, what is your specific technical argument for why Velos handles document ambiguity better, and do you have benchmark data to support that claim?

8. The insurance industry has specific regulatory requirements around data residency, MNPI handling, and audit trails — how does your technical architecture address SOC 2 compliance, data encryption in transit and at rest, and the audit trail requirements that insurance regulators impose?

9. Your YC profile shows an earlier launch under the name "GradientJ" for GPT-3 application management — how did you get from that general LLM application platform to the specific focus on insurance back-office automation, and what did you learn in that pivot that shaped your current approach?

10. The "AI that follows your rules" framing is central to your pitch — what happens in practice when the AI makes an error (misclassifies a document, extracts the wrong premium amount), how does the customer detect and correct it, and who bears the financial liability for processing errors?
