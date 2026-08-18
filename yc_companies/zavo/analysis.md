# Zavo -- VC Analyst Investment Memo

**YC Batch:** F25 (Fall 2025)
**Headquarters:** London, United Kingdom
**Category:** AI Operating System for Restaurants / Hospitality Tech / Embedded Payments / Vertical SaaS
**Team:** 8 | **Website:** https://zavopay.com
**YC Group Partner:** Tom Blomfield
**Data Confidence:** Medium -- product live, detailed feature pages, limited public traction metrics

---

## The Industry Reality and Underlying Pain

The restaurant technology market is a textbook case of fragmentation-induced dysfunction. A typical full-service restaurant in 2025 operates with a cobbled-together stack of 7-12 separate software products: a point of sale system (usually Square, Toast, or a regional incumbent), a separate payment processor (often locked in by the POS vendor at unfavorable interchange rates), a reservation management system (OpenTable, Resy, or SevenRooms), a staff scheduling tool, an inventory management system, a marketing and loyalty platform, a kitchen display system that may or may not talk to the POS, and a back-office accounting integration. None of these were designed to work together. Each has its own login, its own data model, its own customer support team to call when something breaks.

The operational consequences are concrete and measurable. During a Saturday dinner rush, the POS does not know a table has been seated by the reservation system until a server manually updates it. The payment processor batches transactions at the end of the night rather than reconciling in real time with the POS revenue figures. The marketing platform cannot see what a guest ordered because the POS data is not shared with it. A manager who wants to know whether the new prix fixe menu is driving higher revenue per cover has to export three different spreadsheets and combine them manually.

For restaurant operators, this fragmentation is not just operationally frustrating -- it is financially costly. Tips, covers, and margins are thin in hospitality. Any inefficiency in payment processing (non-transparent pricing, delayed payouts), any friction in service (slow POS during a rush, offline payment terminal), or any missed upsell opportunity (no personalized guest history at time of service) directly impacts profitability.

The payments angle is particularly acute. Restaurant payment processing is a $100B+ annual volume market in the US alone. Most restaurant operators are locked into payment processing through their POS provider at bundled rates they neither understand nor chose. The interchange model is opaque. Payouts are delayed 2-3 days. For an industry operating on 5-10% net margins, the difference between 2.3% and 2.7% processing rates on $1M in annual revenue is $4,000/year in pure margin.

---

## Why This Problem Deserves a Company, and Why Now

Zavo's opportunity is the intersection of three trends.

First, the restaurant industry is ready for a full-stack replacement. Toast's $3.4B IPO validated that restaurants would pay for a vertically integrated POS-plus-payments stack. But Toast is a 2012 company with architecture decisions made before modern AI capabilities existed. It is built to integrate -- not to automate. The next generation of restaurant tech will not bolt AI onto a traditional POS; it will rebuild the stack so that AI-driven automation is the default, not the exception.

Second, embedded payments in vertical SaaS is a proven and lucrative model. The mechanics are well-understood: build a vertical SaaS product for a specific industry, integrate payments natively, capture interchange economics that would otherwise go to Square or Stripe. The key is that payment economics -- typically $1-2 per transaction or 0.2-0.5% of GMV above interchange -- are recurring, high-margin, and tied to the customer's business volume rather than their headcount or feature usage. For a restaurant processing $2M/year in card payments, Zavo captures $20,000-40,000 in annual payment revenue before any SaaS fees.

Third, agentic AI is creating a specific new capability in restaurant operations: autonomous workflow management. Zavo's "Zavo Intelligence" and "Zavo Voice" product components suggest the system goes beyond passive software into active operational assistance: automatically routing orders from different channels to the correct kitchen station; identifying service anomalies in real time; analyzing reservation patterns to optimize staffing levels; and proactively prompting servers with upsell suggestions based on table composition and order history.

