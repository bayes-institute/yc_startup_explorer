# Veles – Investment Memo

**Batch:** W24 (Winter 2024)
**Stage:** Seed
**Location:** Santa Barbara, CA
**Team Size:** 5
**Website:** http://www.getveles.com
**YC URL:** https://www.ycombinator.com/companies/veles
**Primary Partner:** Brad Flora

---

## 1. Industry Reality and Underlying Pain

Configure-Price-Quote (CPQ) software exists at the intersection of the two most painful moments in any B2B sales process: building a custom quote and getting it approved. For the first decade of SaaS growth, this problem was solved by enterprise CPQ platforms — Salesforce CPQ, Conga, DealHub, Apttus — that were designed for the large enterprise with a dedicated RevOps team, a CPQ administrator, and a six-figure implementation budget. These tools are powerful but operationally heavy: they take months to configure, require specialized knowledge to maintain, and reflect a world where the complexity of custom quoting was a problem only large organizations had.

The structural change in the market is that mid-market and scaling B2B SaaS companies now have the same complexity — custom terms, multi-year contracts, ramp schedules, volume pricing, usage tiers, conditional discounts — but without the RevOps infrastructure to manage it. A Series B SaaS company with 30 reps and a deal desk of one person cannot run Salesforce CPQ effectively. They fall back on spreadsheets, ad-hoc Slack channels, email threads, and manual CRM updates. The result is slow quote cycles, inconsistent pricing, discount leakage, and deals that die waiting for approvals from people who are unreachable.

The problem is not that CPQ software does not exist — it is that the existing solutions were not designed for the organizational context in which most of the growth in enterprise SaaS is actually happening.

## 2. Why This Problem Deserves a Company Now

Three converging trends create the opening. First, the rise of AI agents makes the actual quoting workflow automatable in a way it never was before: if a call transcript can be ingested and the right quote constructed from it with minimal human intervention, the entire bottleneck of manual quote assembly disappears. Second, the category of "MCP-native" tooling (Model Context Protocol, introduced by Anthropic) creates a new class of software infrastructure where AI agents can call tools in a standardized way — Veles's claim to be "MCP-native" positions it as infrastructure for the AI-augmented sales stack rather than just another SaaS point tool. Third, the fragmentation of the sales tech stack (Gong for call intelligence, Salesforce/HubSpot for CRM, Slack for communication) creates a need for a layer that connects these systems in a quoting-specific workflow, and Veles has built exactly that connective tissue.

The founders' background is particularly germane: Simon Ooley was inside Procore (one of the most admired enterprise SaaS go-to-market operations) and experienced the CPQ pain from the buyer side. Patrick Koperwas was an early employee at both Procore and Tegus — he has seen the data and analytical side of enterprise sales operations. This is not a team that theorized the problem from the outside.

## 3. What Customers Did Before

The letter on Veles's website is unusually honest about the status quo: a founder closes first deals on handshakes and Stripe links, then a customer wants a ramp-up, custom terms, or annual billing — and suddenly they are duct-taping spreadsheets to their CRM. That is an accurate description of how most scaling B2B SaaS companies operate.

The specific workflow before Veles looked like this: a rep finishes a discovery call and opens a spreadsheet template that a RevOps person built six months ago and has not been updated since. They try to fill in the right discount based on a pricing guide that lives in a Google Sheet that may or may not be current. They message the deal desk on Slack to ask if a 22% discount is acceptable. The deal desk person responds two days later. The rep generates a PDF quote from the spreadsheet, emails it to the customer, and manually updates Salesforce with the quote details. The approval trail lives entirely in Slack messages. Two weeks later, nobody can reconstruct the approval chain for an audit. This process describes how the mid-market CPQ problem has been "solved" at thousands of companies.

## 4. Product Mechanics

Veles operates in four sequential steps that mirror the actual sales motion. First, the system ingests a call transcript automatically when a sales call concludes (via Gong or similar integrations). Second, an agent reads the transcript against deal stage and intent signals — it checks whether pricing was discussed, whether the buyer asked for a proposal, and whether a quote already exists in the CRM for this deal. Third, if a quote is warranted, the agent constructs one using the company's pricing book, discount guardrails, and packaging rules — the system pulls the relevant products, applies the right pricing logic, and generates a structured quote. Fourth, the quote is delivered to the rep's Slack channel or CRM record for review before sending.

