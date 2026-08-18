# Avina — VC Analyst Investment Memo

**YC Batch:** S22 (Summer 2022) | **Location:** New York City, NY | **Category:** B2B Sales / GTM Intelligence / AI Agents
**Team:** 5 | **Founded:** 2022 | **Website:** avina.io
**Data Confidence:** High — website fully crawled with detailed feature descriptions, pricing page, and integrations page

---

## Industry Reality and Underlying Pain

B2B sales teams spend an extraordinary amount of time and money on outbound prospecting that reaches the wrong people at the wrong time. The fundamental problem is intent mismatch: a sales rep sending cold emails to a list of ICP-fit companies does not know which of those companies are actually in the market for their product right now. Without that knowledge, outbound is essentially random sampling — some percentage of targets happen to be in-market and respond, but the majority ignore the outreach because it is not relevant to their current priorities. The industry average cold email reply rate is approximately 2 to 4 percent, which means that 96 to 98 percent of outreach effort produces no result.

The concept of "warm outbound" — reaching out to prospects who have shown some form of buying intent — has existed as a best practice for years, but executing it at scale has been operationally impossible. The signals that indicate buying intent are scattered across many data sources: a prospect visits your website, joins a competitor's LinkedIn group, posts about a problem your product solves, changes jobs and takes their previous vendor relationship with them, or starts hiring for roles that suggest they are building in your category. Monitoring all of these signals manually for a large target account list is not feasible for any sales team.

The prior generation of intent data tools (Bombora, G2 Intent, TechTarget) attempted to solve this by aggregating third-party content consumption signals — tracking which companies have employees reading content on topics related to your product category across a network of B2B media sites. These tools provide industry-level intent signals ("Company X has employees reading content about CRM software") but lack the specificity and real-time responsiveness that sales teams need for meaningful prioritization. A signal that a company is generally interested in CRM software does not tell a sales rep when to call, what to say, or who to contact.

## Why This Problem Deserves a Company Now

The timing for Avina is driven by the convergence of three capabilities that have matured simultaneously. First, AI language models can now read web content, job postings, LinkedIn profiles, news articles, and social media posts and extract meaningful signals from natural language at scale — identifying a "company just launched a new product" signal or a "company is hiring aggressively in their data team" signal without requiring pre-defined rule matching. Second, web data aggregation infrastructure has matured to the point where real-time monitoring across the entire web is economically feasible for a startup. Third, the buyer psychology around AI-powered sales tools has shifted from skepticism to urgency — sales teams that did not adopt AI tools in 2023-2024 are now watching competitors outperform them and are actively looking for solutions.

Avina specifically positions against the limitations of prior intent data tools by offering custom AI signals — letting sales teams describe buying behavior in plain language (for example: "company recently switched their core software platform") and having Avina's AI build a custom signal that detects that behavior across the web. This capability is only possible with modern LLMs and represents a genuine advance over rule-based signal matching.

The founder history is relevant: both Vivek Sudarsan and Mike Wang previously built Bowtie, an AI receptionist company that was acquired by Mindbody. This is directly relevant evidence of their ability to build AI-powered communication products and execute to acquisition, though the domain shift from AI receptionist to GTM signals is significant.

## What Customers Did Before

Before tools like Avina, B2B sales teams managed their outbound prospecting through a combination of manual research and basic automation. Sales reps would build prospect lists using ZoomInfo or Apollo.io for contact data, use LinkedIn Sales Navigator to monitor account activity, manually check a company's website and news for events, and use Google Alerts for name-based news monitoring. This process is extremely time-consuming — a thorough manual research process for a target account might take 30 to 60 minutes per account — and does not scale to the number of accounts a typical sales team needs to monitor.

The prior generation of intent data tools added a layer of third-party intent signals (Bombora, G2) but required manual interpretation and had significant latency — signals arrived weekly or monthly rather than in real time. Sales engagement platforms (Outreach, Salesloft) automated the email and call sequencing but did not help with the prior step of identifying which accounts were worth sequencing.

