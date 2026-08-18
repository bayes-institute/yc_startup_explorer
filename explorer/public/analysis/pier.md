# Investment Memo: Pier

**Batch:** W23 | **Stage:** Early Growth | **Team:** 4 | **Location:** San Francisco, CA
**Tagline:** Stripe for Credit -- Trusted Credit Compliance Partner

---

## 1. Industry Reality and Underlying Pain

Launching a credit product is one of the most legally fraught and technically complex undertakings in fintech. Consumer and commercial lending is governed by a patchwork of federal law (Truth in Lending Act, Equal Credit Opportunity Act, Fair Debt Collection Practices Act), 50 state-level lending license regimes with different thresholds, rate caps, disclosure requirements, and renewal schedules, and overlapping supervision from state banking regulators, the CFPB, and the OCC. Beyond the legal complexity, the technical requirements are substantial: loan origination systems, credit bureau integrations (for underwriting and for tradeline reporting), payment rails, loan servicing logic, and compliance audit trails. Companies that want to offer credit products -- whether an app offering salary advances, a marketplace offering BNPL, or a healthcare platform offering financing -- typically face a choice between: (1) spending 6-18 months and several million dollars building internal compliance and tech infrastructure; (2) partnering with a bank on complex program agreements; or (3) not launching the product at all. The market is severely underserved for companies that want option three eliminated.

---

## 2. Why This Problem Deserves a Company Now

The embedded finance wave created a massive new category of companies that are not banks but want to offer credit as a feature: marketplaces, HR platforms, healthcare apps, gig economy companies, community banks wanting to modernize. The regulatory complexity of credit did not decrease, but the demand from non-financial companies to offer credit grew dramatically. At the same time, the infrastructure tooling for other financial primitives (payments via Stripe, banking via Unit and Synapse, identity via Persona) matured enough that credit became the obvious next layer needing an API-first solution. Pier specifically identified that competitors in the credit infrastructure space addressed technology but not compliance, or vice versa -- creating an opening for a product that bundles both. The W23 batch timing coincides with post-ZIRP tightening: credit is harder to originate compliantly, making a compliance-native platform more valuable, not less.

---

## 3. What Customers Did Before

Before Pier, companies wanting to launch credit products had three prior paths. The first was hiring a small army of fintech lawyers, compliance consultants, and engineers to build proprietary origination infrastructure, navigate multi-state licensing, and maintain ongoing compliance -- typically a $2M-$5M investment before a single loan is originated. The second was using legacy lending infrastructure vendors (nCino, Finastra, Temenos) designed for banks rather than fintechs, with 12-18 month implementation timelines and inflexible architectures. The third was white-labeling from a bank partner who provided both capital and compliance cover but extracted economics and imposed severe product constraints. Many companies simply abandoned the idea. The Josh Patel (Marley) testimonial -- "saving us several months of effort and millions of dollars" -- is a precise description of what the prior path cost.

---

## 4. Product Mechanics

Pier operates on two parallel product tracks:

**Credit API Platform:** An API and SDK for launching credit products, covering the full origination-to-servicing lifecycle. Modular, developer-friendly, with low-code (white-label building blocks) and full-code (custom API) paths. Over 2,106,000 configurations of lending parameters with built-in compliance guardrails. Product types covered include personal loans, BNPL, salary advance, credit builder loans, and commercial working capital. The platform handles origination, underwriting decision triggers, loan management, and credit bureau reporting.

**Lama (Compliance Management):** A distinct AI-powered compliance platform covering license management and regulatory operations. Features include an AI License Evaluator (recommends which licenses to pursue and in what order based on product stack and expansion roadmap), an All-in-one License Hub with NMLS and non-NMLS integration, an AI Policy Generator (state-specific compliant policies in seconds), centralized license tracking, and automated regulatory update monitoring. This appears to have evolved into a standalone compliance-as-a-service product that may serve customers beyond the credit API product.

---

## 5. Key Wedge and Differentiation

The Stripe analogy is apt and intentional. Stripe's insight was that payments were not just a technical problem but a trust and compliance problem -- merchants did not want to become payment processors, they wanted to accept payments. Pier's insight is identical: companies do not want to become lenders, they want to offer credit. The bundling of technology and compliance in a single API is the core wedge. Competitors like Canopy (loan servicing API) or LoanPro address parts of the tech stack but not the compliance layer. The Lama compliance product is a second wedge: even companies that have already built lending infrastructure struggle with ongoing multi-state license management, creating a path to sell Lama standalone to the broader fintech compliance market. Jessica Zhang's background -- CoS/PM at Stilt (YC W16, acquired), founding team of Onbo (Stilt's B2B credit API), ex-JPMorgan with $7B+ underwriting/transaction experience -- is precisely the combination needed to credibly build this product.

---

## 6. Customer Profile

