# Investment Memo: Computable

**Batch:** S26 | **Status:** Active | **Location:** New York City, NY | **Team Size:** 2

---

## 1. Executive Summary

Computable is building a financial exchange for GPU compute capacity -- a marketplace and auction platform where buyers can reserve NVIDIA H100 nodes by calendar week, and holders can resell unused capacity on a secondary market. The core insight is that GPU time should trade like a commodity: with price discovery, liquidity, and a standardized contract. As a S26 company, Computable is at the earliest possible stage, but the concept is architecturally sophisticated: a sealed-bid pay-as-bid auction with a fragmentation-minimizing scoring algorithm, a live secondary market with resting bids and offers, and a 2% bilateral platform fee. This is a bet that the GPU compute market will develop the liquidity characteristics of financial commodity markets, and that an independent marketplace operator will own the price discovery and settlement layer.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Computable |
| Website | https://getcomputable.com |
| Batch | YC S26 (Summer 2026) |
| Headquarters | New York City, NY |
| Team Size | 2 |
| Industries | Marketplace, Finance, Cloud Computing, Trading, AI |
| YC Partner | Brad Flora |

Computable operates a two-sided marketplace for GPU capacity reservations. Supply comes from data center operators listing available H100 nodes by calendar week. Demand comes from AI/ML companies, researchers, and enterprises needing compute for training and inference. Computable does not own hardware; it is a pure marketplace and financial infrastructure layer.

---

## 3. Problem Statement

The GPU compute market is structurally broken in three ways:

**1. No spot pricing or futures market.** GPU capacity is purchased through opaque bilateral negotiations with hyperscalers or via spot instances with no price transparency. There is no standardized, publicly discoverable price for a unit of GPU compute at a future date.

**2. No secondary market liquidity.** Companies reserving GPU capacity in advance have no efficient mechanism to sell unused capacity if needs change. Capacity is stranded with no monetization path.

**3. Fragmented supply.** Dozens of GPU cloud providers (CoreWeave, Lambda Labs, Vast.ai, etc.) offer capacity under incompatible terms, making comparison and commitment difficult.

The result is a market where GPU capacity is simultaneously over-reserved by some players and unavailable to others -- a classic market efficiency failure that a well-designed exchange can resolve.

---

## 4. Solution & Product

Computable provides:

**Primary Market (Auction):** A sealed-bid, single-round, pay-as-bid auction for GPU reservations. Each bid specifies whole 8-GPU nodes, a contiguous calendar-week window, and a price per GPU-hour. A proprietary fragmentation-minimizing scoring algorithm selects winners by the combination of price and calendar fit -- ensuring supply inventory is used efficiently rather than stranded in gaps.

**Secondary Market (Marketplace):** After winning an auction, holders can list reservations for resale via resting orders (bids and offers). This creates a secondary market with continuous liquidity and price discovery.

**Delivery:** Winning buyers receive SSH root access to a dedicated virtual machine for the reserved time window.

**Economics:** 2% platform fee charged to both maker and taker on each trade (4% round-trip).

---

## 5. Market Opportunity

The global cloud GPU market was estimated at approximately $3B in 2023 and is projected to reach $50B+ by 2030, driven by AI training and inference. If Computable captures 5-10% of GPU capacity purchases with a 2% bilateral fee, the revenue potential is substantial.

The more relevant analogy is commodity financial exchanges: CME Group generates billions in revenue from futures and options on commodities. If GPU compute becomes a standardized commodity tradeable by the node-week like oil futures trade by the barrel-month, the exchange operating the price discovery layer commands significant pricing power and network effects.

---

## 6. Business Model & Revenue

**Primary Revenue:** 2% platform fee to both buyer and seller on each transaction (4% round-trip economics similar to a financial exchange).

**Secondary Revenue Streams (Potential):**
- Market data licensing (proprietary order flow, price history, auction results)
- Managed services / brokerage for large enterprise customers
- API access for algorithmic trading of GPU capacity
- Financing / credit products for large purchasers

The business model is inherently high-leverage: once the exchange is live and liquid, marginal revenue from additional volume is nearly pure margin. Liquidity begets liquidity -- a classic exchange network effect extremely difficult for competitors to displace once achieved.

---

## 7. Competitive Landscape

| Competitor | Positioning | Key Difference vs. Computable |
|---|---|---|
| CoreWeave / Lambda / Vast.ai | Direct GPU cloud providers | Supply-side players, not neutral marketplace operators |
| AWS/GCP/Azure Spot Instances | Hyperscaler spot markets | Platform-locked, no secondary market, opaque pricing |
| SFCompute | GPU capacity marketplace | Less sophisticated auction/secondary market mechanics |
| Foundry / Together AI | GPU cloud with flexible purchasing | Vertically integrated, not exchange-based |

