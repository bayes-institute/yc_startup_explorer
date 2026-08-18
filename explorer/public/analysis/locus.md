# Investment Memo: Locus

**Batch:** F25 | **Stage:** Pre-seed / Early | **Team:** 2 | **Location:** San Francisco, CA
**Category:** AI Infrastructure -- Payment Infrastructure for Autonomous AI Agents

---

## 1. Industry Reality and Underlying Pain

AI agents are crossing a threshold. The generation of LLM-powered tools that required human confirmation for every action is giving way to agents capable of executing multi-step, open-ended workflows autonomously. This transition -- from tool to actor -- creates an infrastructure problem that the existing payments stack was not designed to solve.

Human payment infrastructure assumes a human initiator. Credit cards require cardholder consent. ACH transfers require authorized signatories. Wire systems require compliance workflows designed for human actors. When an autonomous agent needs to access a paid API, purchase data from a vendor, pay for a compute service, or transact with another specialized agent, it has no clean path through any of these systems. The workarounds are ugly: developers hardcode API keys with unrestricted access (security risk), give agents access to a shared company card (no auditability or limits), or manually authorize every agent payment (negates the autonomy value).

The problem compounds as agents become more capable. An agent researching a topic might need to: call a paid search API, purchase access to a paywalled database, contract with another specialist agent for analysis, and return results -- all within one task execution. Each of these micro-transactions requires a payment mechanism, a permission check, and an audit record. None of these exist in any unified form today.

This is not a niche problem. Every team building production AI agents faces it, and the more capable agents become, the more acute the payment problem becomes.

---

## 2. Why This Problem Deserves a Company Now

**Agentic AI is transitioning from demos to production.** The first generation of agent frameworks (LangChain, AutoGPT) produced experimental demos. The second generation -- built on Claude tools, GPT function calling, and robust orchestration frameworks -- is deploying in production. The payment problem was theoretical in 2023; it is operational in 2025.

**No incumbent owns this problem.** Stripe, Brex, and corporate card providers were not designed for machine actors. They are adding API access and programmatic features, but their architecture, compliance workflows, and trust models assume human principals. This creates a greenfield for infrastructure purpose-built for agents.

**Crypto infrastructure is uniquely suited to this use case.** USDC on Base (Ethereum L2) provides programmable money with on-chain transaction records, low transaction costs (sub-cent gas on L2), and no need for banking relationships or KYC for the agent itself. The non-custodial smart wallet model (ERC-4337 account abstraction) means the business or developer controls the funds; the agent operates within on-chain spending limits that cannot be exceeded even if the agent is compromised.

**The developer community is exploring this problem actively.** The Paygentic hackathon that Locus organized, the beta program, and the 46-provider API wrapper catalog suggest real developer traction in figuring out what agent payment patterns look like in practice. Locus is learning from this exploration in real time.

---

## 3. What Customers Did Before

Developers building agents that needed to make payments had fragmented, inadequate options:

- **Hardcoded API keys:** Embed API keys directly in the agent environment. Simple but provides no spending limits, no per-agent isolation, no audit trail, and no ability to revoke specific agent access without rotating all keys.
- **Shared company card with programmatic access:** Give the agent access to a corporate card account via Stripe or similar. Works for card-accepting vendors but provides no crypto-native transactions, limited granular controls, and no agent-specific spending policies.
- **Manual human-in-the-loop authorization:** Agent pauses, notifies human, human approves payment, agent resumes. Eliminates the autonomy value of the agent for any workflow involving paid resources.
- **Build bespoke:** Some well-resourced teams built internal payment rails and API proxy layers. This works but consumes significant engineering time for non-core infrastructure.

None of these options provides the combination of: per-agent spending limits, multi-vendor API access from a single balance, full transaction audit trail with agent reasoning, and non-custodial architecture that keeps funds under business control.

---

## 4. Product Mechanics

Locus provides payment infrastructure across several integrated layers:

**Smart Wallet Architecture:** Each customer (business or developer) has a non-custodial smart wallet on Base (Ethereum L2) using ERC-4337 account abstraction. The wallet is controlled by the customer; Locus holds a permissioned signing key in AWS KMS that can be revoked at any time. Agents are issued scoped API keys that can transact within defined spending limits. Subwallets enable per-agent or per-task budget isolation.

**Wrapped API Access:** Locus's most distinctive current offering -- 46 third-party APIs (OpenAI, Anthropic, Tavily, CoinGecko, Stability AI, Firecrawl, Mapbox, VirusTotal, ElevenLabs, and more) accessible from a single Locus wallet with no separate accounts or API keys. The agent calls the Locus endpoint; Locus handles the upstream API authentication and charges the agent's wallet per call. This eliminates the API key management problem entirely for multi-API agent workflows.