The combination of signals + enrichment + automated outreach that Avina integrates into a single platform required, before Avina, four to six separate tools: an intent data provider, a contact enrichment tool, a visitor identification tool, a CRM, a sales engagement platform, and manual research by the sales rep. The integration tax across these tools — keeping data synchronized, managing credits and limits across vendors, ensuring signals flow into the right sequences in the right timing — was itself a significant operational burden.

## Product Mechanics

Avina's platform operates across four stages: Find, Enrich, Reach, and Sync. 

The Find stage monitors buying signals across multiple sources simultaneously. The platform tracks website visitors (through an X-Ray Pixel that combines multiple identification providers — RB2B, Vector, Clearbit — into a single pixel), job postings and hiring surges, champion moves (when a decision maker at a customer moves to a new company), social engagement, ad interactions, and open web signals via AI-powered monitoring. The custom AI signal capability — where a user describes a buying behavior in plain language and Avina's AI builds a custom detection system — is the most differentiated feature in this stage. Signals are described as refreshing daily.

The Enrich stage applies ICP filtering (automatically removing companies that do not match the ideal customer profile on industry, size, geography) and AI account scoring that ranks accounts by signal strength, company fit, and historical engagement. Contact enrichment uses waterfall enrichment — cascading through multiple data providers to find the highest-quality email addresses and phone numbers for target contacts. The first contact enrichment is included; additional enrichment costs 1 credit from the plan's monthly credit pool.

The Reach stage automates outreach triggered by signal events. When a prospect visits the pricing page or posts about a relevant problem, Avina can automatically enroll them in a personalized email sequence in the user's sales engagement tool, add them to a LinkedIn ad audience, or create a CRM task for a sales rep to call. The automation removes the latency between signal detection and outreach — from days to seconds.

The Sync stage pushes enriched contacts, signals, and account scores back into CRM and sales engagement tools with bidirectional sync. The integrations page confirms live integrations with Salesforce, HubSpot, Apollo, Attio, Outreach, SalesLoft, Close, Instantly, Lemlist, and LinkedIn.

Pricing uses a credit system where each signal detected costs 1 credit, tech stack signals cost 2 credits, custom AI signals cost 2 credits, and additional contact enrichments cost 1 credit. Plans are tiered from Starter through Growth. The Agentcy tier at $2,500 per month is a fully managed white-glove service where Avina's team runs the entire signal-to-pipeline motion on behalf of the customer.

## Key Wedge and Differentiation

The key wedge is the custom AI signal capability combined with the breadth of signal sources unified in a single platform. Bombora and G2 provide a fixed menu of intent signals; Avina lets customers define their own. This is a fundamentally different product philosophy — rather than telling customers what buying intent looks like, Avina lets each customer define it based on their specific ICP and sales motion.

The X-Ray Pixel that combines multiple website visitor identification providers is also a meaningful differentiator. Most B2B companies use either RB2B or Clearbit for visitor identification; Avina's unified pixel provides better coverage and match rates than any single provider by cascading through multiple identification approaches.

The Agentcy managed service tier is strategically important. It creates a higher-revenue, lower-churn customer relationship for sophisticated buyers who want outcomes rather than software, and it positions Avina as a partner rather than a tool — a positioning that is harder to displace once established.

## Customer Profile

The buyer is the VP of Sales, VP of Marketing, or Head of Revenue Operations at a B2B SaaS company with an established sales team (10 to 200 reps). The user is the individual sales rep who benefits from warm leads and automated outreach, and the RevOps or sales operations person who manages the tool configuration and integrations. The buying conversation centers on pipeline attribution — how much incremental pipeline does Avina generate, and at what cost per opportunity, relative to the current cold outreach stack.

The Agentcy tier targets a different buyer — the startup founder or small sales team that wants the outcomes of a sophisticated GTM operation without building the internal expertise to run it.

## Business Model and Pricing

