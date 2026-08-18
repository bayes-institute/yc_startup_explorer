# IRBC -- Investment Memo

**Batch:** YC P25
**Founded:** 2024
**Location:** New York City, NY
**Team Size:** 3
**Tagline:** AI-native financial institution for global businesses and agents

---

## 1. Industry Reality and Underlying Pain

Cross-border business banking is broken for most of the world. A startup incorporated in Nigeria, a manufacturer in Indonesia, a digital services company in Colombia -- these businesses face a nearly universal problem: the global financial system was architected for large institutions with established credit histories in developed markets, and it treats everyone else as a compliance risk to be minimized rather than a customer to be served.

The specific failure modes are well-documented:

**Banking access:** Most global fintech founders and businesses cannot open a US or EU bank account without a physical presence, a local entity, extensive KYC documentation that requires weeks of back-and-forth, and often a relationship banking contact at a traditional institution. Neobanks like Mercury, Brex, and Relay have solved this for US-incorporated startups, but their reach stops at US-incorporated entities with US addresses.

**Cross-border payments:** SWIFT international wire transfers cost $25-$50 per transaction, take 2-5 business days, and often lose an additional 1-3% to correspondent bank spread on FX conversion. For a company regularly paying international contractors, suppliers, or employees, this is a meaningful operational tax.

**Yield on operating cash:** Business cash sitting in traditional checking accounts earns near-zero interest. In an environment where money market yields were 5%+ through 2023-2024, the opportunity cost of uninvested operating cash is substantial for businesses with six and seven-figure balances.

**Programmable money for AI agents:** A new and emerging problem is that AI agents conducting business transactions -- paying contractors, receiving customer payments, managing operating expenses -- need financial infrastructure natively accessible via APIs and programmable logic, not designed around human-in-the-loop approval workflows.

IRBC thesis is that stablecoins are the enabling technology that makes a new kind of financial institution possible -- one that can serve businesses globally, settle in seconds rather than days, generate yield on deposits through on-chain mechanisms, and expose fully programmable money interfaces (API and CLI) that human teams and AI agents can consume identically.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make 2024-2025 the right moment for an AI-native stablecoin-powered business bank:

**Stablecoin infrastructure maturity:** USDC and USDT have reached the scale ($150B+ combined market cap) and the regulatory clarity (GENIUS Act in the US, MiCA in the EU) where stablecoin-denominated business accounts are a credible alternative to traditional dollar accounts for many businesses. The settlement speed (seconds versus days), programmability, and yield mechanisms that stablecoins enable are now production-grade.

**Global business formation acceleration:** The number of globally-operating businesses -- digital-first companies, remote-first teams, international freelancers and agencies, and cross-border ecommerce operators -- is growing rapidly. These businesses are structurally underserved by banking infrastructure designed for entities with a single physical location in a developed market.

**Agentic AI business operations:** The emergence of AI agents conducting autonomous business transactions is genuinely novel. An agent that can negotiate contracts, approve invoices, route payments, and manage vendor relationships needs financial infrastructure with API-native access controls, programmable approval logic, and audit trails. No incumbent has built for it -- this is a greenfield market growing rapidly as more businesses deploy agentic AI workflows.

---

## 3. What Customers Did Before

Global businesses without access to traditional banking infrastructure have historically relied on:

- **Payoneer / Wise Business:** Cross-border payment platforms that provide multi-currency accounts and international transfers at lower cost than SWIFT. Neither offers stablecoin settlement, yield on deposits, credit products, or truly programmable money interfaces.
- **Traditional bank correspondent relationships:** Expensive, slow, and often requires local legal entities and account minimums that exclude most startups.
- **Crypto OTC desks:** Businesses wanting to transact in stablecoins use OTC desks for large conversions, but these are not integrated into operational banking workflows.
- **Multiple fragmented tools:** A global startup typically uses Wise for international transfers, Mercury or Brex for a US account, a local bank account in their home country, and manually manages FX exposure across all of them. No unified treasury view.
- **No agent-native banking solution:** For AI agent use cases, there is no prior solution. AI agents currently either operate through human-in-the-loop payment approvals or through API wrappers around existing banking tools not designed for autonomous operation.

---

## 4. Product Mechanics

IRBC is building an AI-native financial institution with the following stated product capabilities:

- **Business banking in 160 countries:** Multi-currency accounts accessible to businesses globally without requiring US incorporation or physical presence.
- **Yield on deposits:** Businesses earn interest on operating cash balances through on-chain stablecoin yield mechanisms (money market funds, lending protocols, or Treasury-backed stablecoin yield products).
- **Visa credit cards:** Physical and virtual business cards issued on the Visa network, with programmatic spend controls.
- **Instant global payments:** Stablecoin-settled international transfers that bypass the SWIFT network, enabling near-instant settlement at lower cost.
- **Local payment processing:** Ability to receive payments as a local -- accepting local bank transfers in various currencies, not just stablecoin-denominated receipts.
- **Programmable money via chat and CLI:** Banking operations accessible through conversational interfaces and command-line interfaces -- the specific interface design choices for AI agents and technical teams who want to script financial operations.

Security infrastructure includes AES-256 encryption at rest, TLS 1.3 in transit, multi-factor authentication, biometric verification, role-based access controls, 24/7 automated threat detection, SOC 2 certification, and a 72-hour incident notification guarantee.

**Important data note:** The public profile data for IRBC shows an unusual overlap with another company, Lyra (a video calling platform). One co-founder (Henry Kwon) has a bio referencing "Building Lyra, the final meeting platform," and the news section references Lyra raising $6M from YC and 468 Capital. This anomaly requires clarification in due diligence.

---

## 5. Key Wedge and Differentiation

IRBC differentiation rests on two theses most existing fintech players have not acted on simultaneously:

**Stablecoin-native infrastructure:** Traditional neobanks (Brex, Mercury, Relay, Ramp) are built on traditional banking rails. They inherit the speed, cost, and geographic limitations of those rails even when offering a modern front-end. IRBC, built natively on stablecoins, can offer near-instant global settlement at a fundamentally different cost structure. The yield capability is also stablecoin-native: on-chain money markets and Treasury-backed stablecoin products offer yields that traditional demand deposit accounts cannot match.

**Agent-native interface design:** The CLI and chat interface choices are specific design decisions for AI agent compatibility. An AI agent managing company finances needs to query balances, authorize payments, and retrieve transaction history through API calls or structured conversations, not through a browser-based GUI designed for human navigation. Building these interfaces from day one positions IRBC for the agentic finance category before any incumbent has recognized the need.

The combination of these two theses -- stablecoin settlement speed and programmable agent-native interfaces -- defines a position that no current player occupies.

---

## 6. Customer Profile

IRBC target customer is a globally-operating business with significant international payment flows, interest in earning yield on operating cash balances, and either a current need for stablecoin-denominated operations or an AI-agentic business workflow requiring programmable money access.

Specific segments: remote-first startups and technology companies with international teams; digital agencies and consulting firms billing international clients; cross-border ecommerce operators; crypto-native businesses (DeFi protocols, blockchain infrastructure) that need banking comfortable with their business model; and companies deploying AI agent workflows where financial operations need to be autonomous. The 160-country reach is critical for serving globally-operating businesses categorically excluded from US neobanks.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Standard neobank revenue model includes: **interchange revenue** (1-1.5% of Visa card spend -- the primary scaling revenue source); **FX spread** (0.5-1.5% on foreign currency conversions -- significant for a 160-country business); **yield spread** (net interest margin if IRBC earns higher yield on underlying stablecoin assets than it passes to customers); and **subscription / platform fees** for API access, CLI access, or advanced programmatic features.

The stablecoin-native model may have lower cost of holding customer funds than traditional neobanks, but regulatory requirements around holding customer funds in stablecoins are an evolving and important variable.

---

## 8. Competitive Landscape

**Traditional business neobanks:** Mercury, Brex, Ramp, Relay -- US-centric, USD-focused, built on traditional banking rails. Strong product quality but geographically limited and not stablecoin-native.

**International business payment platforms:** Wise Business offers multi-currency accounts with competitive FX rates but no stablecoin infrastructure, no AI-native interfaces, and no yield products. Payoneer has broader geographic reach but similar limitations.

**Crypto-native business banking:** Coinbase Business accepts crypto payments but is not designed as primary business banking. Bridge (acquired by Stripe) is a stablecoin API rather than a full business banking platform.

