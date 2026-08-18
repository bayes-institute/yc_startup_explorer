# Investment Memo: Openmart (YC W24)

Tagline: Local business data intelligence platform
Batch: Winter 2024 | Status: Active | Team: 6 | Location: San Francisco
Founded: 2023 | YC Partner: Gustaf Alstromer
Website: openmart.com

---

## 1. Industry Reality and Underlying Pain

There are approximately 30 million small businesses in the United States alone, and over 300 million globally. They collectively represent one of the largest addressable markets in the economy: food and beverage distributors, insurance agents, point-of-sale vendors, commercial cleaning services, payroll processors, and thousands of other B2B companies all rely on reaching local business owners as their primary customer acquisition channel.

The problem is that local business data is extraordinarily difficult to assemble reliably. A restaurant owner name, verified email, and phone number are not in Salesforce AppExchange or ZoomInfo enterprise database -- those platforms were built for enterprise-to-enterprise sales, not enterprise-to-SMB. Local business data lives fragmented across Google Maps, Yelp, state licensing databases, county records, and individual websites. It is noisy, outdated, and structured inconsistently. Verified owner contact information -- as opposed to the general business line -- is especially hard to obtain.

Companies that sell to local businesses were spending enormous time and money on bad data: salespeople manually verifying leads, marketing teams burning credits on emails that bounce, and operations teams reconciling inconsistent records across multiple data vendors.

---

## 2. Why This Problem Deserves a Company Now

The convergence of AI-powered data enrichment and the rise of programmatic outreach has created the conditions for a specialized local business intelligence platform to succeed.

Until recently, building a reliable database of 50M-plus local businesses would have required either an army of human researchers or prohibitively expensive data partnerships. AI-powered scraping, classification, and verification pipelines have dramatically reduced the cost of building and maintaining this data asset. The result is that a startup can now build a data product that was previously achievable only by well-capitalized incumbents.

Simultaneously, the adoption of sales automation and outreach platforms such as Clay, Apollo, Instantly, and Smartlead has normalized programmatic, data-driven outreach -- but these platforms have not solved the local business data gap. They are excellent at enterprise-to-enterprise outreach but weak on the SMB layer. Openmart explicit integration with Clay (per their YC launch Get local business contacts in Clay) signals they understand this distribution channel.

---

## 3. What Customers Did Before

Companies selling to local businesses had five unappealing alternatives. List brokers such as InfoUSA, Data.com, and Acxiom offered expensive, notoriously stale data often 12 to 24 months old, with high bounce rates and no owner-level contact info. Manual research had inside sales reps manually searching Google Maps, Yelp, and LinkedIn -- effective but completely unscalable, typically taking 15 to 30 minutes per verified lead. The Google Maps API returns basic business info but no contact info, no owner-level data, no enrichment, and is expensive at volume. Some industries have niche databases built by trade associations but these are expensive, often outdated, and hard to integrate programmatically. LinkedIn Sales Navigator works for enterprise but is largely useless for the owner of a barbershop or a plumbing business without a LinkedIn profile.

The result was that local business outreach was dominated by whoever could afford to build or buy the best proprietary list -- a significant structural disadvantage for growth-stage companies trying to scale into SMB markets.

---

## 4. Product Mechanics

Openmart operates across several interconnected layers.

Core database: 50M-plus local businesses (200M-plus total records claimed) across 16 countries, with 40 to 50-plus verified data fields per business. Includes business name, category, location, hours, revenue estimates, tech stack detection, and review/rating data.

Owner identification (Owner Finder): The high-value capability -- mapping from business to actual owner identity and verified contact information (email and phone). This is the hardest data to obtain and the most valuable for outreach.

Data enrichment API: REST API with 99.9% uptime SLA that developers and sales ops teams can use to pull or refresh local business data programmatically. Positioned as a Google Places API alternative with substantially more fields and lower cost.

Scraping infrastructure: Google Maps scraper, Yelp scraper, and Reviews scraper -- suggesting Openmart actively maintains its own data collection pipelines rather than solely relying on licensed data.

Openclaw AI sales agent: A newer product that takes a natural-language description of an ideal customer profile and builds a full execution plan automatically, packaging the output into organized deliverables ready for outreach. This is the AI overlay on top of the database.

Pricing uses a credit-based model: Free tier (50 searches/month, view 5K leads), Starter (200 searches/week, 5K credits/month with email at 0.3 credits, owner email at 3 credits, owner phone at 8 credits), Pro (30 searches/minute rate limit, 10K credits/month, 3 seats), and Enterprise (custom credits, advanced integrations, dedicated support).

---

## 5. Key Wedge and Differentiation

The primary wedge is verified owner contact data for local businesses at scale -- a capability that major data incumbents have not prioritized because their core customers are enterprise-to-enterprise. ZoomInfo database is built for reaching the VP of Sales at a 500-person company, not the owner of a hair salon.

Secondary differentiation includes an API-first architecture that positions Openmart as infrastructure rather than just a UI tool -- stickier and harder to replace once embedded in a customer sales stack. The breadth of data fields (50-plus) enables sophisticated segmentation. The Google Places API alternative positioning captures cost-conscious developers. The Clay integration as a distribution channel reaches the high-intent sales ops community. The coverage of 500-plus business categories across 16 countries is a meaningful scale claim expensive for a new entrant to replicate.