Current customers are non-bank companies that want to embed credit as a feature in an existing product: marketplace platforms adding BNPL to increase order size and conversion, HR/payroll platforms offering salary advance as an employee benefit, consumer apps adding credit builder as a retention and LTV tool, healthcare platforms offering financing for elective procedures, and small businesses wanting to offer commercial working capital to customers. The ideal customer is a Series A-C company with a functioning product and user base who has concluded that credit is the next feature to build but does not want to build the infrastructure. The customer referenced (Marley) appears to be a consumer-facing app that needed fast time-to-market with compliance confidence.

---

## 7. Business Model and Pricing

Pier's revenue model is SaaS-based with usage-tied components. The platform likely charges a monthly or annual platform fee for API access and compliance infrastructure, plus per-loan or per-origination fees tied to volume. The Lama compliance management product may carry a separate license or subscription fee, particularly for multi-state license management which has clear ongoing value. Customers avoid 6-9 months of development time and millions in compliance infrastructure, creating strong ROI justification for even a $5K-$20K/month platform fee. The $2.4M seed round (January 2024) at team size of 4 is extremely capital-efficient, suggesting the founders are building deliberately.

---

## 8. Competitive Landscape

The credit infrastructure space includes: Unit (broader banking API, now adding lending features), Synctera (BaaS platform with lending), LoanPro (loan servicing/management API), Canopy (loan servicing), Bloom Credit (credit bureau data and reporting API), and newer entrants targeting embedded lending. Niche competitors include Payitoff (student loan API), Wisetack (BNPL for home services), and vertically focused embedded credit players. The full-compliance-bundled positioning is Pier's primary differentiator, as most competitors require customers to still handle their own licensing and regulatory posture. On the compliance-only side, ComplyAdvantage, Hummingbird, and specialized fintech law firms are partial substitutes for the Lama product. The risk is that Stripe itself enters the lending API space, or that Unit bundles compliance more aggressively.

---

## 9. Expansion Path

The natural expansion trajectory has three stages. First, deepen in the US market by adding more credit product types (small business lending, equipment financing, revolving credit) and more state licenses to the coverage map. Second, expand Lama as a standalone compliance management product to the broader fintech market -- companies that are not Pier API customers but need license management infrastructure represent a large addressable market (estimated thousands of licensed fintechs in the US). Third, international expansion to other common law markets (UK, Canada, Australia) where similar compliance complexity exists but fewer embedded credit infrastructure options are available. A potential network effect play is connecting Pier's origination platform to a curated set of capital providers (banks, credit funds) who want to deploy into specific verticals, creating a marketplace that benefits from Pier's compliance infrastructure as a trust layer.

---

## 10. What Is Missing from Public Data

The most important unknowns: current ARR and loan volume originated through the platform; whether Lama is generating meaningful standalone revenue separate from the API product; churn rate among API customers; the specific bank partner relationships that underpin the charter and capital for originated loans (is Pier acting as a technology vendor, a licensed lender, or both, and in which states?); whether the team of 4 is the full team or whether there are contractors augmenting capacity; and how the AI policy generation in Lama handles rapidly changing state regulations without introducing compliance risk. The $2.4M raise at 4 people suggests very lean burn, which is impressive but also raises questions about whether the team can scale sales and customer success fast enough to capture the market.

---

## 11. Founder Interview Questions

1. You describe Pier as "Stripe for credit" -- Stripe's scale came from serving thousands of developers with self-serve onboarding. Can a fintech company self-serve onto Pier and originate their first loan without talking to a human, and if not, what would it take to get there?
2. What is the actual regulatory structure -- are you a licensed lender in any states, or are you always providing technology to a licensed lender? And how does this distinction affect your liability exposure if a customer violates a regulation using your platform?
3. Lama appears to be a meaningfully different product from the credit API -- are there customers using Lama who do not use the credit API, and do you see these as one company or eventually two?
4. The credit infrastructure market has seen some notable failures (Synapse collapse, banking partner instability) -- who are your banking partners, and how do you structure your dependencies to protect customers from partner risk?
5. With a team of 4 and a product that touches multi-state compliance, how are you managing the regulatory monitoring function -- is there a human compliance expert on the team, or is this being done algorithmically?
6. Your customer testimonial describes 6-9 months in time savings -- what does a typical customer's integration timeline actually look like from API key to first originated loan?
7. The 2.1M+ lending configurations sounds impressive -- how do you prevent a customer from accidentally configuring a loan product that is non-compliant in a specific state, and has any customer ever encountered a compliance issue using your platform?
8. What is the competitive moat in Lama specifically -- what prevents a RegTech-focused company or a law firm from building a similar license management product and undercutting you on price?
9. You raised $2.4M in January 2024 at team of 4 -- what is your current revenue run rate, burn rate, and runway, and what milestone triggers your next raise?
10. The embedded lending market is large but the sales cycle is long and the legal/compliance diligence required by enterprise customers is significant -- what is your average sales cycle, and what is the fastest you have ever taken a customer from first call to originated loan?