The approval layer is equally automated: rules set once by RevOps determine which discounts auto-approve (Veles claims 73% of approvals across their customer base auto-resolve), which route to the direct manager, and which require deal desk or legal involvement. Approvers receive the request in Slack, Teams, or email with a one-click approval mechanism, and approval status syncs back to the Salesforce opportunity automatically. The CRM integration (Salesforce and HubSpot) is a same-day self-service setup, which is a direct contrast to legacy CPQ implementations.

## 5. Key Wedge and Differentiation

Veles's primary wedge is the agent-native quoting loop: the system does not just manage the quoting process, it initiates and constructs the quote from raw call intelligence with minimal rep involvement. This is categorically different from existing CPQ tools, which require a human to open the tool, select the right products, and build the quote. The "call to quote in four steps" workflow reduces the manual component to a final review before sending.

The MCP-native positioning is a strategic bet on where the sales tech stack is heading — if AI agents become the primary orchestrators of sales workflows, a tool built to be called by agents (rather than by humans) has a structural advantage over legacy CPQ systems that assume human-initiated actions.

The secondary wedge is the zero-implementation-cost setup: RevOps leaders can deploy Veles over a long lunch without an implementation partner, which eliminates the primary objection to switching CPQ systems. This dramatically lowers the cost of customer acquisition for deals where the incumbent CPQ vendor is extracting value primarily through switching costs.

## 6. Customer Profile

Veles's stated customer base includes 4,000+ AEs and RevOps leaders at companies like Procore (the most prominent reference), Maybern, Euna Solutions, XOi, and Orca. This is a mix of mid-market B2B SaaS companies with deal complexity (Procore is a public company, which is an unusual and impressive reference for a seed-stage CPQ tool) and smaller companies where the CPQ problem is acute but the implementation budget is constrained.

The champion persona within each account is the RevOps lead or head of sales operations — someone who owns the quoting infrastructure and experiences the daily friction of the current process. A secondary champion is the VP of Sales, who cares about deal velocity and discount discipline. Both champions exist in the target company size range ($10M-$200M ARR, 10-100 reps), which is the classic mid-market SaaS segment.

The Procore reference is particularly notable: Procore is a sophisticated buyer with mature RevOps infrastructure, which suggests Veles is not just a "good enough for now" solution but is genuinely competitive on features that enterprise-adjacent companies require.

## 7. Business Model and Pricing

Veles uses a freemium model (free for founders just getting started) with pricing that scales with the number of active contracts managed. The self-described philosophy is "we only grow when you do," which aligns incentives well and reduces the initial objection to adoption. The slider-based pricing estimator on the pricing page suggests usage-based pricing rather than pure per-seat pricing, which is consistent with the "active contracts" metric.

The implications for unit economics are positive in expansion-revenue scenarios but require careful attention to gross margin: if the pricing model is volume-based and usage scales linearly with compute costs (agent inference per quote, approval routing logic, CRM sync calls), the margin structure depends on how efficiently the underlying AI inference is priced. At early stages, the freemium tier creates adoption inertia, but the upgrade threshold needs to be calibrated carefully to avoid trapping high-usage companies on the free tier.

## 8. Competitive Landscape

The CPQ landscape is stratified. At the enterprise end: Salesforce CPQ (now Revenue Cloud), Conga, DealHub, Apttus, and Oracle CPQ — all expensive, complex, and implementation-heavy. At the modern mid-market end: DealHub (also targeting mid-market with a lighter setup), Pricefx (manufacturing-focused), Zuora (subscription-billing focused), and HubSpot Quotes (basic, native to HubSpot). In the AI-native layer: several early-stage tools are emerging, and Gong itself has introduced quoting features in its revenue intelligence platform.

