# Tint — Investment Memo

**Batch:** W21 (Winter 2021) | **Stage:** Growth (Series A+) | **Team:** 40 | **Location:** San Francisco, CA
**Founded:** 2018
**Founders:** Matheus Riolfi (CEO), Jerome Selles (CTO)
**YC Partner:** Harj Taggar
**Website:** https://www.tint.ai

---

## 1. Industry Reality and Underlying Pain

Insurance in the United States is a $1.5 trillion industry that has been structurally resistant to technology for decades. The distribution layer — how insurance products reach end consumers — has historically run through agents, brokers, and direct-to-consumer channels, all of which require the customer to consciously seek out and purchase a policy. This model creates significant protection gaps: consumers who rent an RV, share a home on Airbnb, lease a car through a peer-to-peer marketplace, or run cargo on a logistics platform often do not realize they are underinsured until a loss event occurs.

Embedded insurance — coverage sold at the point of transaction, directly within a platform or marketplace — is structurally superior for both distribution and consumer experience. An RV renter on Outdoorsy who sees a clear insurance option at checkout is far more likely to purchase appropriate coverage than one who must separately seek out a standalone policy. For platforms, embedded insurance is also a revenue opportunity and a competitive differentiator that increases basket size and customer trust.

The barrier has never been consumer demand — it is the extraordinary operational complexity of actually offering insurance through a third-party platform. A tech company seeking to embed insurance must navigate carrier relationships, underwriting logic, state-by-state regulatory licensing, policy management systems, claims infrastructure, premium billing, and audit trails. Historically, only the largest platforms (Airbnb, Uber) had the resources to build or negotiate this infrastructure directly. Smaller and mid-market platforms were simply excluded.

---

## 2. Why This Problem Deserves a Company Now

The embedded finance wave that transformed payments (Stripe), lending (Plaid ecosystem), and banking-as-a-service (Unit, Column) is now reaching insurance — and Tint is positioned at the right moment of that transition. Three market dynamics accelerate the opportunity.

First, platform and marketplace proliferation in mobility, sharing economy, and logistics has created a large and growing set of digital-native companies that need insurance infrastructure but cannot build it themselves. These companies already have customer trust, distribution, and captive audiences — they simply need an insurance operating system to activate that distribution.

Second, regulators have become more accommodating of embedded insurance through API-based intermediaries, reducing the compliance risk of the model.

Third, AI tooling now allows dynamic underwriting and pricing that was previously impossible at the speed and scale that digital platforms require. Real-time underwriting decisions, fraud detection, and claims triage can now be automated in ways that make the unit economics of embedded insurance viable for smaller transaction sizes.

Tint's W21 vintage — four-plus years of production operation since YC — means they have already built and stress-tested their infrastructure at real scale. They are not a theoretical product; they are a live MGA operating real programs.

---

## 3. What Customers Did Before

Platform operators seeking embedded insurance had three pre-Tint options, all severely limiting. First, they could become a licensed insurance intermediary themselves — a 12 to 24 month process requiring legal expertise, carrier negotiations, state-by-state filings, and ongoing compliance overhead that is orthogonal to their core business. Second, they could partner with a traditional MGA or carrier and integrate via a bespoke API — a slow, expensive negotiation process that typically took 6 to 18 months and produced inflexible rate structures. Third, they could simply not offer insurance, leaving that gap for competitors to fill or leaving customers underprotected.

The economic consequence of the third path was significant: platforms without embedded insurance saw lower booking conversion rates, higher fraud exposure, and regulatory risk in some jurisdictions where coverage was effectively mandated.

---

## 4. Product Mechanics

Tint operates as both a Managing General Agent (MGA) and a technology platform — a dual model that is rare and strategically significant.

**As an MGA:** Tint designs and manages embedded insurance programs for its target verticals (mobility, transportation and logistics, property management). Tint brings carrier relationships, handles compliance and regulatory filings, and pays claims. The platform provides the insurance product; the partner platform provides distribution. Revenue comes from program management fees and carrier commissions.