**AI agent finance:** There is no established competitor in the AI agent-native banking category -- this is genuinely greenfield.

IRBC position depends on being early in a market with no established player (agent-native finance) combined with global reach that existing neobanks have not achieved. The execution risk is enormous: building a licensed financial institution across 160 countries with stablecoin infrastructure is a monumental regulatory and operational challenge for a 3-person team.

---

## 9. Expansion Path

1. **AI agent financial infrastructure as a platform:** IRBC could evolve from a business bank into a platform that other companies build AI-agentic financial products on top of -- the CLI and API infrastructure becoming an SDK for giving AI agents financial capabilities.

2. **Stablecoin treasury management:** Sophisticated treasury management products (yield optimization across stablecoin protocols, stablecoin-denominated credit facilities) for businesses with large operating cash positions.

3. **Credit products:** Business credit cards and working capital loans are the highest-margin products in business banking. IRBC transaction history enables underwriting for businesses that lack traditional credit histories -- a massive opportunity in emerging markets.

4. **Geographic depth:** Evolving from global reach with shallow product toward deep local regulatory compliance and local payment method support in specific high-value markets (India, Brazil, Nigeria, Indonesia).

5. **Enterprise AI agent treasury:** Large enterprises deploying autonomous AI agents for procurement and vendor management need institutional-grade programmable money infrastructure with complex approval hierarchies and compliance documentation.

---

## 10. What Is Missing from Public Data

- **Regulatory licensing status:** Operating a financial institution across 160 countries requires either local licenses or partnerships with regulated entities in each jurisdiction. The specific structure is not disclosed -- this is the most critical due diligence question.
- **Founder data ambiguity:** The YC company profile contains data that appears to overlap with another company (Lyra). A co-founder bio references a different company; news items reference a different company fundraise. This requires urgent clarification.
- **Customer count and revenue:** With a 3-person team and founding date of 2024, the company is very early. Whether it has paying customers and whether the product is live in production are unknown.
- **Stablecoin partner and custody infrastructure:** Which stablecoin issuer, custody provider, and blockchain network is not disclosed.
- **Visa card issuance partner:** Issuing Visa cards requires a principal membership or BaaS partner (Marqeta, Lithic, Stripe Issuing). The specific partner matters for regulatory coverage and program economics.
- **160-country claim:** Whether "operate in" means accepting signups, having local banking partnerships, or having local regulatory approval is critical to evaluate.

---

## 11. Founder Interview Questions

1. Your YC company profile appears to contain data associated with a different company (Lyra, a video calling platform). Can you clarify the team composition, whether any co-founders have other active ventures, and whether the IRBC entity has any relationship to Lyra?

2. Operating a financial institution in 160 countries requires enormous regulatory infrastructure. What is your current licensing structure, and which countries are you actually live and operational in today?

3. Your stablecoin-native thesis is compelling, but stablecoin regulation is evolving rapidly in the US (GENIUS Act), EU (MiCA), and many other jurisdictions. How are you structuring your stablecoin operations to remain compliant as regulatory frameworks solidify?

4. The "programmable money for AI agents" positioning is genuinely novel. Do you have any customers or pilots today where AI agents are actively making financial decisions through your infrastructure, and what does that use case actually look like in production?

5. Yield on deposits is a core value proposition. What is the specific mechanism -- on-chain money markets, tokenized Treasuries, or a stablecoin issuer yield product -- and what counterparty risks does the customer bear?

6. What is the competitive moat you see against Bridge (now Stripe stablecoin infrastructure layer) combining with Stripe existing business banking products to offer an equivalent service to global businesses?

7. Your Visa card issuance capability implies either a bank license or a BaaS partnership. Who is your banking partner, and do they have the right to terminate the relationship if regulatory issues arise?

8. With a 3-person team, how are you managing the combination of product development, business development, compliance, and operations that a regulated financial institution requires? What are the first 5 hires you intend to make and in what priority order?

9. What is your current MRR/ARR, how many business accounts are live and active, and what is the average monthly transaction volume per customer?

10. The customer you are building for -- a globally-operating business that wants to bank, earn yield, spend on Visa, make instant global payments, and run AI agents through their finances -- is a sophisticated buyer. Where are you finding these customers today, and what is the typical sales and onboarding timeline?
