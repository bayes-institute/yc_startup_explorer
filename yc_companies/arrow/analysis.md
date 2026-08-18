# Arrow — VC Analyst Investment Memo

**YC Batch:** S21 | **Location:** Singapore | **Category:** Fintech / E-commerce / Checkout Infrastructure
**Team:** 18 | **Founded:** 2020 | **Website:** arrowcheckout.com
**Data Confidence:** Low — no press coverage, no news articles, no crawled website content; analysis relies primarily on YC profile and founder LinkedIn backgrounds

---

## Industry Reality and Underlying Pain

Southeast Asia's e-commerce market is one of the most dynamic in the world — Shopee, Lazada, and TikTok Shop collectively process hundreds of billions of dollars in gross merchandise volume annually — but the checkout experience for direct-to-consumer brands operating outside these dominant platforms remains fragmented, conversion-destroying, and deeply unsuited to the region's payment infrastructure. When a consumer in Manila or Jakarta lands on a brand's own website and proceeds to checkout, they encounter a process designed for the Western internet: email and password account creation, credit card entry, redirect to a payment gateway, another redirect for 3D Secure authentication, and then a confirmation page that may or may not load reliably on a 4G mobile connection.

This is catastrophically poor design for a market where the vast majority of internet activity happens on mobile devices, where credit card penetration is low (below 10% of adults in most SEA markets), and where preferred payment methods are intensely localized — GCash in the Philippines, GoPay and OVO in Indonesia, PromptPay in Thailand, DuitNow in Malaysia. A brand selling its own direct-to-consumer products needs to integrate with a dozen different payment methods to cover its addressable market, and each integration must be maintained as mobile wallets and bank transfer schemes evolve. The technical burden is prohibitive for most small D2C brands, and the checkout UX they can actually ship is a conversion-rate nightmare.

Cart abandonment rates in SEA e-commerce are estimated at 70-80% (industry benchmark), with checkout friction — particularly account creation requirements and payment method mismatches — accounting for a significant share of that abandonment. For a D2C brand in the region, the difference between a 2% and a 4% checkout conversion rate is the difference between a viable business and a loss-making one.

## Why This Problem Deserves a Company Now

The timing argument for Arrow centers on the structural shift happening in SEA e-commerce from platform-dominated to multi-channel commerce. For the first decade of SEA e-commerce, brands had little reason to invest in their own checkout because all their sales happened on Shopee or Lazada, which handled payments natively. But the cohort of SEA brands that reached meaningful scale on those platforms are now investing in direct channels — their own apps and websites — precisely to escape the 15-25% take rate imposed by the major platforms. This creates demand for a best-in-class branded checkout experience that simply did not exist in meaningful volume three or four years ago.

At the same time, the mobile payments infrastructure in SEA matured dramatically between 2018 and 2022. GoPay, OVO, and GrabPay scaled to tens of millions of users in Indonesia and Singapore. QR code-based payment schemes achieved critical mass across the region. The infrastructure for seamless mobile-native checkout now exists; what was missing was a checkout layer that could aggregate it all and present it to the consumer in a frictionless way.

## What Customers Did Before

D2C brands in Southeast Asia building their own checkout experience had three prior paths. They could use Shopify with a Southeast Asian payment gateway plugin — but Shopify checkout flow was not designed for SEA mobile UX or payment methods, and the plugin ecosystem was fragmented, with each local payment method requiring a separate integration. They could build a custom checkout natively — expensive in engineering time, requiring ongoing maintenance as payment rails evolve, and unlikely to achieve the one-click frictionlessness that consumers accustomed to Shopee checkout expected. Or they could use a regional payment gateway like 2C2P, Omise, or Xendit, which provided the payment rails but offered no checkout UX or stored-credential functionality that would allow repeat customers to check out without re-entering their payment details.

None of these options gave a D2C brand what Arrow promises: a hyperlocal, mobile-first checkout that recognizes returning customers, supports their preferred payment methods, and does not require account creation. The closest analogue globally is Bolt or Shop Pay in North America, but neither has built for SEA payment landscape or mobile-first context.

## Product Mechanics

Arrow product is a hosted checkout layer that D2C brands in Southeast Asia can embed into their e-commerce websites and apps. When a shopper proceeds to checkout on a merchant site, they are presented with Arrow checkout interface rather than a generic payment form. Arrow handles the full checkout flow: customer identification (via phone number or email), payment method selection from the full local menu (credit cards, debit cards, mobile wallets, bank transfers, buy-now-pay-later options), and authentication — all without requiring the shopper to create a new account with the merchant. Returning shoppers who have used Arrow on any other merchant site are recognized automatically, allowing one-click or near-one-click repeat purchases across the Arrow merchant network.

This network effect is the key mechanic: the more merchants that accept Arrow checkout, the more shoppers who have a stored Arrow credential, and the more valuable the checkout becomes to any individual merchant because a larger fraction of their shoppers arrive already identified. The merchant integration is presumably via a JavaScript embed or SDK for web, and a mobile SDK for iOS and Android apps, with backend API calls to Arrow payment orchestration layer that connects to local payment providers in each SEA market (inferred).

## Key Wedge and Differentiation