**As a technology platform:** Tint licenses its operating system to other MGAs and insurance programs that want to build embedded products on top of Tint's infrastructure. This layer includes: real-time quoting with configurable rate tables, policy lifecycle management (bind, endorse, renew, cancel), AI-assisted claims triage and workflow, compliance and regulatory reporting, billing and payments, and partner and API management. Critically, configuration changes (rate tables, coverage rules, eligibility logic) take effect immediately without an engineering deployment — a no-code-first architecture that dramatically reduces operational latency.

The AI layer is native to the architecture, not bolted on. Workflow execution, pricing decisions, underwriting logic, and claims triage all run with AI assistance embedded directly into the operational flow.

The dual model is self-reinforcing: running its own programs generates real risk data that improves Tint's underwriting models, which makes the technology platform more valuable for third-party licensees, which generates more data and fee revenue.

---

## 5. Key Wedge and Differentiation

Tint's differentiation is built on three compounding advantages.

**Production-hardened infrastructure:** Tint's platform has processed real risk, real claims, and real regulatory requirements in multiple states and verticals. This is not a demo environment — it is battle-tested infrastructure. New platform licensees benefit immediately from years of operational hardening that would cost them 2 to 4 years to replicate independently.

**No single carrier lock-in:** Tint allows customers to bring their own carrier panel or access Tint's panel. Coverage logic, rate models, and IP remain with the customer. This anti-lock-in positioning is attractive to sophisticated operators who have been burned by platform lock-in in other categories.

**Operator-speed configuration:** The ability to modify rate tables, coverage rules, and eligibility logic without an engineering deployment is a genuine operational advantage. In a category where competitive pricing moves quickly and regulatory requirements vary by state, this agility is meaningfully valuable.

**Founder domain expertise:** Matheus Riolfi spent years as Director of International Expansion at Turo, where he personally navigated insurance sourcing in multiple countries and designed risk management frameworks. Jerome Selles was Head of Data at Turo. This is not a team that learned about insurance from the outside — they lived it inside a scaling marketplace.

---

## 6. Customer Profile

Tint targets two customer archetypes.

**Platform and marketplace operators:** Mid-market to large digital platforms in mobility (RV rentals, car sharing, fleet management), transportation and logistics (freight brokers, last-mile delivery, gig-economy trucking), and property management (short-term rental, tenant services). These customers want to offer great coverage to their users without becoming insurance companies. Their economic driver is conversion rate uplift and new revenue from insurance attach rates.

**Insurance program operators (MGAs, carriers, brokers):** Companies that need to launch or operate embedded insurance programs but want to build on existing infrastructure rather than from scratch. These customers are buying the technology platform license, not Tint's carrier relationships. They value speed to market, configuration flexibility, and avoiding the capital intensity of building core insurance systems.

The buyer in both cases is senior — typically a CFO, CPO, or VP of Insurance/Risk — because the decision involves regulatory compliance and carrier relationships, not just a SaaS subscription.

---

## 7. Business Model and Pricing

Tint operates on a multi-stream revenue model reflecting its dual MGA/platform role.

**Program management revenue:** As an MGA, Tint earns underwriting fees and profit share on the programs it manages. This is insurance economics — revenue scales with premium volume, not just customer count. Premium volume depends on platform partner GMV and attach rates.

**Technology platform licensing:** For third-party program operators using Tint's OS, revenue is likely a combination of SaaS subscription (platform access) and usage-based fees (per policy, per API call, per claim processed). This layer carries higher gross margins than MGA program management.

**Carrier margin:** As a program manager with carrier relationships, Tint earns a spread between the risk it underwrites and the premiums it collects. Favorable loss ratios improve the economics over time.

The company has published a Series A announcement (February 2022), indicating it has already demonstrated sufficient scale to attract institutional capital. Team size of 40 suggests meaningful revenue — likely $5 to 15M ARR range at this stage, though exact figures are not public.

---

## 8. Competitive Landscape

**Embedded insurance platforms (Boost Insurance, Cover Genius):** Direct competitors offering similar API-based embedded insurance infrastructure. Boost focuses on program enablement; Cover Genius has a stronger international footprint. Tint differentiates via its self-operated MGA programs that generate proprietary risk data.

