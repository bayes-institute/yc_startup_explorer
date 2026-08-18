# Uno Wallet -- VC Investment Memo

**Batch:** P26 | **Stage:** Pre-launch / Waitlist | **Team:** 2 | **Location:** San Francisco, CA
**Tagline:** The AI mobile wallet that replaces Apple Pay

---

## 1. Industry Reality and Underlying Pain

Americans collectively own approximately 1.1 billion credit and debit cards and leave an estimated $50-$100 billion in unclaimed credit card rewards on the table annually. The primary reason is decision fatigue: selecting the optimal card for every purchase requires knowing each card's reward structure, rotating quarterly categories, annual benefit status, and merchant category codes -- and making that calculation 30-50 times per month in real time at the point of sale.

The consumer credit card market is deliberately designed to obscure this optimization. Banks profit from the spread between the rewards they advertise and the rewards consumers actually redeem. The average American earns 1.2% cash back equivalent on their spend when optimized card selection across their portfolio could earn 3-6% on the same spend. The gap is not theoretical -- it is a function of cognitive overhead at the checkout counter.

The problem has been documented for years. Apps like CardPointers and MaxRewards attempt to solve it through education and suggestion -- they tell you which card to use before you go to the store. None of them have achieved mass adoption because they require a behavior change (consulting an app before paying) that competes with the friction-free tap-to-pay behavior that Apple Pay and Google Pay have trained into consumers.

Uno's insight is that the optimization must happen at the point of payment, not before. Instead of telling you which card to use, Uno becomes the default wallet and makes the selection automatically. The behavior change required is switching from Apple Pay to Uno -- a one-time switch rather than a per-transaction consultation.

---

## 2. Why This Problem Deserves a Company Now

Three developments create the current opportunity window.

First, the regulatory and technical landscape for third-party mobile wallets has improved. The EU's Digital Markets Act has forced Apple to open NFC access on iOS to third-party wallet apps, which was previously impossible. In the US, similar regulatory pressure is building, and Android has always permitted third-party NFC wallets. Uno's viability as an Apple Pay replacement is contingent on NFC access -- a regulatory change that has recently become more favorable.

Second, consumer awareness of credit card optimization has increased significantly. The travel hacking and credit card points communities have grown substantially, and mainstream consumers have become more aware that they are leaving rewards on the table. The audience receptive to a product like Uno is larger than it was three years ago.

Third, AI models now have sufficient capability to handle real-time merchant categorization, rewards structure lookups, and card selection decisions with low latency and high accuracy. The technical feasibility of an intelligent wallet has crossed a viability threshold.

---

## 3. What Customers Did Before

Consumers trying to optimize their credit card rewards have used four approaches:

**Manual memorization.** Power users memorize which card earns the most in which category (Chase Sapphire for dining, Amex Gold for groceries, Citi Double Cash for everything else) and mentally apply this at checkout. This works for disciplined users with simple card portfolios. It breaks down when cards have rotating categories, when the portfolio grows beyond 3-4 cards, or when the user is tired or in a hurry.

**Dedicated optimization apps.** CardPointers, MaxRewards, and Wallet analyze a user's card portfolio and recommend the best card before each purchase. These apps require active consultation before paying and have limited integration with the actual payment process. Adoption is real but modest -- the friction of consulting the app before tapping is too high for most users.

**Simplification.** Most consumers solve the cognitive overhead problem by carrying one or two cards and accepting suboptimal rewards rather than managing a complex portfolio. This is the majority behavior and the primary outcome Uno competes with.

**Professional management.** High-net-worth individuals sometimes work with financial advisors or credit card consultants to optimize their portfolio. This is a niche market.

Uno's approach -- becoming the default wallet rather than an advisory app -- is genuinely differentiated from the advisory model. It requires less behavior change per transaction at the cost of more behavior change upfront (switching the default wallet).

---

## 4. Product Mechanics

Uno operates as a layer on top of the user's existing card portfolio:

**Card connection:** Users securely connect all their existing credit and debit cards. Uno reads each card's points structure, annual benefits, and rotating category calendar. No new card is required.

**Wallet replacement:** Uno becomes the default mobile wallet, replacing Apple Pay or Google Pay as the default double-click-and-tap experience on the user's phone.

