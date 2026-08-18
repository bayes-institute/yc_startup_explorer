# Anchor -- VC Analyst Investment Memo

**YC Batch:** S22 | **Location:** Lagos, Nigeria | **Category:** Banking-as-a-Service, Fintech, B2B, API
**Team:** 8 | **Founded:** 2022 | **Website:** https://getanchor.co
**Data Confidence:** Medium -- website crawled with basic product overview; YC profile and press coverage provide funding context

---

## Industry Reality and Underlying Pain

Africa, and Nigeria specifically, has one of the largest underbanked populations in the world, with hundreds of millions of individuals and businesses lacking access to formal financial infrastructure. The gap is not primarily one of consumer demand but of financial infrastructure availability. Building a digital financial product in Nigeria historically required a company to either obtain its own banking license (a multi-year, capital-intensive regulatory process), partner with an existing bank through an ad-hoc arrangement (slow, expensive, and requiring significant legal negotiation), or operate informally outside the regulatory perimeter (high risk). None of these paths is accessible to most startups.

The consequence is that countless Nigerian tech companies that could benefit from embedding financial services -- neobanks, lending apps, insurance platforms, payroll tools, logistics companies -- either forgo the financial services component entirely, build it in a legally gray area, or spend 18-24 months and significant capital before they can offer a basic savings account to their users. This creates a structural drag on fintech innovation in Nigeria and across sub-Saharan Africa. The pain is most acute for startups and growth-stage companies that need banking functionality as a feature layer within a broader product, not as their core business.

The regulatory complexity compounds the infrastructure challenge. Central Bank of Nigeria (CBN) regulations require specific licenses for different financial activities: payment service banks, microfinance banks, payment solution service providers, and others. Navigating this web of requirements, maintaining ongoing compliance, and keeping pace with regulatory changes is a full-time function that most startups cannot afford to staff internally.

## Why This Problem Deserves a Company Now

The Banking-as-a-Service model became viable in Africa in the 2020-2022 timeframe due to a convergence of factors. The CBN issued new fintech-friendly regulations and sandbox frameworks that created clearer pathways for technology companies to operate in partnership with licensed institutions. Successful infrastructure plays in the US (Synapse, Unit) and Europe (Railsr, Solaris) demonstrated that the BaaS model could work at scale and provided a playbook for emerging market adaptation. Nigeria specifically saw a surge in venture capital into fintech (Flutterwave, Paystack, OPay, PalmPay) that demonstrated the appetite for financial infrastructure plays.

The specific enabling insight for Anchor is that developers in Nigeria need the same kind of clean, well-documented API experience that Stripe and Plaid provided to US developers, but applied to the specific regulatory and banking infrastructure of the Nigerian market. The founders have direct fintech operating experience in Nigeria (Segun Adeyemi previously sold Amplifypay and helped JUMO expand into Nigeria), giving them the regulatory relationships and market knowledge to execute where a US-based infrastructure company could not.

## What Customers Did Before

Before Anchor, companies wanting to embed banking in Nigeria had three paths. First, partner directly with a commercial bank like GTBank, Access Bank, or UBA for an API integration -- a process that typically requires 6-12 months of negotiation, a significant minimum commitment, and ongoing relationship management with a bank partner that is not optimized for developer experience. Second, use payment infrastructure providers like Flutterwave or Paystack for payment rails only, without the ability to create user accounts or offer savings products. Third, apply for their own banking license, which for a microfinance bank in Nigeria requires minimum capital of N200 million (approximately $130,000 at current rates) and 6-18 months of regulatory review.

None of these paths gives a startup developer a clean REST API they can call today to spin up a bank account. The pre-Anchor world meant that the decision to add financial features to a product was a major strategic commitment rather than a feature addition.

## Product Mechanics

Anchor provides a suite of financial APIs that allow developers and businesses to create and manage bank accounts, execute fund transfers, issue debit and virtual cards, offer savings and investment products, and extend credit facilities. The product includes both API access for developers building custom products and a dashboard for non-technical operators to manage their financial services stack.

Crucially, Anchor provides regulatory coverage and compliance support. This means that a company building on Anchor does not need to obtain its own banking license or maintain an independent compliance function -- Anchor provides the regulated infrastructure and assumes the associated regulatory obligations. The product operates in Nigeria and is expanding to the US market based on the company description. The website confirms the product covers accounts, payments, cards, credit, and savings and investment products as a fully integrated suite.

## Key Wedge and Differentiation

Anchor's key wedge is the combination of regulatory coverage and developer experience -- two things that are not currently available together in the Nigerian market. The regulatory coverage means that companies building on Anchor do not need to obtain their own licenses, which eliminates the single largest barrier to fintech product development in Nigeria. The developer experience means that the actual integration is as close to the Stripe experience as the regulatory constraints of the Nigerian market allow.

