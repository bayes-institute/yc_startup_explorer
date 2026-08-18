# Investment Memo: OWNY

**Batch:** S18 | **Status:** Active | **Team:** 10 | **Location:** San Francisco, CA
**Website:** https://www.owny.com | **Industries:** Fintech, Banking as a Service, Artificial Intelligence, Crypto / Web3

---

## 1. Industry Reality and Underlying Pain

Managing capital formation and banking operations for a private company -- particularly an early-stage startup, fund, or growth-stage business -- involves a fragmented, expensive, and operationally painful stack of legacy and patchwork systems. A company raising a SAFE round, running a rolling fund, and managing multi-currency treasury operations simultaneously touches at least four or five separate systems: a cap table platform (Carta, Pulley), a banking provider (Mercury, SVB's replacement, or a traditional bank), a fund administration service, a wire payment processor, and if crypto is involved, a separate custody solution.

The coordination cost is real and underappreciated. Founders and finance teams spend hours reconciling investor data across systems, manually instructing wire transfers, managing currency conversions, and ensuring compliance with the documentation requirements of SAFEs, convertible notes, and fund structures. For fund managers -- emerging VCs, family offices, search funds -- the burden is even heavier: investor onboarding, capital call mechanics, distribution waterfalls, and banking must all coordinate across disconnected infrastructure.

The banking piece is particularly acute post-SVB. The March 2023 collapse of Silicon Valley Bank exposed how operationally fragile the treasury and wire payment infrastructure of the startup ecosystem was: companies had operating capital, payroll, and incoming wire payments all concentrated in a single banking relationship. The aftermath pushed the ecosystem toward solutions that aggregate banking relationships, add redundancy, and make treasury management more programmatic.

Owny's thesis is that capital management (issuance, investor relations, cap table-adjacent workflows), banking (multi-currency accounts), and payment infrastructure (ACH/wire globally) should be unified in a single platform rather than assembled from disconnected point solutions.

---

## 2. Why This Problem Deserves a Company Now

Several structural forces make this the right time:

**Regulatory modernization of payment rails:** The ISO 20022 migration is the most significant modernization of global payment messaging infrastructure in decades. SWIFT, Fedwire, CHIPS, and TARGET2 are all migrating to ISO 20022, creating an opportunity for platforms that natively speak the new standard to serve bank and SWIFT member clients who are upgrading their integration layers. Owny's explicit ISO 20022 support (pacs.008, pacs.009, pacs.002) positions it as infrastructure for this transition.

**Fintech infrastructure maturity:** Banking-as-a-Service (BaaS) infrastructure -- provided by banks like Column, Cross River, Evolve, and Grasshopper -- now enables fintech companies to offer banking products without becoming banks themselves. Owny can build banking products on top of this infrastructure rather than negotiating direct bank licenses.

**Post-SVB treasury awareness:** The SVB collapse forced startup founders, VCs, and their finance advisors to think seriously about treasury risk for the first time. Demand for programmatic, multi-bank treasury solutions increased substantially in 2023-2024.

**Coinbase Institutional partnership:** The optional crypto custody and solutions integration through Coinbase Institutional gives Owny a credible path into the crypto-native fund and treasury market without building custody infrastructure itself.

**Global payment friction:** International wire transfers remain expensive (typically $25-50 per transfer plus correspondent bank fees), slow (1-3 days), and opaque. Platforms that aggregate and optimize global payment routing serve a genuinely painful need for companies with international operations, investors, or subsidiaries.

---

## 3. What Customers Did Before

Companies managing capital, investors, and banking across multiple products have historically assembled their own stacks:

**Capital issuance (SAFEs, Notes, Funds):** AngelList (rolling funds, SPVs, syndicates) dominates the startup fund and SAFE market. Carta handles cap table management and some primary issuance. Attorney fees and manual document management handle the rest. For small fund managers, the overhead is proportionally painful: a $5M rolling fund might pay $50,000+ annually in legal and administrative costs that Owny could automate.

**Investor management:** Spreadsheets, Carta, Visible (investor reporting), or custom-built portals. No unified system connects investor identity, commitment tracking, capital calls, and distributions to actual banking and payment execution.

**Treasury and banking:** Mercury (startup banking), Brex (spend management and banking), traditional banks for wire capabilities. None of these natively integrate with cap table or investor management workflows.

**Global wire payments:** Traditional banks (slow, expensive), Wise for Business (cheaper but limited for institutional use cases), SWIFT-connected banks (expensive, relationship-driven). The institutional wire market is expensive and non-programmable for most companies.

**Crypto custody:** Coinbase Custody, Anchorage, BitGo -- separate standalone products with no connection to fiat banking or investor management.

The assembly cost of this stack -- time, integration complexity, reconciliation burden, and multiple vendor relationships -- is the pain Owny targets.

---

## 4. Product Mechanics

Owny operates as a unified capital and banking platform with three main functional layers:

**Capital issuance and investor management:**
The portal enables businesses to issue Funds, SAFEs, and Notes. This is the fund formation and investor onboarding layer -- creating the legal instruments, managing investor commitments, and tracking the capital stack. The investor portal provides document management, capital call mechanics, and investor status visibility.

**Banking and treasury:**
Multi-currency accounts with ACH and wire payment capability globally. This is the banking-as-a-service layer: a business has accounts within Owny's platform from which they can send and receive payments.

**Payment execution (developer API):**
Owny exposes a REST API and ISO 20022 messaging layer for programmatic payment execution:

- Wire payments: Domestic USD (Fedwire, same-day settlement) and international (USD, EUR, GBP, additional currencies by request, 1-3 business day settlement via correspondent banking)
- Accounts and transactions: List accounts, query transaction history with filters
- Webhooks: Subscribe to payment status and deposit events
- ISO 20022: pacs.008 (FIToFICustomerCreditTransfer), pacs.009 (FinancialInstitutionCreditTransfer), pacs.002 (payment status reports)

Two integration channels serve different customer types: REST API (JSON, webhooks, best for fintechs and platforms) and ISO 20022 (XML, pacs.002 status, best for banks and SWIFT members). This dual-channel approach meaningfully expands the addressable customer base beyond fintechs to include financial institutions upgrading to ISO 20022.

**Optional crypto custody:** Via Coinbase Institutional, adding digital asset management to the same portal that manages fiat banking and investor relations.

---

## 5. Key Wedge and Differentiation

Owny's differentiation operates at two levels:

**Integration as the wedge:** No incumbent product combines fund/SAFE issuance, investor management, multi-currency banking, and global wire payments in a single portal. Carta handles cap table. Mercury handles banking. AngelList handles fund structures. Owny's pitch is that the coordination overhead between these systems is itself a meaningful cost, and eliminating it creates operational leverage for small finance teams.

**ISO 20022 as a technical moat:** The decision to build native ISO 20022 messaging (not just REST wrappers) is a significant technical investment that positions Owny to serve banks and SWIFT members -- a customer segment with far larger transaction volumes and willingness-to-pay than startups. The ISO 20022 migration is a multi-year global transition; being a native participant rather than a layer on top of legacy systems is a durable technical advantage.

**Founder credibility in banking regulation:** CEO Umed Latifov served as Vice Chair of the Central Bank of Tajikistan and then Vice Minister of Finance, overseeing the country's payments infrastructure overhaul. This is not startup credibility -- it is the credibility of someone who has operated at the regulatory and infrastructure level of sovereign payment systems. For a product targeting banking relationships, treasury operations, and ISO 20022 compliance, this background is unusually well-matched.

**Coinbase Institutional integration:** The optional crypto custody partnership is a meaningful differentiator for the growing segment of funds and companies managing both fiat and digital assets. This integration is not trivial to replicate for competitors without comparable institutional relationships.

---

## 6. Customer Profile

Owny's customer profile spans three distinct segments:

**Emerging fund managers:** Emerging VCs, SPV managers, search funds, and rolling fund operators who need to issue fund structures, manage investor relationships, and execute capital calls and distributions -- without the overhead of traditional fund administration. This segment is underserved by current tools; AngelList charges significant carry-based fees and Carta focuses on equity cap tables rather than fund structures.

**Growth-stage startups:** Companies that have raised institutional capital and need professional investor portals, multi-currency treasury management, and programmatic payment execution -- beyond what Mercury or Brex provide. Post-Series A companies with international operations, foreign investors, or multi-currency payroll are the natural fit.

**Fintech platforms and developers:** Companies integrating Owny's API to offer wire payment capabilities within their own products. The developer documentation, sandbox environment, and ISO 20022 support are signals of a developer-facing go-to-market.

**Banks and SWIFT members (ISO 20022 channel):** Financial institutions needing to integrate with ISO 20022 rails for cross-border payments. This is the highest-value customer segment but also the longest sales cycle.

The team of 10 and 4 open job postings suggest the company is still in early commercial stage, likely with a mix of direct customer relationships and API-driven distribution.

---

## 7. Business Model and Pricing

Owny's pricing is not publicly disclosed, but the product architecture suggests several revenue streams:

**Transaction fees on wire payments:** Wire transfers are typically charged at $15-50 per domestic transfer and $25-100 per international transfer. With programmatic payment execution at scale, this is a volume-dependent revenue stream with high margins.

**Platform fees / SaaS:** Monthly or annual fees for the investor portal, fund issuance tools, and banking dashboard. Fund administration software typically charges 10-20 bps on AUM or a flat fee ($5,000-$25,000 annually for small funds).

**FX conversion spread:** Multi-currency accounts generate revenue on currency conversion at a spread above the interbank rate. This is standard in the banking-as-a-service model.

**Interest on deposits:** Banking platforms earn net interest margin on customer deposits. In a 4-5% interest rate environment, this can be meaningful on enterprise treasury deposits.

**API access pricing:** Per-call or volume-tiered pricing for the REST API and ISO 20022 integration, particularly for platform partners who embed Owny in their own product.

The S18 batch means Owny has been operating since 2018 (though YC lists 2019 as founding year). Seven years in, with a team of 10 and 4 job postings, the company is clearly not in hypergrowth -- but it is active and generating some revenue. The longevity suggests either a durable niche product or a company that has iterated through several models before arriving at the current position.

---

## 8. Competitive Landscape

**AngelList:** Dominant in rolling funds, SPVs, and startup investing infrastructure. Strong network effects among angels and emerging managers. Weakness: focused on equity-adjacent products, not integrated banking or global payments. Charges 5% carry on some products.

**Carta:** Cap table management, equity plan administration, fund administration for VC firms. Broad but not deep in banking or payment execution. Recent controversies have created customer relations challenges.

**Mercury:** Startup banking. Excellent UX, FDIC-insured via partner banks, API access. Weakness: no capital formation products, no ISO 20022 support, no investor management features.

**Brex:** Spend management, corporate cards, and banking for startups. Recently pivoted toward enterprise. Weakness: not in the capital management space.

**Stripe Treasury:** Payment infrastructure with banking capabilities via BaaS partners. Developer-focused but no capital formation or investor management layer.

**SWIFT / Fedwire direct:** Banks integrating directly. Owny's ISO 20022 channel competes with direct SWIFT connectivity for institutions that need a simpler integration point.

Owny's competitive white space: no well-funded competitor is combining fund issuance + investor management + banking + global wire payments + crypto custody in a single portal. The individual pieces are well-covered; the integration is not.

---

## 9. Expansion Path

Near-term growth levers:

1. **Fund manager community:** The emerging manager market (fund sizes $5M-$50M) is large, underserved, and price-sensitive to the high fixed costs of traditional fund administration. A community-led go-to-market through AngelList alumni, YC alumni networks, and fintech meetups could drive rapid customer acquisition at low CAC.

2. **API distribution:** Fintech platforms building payment products can embed Owny's wire execution layer without building their own banking relationships. A developer-friendly API with sandbox, competitive pricing, and ISO 20022 support could attract developers building treasury, payroll, or accounts payable products.

3. **ISO 20022 migration timing:** The global ISO 20022 migration is ongoing through 2025-2027. Community banks, credit unions, and regional banks that need to update their payment messaging infrastructure represent a meaningful market. Owny's native ISO 20022 implementation at lower cost and faster integration could win a meaningful number of these institutions.

Medium-term platform vision:

4. **Cross-border payment rails:** As Owny's banking relationships and ISO 20022 compliance mature, building direct clearing relationships (rather than relying on correspondent banks) would dramatically improve margin and speed on international transfers.

5. **AI-powered treasury advisory:** Given the "AI-centric" framing in the YC launch title, natural product expansion includes AI-powered cash management recommendations, FX hedging suggestions, and investor communication drafting.

6. **Multi-entity management:** Holding companies, fund-of-funds, and VC firms with multiple portfolio companies need consolidated treasury views and intra-entity transfer capabilities. Building this use case deepens stickiness and increases transaction volume per enterprise customer.

---

## 10. What Is Missing from Public Data

- Revenue and AUM managed: No disclosed revenue, customer count, or assets under management/administration. The longevity without obvious hypergrowth suggests a steady-state niche product, but actual scale is unknown.
- Banking partners: Which bank(s) does Owny partner with for the underlying BaaS infrastructure? This is critical for regulatory compliance, FDIC coverage, and wire payment capabilities.
- Fund structures offered: What specific fund structures can be issued on Owny? LP structures, Delaware LLCs, Cayman vehicles? The legal complexity of multi-jurisdiction fund formation is significant and the documentation is thin publicly.
- Crypto product depth: The Coinbase Institutional integration is mentioned as "optional features." What custody services are actually available -- simple cold storage, staking, DeFi access?
- Regulatory posture: Is Owny registered as an investment adviser (RIA), a money transmitter, or operating under bank partner exemptions?
- Funding history: No public funding rounds visible beyond YC S18. Seven years of operation with 10 employees and no obvious VC-scale financing suggests either profitability, undisclosed external funding, or a bootstrapped model.
- Cap table adjacent competition with Carta: Given Carta's struggles and reputation issues, there may be meaningful customer displacement opportunity. Whether Owny is actively capturing displaced Carta customers is unknown.

---

## 11. Founder Interview Questions

1. You have been operating since 2018/2019 -- seven years is a long runway for a 10-person company. What does your current revenue look like, what is your growth rate, and how are you thinking about the next financing event to scale? What did the business look like in years 1-3 versus today?

2. Your fund issuance product competes with AngelList, which has deep network effects among angels and emerging managers and charges carry rather than fees. How do you win fund managers away from AngelList, and what is your average contract value on the fund administration side?

3. The ISO 20022 support is a technically sophisticated choice that suggests you are targeting banks and SWIFT members, not just startups. What percentage of your current customers are fintech platforms or developers versus fund managers versus financial institutions, and where is your ACV highest?

4. Umed's background as Vice Chair of the Central Bank of Tajikistan and Vice Minister of Finance is unusual for a YC company. How specifically has that regulatory and infrastructure experience shaped Owny's product architecture and banking partner relationships, and does it give you access to institutional banking customers that other fintechs cannot reach?

5. Which bank or banks underlie your banking-as-a-service product, and how does your regulatory structure work -- are you a licensed money transmitter, an RIA, or operating under your banking partner's licenses? How did SVB's collapse affect your banking partner relationships and product continuity?

6. The Coinbase Institutional integration for crypto custody is listed as optional. How many of your customers actually use it, and are there emerging managers specifically choosing Owny because of the crypto custody integration? Is the digital asset fund market a meaningful segment or a future roadmap bet?

7. Your API supports both REST and ISO 20022. What is the split between customers using each channel, and for the ISO 20022 customers, are these banks integrating you as a payment execution layer in their core payment infrastructure, or are these fintechs using ISO 20022 formatting for specific transactions?

8. The global wire market is dominated by SWIFT and correspondent banking with large established players. What is your pricing relative to a company using JPMorgan or Citibank for international wires, and how do you compete on reliability and correspondent bank relationships for exotic currency corridors?

9. The YC launch title mentions "AI-centric capital and banking solutions." What is the actual AI in the product today, and what is your roadmap for AI features -- is this treasury optimization, document automation for fund formation, or something else?

10. A company combining fund issuance, investor management, multi-currency banking, and global wire payments could genuinely be the financial operating system for emerging fund managers. What is preventing you from growing faster into that positioning, and what would you do with a $10M Series A today that you cannot do with current resources?
