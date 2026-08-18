# Standard AI — VC Investment Memo

**Company:** Standard AI (fka Standard Cognition)
**Batch:** S17 | **Founded:** 2017 | **Status:** Active
**Team:** 150 | **Location:** San Francisco, CA
**Sector:** Retail Tech / Computer Vision / AI-Powered Checkout

---

## 1. Industry Reality and Underlying Pain

Physical retail runs on a labor model that has not fundamentally changed in decades: cashiers scan items, collect payment, and process receipts. Checkout is simultaneously the largest labor cost center in a store and the primary point of customer friction. For a large-format grocery or convenience retailer operating hundreds of locations, checkout labor can represent 30–50% of total store labor costs.

Minimum wage increases across US states have accelerated the economics; a store running 10 checkout lanes at 40 hours per week per lane carries millions of dollars in annual labor cost before factoring in training, turnover, and shrinkage liability. Self-checkout shifted some cost but introduced a new class of problem: unintentional and intentional theft, poor customer experience for large baskets, and the need for human attendants anyway.

Retailers face existential pressure from e-commerce. The physical store's last defensible advantage is immediacy. Frictionless checkout is the logical extension of that advantage: eliminate the queue entirely and the store becomes a materially better experience than ordering online.

## 2. Why This Problem Deserves a Company Now

Three forces aligned in the 2017–2020 window. First, computer vision reached operational sufficiency: deep learning object recognition hit thresholds where it could reliably identify thousands of SKUs under variable lighting and occlusion. Second, camera hardware costs collapsed to where a ceiling-mounted network became a viable capital expenditure within a normal store buildout. Third, Amazon Go validated the market and simultaneously gave traditional retailers a strategic incentive to find an independent, non-Amazon solution. Standard AI positioned as the neutral, retailer-controlled option.

## 3. What Customers Did Before

Before autonomous checkout, retailers had three options. Staffed checkout lanes: high labor cost, finite throughput. Self-checkout kiosks: lower direct labor but requiring attendants, high shrinkage rates. Mobile scan-and-go apps: required behavioral change and honor-system compliance with its own shrinkage exposure. All three options require either significant labor or significant customer behavior change.

## 4. Product Mechanics

Standard AI installs an overhead camera network throughout a retail location, mounted in a grid pattern on the ceiling. Cameras track every person and every product throughout the store. Computer vision models identify which items each customer picks up, puts back, or carries to exit. There is no turnstile, no dedicated exit lane, and no required interaction with hardware by the customer. Payment is linked through an app or to a payment method registered at entry.

The system is software-driven on top of commodity camera hardware — Standard AI's key architectural bet versus Amazon Go's proprietary sensor fusion approach. This makes deployments cheaper, faster, and more retrofittable into existing store footprints. The platform is designed to be licensed to retailers rather than operated as a captive channel: retailers retain their customer relationship and transaction data.

## 5. Key Wedge and Differentiation

Standard AI's primary wedge is positioning as the independent, retailer-owned alternative to Amazon's Just Walk Out. Any retailer deploying Amazon Just Walk Out gives a direct competitor line-of-sight into their transaction volume, product mix, and customer behavior. Standard AI offers the same experience without that concession.

The second lever is hardware agnosticism. Building on commodity cameras rather than proprietary sensors allows retrofitting existing stores, dramatically changing the ROI calculation for a retailer considering a pilot. The third lever is the software licensing model: Standard AI remains a B2B infrastructure layer collecting per-transaction or subscription fees, a cleaner and more scalable model than operating stores directly.

## 6. Customer Profile

Primary customers are large-format and mid-format convenience and grocery retailers: chains with 50+ locations, high throughput, meaningful labor cost pressure, and awareness of Amazon's retail ambitions. Convenience stores, stadium and arena concessions, and airport retail are secondary targets where transaction velocity is high. The buyer is typically a VP of Store Operations or Chief Digital Officer, with IT and facilities sign-off required for the physical installation.

## 7. Business Model and Pricing

Standard AI's model layers B2B SaaS on top of a hardware installation. Revenue likely combines a one-time or amortized installation fee, a monthly platform fee per location, and a per-transaction fee at scale. At 150 employees and with roughly $132M raised through 2021, the company is operating at meaningful scale but has not achieved the exit or revenue multiples that would justify that capital if measured against traditional SaaS benchmarks. The critical question is whether per-location economics are strong enough to justify the capital intensity of each deployment and how quickly a retailer moves from pilot to full rollout.

## 8. Competitive Landscape

Amazon Just Walk Out remains the category-defining product. It expanded into third-party venues (airports, stadiums, small-format retail) even as it retreated from full-size Amazon Fresh grocery in 2024 — a signal about the limits of the technology at large footprints. Zippin was acquired by Diebold Nixdorf in 2023. Grabango shut down in 2023 after failing to raise follow-on capital. Trigo remains active in Europe. The shakeout leaves Standard AI as the primary independent US alternative to Amazon, though it also signals the structural difficulty of the market.

## 9. Expansion Path

Near-term expansion follows store count: more locations per existing customer, more retail chains. Medium-term, the platform expands horizontally into loss prevention analytics, inventory management (real-time shelf-level tracking), and customer analytics (flow, dwell time, zone engagement) — all leveraging the installed sensor network without incremental hardware cost. Europe and Asia represent large convenience retail markets where Amazon's competitive position is weaker.

## 10. What Is Missing from Public Data

Critical unknowns: (1) revenue and revenue growth rate — nine years of operation without a public exit or disclosed metrics is unusual; (2) unit economics per deployment — does each location generate enough recurring revenue to justify installation and compute costs; (3) customer concentration — is revenue distributed across many chains or concentrated in two or three accounts; (4) company health — the website returning a 403 Forbidden error may indicate operational stress, restructuring, or a fundraising process; (5) real-world accuracy and shrinkage rates in production environments; and (6) capital requirements for continued scaling to profitability.

## 11. Founder Interview Questions

1. The autonomous checkout market has seen Grabango shut down and Amazon retreat from large-format grocery with Just Walk Out. What specifically did Standard AI learn from those failures, and how has the product or go-to-market changed as a result?

2. Walk me through the unit economics of a single store deployment today — what does installation cost, what is the monthly recurring fee, and at what transaction volume does a location become profitable for both Standard AI and the retailer?

3. Amazon Just Walk Out has moved aggressively into airports, stadiums, and small-format venues. Is that the same market you are targeting, or are you primarily pursuing a different format or customer segment where Amazon is not the reference competitor?

4. Your website is currently returning a 403 error. What is the current state of operations, and is the company going through a restructuring, a pivot, or a fundraising process?

5. With nine years of history and roughly $132M raised, what are the key milestones that were missed versus plan, and what does the path to profitability look like from where the business is today?

6. How does your system handle edge cases requiring human judgment — contested items, damaged goods, items without barcodes, or customers who pack items into bags before reaching any exit point?

7. What does your customer base look like today in terms of number of locations live, contract structure, and gross margin per location?

8. How do you think about the long-term defensibility of your computer vision IP as foundation models make generic object recognition increasingly commoditized?

9. The retailer-owned positioning versus Amazon has been the core narrative since founding. Has that resonated commercially with enterprise buyers, or have retailers made decisions primarily on deployment economics rather than competitive concerns about Amazon?

10. If you could only retain three members of the current 150-person team and rebuild around them, who are they and what are their functions — what is the true core of the company's value?