The most important competitive dynamic is with Salesforce CPQ — many of Veles's target customers are already Salesforce users who have been through or considered Salesforce CPQ. Veles's positioning as a complement to Salesforce (it syncs to Salesforce opportunities but does not try to replace Salesforce) rather than a replacement is smart: it avoids the "rip and replace" objection and can live alongside existing CRM investments.

## 9. Expansion Path

Several expansion vectors are visible. First, the contract execution layer: Veles's current positioning ends at "drop the quote in the rep's Slack" and mentions Stripe integration for signed contracts, but the gap between approved quote and executed contract (DocuSign, native e-signature, contract management) is a natural expansion. Second, pricing experimentation infrastructure: the Gong integration creates a closed loop between pricing experiments and sales conversation outcomes, which could power a "pricing analytics" layer where RevOps can test pricing structures with real deal outcome data. Third, international expansion: CPQ complexity does not decrease outside the US, and the mid-market SaaS segment is global. Fourth, vertical deepening into professional services, SaaS with usage-based components, and product-led growth companies that have a mix of self-serve and sales-assisted revenue.

The product's MCP-native architecture also positions it well as an agent-callable tool in a broader AI sales agent ecosystem — as companies build internal AI sales agents, Veles's pricing intelligence and approval engine could become an API-first product rather than just a UI-first product.

## 10. What Is Missing from Public Data

Key missing information includes: (a) current ARR and growth rate — with 4,000+ AEs as users, the user count is impressive but the revenue concentration around Procore is unclear; (b) whether the Procore deployment is an enterprise contract or a departmental adoption, which affects ACV interpretation; (c) the average contract value and payback period — "scales with active contracts" is descriptive but not specific; (d) churn and net dollar retention — CPQ is a sticky product if the rules and pricing books are deeply embedded, but stickiness depends on implementation depth; (e) how the "73% auto-approve" statistic was calculated and whether it holds across all customer types or just specific configurations; (f) the competitive win/loss rate specifically against DealHub, which is the most direct mid-market competitor.

The pricing page's slider-based estimator is deliberately opaque — "volume discounts kick in automatically" without any anchoring data point makes it impossible to estimate customer lifetime value or ACV from public information.

## 11. Founder Interview Questions

1. Procore is your marquee customer reference and both founders have direct Procore experience — how did the Procore relationship originate, and is Procore's adoption company-wide or within a specific business unit? What is the ACV of that relationship, and how are you avoiding over-reliance on a single marquee customer for your credibility narrative?

2. Your "73% of approvals auto-resolve" statistic is striking — how was that measured, across which customer segments, and what does the remaining 27% that requires human intervention look like in terms of time-to-resolution?

3. You claim MCP-native architecture — can you explain specifically what that means in your product today, and how it changes the integration pattern with other sales tools? Are there production customers using Veles through an AI agent calling it as an MCP tool, or is this primarily a forward-looking positioning?

4. The competitive gap you are filling is between "founder closes deals on Stripe links" and "enterprise deploys Salesforce CPQ" — as your customers grow and eventually need to adopt Salesforce CPQ or DealHub for enterprise procurement compliance, what is your retention strategy to prevent churn at the natural upgrade threshold?

5. DealHub is also targeting mid-market with a lighter-weight CPQ offering — what is your specific competitive positioning against them, and have you had head-to-head evaluations? Where does Veles win and lose?

6. Your pricing model scales with active contracts — what is the average number of active contracts per customer, what does a typical customer's monthly bill look like at the free vs. paid threshold, and what is your current average ACV?

7. The agent-driven "call to quote" workflow depends on Gong integration for transcript ingestion — how does the workflow function for customers who use other call intelligence tools (Chorus, Otter, or native Zoom recording), and what percentage of your customer base is Gong-dependent?

8. Simon reads every customer email himself — what are the two or three most common requests or objections you hear from customers that are not yet addressed in the product, and how are you prioritizing them?

9. You have 5 people and are managing 4,000+ AE users across multiple enterprise accounts — what is your customer success model, and how are you maintaining implementation quality and customer satisfaction without a large CS team?

10. The free-for-founders tier is a deliberate growth motion — what is your conversion rate from free to paid, and what event or threshold most reliably predicts that a free user will convert?
