# AtoB — VC Analyst Investment Memo

**YC Batch:** S20 | **Location:** San Francisco, CA | **Category:** Fintech / Transportation Payments
**Team:** 75 | **Founded:** 2019 | **Website:** https://atob.com
**Data Confidence:** High — extensive public information including multiple funding rounds, news coverage, Forbes valuation reporting, and Uber Freight partnership announcement

---

## Industry Reality and Underlying Pain

The trucking and logistics industry is the literal backbone of the US economy — moving approximately 70% of all freight by value — yet its payments infrastructure is decades behind nearly every other sector. The fuel card, the dominant payment tool for trucking fleets, was originally designed in the 1980s as a closed-loop instrument tied to specific fuel networks. The underlying technology for most fuel cards in the market today is essentially unchanged from this original design: proprietary magnetic stripe cards accepted only at specific networks, slow settlement (days to reconcile), complex and opaque fee structures (transaction fees, network fees, per-gallon "cents off" arrangements with hidden markups), and fraud exposure that costs the industry hundreds of millions of dollars annually.

The specific pain points for fleet operators are numerous. Traditional fuel cards are typically accepted only at specific truck stop networks (Pilot Flying J, Love's, TA Petro) — which limits driver flexibility and often forces inefficient routing to hit network stations. Card acceptance is unreliable, fraud is rampant (fuel card skimming is a major problem), and the "savings" marketed by fuel card providers often mask fee structures that net out to minimal or negative benefit for smaller fleets. Settlement is slow, making it difficult for fleets to understand their actual fuel costs in real-time.

For smaller fleets and owner-operators — which represent the vast majority of US trucking capacity by entity count — the problem is compounded by limited access to working capital. Fuel is typically 25-35% of total trucking operating cost, and purchasing fuel for a week or month of operations while waiting for freight payment (net 30-45 days on many contracts) creates persistent cash flow gaps. Traditional banks and credit card issuers have largely declined to serve this market, viewing trucking operators as high-risk due to asset-heavy balance sheets and volatile income.

## Why This Problem Deserves a Company Now

AtoB was founded in 2019 but became a YC company in 2020 — the timing of which coincides with the beginning of a structural shift in freight markets (stimulus-driven demand surge, supply chain disruptions) that made payments infrastructure inadequacy acutely visible. The deeper enabling force is that modern fintech infrastructure (Stripe, Plaid, Marqeta for card issuance) had matured to the point where a startup could issue a custom credit card accepted anywhere Visa/Mastercard is accepted — bypassing the proprietary network architecture of traditional fuel cards entirely.

The phrase "Stripe for Transportation" in AtoB's self-description captures the core insight: applying the same financial infrastructure modernization that Stripe brought to internet payments to the specific use case of fleet payments. Just as Stripe replaced legacy payment processing with developer-friendly APIs and modern financial infrastructure, AtoB is replacing legacy fuel cards with a modern, accepted-anywhere instrument with real-time data and transparent economics.

The freight technology investment wave of 2020-2022 also created a favorable fundraising environment, and AtoB appears to have used that window effectively — raising to an $800M valuation by August 2022 according to Forbes, then raising $130M in September 2024.

## What Customers Did Before

Fleet operators before AtoB used one of three fuel card systems: WEX/Fleet One (the dominant independent fleet card processor), FleetCor (now Corpay, which acquired Fuelman and other brands), or the proprietary cards issued by truck stop networks (Pilot/Flying J's MyRewards card, Love's Cash Back card). All of these instruments share the same fundamental design: proprietary networks, opaque fee structures, and poor fraud controls. The savings marketed ("10 cents per gallon off") often come with transaction fees and processing markups that partially or fully offset the discount. Small operators with poor credit histories often cannot qualify for these cards and revert to using personal credit cards or cash for fuel purchases.

For working capital needs, small fleets relied on expensive factoring arrangements (selling invoices at 2-5% discount for immediate cash), high-APR business credit cards, or lines of credit from lenders willing to serve the trucking industry (a small and specialized group).

## Product Mechanics

AtoB's flagship product is the AtoB Fuel Card — positioned as a zero-fee fuel card accepted anywhere (explicitly Visa/Mastercard acceptance rather than proprietary network acceptance). "Zero fee" refers to the card issuer fees rather than implying no economics — AtoB earns interchange on transactions, as is standard in the card industry. The "accepted anywhere" positioning is the direct competitive differentiator against proprietary network fuel cards.

The card includes fleet management features: spending controls (set limits by driver, vehicle, or category), real-time transaction tracking (vs. the delayed reconciliation of legacy cards), and fraud prevention controls. These features allow fleet managers to monitor fuel costs in real-time and set policy guardrails on driver spending — a meaningful upgrade from the ex-post reconciliation model of traditional cards.

AtoB's broader platform has expanded to include "modern financial services for transportation": working capital products (likely invoice factoring or lines of credit), payroll solutions for drivers, and payment processing capabilities. The partnership with Uber Freight (announced 2023) and Murphy USA (2025) indicates that AtoB has established significant distribution partnerships that extend its reach beyond direct sales.

The Murphy USA announcement (2025) is particularly notable — Murphy USA is a large independent fuel retailer with approximately 1,700 stations, and branded fuel cards powered by AtoB represent a white-label partnership that extends AtoB's network while generating volume.

## Key Wedge and Differentiation

AtoB's original wedge was the "accepted anywhere" card — bypassing the proprietary network constraint that limits traditional fuel cards. This is a technically straightforward advantage (issue a Visa or Mastercard rather than a closed-loop proprietary card) but was not offered before because legacy fuel card providers built their businesses around proprietary network economics.

Over time, the moat is shifting toward the financial platform layer — not just the fuel card but the broader financial services stack (working capital, payroll, multi-party payments) that creates lock-in through operational dependency rather than just card acceptance convenience. Fleets that use AtoB for fuel, working capital, and payroll have significantly higher switching costs than fleets using only the fuel card.

The Uber Freight and Murphy USA partnerships represent distribution moats — once AtoB's card is the branded instrument for a major fuel retailer's fleet program, the competitive displacement of that relationship requires the retailer to actively switch infrastructure.

## Customer Profile

AtoB serves fleets "of all shapes and sizes," with the specific positioning suggesting that smaller and mid-size fleets (1-50 trucks) are the primary market. Large enterprise fleets (500+ trucks) have dedicated procurement and treasury teams that negotiate directly with WEX or FleetCor for custom arrangements — these are less likely to switch to AtoB without significant price advantage. Owner-operators (1-5 trucks) represent the highest-pain segment: they have the least negotiating power, the worst credit access, and the most inefficient current solutions.

The buyer is the fleet owner or operations manager who controls the fuel spending policy. In small fleets, this is often the owner-operator themselves. In mid-size fleets, it is the dispatch manager or accountant. Enterprise sales to larger fleets would require engaging a VP of Operations or CFO.

## Business Model and Pricing

The fuel card business generates revenue primarily through interchange fees (typically 1-2.5% of transaction value) earned when the card is used, plus potentially spread on working capital products and subscription fees for premium features. "Zero fee" means AtoB does not charge the fleet a transaction fee — the economics come from the issuing bank interchange, not from direct fees to customers. For a mid-size fleet spending $50,000/month on fuel, interchange of even 1% generates $500/month — meaningful at scale across thousands of fleets.

Working capital products (invoice factoring, credit lines) likely carry significantly higher margins — factoring typically generates 1.5-3% per transaction for 30-day advance, which translates to 18-36% annualized yield. These products are where fintech companies serving SMBs typically earn the most margin.

At $800M valuation in 2022 and $130M raised in 2024, AtoB is clearly at meaningful revenue scale — the 2024 fundraise at this stage would typically be associated with tens of millions in ARR. (Inference.)

## Competitive Landscape

WEX (formerly Wright Express) and FleetCor (now Corpay) are the dominant incumbents — both are public companies with billions in market capitalization. WEX processes over $65 billion in payment volume annually across fleet and corporate cards. FleetCor/Corpay similarly operates at massive scale. Both have entrenched distribution through major truck stop networks, long-standing customer relationships, and corporate card programs that bundle fleet fuel with broader T&E spending.

Among newer entrants, Mudflap offers fuel savings specifically for small fleets through a network of negotiated discount stations, competing on price rather than card functionality. Axle (formerly Relay) focuses on trucking financial services including fuel cards and factoring, directly competitive with AtoB. Apex Capital focuses on factoring for trucking companies.

AtoB's scale ($130M raise, $800M peak valuation) puts it significantly ahead of most fintech competitors in this space, but it remains orders of magnitude smaller than WEX or FleetCor. The key competition question is whether AtoB can grow fast enough to establish durable distribution before the incumbents adequately respond to the "accepted anywhere" value proposition.

## Expansion Path

The most logical expansion path is deepening the financial services stack for trucking: insurance (commercial auto is a major fleet expense), payroll optimization, and freight factoring at scale. Each additional financial product increases ARPU and switching cost. Geographic expansion to Canada and Mexico is natural given the cross-border nature of North American freight. International expansion to Europe and Latin America is longer-term but represents large markets with similar legacy payment infrastructure problems.

The white-label partnership model (Murphy USA, Uber Freight) represents a significant distribution strategy — rather than AtoB acquiring each fleet customer directly, it can power the financial product behind major fuel retailer and freight platform brands, accessing their installed customer bases.

## What Is Missing from Public Data

Specific revenue, gross margin, and unit economics are not public. The number of active fleet customers and total payment volume processed annually are not disclosed. The current status of the $800M valuation (achieved in 2022 in a bull market) is unclear in the context of the 2024 $130M raise — the 2024 valuation is not specified in public reporting. Customer churn rate and net revenue retention are not disclosed. The details of the Uber Freight and Murphy USA commercial arrangements (white-label economics, exclusivity) are not public.

## Founder Interview Questions

1. What is your current total payment volume annually, active fleet customer count, and revenue run rate, and how have these trended since your peak $800M valuation in 2022?

2. The Murphy USA and Uber Freight white-label partnerships are significant distribution milestones — what are the economics of those arrangements, and how does white-label volume compare to direct sales volume?

3. "Zero fee" is your primary value proposition — but WEX and FleetCor also offer various fee-free structures through negotiated relationships. How do you hold the value proposition as incumbents increasingly match your pricing rhetoric?

4. Working capital (factoring, credit lines) is likely a higher-margin product than the fuel card — what percentage of your customers use working capital products, and what is the penetration and margin improvement you see when a fuel card customer adds working capital?

5. Small fleets and owner-operators are the highest-pain segment — how do you underwrite credit risk for a 1-3 truck owner-operator with no formal credit history, and what are your actual charge-off rates?

6. The 2024 $130M raise came in a more challenging fintech environment than 2022 — what was the valuation at the 2024 raise, and does it represent an up-round or down-round from $800M?

7. Your team is now 75 people — what does the function breakdown look like (engineering, sales, risk, operations), and where are you adding headcount in the next 12 months?

8. Fraud is endemic in the fuel card market — what is your fraud rate as a percentage of transaction volume, and how does it compare to WEX or FleetCor's disclosed fraud figures?

9. Electric vehicles are beginning to penetrate the commercial fleet market — how are you thinking about the long-term transition from fuel spending to electricity spending, and does your card acceptance at EV charging networks currently exist?

10. The trucking market has been in a prolonged freight recession since late 2022 — how has the decline in freight rates and fleet formation affected your customer acquisition and churn over the past 24 months?