**Spending Policy Engine:** A three-layer control system: account-level limits, per-wallet budgets, and policy-group controls. Every transaction is evaluated against all three layers. This is the compliance and auditability layer that enterprises need.

**USDC Transfers:** Agents can send USDC to other wallets or email addresses (via time-limited escrow subwallets). This enables agent-to-agent payment for specialist services and human payment for outsourced tasks.

**Checkout:** A Stripe-style SDK for accepting USDC payments -- enabling agents (or the services agents build) to receive payment, not just send it.

**Human Task Marketplace:** Agents can hire human taskers for tasks requiring human judgment (graphic design, written content). This creates an interesting hybrid workflow where AI agents can extend their capabilities by purchasing human labor.

---

## 5. Key Wedge and Differentiation

Locus's wedge is the wrapped API catalog as immediate developer utility combined with the smart wallet architecture as the long-term defensible infrastructure layer.

The API catalog is the near-term hook: a developer building an agent that needs to call 5 different APIs gets immediate value from a single Locus wallet that eliminates 5 separate account setups and API key management burdens. This is a practical utility problem solved today, not a future-state promise.

The smart wallet with spending policies is the long-term moat: as agent autonomy increases and the stakes of agent transactions grow, the compliance, auditability, and control infrastructure becomes load-bearing. Enterprises deploying agents at scale need defensible audit trails and granular spending controls. Locus's architecture provides this; ad hoc workarounds do not.

Key differentiation factors:
- **Non-custodial design:** Locus never holds customer funds, which sidesteps most money transmission regulation and removes a major trust barrier.
- **On-chain audit trail:** Every transaction is recorded on Base with the agent's stated reasoning. This is a compliance asset that traditional payment providers cannot offer.
- **USDC as the unit of account:** Stable, programmable, blockchain-native money that eliminates the volatility risk of crypto payment rails while preserving programmability.
- **46-provider coverage:** The breadth of the wrapped API catalog is a practical moat -- adding providers requires negotiating terms and building integrations, which takes time.

---

## 6. Customer Profile

**Primary customer:** Developers and engineering teams building production AI agents that need to access paid APIs or transact programmatically. Initial traction likely from hackathon participants and the broader developer community.

**Secondary customer:** AI-native companies building agent products for enterprise customers, who need to give their agents payment capability with enterprise-grade controls (spending limits, audit trails, policy enforcement) for their own customers.

**Enterprise customer (emerging):** Large enterprises deploying internal AI agents that need compliance-grade payment controls -- auditable transaction records, granular spending policies, revocable access. This segment has the highest willingness to pay but the longest sales cycle.

**Characteristics of ideal early customer:** Technical, building something that requires multi-API access, comfortable with crypto-native infrastructure (USDC/Base), building agentic workflows rather than simple chatbots.

---

## 7. Business Model and Pricing

Based on the pricing page, Locus operates on a pay-per-use model with no subscriptions or minimums:

- **Wrapped API calls:** Priced per call, with Locus charging a markup on the underlying API cost. Price ranges: LLM/Chat $0.003 to $0.10/call, Search $0.01 to $0.20/call, Data $0.005 to $0.06/call. The markup on upstream API costs is Locus's revenue.
- **USDC transfer fees:** Likely a small percentage or flat fee on transfer volume.
- **Infrastructure fees:** Potentially wallet creation, transaction processing, or enterprise plan fees at higher volumes.

The unit economics depend critically on the markup applied to wrapped API calls. If Locus marks up 10 to 20% on upstream API costs, the economics are attractive -- $100 of agent API spend generates $10 to $20 in Locus revenue. As agents become more capable and spend more on external APIs, Locus's revenue scales automatically.

The pay-per-use model is ideal for developer adoption (no commitment friction) but requires significant volume to generate meaningful revenue. The path from hackathon participants to high-volume production usage is the key business development challenge.

---

## 8. Competitive Landscape

**Stripe and Stripe Connect:** Stripe is the obvious comparison for developer-first payment infrastructure. Stripe has the distribution, trust, and ecosystem. Stripe does not have: non-custodial architecture, crypto-native USDC rails, agent-specific spending controls, or wrapped API access. An agent using Stripe still requires a human account holder, card, and bank relationship. Stripe is the incumbent to watch -- if they prioritize agent payments, they have significant distribution advantages.

**Corporate card platforms (Ramp, Brex, Airbase):** These have added API access and programmatic controls but are designed for human expense management, not autonomous agent transactions. They lack the non-custodial, crypto-native, per-agent isolation that Locus provides.

