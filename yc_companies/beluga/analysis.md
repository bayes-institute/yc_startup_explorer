# Beluga — VC Analyst Investment Memo

**YC Batch:** P25 | **Location:** San Francisco, CA | **Category:** Creator Marketing / MarTech / AI
**Team:** 3 (Fernando Young, CEO; Jack Swisher, CTO) | **Founded:** 2024 | **Website:** https://www.trybeluga.ai
**Data Confidence:** Medium — website provides specific performance metrics from real client campaigns (case study with Codebuff: 200 to 1,200 DAU peak); founder backgrounds are credible and verifiable; ARR and customer count are not disclosed.

---

## Industry Reality and Underlying Pain

Creator marketing — paying YouTube creators, Instagram influencers, TikTok personalities, and podcast hosts to promote products to their audiences — has grown from a niche channel to a dominant customer acquisition path for consumer and prosumer software products. Brands spent an estimated $21 billion on influencer marketing in 2024, with the majority of that growth driven by software companies acquiring developers, prosumers, and tech enthusiasts through the specific YouTube and podcast creators those audiences trust.

The structural problem with creator marketing at scale is that it is operationally labor-intensive in ways that resist automation. A brand running creator marketing must: identify creators whose audiences match their target customer (not just by follower count but by audience demographics and behavioral intent); evaluate pricing against implied CPM and audience quality; negotiate rates with creators whose agents or management have no standardized pricing sheets; draft and review contracts with IP rights, performance guarantees, and usage terms; brief creators on key messages while allowing creative latitude; review content before publication for brand compliance; process international payments to creators with varying tax treatment; and track campaign performance by linking specific creator placements to downstream user acquisition.

Each of these steps requires a different skill set: data analysis for audience evaluation, negotiation experience for pricing, legal knowledge for contracts, creative judgment for content review, finance operations for payments, and analytical tools for attribution. A company doing creator marketing at meaningful scale needs a team of specialists — Beluga's website notes that "one of the biggest spenders in creator marketing employs 30+ people just to manage creators, and each rep can only handle around 18." This is not a talent problem; it is a structural problem where the workflow is too fragmented to be handled efficiently by generalists.

The AI opportunity in creator marketing is real but has been approached badly by most incumbents. Existing influencer marketing platforms (Grin, Aspire, CreatorIQ) provide databases for creator discovery and light CRM functionality for campaign tracking, but they do not execute the campaign on the brand's behalf — they provide tools for human operators to work faster. The gap between "software that helps humans do creator marketing" and "software that actually runs creator marketing as a managed service" is where Beluga sits.

## Why This Problem Deserves a Company Now

Three conditions converge in 2024–2026 to make managed creator marketing viable as a software product. First, AI has matured sufficiently for the most labor-intensive creator marketing tasks: audience analysis at scale, pricing benchmarking against historical CPM data, contract generation from templates, and campaign performance attribution are all tasks where LLMs and ML models can now produce reliable outputs that previously required expert human judgment. Second, the creator economy has developed enough market infrastructure — standardized rate cards, creator management agencies, payment platforms — that a third party can now navigate it programmatically without needing to establish personal relationships with every creator. Third, the total universe of software companies that should be running developer and tech creator marketing but are not doing so because of operational complexity is now large enough to constitute a real market.

Fernando Young's GTM background at Meta and HubSpot, and Jack Swisher's AI engineering background from Bubble, represent the two competencies the product requires: understanding how performance marketers think about attribution and channel efficiency (Fernando), and building the AI systems that automate the campaign operation workflow (Jack). The combination of a performance marketing expert and an AI engineer building a managed service rather than another influencer database is a differentiated approach.

## What Customers Did Before

Before Beluga, a company wanting to run creator marketing at scale had three options. The first was building an in-house creator marketing team: hire a creator partnerships manager, a contracts specialist, a performance analyst, and eventually a full team as the channel grew. The cost is high, the ramp time is long (6–12 months to build expertise and creator relationships), and the headcount does not scale down when campaigns pause. The second option was engaging an influencer marketing agency: agencies provide the expertise but charge fees of 15–25% of managed spend plus retainer fees, and they rarely provide the attribution transparency that performance marketers demand. The third option was using self-serve platforms like Grin or AspireIQ for database access and then managing the operations manually — which preserves control but requires the in-house expertise the company likely doesn't have.

Beluga's case study on Codebuff (the AI coding tool) is instructive: the company needed developer awareness at a product relaunch and used Beluga to match the launch with YouTube creators that developers watch for AI coding tool reviews. The result — 200 to 1,200 DAU peak — demonstrates that the managed service can deliver the same performance outcome that an in-house team would achieve, at a fraction of the operational complexity.

## Product Mechanics

Beluga operates as a fully managed creator marketing service — not a SaaS platform that customers self-operate. The workflow is: the brand shares their goals (target audience, budget, desired conversion event); Beluga handles sourcing and vetting creators (audience fit scoring against the target category), pricing and negotiation (modeling implied CPM and benchmarking offers against market rates), contracts and content review (standardized contract templates with brand-specific terms, content brief creation and draft review), creator payments (handling international creator payments with tax documentation), and performance tracking (unique tracking links per creator, real-time dashboard showing clicks and signups per creator).

The AI components are embedded throughout this workflow rather than being a standalone feature. Audience fit scoring uses ML classification of creator audience demographics and content categories. Pricing benchmarking uses a database of historical CPM rates to evaluate whether each creator's ask is fair. Contract generation uses LLM-based document assembly from standardized templates. Attribution tracking uses first-party link data rather than probabilistic attribution models.

