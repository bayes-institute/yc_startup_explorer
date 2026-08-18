# Investment Memo: Glimpse (YC S20)

**Company:** Glimpse
**Batch:** Summer 2020
**Website:** https://tryglimpse.com
**Location:** New York City, NY
**Team Size:** 27
**Status:** Active
**Funding:** $10M Series A (April 2025); $35M round led by a16z (March 2026)

---

## 1. Industry Reality and Underlying Pain

Consumer packaged goods (CPG) brands selling through retail channels -- grocery, mass market, drug, club -- face a structural cash problem that is almost invisible to outsiders: trade deductions. Every time a brand ships product to a retailer like Walmart, Target, or Kroger, the retailer withholds payment for a long list of charges: promotional allowances, distribution fees, spoilage, short shipments, advertising co-op, slotting fees, and dozens of others. These are called deductions, and for a mid-size CPG brand doing $100M in revenue, deductions can run 15-25% of gross sales.

The fundamental problem is not that deductions exist -- they are contractually expected in many cases. The problem is that retailers take many deductions that are invalid: amounts exceeding contractual limits, deductions for promotions the brand did not authorize, duplicate charges, and fees applied to shipments where compliance requirements were met. Brands have the right to dispute invalid deductions and recover cash, but doing so requires reviewing each deduction individually, pulling supporting documentation (PODs, invoices, promotional contracts), filing dispute paperwork through retailer portals (each with its own interface and process), and then following up repeatedly.

For a $1B CPG, this means an entire team of finance and accounts-receivable staff spending the majority of their time on what is essentially manual document review and data entry. Win rates on disputes are high -- Glimpse reports a 91% dispute win rate -- but the throughput problem means most brands only dispute a fraction of what they could, leaving millions of dollars on the table annually.

---

## 2. Why This Problem Deserves a Company Now

Three factors make this the right moment.

First, AI agents capable of navigating semi-structured web portals, reading PDFs, cross-referencing invoices, and drafting dispute letters have become viable at production scale only in the last two to three years. Earlier automation attempts (RPA, macros, offshore teams) were brittle and required constant maintenance.

Second, the CPG industry is under margin pressure from multiple directions simultaneously: retailer power consolidation, private label competition, post-pandemic normalization of trade spend, and rising input costs. CFOs at CPG brands are actively hunting for margin recovery tools with clear ROI, not speculative bets.

Third, the regulatory and contractual complexity of deduction management has increased as retailers consolidate. Walmart handles deductions through a proprietary portal (ABAR) with its own dispute windows and documentation requirements. The fragmentation of retailer portals creates a moat for a software company that has invested in building integrations across all major retailers -- an investment that is painful to replicate.

Glimpse's own benchmark is striking: one AI agent reviewed 17,000 deductions for a $1B CPG in under 24 hours. That work would require an FTE approximately two years to complete manually.

---

## 3. What Customers Did Before

Before Glimpse, CPG finance teams handled deductions through a combination of:

- **Dedicated deduction analysts:** Companies hire entire teams of AR specialists to work deductions manually. For larger brands, this is a department of 10-30 FTEs.
- **Offshore BPO:** Some brands outsource deduction management to offshore operations centers. This reduces labor cost but introduces quality control problems and documentation handling delays.
- **Partial automation with ERPs:** SAP and Oracle AR modules have basic deduction matching but require manual intervention for disputes and do not interface with retailer portals.
- **Third-party brokers:** Consultants or specialized firms who work deductions on a contingency basis (taking 15-25% of what they recover). These firms lack the throughput of an AI-native solution.
- **Selective disputing:** Many brands simply do not dispute smaller deductions because the cost of analyst time exceeds the recovery value -- a decision that adds up to significant revenue leakage at scale.

---

## 4. Product Mechanics

Glimpse deploys AI agents that operate across the deductions workflow end-to-end:

- **Retrieval:** Agents automatically pull deduction data from retailer portals -- Walmart ABAR, Target ProDeal, Kroger GRS, and others -- using authenticated sessions that replicate what a human analyst would do.
- **Classification and validation:** Agents cross-reference each deduction against the brand's own ERP data (invoices, promotional commitments, shipment records) to determine whether the deduction is valid, invalid, or requires additional documentation.
- **Cash application:** Agents automate matching of payments to open invoices -- a time-consuming task that typically requires manual intervention when deductions are taken.
- **Dispute filing:** For invalid deductions, agents draft and file disputes through the appropriate retailer portal, attaching supporting documentation automatically.
- **Lookback review:** Glimpse typically starts engagements with a lookback of the past 12 months, recovering revenue that was never disputed and establishing a baseline of leakage.

The pricing structure is described as incentive-aligned, suggesting an outcome-based or success-fee component -- likely a combination of base SaaS fee plus a percentage of recovered revenue.

---

## 5. Key Wedge and Differentiation

Glimpse's primary wedge is the lookback analysis. Offering to review the past year of deductions as a starting engagement delivers immediate, quantifiable ROI before any ongoing contract is signed. For a brand with significant deduction leakage, the lookback alone can recover $1M-$10M+, making the sales conversation about sharing in upside rather than budget allocation.

The 91% dispute win rate is a critical proof point. If accurate at scale, it means the AI is correctly classifying invalid deductions with very high precision -- a harder problem than it sounds, because dispute windows are narrow and submitting a dispute for a valid deduction damages the retailer relationship.

The incentive-aligned pricing structure further differentiates Glimpse from pure SaaS competitors by removing the procurement friction of fixed software budgets and aligning Glimpse's interests with the customer's outcome.

---

## 6. Customer Profile