---

## 6. Customer Profile

Primary buyers: Enterprise companies with SMB sales motions -- distributors in food, beverage, and supplies; fintech companies selling POS, payroll, and working capital products; telecom companies; insurance agencies. These are often companies with revenue in the tens to billions of dollars with dedicated sales and ops teams. Sales tech and data companies building on top of Openmart API to power their own local business products. Growth-stage B2B SaaS companies whose target customer is a local business owner.

Secondary buyers: Researchers and market intelligence teams understanding the competitive landscape of local businesses in a geography for investment, expansion, or acquisition decisions. Per public data, over 10,000 companies use Openmart -- a significant volume metric if accurate, though likely concentrated in lower-tier plans.

---

## 7. Business Model and Pricing

Credit-based SaaS with self-serve entry and enterprise upmarket motion. The credit model is well-suited to local business data because different data fields have meaningfully different production costs: business email is cheap to retrieve; owner phone is expensive to verify.

Key economics: Low customer acquisition cost through self-serve free tier and integrations (Clay). Expansion revenue driven by credit consumption as customers scale outreach programs. API tier creates high-volume, high-value enterprise contracts. Enterprise tier with custom pricing suggests deals in the range of 10K to 50K USD annually for high-volume buyers. The TechCrunch coverage in August 2024 validates the enterprise motion. The Forbes Next Tech Unicorns feature in June 2024 validates investor interest.

---

## 8. Competitive Landscape

Established data incumbents: ZoomInfo and Seamless.ai are enterprise-focused with weak SMB/local business coverage. InfoUSA and Data Axle are legacy local business data brokers with expensive, stale data, no API, and no AI enrichment. Apollo.io has strong enterprise-to-enterprise coverage but limited local business depth.

Adjacent tools: Yelp Fusion API and Google Places API offer limited fields, no owner info, restrictive terms, and expensive at volume. Apify and Outscraper are raw scraping tools requiring technical setup -- not a finished data product. Proxycurl is focused on LinkedIn data enrichment with limited local business coverage.

Openmart clearest competitive advantage is focus: they are the only company of scale explicitly built around local business data as the primary use case, with depth (owner contacts, tech stack, 50-plus fields) that incumbents do not prioritize.

---

## 9. Expansion Path

Near-term product: Openclaw -- the AI sales agent layer -- is the natural evolution. Moving from selling data to selling workflows (find these leads, enrich them, sequence the outreach) dramatically increases wallet share per customer and stickiness. This mirrors Clay evolution from data enrichment to orchestration.

Vertical depth: Go deep in specific high-value verticals where the data is most valuable -- restaurants (huge TAM for food distributors), healthcare practices (large market for medical billing, insurance, and supply vendors), automotive services (large market for parts, insurance, financing). Vertical depth could mean custom data fields that command premium pricing.

International: Existing 16-country coverage positions Openmart to serve global enterprises executing local outreach in multiple markets. Data partnerships: Partnering with POS systems, payroll providers, or e-commerce platforms that have first-party local business data could dramatically improve data freshness and accuracy -- and create a defensible data moat competitors cannot replicate.

---

## 10. What Is Missing from Public Data

Data freshness and accuracy metrics are not disclosed: refresh frequency, verified email deliverability rate, and the percentage of owner contacts that are current are the metrics that determine whether Openmart is a premium data product or a commodity list. No ARR is disclosed; the 10,000 companies figure is impressive but heavily weighted by free-tier users, and paying customer count and ACV would be more informative. Owner identification methodology is unclear -- this is the hardest problem in local business data and the clearest differentiator if done well. Monthly revenue retention is unknown. Openclaw traction is unclear -- it appears in the product but is not clearly highlighted, and whether it is generating meaningful revenue matters.

---

## 11. Founder Interview Questions

1. What is your email deliverability rate for business emails and owner emails in your database -- and how do you measure and improve it? This is the single most important quality signal for a data product.

2. The 10,000 companies use Openmart stat is impressive -- what does the actual paying customer distribution look like across Starter, Pro, and Enterprise tiers, and what is the average ACV?

3. How do you obtain and verify owner contact information specifically -- is this through public record aggregation, proprietary scraping, community contribution, or a combination?

4. Richard, you built Chrome-GPT and contributed to LangChain before starting Openmart -- how much of your data collection and enrichment pipeline is AI-native, and what is the cost structure of maintaining 50M-plus records?

5. Your Clay integration positions you as a data layer inside the modern sales stack. Are you a distribution channel for Clay customers, or do you see Clay as a future competitor as they build more native data capabilities?

6. What is your monthly revenue retention rate -- and what does the credit consumption curve look like for a customer in their first 6 months versus month 12?

7. The Openclaw AI sales agent product appears to be a meaningful expansion -- is it live with paying customers today, and how does it change your ACV and sales motion?

8. Kathryn, you come from growth at Pinterest which is a very different consumer product motion. How has that background shaped how you think about Openmart own growth and distribution?

9. How do you think about the competitive risk from ZoomInfo or Apollo building a serious local business data product -- do you believe your head start and focus create a durable moat, or do you need to move fast to a more defensible position?

10. What is the one data type or enrichment capability that your enterprise customers ask for most that you do not yet offer -- and what is the plan to build it?