Computable has no direct competitor building a true financial exchange for GPU compute with open secondary market trading. The key competitive advantage is the combination of auction design sophistication, secondary market liquidity, and neutral positioning.

---

## 8. Team Assessment

Founder information is not publicly disclosed in available data, reflecting the very early stage of the company (S26 batch). The sophistication of the product design -- the auction mechanism with fragmentation charges, the TOS covering Sanctions/Export Controls, margin/deposit mechanics -- suggests at least one founder with deep financial markets or exchange infrastructure background. The New York City location is consistent with financial markets pedigree.

YC partner Brad Flora brings relevant experience in marketplace and B2B SaaS businesses. With only 2 founders and no disclosed team composition, the key diligence questions are: exchange infrastructure experience, GPU/cloud industry relationships for supply acquisition, and financial markets regulatory knowledge.

---

## 9. Traction & Milestones

As an S26 company, Computable is at the earliest stage. Observable signals:
- Platform is live with a functioning marketplace interface (H100 SXM listed)
- Full legal infrastructure in place: detailed TOS (updated August 6, 2026), Acceptable Use Policy, auction rules (Annex A)
- Stripe payment integration operational
- Sanctions/Export Controls compliance framework established
- Genesis Auction announced with formal rules, suggesting first transactions are imminent

---

## 10. Risks & Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Cold start liquidity problem (two-sided marketplace) | Very High | Seed supply side before launch; auction format aggregates demand efficiently |
| GPU supply commoditization (H100 -> H200 -> B200 obsolescence) | High | Support multiple SKUs; contract structure is adaptable |
| Hyperscaler builds competing exchange | High | First-mover liquidity network effects; neutral positioning vs. conflicted hyperscaler |
| Export controls / regulatory risk on GPU resale | High | Sophisticated Sanctions/Export Controls framework already embedded in TOS |
| Customer default on GPU reservations (credit risk) | Medium | 10% deposit requirement; deposit forfeiture on default |
| Small team execution risk (2 founders) | Medium | YC support; hire rapidly post-seed |

---

## 11. Investment Thesis & Recommendation

**Bull Case:** Computable is building the first true financial exchange for GPU compute at exactly the right moment -- when the market is large enough to support liquidity, fragmented enough to need price discovery, and standardized enough (H100/H200 specs) to support fungible contracts. If the company achieves liquidity on both sides of the marketplace, it benefits from classic exchange network effects: liquidity attracts more participants, which deepens liquidity, creating a near-impenetrable moat. The market data business alone (order flow, pricing history, auction results) could be extraordinarily valuable to the AI industry.

**Bear Case:** Exchange businesses are extraordinarily difficult to bootstrap. The cold-start liquidity problem is among the hardest in product development. A well-capitalized competitor (NVIDIA, CoreWeave, AWS) could enter with massive supply-side advantages. The two-person team must execute a two-sided marketplace, a sophisticated auction mechanism, financial compliance, and enterprise sales simultaneously.

**Recommendation: High-Conviction Early Stage Bet.** The concept is technically sophisticated, the timing is right, and the business model -- if liquidity is achieved -- has extraordinary upside. Strong interest at seed stage, contingent on diligence of founder background and early supply-side commitments.

---

## 10 Founder Questions

1. What is your current supply pipeline -- how many data center operators or GPU cloud providers have committed capacity to the marketplace, and what is the total addressable weekly node inventory?

2. What was the outcome of the Genesis Auction? How many bids were submitted, how many were accepted, and what was the total GMV?

3. Walk me through the fragmentation-minimizing algorithm in detail -- has it been validated in live conditions, and how does it perform when inventory is sparse vs. dense?

4. What is your regulatory and legal strategy for operating what functions as a commodity exchange -- have you engaged counsel on CFTC classification and whether GPU capacity contracts could be deemed derivatives?

5. Who are the founders, and what is the background that makes you the right team to build a financial exchange? Do either of you have exchange infrastructure, commodity trading, or GPU cloud operations experience?

6. How are you managing counterparty credit risk beyond the 10% deposit -- what happens if a winning bidder pays the deposit but defaults on the balance?

7. What is your strategy for building secondary market liquidity quickly enough that buyers perceive the secondary market as a real exit option when purchasing in the primary auction?

8. GPU SKUs are evolving rapidly (H100 -> H200 -> B200 -> Rubin). How does your contract standardization strategy evolve as the underlying hardware changes?

9. Have you modeled the impact of NVIDIA DGX Cloud expansion on your supply side -- and what is your strategy if NVIDIA decides to operate a competing exchange directly?

10. What does your path to $10M ARR look like in terms of GMV, take rate, and timeline -- and what are the key milestones that would signal you are achieving escape velocity?