Credit-based monthly plans ranging from Starter through Growth, with the Agentcy managed service at $2,500 per month. The credit model aligns revenue with usage, which is appropriate given the variable volume of signals across customers. The 7-day free trial on all plans (no credit card required) reduces the friction to try the product. Pricing specifics for the lower tiers are not confirmed from the crawl — only the Agentcy tier price of $2,500 per month is explicitly stated.

## Competitive Landscape

The GTM intelligence and warm outbound space is competitive and rapidly evolving. The most directly comparable tools are Unify (which Avina itself cites as a comparison in the YC description) and Common Room. Unify focuses on product-led growth signals — monitoring how target accounts interact with your product — and has expanded to broader signal tracking. Common Room aggregates community signals (Slack, Discord, GitHub) with commercial signals. Demandbase and 6sense are larger enterprise intent data platforms that are significantly more expensive and complex.

The horizontal threat comes from CRM platforms (HubSpot adding intent signals, Salesforce with its AI roadmap) and sales engagement platforms (Outreach and Salesloft adding signal monitoring features). If HubSpot bundles basic intent signals into its standard CRM plans, it reduces the urgency for SMB buyers to adopt a standalone signal platform.

## Expansion Path

The most natural expansion for Avina is into the enterprise segment — large sales teams (200+ reps) with more complex ICP definitions, more data sources to integrate, and larger budgets. The Agentcy managed service is already a step in this direction. Enterprise expansion would require more sophisticated account-based reporting, multi-seat permissions, and more robust security and compliance infrastructure.

A second expansion is into channel sales signals — monitoring signals that indicate a prospect is a good fit for a partner or reseller, rather than direct sales. This is a largely unserved segment of the intent data market.

## What Is Missing from Public Data

Actual pricing for Starter and Growth tier plans (credit volume per plan, monthly cost) is not confirmed from the crawl — only Agentcy's $2,500 per month is specified. Customer count and ARR are not public. The specific false positive rate on custom AI signals — how often does the AI identify a signal that turns out not to be real buying intent — is not discussed publicly. The team of five people is small for a platform with this breadth of features; how the product is maintained and supported at scale is unclear.

## Founder Interview Questions

1. You describe Avina as a comparison to Unify or Common Room. Both of those companies have raised significant capital and are expanding their feature sets. What do you do materially better than Unify, and in what customer situations do you reliably win over them?

2. Your custom AI signal capability is the most differentiated feature. What is the false positive rate on custom signals — how often does the AI flag a signal that turns out not to indicate genuine buying intent, and how does false positive rate affect customer trust and usage patterns?

3. The X-Ray Pixel combines multiple visitor identification providers. What is your match rate for B2B website visitors (what percentage of companies can you identify from an anonymous visit), and how does this compare to using RB2B or Clearbit alone?

4. The Agentcy managed service at $2,500 per month is your highest-value tier. What is the labor cost to deliver this service, and what is the gross margin on Agentcy versus software-only plans?

5. You self-describe as SOC 2 compliant. Is this SOC 2 Type I or Type II, and when was the audit completed?

6. What is your current ARR and month-over-month growth rate over the last six months?

7. The credit-based pricing model means customers who generate fewer signals pay less. Does this create a churn risk for customers with high signal volumes who hit their credit limits and experience friction, or is the high-volume customer actually your most engaged?

8. Your founding team built Bowtie (AI receptionist for fitness studios) before Avina. What from that experience specifically applies to building Avina, and what is different about GTM intelligence as a product category versus AI communication tools?

9. LinkedIn has been increasingly restrictive about data scraping and signal extraction. How does this affect your ability to monitor LinkedIn signals, and what is your fallback if LinkedIn further restricts automated monitoring?

10. The warm outbound category is explicitly about replacing cold outbound. But sales teams have both an inbound and an outbound motion — does Avina help with inbound lead prioritization (which incoming leads to respond to first), or is it exclusively an outbound tool?