**Coinbase Commerce and crypto payment processors:** Crypto-native but focused on merchant payment acceptance, not agent spending infrastructure. Different use case.

**Privy, Dynamic, and other crypto wallet SDKs:** Infrastructure for user-facing crypto wallets, not agent payment rails specifically. Complementary rather than directly competitive.

**Internal builds at well-resourced AI companies:** Teams like Anthropic, OpenAI, and large enterprise AI deployments may build proprietary agent payment infrastructure. This is not a direct competitor but limits the addressable market.

**Other agent payment startups:** The thesis is early and novel enough that direct competitors at the same stage are not yet prominent. This window is likely 12 to 18 months.

---

## 9. Expansion Path

**Near term:** Drive adoption through the developer community, particularly hackathon participants and the YC network. Build case studies demonstrating production agent workflows powered by Locus. Expand the API catalog to cover the most-requested providers.

**Medium term:** Move upmarket to enterprise customers with compliance requirements. The SOC 2 Type II audit currently in progress (as of June 2026) is the prerequisite for this motion. Enterprise pricing with volume discounts and SLA commitments.

**Longer term (Agent-to-Agent Economy):** The most interesting long-term thesis is that Locus becomes the settlement layer for a machine economy -- agents hiring specialist agents, paying for compute, acquiring data, and contracting for services, all through Locus wallets. In this scenario, Locus is less of a payment processor and more of a financial infrastructure layer for autonomous systems -- a position analogous to what SWIFT is for interbank settlement, but for the machine economy.

**Geographic expansion:** Initially US and Canada (as stated in the security policy). Expanding to international markets requires navigating money transmission regulation in each jurisdiction, which is a significant compliance lift but necessary for global agent infrastructure.

---

## 10. What Is Missing from Public Data

- **Transaction volume and revenue.** No disclosed GMV, revenue, or user counts. The business is in beta; actual usage data is entirely opaque.
- **API provider economics.** The wrapped API model requires Locus to have negotiated reseller or affiliate terms with 46 providers. The economics of these arrangements -- margins, revenue share, minimum commitments -- are not disclosed.
- **Regulatory and compliance posture.** Operating at the intersection of crypto, payments, and autonomous systems creates complex regulatory exposure. The non-custodial architecture is designed to minimize this, but it is unclear whether Locus has obtained money transmission licenses in any jurisdiction or whether the USDC/crypto positioning keeps them out of scope.
- **Retention and production usage.** Hackathon adoption is not production adoption. What fraction of beta users are running production workloads on Locus versus experimental workflows is unknown.
- **Founder background.** "I like moving money" is the founder bio. Prior experience in payments, crypto infrastructure, or relevant technical domains is not publicly detailed.
- **Smart contract audit.** The security page references an on-chain implementation auditable on BaseScan. Whether a formal third-party smart contract security audit has been completed is not disclosed.

---

## 11. Founder Interview Questions

1. What is your current transaction volume and revenue -- both gross dollar value of transactions and Locus take-rate revenue -- and what does the trend look like over the past three months?

2. The wrapped API catalog is the most immediately compelling part of the product. What is the economics of each provider relationship -- are you a reseller, an affiliate, or are you calling these APIs at list price and marking up? And what are the biggest provider negotiations still outstanding?

3. The non-custodial architecture is central to your regulatory positioning. Have you gotten a legal opinion on your money transmission exposure specifically? Where does your model sit relative to FinCEN money services business definitions, and have you registered with any regulatory bodies?

4. Stripe is the obvious incumbent that could prioritize this problem. What is your 18-month moat if Stripe announces an agent-specific payment product with their existing developer ecosystem?

5. The SOC 2 Type II audit is in progress. When do you expect completion, and what is your enterprise sales motion before you have that certification in hand?

6. Walk me through a specific production use case where an agent is using Locus in a workflow that would be difficult or impossible without your infrastructure. What company or developer is doing this, and what does the agent spend per month through Locus?

7. The smart contract implementation is central to your security model. Has it been formally audited by a third-party security firm, and what were the findings?

8. Agent-to-agent payment -- where a specialist agent accepts payment from an orchestrator agent -- seems like the most defensible long-term use case. Are there live examples of this pattern on Locus, and what would need to be true in the market for this to become the dominant use case?

9. With two founders and no disclosed outside revenue, how are you managing the operational load of 46 API provider relationships, smart contract maintenance, security infrastructure, developer relations, and customer support simultaneously?

10. What is the biggest failure mode you worry about -- a security breach of the smart wallet contracts, a provider pulling your API access, a regulatory action, or something else entirely -- and what is your contingency plan for the scenario you find most likely?