Arrow differentiation rests on two things that are genuinely hard to replicate. First, the stored credential network — once enough consumers have their payment preference stored in Arrow system, the network becomes self-reinforcing and merchant adoption becomes easier because the time-to-conversion benefit is immediately demonstrable. Second, the team specific payment infrastructure expertise in SEA: Liat Beng Neo (previously GrabPay, Alipay/Ant Financial, and helloPay before the Ant acquisition), Sebastian Roervig (Grab Financial, Daraz/Alibaba, Abra), and Sudhan Raj (scaling apps across six SEA countries, raised from 500 Startups). This is a team that has collectively operated at the center of SEA payment infrastructure build-out, which provides both regulatory relationship capital and a deeply realistic understanding of the technical complexity of local payment integrations.

The closest competitive threat is Shopify own checkout optimization efforts, but Shopify is a horizontal platform that cannot invest deeply in the integration complexity of 15 different SEA payment methods while also serving its global merchant base. Arrow can be — and needs to be — obsessively local in a way Shopify cannot.

## Customer Profile

Arrow immediate customer is the D2C brand operator — the e-commerce manager, Head of Digital, or CTO at a direct-to-consumer brand in Singapore, Malaysia, Indonesia, or the Philippines with a meaningful online store. These buyers evaluate checkout solutions on conversion rate improvement (the primary metric), integration complexity, payment method coverage, and compliance and security certification. The buyer is distinct from the end user (the shopper), which is typical for payment infrastructure. Enterprise D2C brands (with dedicated e-commerce and payments teams) evaluate on data portability, analytics depth, and enterprise support SLAs. SME D2C brands evaluate primarily on price and ease of integration.

## Business Model and Pricing

Arrow revenue model is almost certainly transaction-based — a percentage of gross merchandise volume processed through the checkout (inferred), consistent with the standard payment gateway business model. Take rates for checkout solutions in SEA typically range from 1.5% to 3% of transaction value, depending on the payment method mix and the merchant volume. A SaaS subscription element (monthly fee for access to the platform) is possible but less common in pure checkout businesses where volume-based pricing aligns incentives between Arrow and the merchant (inferred). No pricing is publicly disclosed.

## Competitive Landscape

The primary competitive alternatives are global checkout platforms (Shopify Checkout, WooCommerce extensions, Stripe embedded checkout), which lack SEA-specific optimization, and regional payment gateways (Xendit, 2C2P, Omise, Doku) that provide payment rails but not the stored credential or one-click checkout layer. The most direct analogues and potential competitors are Paymongo (Philippines-focused payment gateway with checkout components) and Midtrans (Indonesia, owned by Gojek ecosystem). Neither has built the cross-border stored credential network that is Arrow central moat claim. Grab own merchant payment products are the most sophisticated competitive threat given GrabPay consumer reach, but Grab developer ecosystem has been notoriously difficult to integrate with and the company has not historically invested in direct D2C merchant checkout as a core business line.

## Expansion Path

The natural expansion path is geographic densification within SEA first — adding Vietnam, Thailand, and the Philippines to the core Singapore, Malaysia, and Indonesia footprint, as each market requires fresh payment method integrations and local entity relationships. After establishing the stored credential network at scale in the consumer-facing dimension, Arrow could expand into data products for merchants (shopper insights, abandonment analytics, segmentation) — similar to how Stripe evolved from payment rails into Stripe Radar fraud detection and other platform services. A buy-now-pay-later integration or own BNPL product is also a natural adjacency, as it addresses the credit-constrained consumer segment that represents a significant share of SEA online shoppers.

## What Is Missing from Public Data

There is almost no public data available about Arrow beyond the YC profile. There are no news articles, no press releases, no disclosed revenue figures, no merchant count, no disclosed funding beyond the YC standard batch investment. The website (arrowcheckout.com) content was not crawled successfully. It is unclear whether the company is still actively operating or has stalled — the team size of 18 could indicate meaningful traction or could reflect a company that has been flat for some time. The zero job postings count is concerning for a company that should be growing its payment integrations and sales team if traction is strong.

## Founder Interview Questions

1. What is your current GMV processed through Arrow checkout, and what does your month-over-month growth rate look like — is the business actively growing or in a plateau?
2. How many merchants are live on Arrow today, and what is the stored credential penetration — what fraction of shoppers arriving at an Arrow-powered checkout are already recognized with stored payment details?
3. The SEA payment landscape changes rapidly — which payment methods did you prioritize first, and how are you managing the integration complexity as new methods (QR code schemes, digital wallets) emerge?
4. Who are your two or three largest merchant customers, and what conversion rate improvement have they documented post-Arrow integration compared to their prior checkout?
5. The team has deep GrabPay and Ant Financial backgrounds — have you leveraged those relationships to secure any preferential access to payment APIs, and do any of those former employers represent a competitive threat in the merchant checkout space?
6. Shopify is expanding aggressively in SEA — are your merchants primarily Shopify-based, WooCommerce-based, or custom-built, and how does that affect your integration strategy?
7. The zero news coverage and zero job postings in the public data are striking — is the company in stealth, revenue-constrained on hiring, or is something else happening strategically that explains the low public profile?
8. What is your take rate per transaction, and what does the unit economics look like per merchant — at what GMV per merchant does the account become profitable for Arrow?
9. How do you think about the competitive moat as GrabPay, Sea Group (ShopeePay), and GoTo Group all have massive consumer payment install bases and are moving into merchant services?
10. What would it take for Arrow to achieve the kind of stored credential penetration that makes the network effect truly self-reinforcing — is there a critical mass number of merchants or consumers you need to reach to see compounding organic growth?