The key product insight is the positioning as "creator marketing that scales like paid ads." Performance marketing (paid social, search) is a channel that scales linearly with budget — a company can increase spend by 10x and reach 10x the audience without proportional headcount growth. Creator marketing at most companies does not scale this way: increasing campaign volume requires proportional increases in creator partnerships headcount. Beluga's managed service model breaks this coupling.

## Key Wedge and Differentiation

The managed service model — as opposed to SaaS tooling — is both the wedge and the defensibility mechanism. Creator marketing has network effects built into it: every campaign Beluga runs increases their database of creator performance data, pricing benchmarks, and audience quality signals. A company with 100 campaigns of data can evaluate creator pricing better than a company with 10. This data advantage compounds over time in ways that a generic platform with users doing their own research cannot.

The attribution capability ("$100k+ saved in creator rate negotiations"; "every creator gets a unique link") addresses the specific objection that has historically prevented performance marketers from scaling creator marketing: it is unmeasurable compared to paid social. By building attribution into the managed service from the start, Beluga speaks the language of performance marketing rather than brand marketing — a buyer universe that makes capital allocation decisions on measurable ROI, not reach metrics.

## Customer Profile

The primary Beluga customer is a growth-stage B2B or developer-focused company (seed through Series F, per the case studies) that has a clear target audience accessible via creator content — developers via YouTube coding channels, finance professionals via podcast content, gamers via streaming platforms. The buyer is typically a VP of Marketing or Growth, or at early-stage companies a technical co-founder managing marketing directly. The person signing the contract cares about measurable CAC reduction and scalable acquisition — not brand awareness.

The case studies on the website (a YC startup and a Series F company are both mentioned as clients) suggest Beluga is already serving a range across startup stages, which reduces concentration risk relative to serving only early-stage companies.

## Business Model and Pricing

Beluga's business model is almost certainly a managed service fee structure: a percentage of managed creator spend, a retainer fee for ongoing management, or a blended model combining both. (Inference — no pricing is publicly disclosed.) This is standard for managed marketing services; agencies in the creator marketing space typically charge 15–20% of managed spend plus a management fee. For a startup spending $50,000/month on creator marketing, a 15% management fee represents $7,500/month in Beluga revenue.

The $100k+ saved in creator rate negotiations claim is a useful signal: if Beluga is negotiating better rates than customers would get directly, the management fee can be partially offset by savings on creator costs, making the total cost of using Beluga potentially lower than self-managing.

## Competitive Landscape

The creator marketing space has multiple layers of competition. Traditional influencer marketing agencies (Whalar, Influential, Open Influence) provide the managed service model but without AI-driven efficiency or the performance attribution rigor. SaaS platforms (Grin, Aspire, CreatorIQ, Later Influence) provide the database and workflow tooling but require in-house operators. Newer AI-native competitors (Archive, Captiv8, Tagger) are adding AI features to existing platform models. None of the established players focuses specifically on the tech/developer audience segment that YC startups and Series-stage tech companies serve.

Beluga's positioning in the tech startup ecosystem is a specific niche choice: startups are a concentrated customer group with similar creator audiences (developers, tech enthusiasts), similar attribution requirements (measurable signup-level tracking), and similar buying behaviors (founder-led decisions, fast sales cycles). Serving this niche well creates a reference customer flywheel within the startup ecosystem.

## Expansion Path

The natural expansion from tech startup creator marketing is into adjacent verticals with similar characteristics: gaming companies marketing to gamer audiences, fintech companies marketing to personal finance audiences, health tech companies marketing to wellness content audiences. Each vertical has a distinct creator ecosystem, but the underlying managed service infrastructure (sourcing, negotiation, contracts, payments, attribution) transfers across verticals.

A second expansion path is upmarket: as Beluga builds creator relationship infrastructure and performance data, they can serve enterprise marketing budgets that are orders of magnitude larger than startup spending. The operational infrastructure required to run a $5M/month creator marketing program is the same as for a $50K/month program — scaling revenue without proportional cost scaling is the SaaS-like unit economics goal.

## What Is Missing from Public Data

Total managed creator spend, ARR, and customer count are not disclosed. The specific pricing model (percentage of spend, retainer, or hybrid) is not published. The number of creators in the network and their geographic and platform distribution are not specified. The team composition beyond the two co-founders is not described. Customer churn rate and repeat campaign rate — the key retention metrics for a managed service business — are not available.

## Founder Interview Questions

1. What is your current ARR or monthly managed spend, and how many active client campaigns are running at any given time?

2. The Codebuff case study (200 to 1,200 DAU) is a compelling reference — how repeatable is that result, and what percentage of campaigns achieve similar performance multiples?

3. What is your pricing model — percentage of managed spend, monthly retainer, or per-placement fee — and what is the typical contract value for a client?

4. The $100k+ saved in creator rate negotiations is a strong proof point — how do you build and maintain the pricing database that powers those negotiations, and how does the data advantage compound over time?

5. Who is the primary buyer at client companies — marketing leads, growth leads, or technical founders — and what does the sales cycle look like from first contact to first campaign launch?

6. How do you handle the content review step: is it human review, AI review, or a combination, and what is your error rate on content that needs revision before publication?

7. You currently focus on tech companies and developer tools — is that a deliberate niche strategy, and what would need to be true to expand into adjacent verticals like gaming or fintech?

8. Creator marketing has attribution challenges that paid social does not — how do you handle multi-touch attribution when a user might see three creator posts before signing up, and how do you report this to clients?

9. What is the human-to-campaign ratio at Beluga today — how many concurrent campaigns can a single team member manage — and how does AI help you achieve better leverage than a traditional agency?

10. Given that the managed service model requires operational trust from clients, how are you thinking about building the client relationship infrastructure (account management, reporting cadence, escalation processes) as you scale?