The competitive moat has two dimensions. First, the regulatory relationships and compliance expertise built by Anchor are difficult to replicate quickly -- knowing which CBN officials to work with, understanding the nuances of which activities require which licenses, and having an established track record of compliant operations takes years to build. Second, the network effect of having customers (companies building on Anchor) creates data about what products work and what API patterns developers need, which informs continued product development.

## Customer Profile

The primary buyer is a CTO or head of product at a Nigerian tech company that needs to embed financial features. The use cases include: a logistics company that wants to offer driver wallets for salary payments; an e-commerce platform that wants to offer embedded buy-now-pay-later; a gig economy app that needs to pay freelancers quickly; an HR platform that wants to offer savings products to employees. The user is the developer integrating the API; the buyer is the product or business leader deciding to use Anchor.

The evaluation involves assessing the API documentation, testing the sandbox environment, reviewing the regulatory framework, and potentially meeting with Anchor to understand the compliance coverage scope. The sales motion is likely developer-led with enterprise sales support for larger implementations.

## Business Model and Pricing

Anchor earns revenue through a combination of transaction fees on payments processed through its infrastructure, subscription or per-seat fees for API access and compliance support, and potentially net interest margin on funds held in accounts on its platform. Specific pricing is not publicly available from the crawled website. The pre-seed round of $1M+ raised at the time of the YC batch (August 2022) suggests the company was early-stage at funding but has had three-plus years to develop revenue since.

The BaaS business model in emerging markets typically requires careful unit economics management: transaction fees must be high enough to cover the compliance and operational overhead of serving regulated financial products, but low enough to be competitive with the manual alternatives or other infrastructure options.

## Competitive Landscape

In Nigeria, the primary competitors are direct bank partnerships (no BaaS layer) and adjacent payment infrastructure providers who are expanding into broader financial services. Nomba (formerly Kudi) has evolved from a POS terminal company toward broader financial infrastructure. Flutterwave and Paystack offer payment infrastructure but not the full embedded banking stack. Lenco and Brass serve Nigerian SMBs directly rather than as infrastructure for other companies.

The US market, which Anchor appears to be expanding into based on the website, is much more competitive: Unit, Treasury Prime, Synapse (bankrupt as of 2024), Bond, and Column are all well-capitalized BaaS providers. Anchor would need a specific angle -- perhaps serving African diaspora companies or cross-border use cases -- to compete effectively in the US market.

## Expansion Path

The natural expansion from Nigeria is pan-African: Ghana, Kenya, South Africa, and Egypt each have their own regulatory frameworks and banking infrastructure challenges that create the same opportunity for a BaaS layer. Anchor's regulatory expertise in Nigeria, while not directly transferable, provides a template and credibility for approaching regulators in other markets.

Within Nigeria, expansion across product lines -- adding insurance infrastructure, investment products, and more sophisticated credit underwriting -- would increase wallet share with existing customers and deepen the switching costs. A developer ecosystem play (detailed documentation, SDKs in multiple languages, a public API marketplace) would broaden the customer base beyond the current pipeline.

## What Is Missing from Public Data

Current revenue run rate and customer count are not publicly available. The specific mechanics of the regulatory coverage Anchor provides -- which licenses it holds versus which it partners for -- are not detailed publicly. The US expansion mentioned on the website is described but not elaborated: what specific use case or customer segment are they targeting in the US? The founding team has three members beyond Segun Adeyemi whose backgrounds are not detailed in public bios. No customer names or case studies are publicly available.

## Founder Interview Questions

1. How many companies are currently building on Anchor, and what is the aggregate transaction volume processed monthly through your infrastructure?

2. Which CBN licenses does Anchor hold directly, and which activities are covered through partnerships with licensed banks? How does this affect the scope of what your customers can offer?

3. Your website mentions both Nigeria and the United States -- what is the specific go-to-market strategy for the US? Is it serving African diaspora use cases, or competing with Unit and Treasury Prime directly?

4. What happened in the three years since your YC S22 batch and the $1M pre-seed raise -- have you raised additional capital, and what is the current company financial position?

5. What is your typical ACV for a customer, and what does the pricing model look like -- transaction fees, subscription, or both?

6. How does your compliance coverage work practically -- if a customer builds a product on Anchor that violates CBN regulations, what is the liability model?

7. Who are your 2-3 largest customers by transaction volume, and what products are they building on Anchor?

8. What is the biggest technical challenge in building BaaS infrastructure for Nigeria specifically -- is it the banking APIs, the identity verification layer, or something else?

9. How do you think about the competitive threat from large banks (GTBank, Access Bank) if they decide to offer their own developer-friendly APIs?

10. What does the path to profitability look like -- at what transaction volume or customer count does the business reach unit economic breakeven?
