# Investment Memo: Grade
**YC Batch:** W26 | **Stage:** Pre-seed / Seed | **Location:** San Francisco, CA | **Team:** 2
**Customers:** 3,200+ creators paid | **Countries:** 190+ | **Volume:** $10M+ paid out

---

## 1. Industry Reality and Underlying Pain

The creator economy and the emerging AI agent economy share an identical financial infrastructure problem: how do you pay for work completed rather than time worked, at global scale, with full regulatory compliance? Traditional payroll infrastructure (Deel, Gusto, Rippling) is built for employment relationships - fixed salaries, regular pay cycles, employee tax withholding. It does not map to performance-based compensation where payment triggers are task completion, content publication, or measurable outcomes.

For brands paying creators: a brand running an influencer campaign across 200 creators in 40 countries faces 200 separate invoice reconciliation events, 40 different tax jurisdictions, identity verification requirements, DAC7 reporting obligations in the EU (mandatory reporting of every platform payment to creators, effective 2024), and the EU Platform Workers Directive (effective December 2026) requiring proof that creators are not misclassified as employees.

The AI agent dimension is equally compelling: as companies deploy AI agents that complete discrete tasks, they need a payment mechanism tied to task completion rather than runtime. Existing payment APIs (Stripe) are generic and do not handle the compliance, tax reporting, or contractor classification questions that agent payments will trigger.

---

## 2. Why This Problem Deserves a Company Now

Two parallel catalysts converge:

**Creator economy regulatory pressure:** DAC7 took effect January 2024, requiring EU-based digital platforms to report all payments to creators annually to their tax authority. Any brand paying EU creators is now subject to this reporting. The EU Platform Workers Directive (by December 2026) adds employment classification requirements. These carry significant penalties and are actively enforced.

**AI agent workforce emergence:** The gig economy for AI - where software agents complete work and receive compensation tied to outcomes - is nascent but directionally clear. Grade's positioning as the API for paying AI agents and contractors based on performance is the first-mover claim in this category.

---

## 3. What Customers Did Before

Brands managing creator payouts historically used: (a) manual invoice collection and bank wire processing - finance teams chasing creator invoices, manually entering bank details, hoping for tax form compliance; (b) generic payment APIs (Stripe, Wise, Bill.com) - these handle money movement but not compliance, KYC, or DAC7 reporting; (c) influencer marketing platforms (AspireIQ, Grin) - these manage campaign workflow but outsource the payment and compliance layer to the same fragmented infrastructure.

The Merchant of Record model - Grade becoming the legal counterparty to every creator - is the structural innovation. By inserting Grade between the brand and creator, the brand's DAC7 obligation, employment classification risk, and tax withholding complexity transfer to Grade.

---

## 4. Product Mechanics

Grade operates as a Merchant of Record for creator and contractor payments:

**Onboarding:** Brands enter creator email addresses. Grade automatically collects tax forms (W-8BEN, W-9, local equivalents) and verifies identity via KYC. Creators never need to create an account on Grade - frictionless for the creator, reducing the back-and-forth that typically delays payments.

**Payment rules:** Brands configure payment triggers - flat fees, performance bonuses, or hybrid structures. Grade calculates each creator's earnings.

**Batch payment:** Brands fund a single balance and approve a batch. Grade distributes individual payments across 190+ countries via local bank transfers, Wise, PayPal, and other local payment methods.

**Compliance output:** Grade handles DAC7 reporting, KYC documentation, and tax form collection. Finance receives a single consolidated invoice from Grade - not 200 individual creator invoices.

**AI Agent payments (emerging):** The same infrastructure (performance triggers, compliance, global payouts) is positioned to apply to paying AI agents for completed tasks.

Pricing is transaction-based (no monthly fees, pay per payout), aligning cost with customer value and removing friction for customer acquisition.

---

## 5. Key Wedge and Differentiation

The Merchant of Record structure is the core wedge. By becoming the legal counterparty, Grade absorbs the compliance risk that brands currently carry informally. This is not a workflow tool - it is a legal and financial structure change. Once a brand has transferred their DAC7 liability and employment classification risk to Grade, switching away requires re-establishing that compliance infrastructure internally or with another MoR - a high switching cost.

Secondary differentiation: the no-account-required creator experience. Most creator payment platforms require creators to register and connect bank accounts. Grade inverts this, dramatically reducing administrative overhead for brands managing hundreds of creators.

The AI agent payments angle is currently a differentiating claim more than a live product, but the positioning is sharp: Grade is the only company explicitly building payroll infrastructure designed to accommodate both human contractors and autonomous AI agents.

---

## 6. Customer Profile

Based on the brands.md page: Revolut, Triips, and Volaro are visible as customers - a mix of fintech startups, travel/hospitality brands, and growth-stage companies with meaningful creator programs but without dedicated compliance teams.

The primary buyer: a growth or marketing team at a brand running influencer or creator programs with 50+ creators in multiple geographies, where the finance team has escalated compliance concerns around DAC7 or creator classification.