**Traditional MGAs (Coalition, Cowbell Cyber, etc.):** Focus on specific risk categories (cyber, E&O) rather than horizontal platform infrastructure. They are potential platform licensees, not direct competitors.

**Insurance-as-a-Service players (Socotra, Majesco):** Focus on core insurance administration systems for carriers and large insurers rather than embedded distribution for tech platforms. Different buyer, different use case.

**Large insurance carriers building embedded products internally:** Some tier-one carriers (Travelers, Liberty Mutual) are building embedded partnerships directly. These tend to be slower, more expensive, and less configurable than Tint's platform — but they carry the credibility of a rated balance sheet.

---

## 9. Expansion Path

**Vertical depth:** Tint's stated focus — mobility, transportation/logistics, property management — represents a large fraction of the sharing economy's insurance need. Deepening program expertise and loss ratio data in these verticals creates compounding underwriting advantage.

**Geographic expansion:** Insurance is heavily jurisdiction-specific. US expansion (more states, better regulatory coverage) is the near-term priority. International expansion into markets with favorable embedded insurance regulation (UK, Australia, EU) is a logical medium-term move, particularly given Matheus Riolfi's international expansion background.

**Platform network effects:** As more platforms join Tint's network, Tint aggregates cross-platform risk data that no single platform or carrier can match. This data advantage compounds over time, improving underwriting models and enabling more granular pricing.

**Upmarket to carriers:** The technology platform could expand from MGA/broker customers to carriers themselves seeking modern embedded distribution infrastructure — a larger market but a more complex enterprise sale.

---

## 10. What Is Missing from Public Data

- **Premium volume and loss ratio:** As an MGA, the most important financial metrics are gross written premium, loss ratio, and combined ratio. None of this is publicly available.
- **Platform partner count and retention:** How many active platform partners are live? What is the average attach rate (percentage of platform transactions that result in an insurance purchase)?
- **Technology platform penetration:** How much of Tint's revenue comes from MGA program management versus technology platform licensing? The mix matters enormously for margin profile and scalability.
- **Regulatory status:** Tint needs to be licensed as an MGA in each state it operates. The status and breadth of that licensing is not publicly available.
- **Series A terms and subsequent fundraising:** The Series A was in 2022. It is unclear whether Tint has raised additional capital since.
- **AI model differentiation:** The claim of being "AI-native at the architecture level" is significant but unverified. Understanding what the AI actually does — and whether it produces better underwriting decisions than traditional actuarial models — requires technical diligence.

---

## 11. Founder Interview Questions

1. Matheus, you were at Turo during its rapid scaling and international expansion — can you describe one specific insurance program negotiation you led there that directly informed how you designed Tint's MGA model?

2. What is Tint's current gross written premium volume, and what does the loss ratio look like across your primary verticals — and how has that changed year over year as your underwriting models have matured?

3. You describe Tint as both an MGA and a technology platform — what percentage of current revenue comes from each stream, and where do you expect that mix to be in three years?

4. How many active platform partners do you have, and what is a typical insurance attach rate (percentage of transactions that result in a policy purchase) on your best-performing partner's platform versus the median?

5. Walk me through your carrier panel strategy: how many carriers do you work with across your programs, and how do you negotiate profit-share and capacity arrangements as your loss data matures?

6. The "no lock-in" positioning is attractive to customers, but it means customers can leave more easily. How do you think about switching costs, and what have you observed about actual churn or partner longevity?

7. Your AI claim is central to your positioning — can you describe a specific underwriting or claims decision that your AI model handles today that would previously have required a human underwriter, and what the outcome difference has been?

8. What is the competitive dynamic against Cover Genius, which has strong international embedded insurance infrastructure and has raised significant capital — where does Tint win head-to-head and where do you lose?

9. Given that some large carriers (Liberty Mutual, Travelers) are building embedded programs directly, at what scale does a platform partner make economic sense to do this themselves versus staying on Tint?

10. If you were to raise a growth round today, what are the two or three highest-leverage uses of capital — more states, more verticals, international, or technology platform sales capacity — and how would you prioritize them?
