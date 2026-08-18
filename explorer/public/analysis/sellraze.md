# Investment Memo: SellRaze

**Batch:** YC F25 | **Status:** Active | **Stage:** Seed | **Location:** San Francisco, CA

---

## 1. Executive Summary

SellRaze is an AI-powered cross-listing and inventory management platform for individual sellers and small resellers in the secondhand goods market. Users point a camera at an item; SellRaze identifies it, prices it using market data, and publishes listings across multiple marketplaces (eBay, Poshmark, Depop, Mercari, Facebook Marketplace) simultaneously. The platform also hosts its own marketplace. With 2,500+ items listed daily representing 326K+ in daily inventory value, and a 6-person team out of YC F25, SellRaze is building the operating layer for the massive and growing recommerce economy.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2023 |
| YC Batch | F25 |
| Team Size | 6 |
| Location | San Francisco, CA |
| YC Group Partner | Aaron Epstein |
| Website | sellraze.com |
| Supported Platforms | eBay, Poshmark, Depop, Mercari, Facebook Marketplace |

SellRaze is available as a mobile app (iOS) and web platform. The product supports cross-listing, inventory tracking, negotiation management, price monitoring, and a proprietary marketplace. The primary use case is the casual-to-semi-professional seller who moves secondhand goods across multiple platforms and struggles with the manual overhead of creating and managing listings.

---

## 3. Problem

The US secondhand market is growing rapidly, but selling remains operationally painful:

- **Listing friction:** Creating a high-quality listing on a single marketplace requires photographing, writing a description, researching comparable prices, selecting appropriate categories, and managing shipping options. Multiplied across marketplaces, this is hours of work per item.
- **Inventory sprawl:** Sellers who list on multiple platforms face the risk of double-selling (a sold item still listed elsewhere), fractured inventory views, and manual status updates.
- **Pricing uncertainty:** Without real-time comparable sales data, sellers routinely underprice (leaving money on the table) or overprice (resulting in low sell-through).
- **Discovery disadvantage:** Individual sellers on large platforms compete with professional resellers who use dedicated listing software and repricing tools.
- **Fragmented toolset:** Existing solutions require significant manual input and lack AI-powered identification from camera.

---

## 4. Solution

SellRaze core product is a mobile-first AI listing engine:

1. **Visual item identification:** Point the camera at any item; AI identifies brand, model, condition, and relevant attributes.
2. **Automated pricing:** Market data analysis surfaces comparable sold listings across platforms to suggest optimal pricing.
3. **One-click cross-listing:** Generates platform-optimized listings (title, description, category, attributes) for each selected marketplace simultaneously.
4. **Inventory dashboard:** Unified view of all active listings across platforms, sold items, items pending shipment, and gross inventory value.
5. **Negotiation management:** Tracks offers and counter-offers across marketplaces in one interface.
6. **Local buyer discovery:** Matches sellers with verified buyers nearby to avoid shipping overhead.
7. **Proprietary marketplace:** SellRaze operates its own marketplace as a destination for buyers, providing an additional demand channel for sellers.

---

## 5. Market Opportunity

The US secondhand market is one of the fastest-growing segments in retail:

- **Market size:** The US recommerce market is projected to reach 70B by 2027 (ThredUp Resale Report). Global secondhand clothing alone is expected to reach 350B by 2028.
- **Seller population:** Platforms like eBay (135M buyers), Poshmark (80M registered users), and Mercari claim tens of millions of active sellers. The addressable seller base for cross-listing tools is in the tens of millions.
- **Tailwinds:** Gen Z and Millennial consumer preference for secondhand, sustainability narratives, and inflation-driven resale behavior are accelerating seller participation.
- **Tool monetization:** Cross-listing tools typically charge 10-50/month per seller. At even modest penetration of the active seller population, the SaaS revenue opportunity is substantial.
- **Marketplace GMV:** SellRaze own marketplace creates a GMV monetization layer (take rate on transactions) in addition to SaaS subscription revenue.

---

## 6. Business Model

SellRaze monetization model likely includes:

- **Subscription tiers:** Free tier for casual sellers, paid plans for semi-professional/professional resellers with higher listing volume, bulk tools, and advanced analytics.
- **Marketplace take rate:** Commission on transactions completed through the SellRaze proprietary marketplace.
- **Premium features:** AI-enhanced listing optimization, bulk listing, price comparison tools.

The daily inventory metric (326K in inventory value across 2,500+ daily items) implies an average item value of approximately 130, consistent with apparel, electronics, and collectibles -- categories with strong resale demand.

---

## 7. Traction

- **Daily listing volume:** 2,500+ items added per day, representing 326K+ in daily inventory value. This implies tens of thousands of active sellers on the platform.
- **App Store presence:** Positive App Store reviews from users praising the ease of cross-listing across eBay, Poshmark, Depop, and Mercari.
- **Marketplace live:** The SellRaze marketplace is operational and publicly browsable, with active inventory across clothing, electronics, and other categories.
- **YC F25 admission:** YC acceptance with Aaron Epstein (a senior YC partner with deep consumer and marketplace expertise) as group partner signals conviction in the team and traction.
- **Founder distribution:** Jeff Mao has a built-in distribution angle via his background in reseller communities, which are tight-knit and word-of-mouth driven.

---

## 8. Team