The 3,200+ creators paid and 190+ countries metrics are operational volume claims - the underlying brand customer count is not disclosed, but a rough estimate suggests 20-100 brand customers given typical creator-per-campaign distributions.

---

## 7. Business Model and Pricing

No monthly fees - Grade charges per payout transaction. The Merchant of Record model likely generates revenue through: (a) a transaction fee per payout (e.g., 1-3% of payout value plus a flat per-transaction fee); (b) potentially a FX spread on cross-currency payments; (c) a compliance/reporting fee for DAC7 filing services.

Strong unit economics characteristics: revenue scales directly with payment volume, and marginal cost of processing additional payments is low once the compliance and banking infrastructure is in place. The risk is that at low ACV per brand, customer acquisition costs exceed transaction revenue - the company needs brands with high creator payment volumes.

W26 batch (Winter 2026) indicates a very early-stage company. No revenue figures are publicly disclosed.

---

## 8. Competitive Landscape

- **Deel:** Global payroll and contractor management; strong compliance infrastructure but not designed for performance-based payments; primarily employment-contract oriented
- **Gusto / Rippling:** Employee payroll; no creator or contractor-at-scale use case
- **Stripe Connect:** Handles money movement but not compliance, KYC, or DAC7 reporting
- **Tipalti:** Accounts payable automation for high-volume supplier payments; closer competitor for the brand-side workflow, but positioned for traditional AP rather than creator-specific compliance
- **Grin / AspireIQ:** Influencer platforms that include payment functionality; not MoR, not designed for compliance-first global payouts
- **Trolley (formerly Payment Rails):** Creator/contractor payments API; similar space but less explicit about MoR model and AI agent use case

The AI agent payments angle has no direct competitors publicly positioned there - this is a greenfield category.

---

## 9. Expansion Path

**Near-term:** Deepen EU market penetration around DAC7 enforcement urgency. The December 2026 EU Platform Workers Directive deadline creates a hard urgency window that drives brand adoption.

**Medium-term:** Expand from creator payments into broader performance-based contractor payments - freelance platforms, gig economy operators, any company paying workers on outcomes. The infrastructure is identical; the market is much larger.

**Long-term:** As AI agents proliferate and take on discrete economic tasks, they will need payment accounts, tax identities, and compliance treatment. Grade's positioning as the payments layer for both human and AI workers could be the defining category if the AI agent economy develops as projected.

Data network effects: as Grade processes creator payment data across thousands of campaigns, benchmarking data (typical creator fees by category, geography, engagement tier) could become a separate intelligence product.

---

## 10. What Is Missing from Public Data

- Revenue and brand customer count are not disclosed; 3,200+ creators paid is an operational metric that does not reveal the underlying brand customer base or payment volume
- The AI agent payments use case is prominently marketed but appears nascent - no specific AI agent customer case studies or implementation examples are provided
- Merchant of Record economics: taking on DAC7 liability and employment misclassification risk requires insurance, legal reserves, and ongoing compliance infrastructure - the cost structure for carrying this risk is opaque
- W26 batch means this is a very young company; the CEO managed $10M+ in contractor payouts at a prior company but this is the first time building the infrastructure side
- No data on payout volume ($M processed), transaction fee rates, or brand customer retention
- The creator economy has multiple well-funded incumbents - specific positioning against Tipalti, Trolley, and similar platforms needs sharper articulation

---

## 11. Founder Interview Questions

1. You describe Grade as the API for both creator payments and AI agent payments - are these actually two separate products with different technical implementations, or is the same infrastructure serving both? Which is generating revenue today?

2. The Merchant of Record model means Grade carries DAC7 liability, employment misclassification risk, and KYC obligations - what does your legal and compliance infrastructure look like, and what is the cost of carrying that risk?

3. You have paid 3,200+ creators - how many brand customers does that represent, and what is the average monthly payment volume per brand customer?

4. The EU Platform Workers Directive deadline (December 2026) creates an urgency window - how are you targeting EU-exposed brands, and what does your sales cycle look like?

5. Tipalti processes billions in contractor payments annually and has a compliance layer - how are you winning against them in competitive evaluations?

6. The AI agent payments thesis is compelling but very early - have you shipped any production AI agent payment infrastructure, and if so, what does the use case look like?

7. Your no-account-required creator experience is a strong UX differentiator - what percentage of creator payment failures or delays is your current infrastructure experiencing, and how does that compare to brand expectations?

8. You are a 2-person team with 190+ country coverage - how are you managing local banking partnerships, payment rails, and regulatory compliance across that geographic surface area?

9. Lotanna, you managed $10M+ in contractor payouts at your prior company and found the pain firsthand - what was the specific failure in existing tools you could not solve, and is that the same gap your early customers articulate?

10. If Stripe or Deel decides to build an MoR product specifically for creator payments with DAC7 compliance, what is Grade's durable advantage given their existing global payment infrastructure?