Tom Blomfield, Zavo's YC group partner, built Monzo -- the UK digital bank that pioneered transparent, real-time consumer payments with instant notifications. His involvement suggests specific domain expertise in building payments infrastructure that is genuinely better than incumbents rather than marginally different. The UK restaurant market, where Zavo is headquartered, is a natural first market: a sophisticated hospitality culture, a dense urban restaurant ecosystem in London, and a payments infrastructure (UK Open Banking, instant payment rails) that is more advanced than the US equivalent.

---

## What Customers Did Before

Restaurants operating before Zavo faced the standard set of painful alternatives:

1. **Toast + separate processors + OpenTable.** The most common enterprise-ish stack. Toast handles POS and payments (at Toast's pricing), OpenTable manages reservations independently, and the two systems share data via an API integration that works until it doesn't. Reconciliation requires manual effort. Guest profiles are fragmented between systems.

2. **Square for Restaurants + third-party booking.** Square's restaurant product is functional for simple operations but lacks sophistication for multi-section, multi-course, high-volume service. Payment processing rates are bundled and non-negotiable.

3. **Legacy regional POS (Micros, EPOS Now, Lightspeed).** Older systems with deep feature sets built over decades -- but not AI-native, not unified, and not designed for the mobile-first, reservation-integrated service model that modern restaurants require.

4. **Custom enterprise stacks for chains.** Large restaurant groups build proprietary integrations between best-of-breed point solutions. This requires internal engineering teams, ongoing maintenance, and is out of reach for independent restaurants or small chains.

Zavo's proposition is to eliminate the integration overhead entirely by building every component natively in one system: POS, payments, reservations, voice ordering, marketing, and multi-location management, all sharing a single data model and coordinated by an AI operations layer.

---

## Product Mechanics

Zavo's product architecture, as described on the website, includes:

**Point of Sale:** A fast, intuitive POS built for busy restaurants. Table management with floor plan visualization, custom sections and user permissions, smart coursing (managing multi-course timing automatically), and kitchen display integration. The system is "offline-first" -- it continues operating without internet connectivity, critical for restaurants where a POS outage during service is a catastrophic event.

**Payments:** Integrated payment processing with flat transparent pricing, acceptance of 100+ payment methods, next-day or instant payouts, PCI-compliant processing, offline payment support, free 5G connectivity, and sub-1-second payment approvals. The handheld payment terminal enables tableside ordering and payment -- the service model increasingly preferred by customers and operators alike.

**Reservations and Table Management System (TMS):** Native reservation management integrated with the POS so that table status, party size, and reservation notes are available at the POS without manual lookup. Guest spend data flows back from the POS to the reservation system, building the guest profile over time.

**Zavo Intelligence:** AI-powered analytics and decision support -- specific capabilities are not fully described on the public page, but the positioning suggests operational analytics and potentially real-time recommendations to floor managers.

**Zavo Voice:** A voice interface -- likely AI-powered voice ordering or voice reservation management, either as a phone-based reservation system, a tableside voice ordering capability, or both.

**Marketing:** Customer-facing marketing tools, presumably including CRM capabilities, targeted offers to repeat guests, and loyalty program infrastructure.

**Multi-location:** Centralized control across brands, companies, and franchises -- the feature set required for restaurant groups and franchise operators to manage multiple sites from a single administrative interface.

The go-live promise -- "within 24 hours" -- is a specific and strong operational claim. Menu migration, hardware installation, and staff training in under 24 hours would be a significant differentiator for operators who are reluctant to switch systems because of the disruption to operations.

---

## Key Wedge: Unified Data Model Enabling AI Coordination

The structural advantage of Zavo's full-stack architecture is that every operational signal flows through a single data model. When a guest makes a reservation, the POS already knows who is coming, how many covers, what they ordered last time, and what the reservation note says. When the table is seated, the kitchen display knows the table's order history and can flag if a returning guest has a known dietary restriction. When the payment is processed, the reservation system automatically closes the table and the guest profile is updated with the evening's spend.

This coordination is only possible without integration overhead because Zavo controls every layer. A restaurant running Toast + OpenTable + a third-party CRM has three separate data models that share partial information on a delay via API. Zavo has one data model that all components read and write simultaneously.

The payments layer is the economic anchor. Embedded payment processing in vertical SaaS creates a revenue stream that grows with customer GMV rather than headcount or feature usage. For Zavo, which is targeting the restaurant segment, the payment volume attached to an active customer is typically $500k-$5M+ per year for a full-service independent restaurant. At a 0.25% net take rate above interchange, that is $1,250-$12,500/year in payment revenue per customer, layered on top of any SaaS fees.

---

## Customer Profile

**Primary customer (near-term):** Full-service independent restaurants and small restaurant groups in London and major UK cities. These operators run 50-200 covers per service, have existing multi-system tech stacks, and are open to switching if the onboarding is low-friction and the operational improvement is visible quickly.

**Enterprise customer:** Multi-location restaurant groups and franchise operators with 5-50 sites. The multi-location management feature is specifically designed for this customer -- centralized control, consistent data, cross-site performance analytics. These customers have higher ACV ($50k-500k+ annually when payments volume is included) and longer sales cycles.

**Expansion to retail:** The original YC launch title mentions "Agentic Point of Sale for restaurants and retail" -- suggesting Zavo has a path into the retail POS market, which shares the same fragmented tech stack problem and offers similar embedded payments economics.

---

## Business Model and Pricing

Zavo's business model follows the proven vertical SaaS + embedded payments playbook:

**SaaS subscription:** A monthly or annual base fee for platform access. For full-service independent restaurants, the likely range is $200-800/month for core POS, reservations, and management features. Enterprise and multi-location pricing is custom.

**Payment processing revenue:** The core economic driver at scale. Flat transparent pricing is a customer-acquisition-friendly positioning; for Zavo, it means capturing the spread between Visa/Mastercard interchange costs and the flat rate charged to customers. At a 0.25% net take rate above interchange, a restaurant processing $2M/year in card payments represents $5,000/year in payment revenue per customer, layered on top of any SaaS fees.

**Hardware margin:** Handheld payment terminals carry a one-time margin on device sale or are subsidized as part of a processing contract. Hardware is the physical lock-in that makes switching painful.

The unit economics are favorable in the same way they are for Toast in the US: the payment revenue attached to a restaurant customer over their lifetime (typically 3-5 years before any meaningful churn) is multiples of the ACV from SaaS fees alone.

---

## Competitive Landscape

| Competitor | Market | Gap vs. Zavo |
|---|---|---|
| Toast | US-primary, expanding to UK | Dominant in US; legacy architecture; not AI-native; processing rates non-transparent |
| Square for Restaurants | Global | Simple operations focus; not AI-native; no multi-location intelligence |
| Lightspeed Restaurant | Global | European presence; modern cloud but not AI-native; complex pricing |
| Tevalis / Tabology | UK-focused | UK market incumbents; legacy architecture; no AI operations layer |
| SevenRooms | Reservations + CRM | Strong in luxury/enterprise hospitality; not a full-stack POS replacement |
| Stripe Terminal | Payments only | Hardware payments; no POS or operations layer |

The most important competitive dynamic is Toast's UK expansion. Toast launched in the UK in 2023 and is aggressively deploying its US playbook. If Toast establishes dominant distribution among mid-market UK restaurants before Zavo reaches scale, Zavo faces a well-capitalized incumbent with a similar integrated POS+payments value proposition.

The second competitive risk is the UK-specific fintech environment. Stripe, Sumup, and Adyen are all active in UK restaurant payments. If any of them acquires or partners with a UK restaurant POS company, they could replicate the integrated stack proposition with significantly more payments infrastructure.

---

## What Is Missing from Public Data

- UK-specific customer count and named reference accounts are not publicly available
- The POS metrics claimed (+22%, -60%, etc.) are not attributed to specific operational categories -- the actual definitions matter for evaluating the claims
- Can Zehebi and Ilkan Gezer have minimal public professional background beyond "Founder @ Zavo" -- their prior experience in restaurants, payments, or enterprise software is not documented
- Pricing and payment processing rates are not publicly disclosed
- The "Zavo Voice" and "Zavo Intelligence" features are named but not described in detail -- whether these are live in production or roadmap items is unclear
- External funding details are not visible in available data
- Staff of 8 for a combined POS + payments + reservations + AI + multi-location product is a significant engineering scope -- how the team is structured matters

---

## Expansion Path

**UK market consolidation:** London is the beachhead, but the UK restaurant market extends to Manchester, Edinburgh, Birmingham, and a dense independent restaurant economy that is underserved by US-centric POS vendors. Establishing 100+ reference customers in the UK creates the distribution foundation for the next phase.

**US market entry:** The US restaurant technology market is 10x larger than the UK. Toast's success demonstrates that US restaurants will pay for integrated POS+payments. Zavo's AI-native differentiation and YC credibility would support a US launch, likely targeting cities with dense independent restaurant cultures where the independent operator audience is most receptive to new entrants.

**Retail vertical:** The original "restaurants and retail" launch description suggests a parallel expansion into retail POS -- coffee shops, boutiques, specialty food retail. The core POS and payments technology is transferable.

**Embedded finance depth:** Payment processing is the first embedded finance product. Working capital advances (lending against future card receivables), business accounts, expense management, and payroll are natural extensions for a platform that already processes the restaurant's revenue. This is the Monzo trajectory applied to restaurant finance -- and Tom Blomfield's direct experience building that product is a material asset.

---

## Ten Founder Interview Questions

1. Tom Blomfield built Monzo, which disrupted incumbent banks with transparent pricing and real-time intelligence. To what extent is Zavo's strategic playbook explicitly modeled on Monzo's approach -- and where does the restaurant context require a fundamentally different strategy?

2. "Go live within 24 hours" is a very specific and operationally ambitious promise for a full POS+payments+reservations replacement. Walk me through what actually happens in those 24 hours for a 100-cover restaurant currently on Toast -- who does the menu migration, hardware installation, and staff training?

3. You have 8 people building POS, payments, reservations, voice, marketing, multi-location, and AI operations. That is a lot of product surface area for a small team. Which of these product lines is the most technically mature today, and which is most likely to be under-engineered relative to what a paying customer would expect?

4. UK restaurant payments is a competitive market with Stripe, Adyen, Sumup, and Square all active. What is your payment processing rate to customers, and what is your net economics above interchange -- and why should a restaurant pay for processing through Zavo rather than negotiating directly with a payments-only provider?

5. The Zavo Intelligence product is positioned as a real-time operations layer. Give me a specific example of an autonomous action the system takes today -- not a recommendation a manager acts on, but something the system does without human approval -- and what the failure mode looks like if that action is wrong.

6. Can and Ilkan, your public bios say only "Founder @ Zavo." What did each of you do before founding Zavo, and what specifically from that experience made you the right people to build an AI operating system for restaurants rather than domain experts with 10 years of hospitality technology experience?

7. Multi-location management is on your product page. How many restaurant groups with 3+ locations are live on Zavo today, and what did the deployment look like -- did they migrate all locations simultaneously, or did they pilot on one location first?

8. The restaurant industry has a reputation for founders who build technology but have never worked a dinner service. What operational problem did you personally encounter, or observe directly, that convinced you this was the right problem to work on?

9. Toast raised $400M before its IPO and has 100,000+ restaurant customers. At what revenue or customer scale does Zavo become defensible against Toast entering the UK market aggressively -- and how do you get there before Toast does?

10. The embedded finance opportunity -- working capital, business accounts, payroll -- is potentially larger than the SaaS revenue. Is that part of the long-term plan, and if so, what regulatory infrastructure would you need to build in the UK to offer lending products to restaurant operators?