**Jeff Mao (Co-founder and CEO):** A former high school sneaker reseller who built custom automation software for Nike drops and later reverse-engineered Amazon anti-bot systems (which, according to his bio, caused supply chain disruptions for PS5s, Xbox Xs, and RTX 30-series GPUs). This is an unusually direct founder-market fit: Mao is not an outsider building for resellers -- he was one. His understanding of seller psychology, marketplace dynamics, and the technical infrastructure of e-commerce platforms is native, not learned.

**Tyler Ma (Co-founder and CTO):** Georgia Tech CS student who dropped out to build SellRaze. The rapid product development cycle implied by achieving meaningful daily listing volume with a 6-person team speaks to strong execution velocity.

**Assessment:** This is a rare case of genuine founder-market fit. Mao history of building reseller tools for personal use -- including tools sophisticated enough to impact major e-commerce platforms -- is direct evidence of product instinct. The risk is that both founders are young with limited enterprise experience, but the consumer/prosumer market they address rewards product intuition over enterprise relationships.

---

## 9. Competitive Landscape

| Competitor | Positioning | SellRaze Advantage |
|---|---|---|
| ListPerfectly | Cross-listing for fashion resellers | No AI visual identification; more manual |
| Vendoo | Cross-listing + inventory management | No AI identification; less AI-native UX |
| CrossList | Chrome extension for cross-listing | Not mobile-first; no AI identification |
| eBay/Poshmark native tools | Platform-native listing tools | Locked to single marketplace |
| Depop Seller Tools | Platform-native | Single marketplace only |

SellRaze core differentiator is the AI-powered camera identification workflow, which eliminates the most friction-heavy step of the listing process. Competitors require sellers to manually enter item details; SellRaze automates this. The proprietary marketplace also creates a unique demand channel unavailable to pure cross-listing tools.

---

## 10. Risks

1. **Marketplace API dependency:** SellRaze entire cross-listing value proposition depends on API access to eBay, Poshmark, Mercari, and Depop. Any of these platforms could restrict or revoke API access, as has happened in other markets (e.g., Reddit API pricing changes). This is the single largest existential risk.
2. **Marketplace competition:** eBay, Poshmark, and Mercari have strong incentives to build AI listing tools themselves, which could negate SellRaze differentiation and reduce the attractiveness of cross-listing.
3. **Monetization clarity:** With minimal pricing information publicly available, it is unclear whether SellRaze is currently monetizing or operating on a freemium/growth-first model. The path to sustainable unit economics needs validation.
4. **Power user concentration:** The 2,500 items/day metric may be driven by a small number of high-volume resellers. If these users churn or receive volume discounts, revenue concentration is a risk.
5. **Geographic limitation:** The current marketplace and platform integrations are US-centric. International expansion would require significant regulatory and localization investment.
6. **AI identification accuracy:** Errors in item identification (wrong brand, wrong model, wrong price) lead to misleading listings and erode seller trust. Sustaining high accuracy across the full diversity of items people sell is technically demanding.

---

## 11. Investment Thesis

SellRaze is building in a large, growing, and consumer-behavioral-tailwind-driven market with a product that demonstrably reduces the highest-friction step in the selling workflow. The founder-market fit is exceptional -- Jeff Mao background as a literal practitioner of advanced reseller techniques is rare and valuable. The traction (2,500 items/day, positive App Store reviews, live marketplace) at a team of six suggests strong product-market signal. The primary risks are API dependency and platform competition -- structural risks that are real but manageable through marketplace diversification, own-platform investment, and building seller loyalty before the incumbent platforms mature their AI tools. At the seed stage, this is a compelling bet on a founder who understands his market at a visceral level, in a category with clear consumer demand and a measurable monetization path.

**Verdict: Strong interest; recommend proceeding to diligence on API relationship health, monetization model, and MAU/DAU retention cohorts.**

---

## 10 Questions for the Founders

1. What is your current MRR, and what is the monetization model -- subscription tiers, marketplace take rate, or both? What percentage of your daily active sellers are on paid plans?
2. What is your relationship with eBay, Poshmark, Mercari, and Depop at the API level -- are you on official developer programs, and have any of them flagged your cross-listing activity as a terms-of-service concern?
3. The 2,500 items/day metric is impressive -- what does the distribution of that volume look like? Is it 10 power sellers or 1,000 casual sellers? What is your weekly/monthly active seller count?
4. What is your D30 and D90 seller retention? What is the primary driver of churn, and which product features most strongly correlate with retained sellers?
5. You have a proprietary marketplace -- what is the current GMV transacting on SellRaze own platform versus the external marketplace listings you facilitate? What is your take rate?
6. How accurate is the AI item identification across diverse item categories, and what is your error rate on pricing suggestions? How do you handle edge cases (rare collectibles, damaged items, unlabeled clothing)?
7. What would you do if eBay or Poshmark restricted API access to cross-listing tools? Is there a contingency plan, and what would the revenue impact be?
8. Jeff background in reseller communities is a distribution asset -- are you actively leveraging those communities (sneaker groups, sports card communities, vintage clothing sellers) for user acquisition? What is your CAC by channel?
9. The average inventory value of approximately 130/item suggests sellers are moving mid-to-high-value goods. Are you intentionally targeting this segment, or is this organic? Are there opportunities in lower-value/higher-volume categories?
10. What is the 12-month product roadmap beyond cross-listing -- are you building toward AI-powered sourcing recommendations, shipping optimization, tax reporting, or other seller workflow automation?