Primary buyer: **VP Finance, CFO, or Controller at a CPG brand with $50M-$5B in annual revenue** selling through major US retail channels. The key qualifier is meaningful deduction volume -- brands below $20M in retail revenue likely do not have enough deduction complexity to justify the platform.

The ideal first customer is a mid-size brand ($200M-$1B in revenue) with a retailer mix that includes at least one of the major mass or grocery chains, where deduction complexity is highest. This customer has an in-house deductions team today, feels the pain of throughput limitations, and has a CFO who thinks in terms of ROI on working capital.

Secondary expansion segment: large CPGs ($1B+) where the scale of deduction volume makes even a 1% improvement in recovery rate worth tens of millions of dollars annually.

---

## 7. Business Model and Pricing

Pricing is described as "simple and incentive-aligned, structured to create clear P&L impact from day one." Based on public data and industry norms for this category:

- **Likely structure:** Base SaaS subscription (platform access, integrations, reporting) plus a success fee on recovered deductions (typically 5-15% of recovered revenue). This aligns Glimpse's revenue with the customer's outcome.
- **Alternative:** All-in SaaS subscription priced as a fraction of the potential recovery upside, positioned as a cost-of-doing-business for the AR function.

The outcome-based model is compelling for early sales but may create revenue volatility as deduction rates fluctuate seasonally or as brands clean up their deduction backlogs. Understanding whether the model transitions to a pure SaaS fee after the lookback phase is important.

The market size math is large: the US CPG industry processes hundreds of billions in trade spend annually, with deduction leakage estimated at 1-3% of gross sales across the industry.

---

## 8. Competitive Landscape

The deductions management category is relatively nascent as a pure SaaS play, but has established players:

- **HighRadius, Billtrust, Cforia:** Enterprise AR automation platforms with deductions modules. Heavy implementations, complex integrations, and not AI-native. Positioned as broad AR platforms rather than deduction specialists.
- **Chargebacks911, Attain:** Niche deduction management consultancies and semi-software tools. Typically human-assisted, not automated.
- **Vividly, Kyndryl:** Trade promotion management tools that include deduction tracking as a feature, not the core product.
- **Emerging AI-native competitors:** The obvious risk is that well-funded AI startups enter this space, or that HighRadius/Billtrust rapidly upgrade their AI capabilities. The moat is in retailer portal integrations and dispute workflow quality.

---

## 9. Expansion Path

- **Retailer breadth:** Expanding integrations from major mass/grocery to specialty, drug, club, and international retailers. Each new retailer integration expands TAM and makes switching more costly.
- **Workflow expansion beyond deductions:** Once trusted with the deductions workflow, Glimpse can expand into adjacent AR processes: trade promotion validation, pricing compliance, invoice reconciliation, and chargebacks.
- **Proactive trade spend optimization:** Moving upstream from deduction recovery to helping brands structure promotional commitments in ways that minimize invalid deductions before they are taken.
- **International expansion:** The UK, Germany, and Australia have significant CPG retail infrastructure with similar deduction dynamics.
- **Data intelligence layer:** Glimpse sits on proprietary data about deduction rates, dispute outcomes, and retailer behavior at scale. This data could be monetized as benchmarking or predictive intelligence for trade finance decisions.

---

## 10. What Is Missing from Public Data

- Specific ARR figures -- the funding ($10M Series A April 2025, $35M led by a16z March 2026) implies strong growth but actual ARR is not disclosed
- Customer count and average contract value -- is this 20 customers at $500K each or 200 customers at $50K each?
- The exact fee structure -- percentage of recovery, flat SaaS, or hybrid
- Churn data -- do customers re-subscribe after their lookback deduction recovery slows?
- Breadth of retailer portal integrations -- which specific retailers are live, and what is the gap to full coverage?
- Whether the company has data or guarantees around its 91% win rate claim
- Founder background in CPG finance or prior company experience -- critical for understanding whether the team has domain credibility with CFO buyers
- Note: the company is listed as YC S20 but with a founding year of 2024, suggesting a significant pivot or relaunch into the current product

---

## 11. Founder Interview Questions

1. The 17,000 deductions in 24 hours benchmark is striking -- what was the false positive rate (disputes filed on valid deductions), and how do you handle the retailer relationship risk when a dispute is filed incorrectly?

2. Your pricing is described as incentive-aligned -- can you walk through a specific contract structure for a $500M CPG brand? What is the base fee, what is the success fee percentage, and what happens to economics after the lookback phase is complete?

3. Which retailers have live automated integrations today, and what is the effort to add a new retailer portal -- days, weeks, or months?

4. Deduction management is a function owned by the finance team, but buying software is often an IT decision. Who is your actual economic buyer, who are your champions, and how do you navigate that internal dynamic?

5. You raised $35M led by a16z in March 2026. What is the primary use of capital -- headcount, retailer integrations, go-to-market, or something else -- and what metrics do you need to hit to justify that capital deployment?

6. What is your net revenue retention? After a customer's initial lookback recovery slows, do they maintain or grow their spend with you, and what keeps them on the platform?

7. The obvious competitive risk is that HighRadius or a similar enterprise AR platform builds an AI-native deductions module and leverages their existing ERP relationships to displace you. How do you think about that threat, and what is your moat?

8. You are described as a YC S20 company but list your founding year as 2024. Can you explain the timeline -- when was the company pivoted or relaunched into its current form, and what was the company before?

9. What does a CPG brand's internal deductions team think about Glimpse -- do they see it as a tool that helps them, or as a threat to their jobs? How do you manage that perception in the sales and implementation process?

10. If you recover $10M for a $1B CPG brand from a lookback, and your fee is 10% of recovery, that is a $1M engagement -- but what is the ongoing annual value after the backlog is cleared, and is that enough to justify the contract renewal?