**Real-time routing:** When the user taps to pay, Uno reads the merchant category code and merchant identity in real time, cross-references against each connected card's current reward structure, and routes the transaction to the highest-earning card automatically.

**Invisible optimization:** From the user's perspective, the experience is identical to Apple Pay -- double click, tap, done. The optimization happens behind the action rather than before it.

The product is currently in waitlist mode, which means the core payment routing technology is not publicly available for review. The technical implementation -- how Uno accesses the NFC stack on iOS and Android, how it reads merchant category codes at payment time, and how it handles edge cases (offline payments, international merchants, merchants with miscoded categories) -- is the critical unknown.

---

## 5. Key Wedge and Differentiation

**The invisibility of the optimization is the product's entire bet.** Every previous attempt to help consumers optimize their credit card rewards has required them to do something -- check an app, remember a rule, switch cards manually. Uno requires them to do nothing differently after the initial setup. The behavioral economics of this are correct: the optimization that happens without cognitive overhead will be adopted; the optimization that requires a decision at the point of friction will not.

**No new card required.** The customer objection to most financial products is needing to sign up for something new. Uno explicitly removes this objection -- it works with cards the user already has. This dramatically lowers the activation energy for a skeptical prospect.

**The founder profile is appropriate for the problem.** Mordi Shadpour has an MBA from Harvard and a Bloomberg Terminal background, suggesting finance domain expertise. He is explicitly building the AI that automates your financial life, starting with the decision everyone gets wrong 50 times a month. Saket Joshi's technical background is not publicly described in detail, which limits the technical founder assessment.

---

## 6. Customer Profile

The initial target customer is:
- A US consumer with multiple credit cards (3 or more)
- Meaningfully engaged with credit card rewards -- knows they are leaving points on the table but does not actively optimize
- Comfortable with mobile payments (already uses Apple Pay or Google Pay regularly)
- Willing to switch their default wallet app for a product that demonstrably improves their rewards earning

The power user segment (travel hackers, points maximizers with 10+ cards) is an obvious early adopter group, but they are also the segment most likely to have already built their own optimization habits. The larger and more valuable market is the mainstream consumer who has 3-5 cards, earns rewards inconsistently, and would benefit from automation without wanting to think about it.

---

## 7. Business Model and Pricing

Uno has not published pricing. The likely monetization paths:

**Interchange revenue sharing:** When Uno routes a transaction to a specific card, the card issuer earns interchange fees from the merchant. There is a theoretical argument that card issuers would pay Uno for routing volume to their cards. This is a complex arrangement that would require bank partnerships.

**Premium subscription:** Users pay a monthly fee (likely $5-$15/month) for the optimization service. The value proposition is easy to sell: if Uno earns you an extra $50/month in rewards, a $10/month subscription is a compelling ROI. The challenge is proving the incremental rewards earned.

**Financial product cross-sell:** Uno could eventually recommend new cards to users when it identifies gaps in their portfolio -- a merchant category where none of their current cards earns well. Affiliate fees from card issuers for new card applications are a meaningful revenue stream.

**Data insights:** Aggregated, anonymized spending data across Uno's user base has value to financial services companies for product design and market research. This is a regulatory-risk-laden path that would require careful compliance work.

---

## 8. Competitive Landscape

**Apple Pay and Google Pay:** The primary behavioral incumbents. They have trained consumers to double-click and tap. Any product asking consumers to replace this behavior must offer a compelling reason to switch. Uno's value proposition (you earn more rewards) is the right answer, but the switching cost is non-trivial.

**CardPointers and MaxRewards:** The advisory-model competitors. These tell users which card to use rather than selecting automatically. Uno's fully automated approach should dominate the advisory approach on activation and retention once the product is available, assuming recommendation accuracy is high.

**Card issuers' own optimization features:** Some premium credit cards (Citi, Chase) have built basic optimization hints into their own apps. These are limited to single-issuer optimization and do not address multi-card, multi-issuer portfolios.

**Curve (UK-based):** Curve is the closest existing product to Uno -- a meta-card that charges transactions to whichever of your connected cards you select, with some optimization features. Curve is available in the UK and Europe. Its expansion into the US has been limited by regulatory complexity. If Curve successfully enters the US market, it is a direct competitor with a longer product track record.

**Future bank-provided optimization:** The long-term risk is that banks build real-time optimization directly into their digital wallets. Banks have all the data they need to do this and strong incentives to retain spending on their own cards. If a major bank ships a portfolio-wide optimization feature in their own wallet, it could preempt the market for Uno.

---

## 9. Expansion Path

**Near-term (0-18 months):** Launch the core product from waitlist mode. Prove that real-time merchant category detection and card routing works reliably across a wide range of merchants, payment terminals, and edge cases. Build the initial user base through the points/miles enthusiast community, where word of mouth is strong and early adopters are vocal.

**Medium-term (18-36 months):** Expand the optimization surface beyond card selection to other financial decisions: which card to use for specific purchases based on purchase protections (extended warranty, trip cancellation insurance), which card's annual benefit to use first before expiration, and proactive recommendations for new cards when the portfolio has gaps.

**Long-term:** The stated vision is automating your financial life. The natural expansion from payment optimization is to broader financial automation: bill payment timing, savings account optimization, mortgage refinancing triggers, tax-loss harvesting reminders. This is a much larger product surface that would require significantly more regulatory and compliance work, but Uno's positioning as the AI financial life manager is the correct long-term vision if the wallet product succeeds.

---

## 10. What Is Missing from Public Data

- NFC access on iOS: The biggest technical and regulatory unknown. Uno is described as replacing Apple Pay on iOS. Whether Uno has implemented iOS NFC access and how it handles the Apple Pay default behavior on iPhone is not disclosed.
- Waitlist conversion and early user data: The product is waitlist-only. No activation rate, no retention data, no reward improvement metrics are public.
- Bank and card issuer relationships: Connecting to card reward structures requires either bank API partnerships (likely via Plaid or similar aggregators) or scraping of card benefit pages. The technical approach and any data access agreements are not described.
- Merchant category code accuracy: Real-time merchant categorization is a solved problem for banks but requires access to payment network data. How Uno reads MCCs at the point of sale is not described.
- Regulatory posture: Mobile wallets that store payment credentials and route transactions are subject to various payment regulations. Uno's regulatory compliance status is not described.
- Technical founder background: Saket Joshi's technical background and role in building the payment routing infrastructure is not publicly detailed.

---

## 11. Founder Interview Questions

1. You describe Uno as replacing Apple Pay. On iOS, Apple controls NFC access through the Apple Pay stack. How specifically does Uno integrate with NFC on iPhone -- are you using the recently opened NFC APIs in specific markets, or is Uno currently iOS-limited in a way that constrains your addressable market?

2. The core product promise is real-time card routing at the point of payment. Walk me through the technical architecture: when I double-click to pay, how does Uno know the merchant category in real time, how fast is the routing decision, and what happens when the routing fails or takes too long?

3. You access each connected card's reward structure, rotating categories, and annual benefits. How do you access and keep this data current -- are you using bank APIs (Plaid, MX), scraping card benefit pages, or manually maintaining a database of card reward structures?

4. Curve in the UK has built a similar meta-card product and has been trying to enter the US market. What do you see as your advantage over Curve if they successfully launch a US product while you are still building?

5. The product is on a waitlist. What is the size of the waitlist, what channels drove waitlist signups, and what does your activation plan look like to convert waitlist users to active users?

6. Your business model is not published. How do you plan to monetize -- subscription, interchange revenue sharing, card recommendation affiliate fees, or something else? What have you learned from any early monetization experiments?

7. Banks have all the data they need to build multi-card portfolio optimization into their own wallet apps. Why have the major card issuers not built this, and what makes you confident they will not build it and undercut your market before you achieve scale?

8. What happens when Uno's card routing recommendation conflicts with a user's preference -- for example, the user wants to hit a spending threshold on a specific card to earn a welcome bonus, but Uno routes to a different card? How does the user override the AI's recommendation?

9. Financial products require significant user trust around payment data. What is your security architecture for storing and transmitting payment card credentials, and what compliance certifications do you have or plan to pursue (PCI-DSS, SOC 2)?

10. You are two founders on a Spring 2026 batch. What is the 18-month roadmap from waitlist to meaningful scale -- what does success look like at the end of 2027, and what are the two or three things that could prevent you from getting there?
