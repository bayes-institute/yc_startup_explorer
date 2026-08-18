# Haven -- VC Investment Memo

**Batch:** W20 (Winter 2020)
**Stage at YC:** Early-stage B2B SaaS
**Sector:** Fintech / Proptech -- Mortgage Servicing Technology
**Location:** New York City, NY
**Website:** havenservicing.com

---

## 1. Industry Reality and Underlying Pain

The U.S. mortgage servicing industry is an $11 trillion asset class built on technology infrastructure from the 1980s and 1990s. Mortgage servicers and subservicers -- the companies that collect monthly payments, manage escrow accounts, and handle customer service on behalf of lenders -- are sitting on enormous books of borrower relationships they are institutionally incapable of monetizing. Core operational systems (Black Knight MSP, Sagent, ICE Mortgage Technology) were designed for compliance and payment processing, not customer engagement or retention.

Mortgage servicers hold Mortgage Servicing Rights (MSRs), contractual rights to service a loan in exchange for a fee (typically 0.25% annually on the outstanding balance). The economic value of that right collapses the moment a borrower refinances away. Servicers historically had no infrastructure to convert goodwill into durable borrower relationships. In a falling-rate environment, servicers face a wave of runoff and have no digital tools to offer competitive refinance products proactively.

The result: servicers watch tens of billions of dollars of MSR value evaporate to competitors who outbid them on rate comparison sites or were faster to reach borrowers. The average servicer borrower engagement is near zero -- monthly payment reminders and annual escrow statements are the entirety of the relationship. Meanwhile, the 53 million Americans with a mortgage increasingly expect the same app-driven, personalized financial experience they get from neobanks and fintech lenders.

---

## 2. Why This Problem Deserves a Company Now

Three structural forces make 2019-2023 the right window to attack this problem:

**Digital expectation gap is peaking.** The cohort of homeowners who bought in 2015-2022 are millennials and Gen Z who conduct nearly all financial activity via mobile. They will not tolerate a 1-800 number as their primary servicer touchpoint. Servicers that cannot meet this expectation will lose borrowers to digitally native lenders at the next refi or HELOC opportunity.

**MSR as an asset class has matured.** Large nonbank servicers (Pennymac, Mr. Cooper, Lakeview) have accumulated MSR portfolios worth hundreds of billions. They are now sophisticated buyers of technology that extends the economic life of those portfolios. Budget exists; the CFO can calculate a direct return.

**Embedded finance creates a new monetization layer.** Beyond retention, servicers can now offer HELOCs, homeowners insurance, home warranties, and moving services through embedded partnerships. Haven platform -- which surfaces borrower intent signals and presents personalized offers -- is positioned to capture a percentage of the gross profit from each adjacent product. This transforms servicer technology from a cost center to a revenue center.

---

## 3. What Customers Did Before

Prior to platforms like Haven, mortgage servicers handled borrower retention through three inadequate methods:

- **Outbound call centers:** Reactive, expensive, and scripted. Agents had no behavioral data and could not personalize conversations. Contact rates for proactive outbound fell below 5% in many portfolios.
- **Generic email campaigns:** Batch-and-blast newsletters with no segmentation beyond loan balance. Open rates under 15%, click-through rates below 1%. No ability to surface prepayment risk or intent signals.
- **Rate-sheet recapture programs:** When a borrower called to inquire about payoff or refinancing, the servicer would attempt to match a competitor rate. This was entirely reactive. By that point, the servicer had already lost the relationship psychologically.

Many mid-tier servicers had no formal recapture program at all. They simply processed runoff as a cost of doing business, writing down MSR values and redeploying capital into new originations.

---

## 4. Product Mechanics

Haven is a B2B SaaS platform deployed by mortgage servicers, subservicers, and correspondent lenders. The product operates across three functional layers:

**Borrower Intent Intelligence:** Haven ingests behavioral data (login frequency, pages visited, payment patterns, equity position changes) and enriches it with external signals (credit bureau triggers, home value appreciation, local real estate market data). A predictive model identifies borrowers likely to prepay -- either through refinance, sale, or payoff -- in the next 90-180 days. This intent score is the core data product that servicers cannot build themselves.

**Homeowner Digital Hub:** Servicers white-label or co-brand a mobile/web portal through which borrowers can track home equity, explore refinance scenarios, view payment history, and model the impact of extra principal payments. The hub is the engagement surface that creates the behavioral data Haven needs to feed its predictive models -- a data flywheel.

**Personalized Offer Engine:** When Haven models identify high-intent borrowers, the platform surfaces personalized financial offers -- refinance quotes, HELOC products, insurance, home services -- through the hub. Servicer clients either fulfill these offers themselves or connect to Haven partner network. Revenue is generated on conversion.

Key metrics referenced on the product site: 1.4M+ borrowers on platform, 11% engagement rate (implying significant outperformance versus industry baseline), and 11+ lender/servicer clients.

---

## 5. Key Wedge and Differentiation

Haven defensible position rests on two interlocking advantages:

**Proprietary behavioral data corpus:** Every borrower interaction on the platform -- equity check, refi calculator use, insurance quote viewed -- becomes a training signal. After two or three years of operating across 1.4M borrowers, Haven intent models have seen behavioral patterns that no point-in-time credit bureau file can replicate. New entrants cannot replicate this dataset without years of deployment and borrower volume.

**Servicer-side integration depth:** Mortgage servicing systems are notoriously difficult to integrate with. Haven has built the data pipelines to extract loan-level data from the major servicing platforms (MSP, Sagent, etc.) and return behavioral signals back in a format compliance teams accept. This integration work represents 18-24 months of institutional scar tissue. Competitors face the same integration gauntlet before they can serve a single client.

The combination of data moat and integration moat creates a switching cost that compounds over time. A servicer that has deployed Haven for 24 months has trained their staff on the workflow, their compliance team has reviewed the data flows, and their borrowers have adopted the portal.

---

## 6. Customer Profile

**Primary buyer:** VP/SVP of Retention or Chief Revenue Officer at a nonbank mortgage servicer or subservicer. Secondary buyers include lenders with owned-servicing portfolios and correspondent lenders seeking to recapture borrowers at refi time.

**Servicer scale range:** Mid-market to large servicers with $5B-$200B in unpaid principal balance (UPB) are the natural fit. Sub-$5B portfolios have limited budget. Over $200B, servicers typically have in-house technology teams and negotiate from a position of extreme power.

**Trigger event:** MSR portfolio acquisition, a new retention initiative following rate environment shift, or a board mandate to improve recapture rates after a period of elevated runoff.

**Champion profile:** A data-literate head of retention or digital experience who has tried to build internal tools, failed, and is now ready to buy. Has the ear of the CFO because MSR runoff is a balance sheet event.

---

## 7. Business Model and Pricing

Haven operates a B2B SaaS model with likely usage-based components:

**Base SaaS fee:** Annual contract, priced per loan on platform (per-UPB or per-loan-count basis). Industry norms for mortgage servicing technology range from $0.50-$3.00 per loan per month depending on functionality depth. At 1.4M loans on platform, even $1.00/loan/month implies $1.4M MRR ($16.8M ARR) at full utilization -- though actual contracted rates and billing structures vary.

**Performance/conversion fee:** A logical extension is revenue sharing on embedded finance conversions -- HELOC closings, insurance policies bound, or refinance originations. This aligns Haven incentives with servicer revenue goals and provides upside beyond the base SaaS fee.

**Implementation and integration fees:** First-year integration and configuration work likely carries a one-time professional services component, which also creates switching cost.

The business scales with the size of the servicer portfolio, creating natural expansion revenue as servicers grow their MSR books through acquisitions.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Sagent Lending / ServiceMac:** Traditional servicing system vendors adding engagement features, but core DNA is compliance and payment processing, not borrower engagement.
- **Brace:** Focused on loss mitigation and hardship workflows for servicers, a different segment of the servicer relationship stack.
- **Large servicer in-house platforms:** Servicers occasionally attempt to build internal retention portals. These projects rarely succeed at the product quality and data science depth Haven offers.

**Adjacent threats:**
- **Total Expert / Salesforce FSC:** CRM platforms used by loan officers that could expand toward servicer retention. General-purpose CRM lacks the mortgage-specific behavioral models Haven has built.
- **Black Knight (now ICE Mortgage Technology):** The dominant servicing system vendor. Could theoretically add an engagement layer, but their incentive is to protect the core MSP contract, not cannibalize it.

Haven clearest competitive risk is consolidation -- if ICE Mortgage Technology decides to bundle a borrower engagement module into MSP licensing, it could commoditize the category. However, large incumbents have consistently failed to build engaging consumer-facing products and typically allow the gap to be filled by specialists.

---

## 9. Expansion Path

**Short term (0-24 months):** Land-and-expand within existing servicer clients. As servicers grow MSR portfolios through bulk acquisitions, Haven per-loan revenue grows without additional sales motion. Add embedded finance verticals (HELOC, homeowners insurance, home warranty) to increase revenue per loan.

**Medium term (2-4 years):** Move downstream to correspondent and retail lenders who want to retain borrowers before they reach the secondary market. A lender who services their own loans is the ideal customer for both origination and servicing retention tools.

**Long term (4+ years):** Become the operating system for the entire post-close homeowner relationship. The platform that controls borrower equity tracking, insurance, tax, and refinance decisions becomes the distribution channel for every financial product a homeowner needs over a 30-year mortgage lifecycle. International expansion (UK, Australia, Canada) is a logical geographic extension once the U.S. model is proven.

---

## 10. What Is Missing from Public Data

- **Revenue and growth rate:** No public ARR or MRR data. A Series A reference in a founder bio suggests the company has raised a Series A round, but size and valuation are not disclosed.
- **Churn and net revenue retention:** Mortgage servicer contracts tend to be sticky but can be disrupted by M&A. NRR above 120% would indicate strong expansion within accounts.
- **Actual recapture rates delivered:** The 11% engagement stat on the website is promising but the critical metric for servicers is retention rate improvement (percentage of at-risk borrowers retained). Proof of 20-30% improvement in recapture rates would be highly compelling.
- **Servicer concentration:** With 11+ clients, there is meaningful risk that 2-3 large clients represent 60-70% of revenue. If any one large servicer departs or is acquired, the revenue impact is severe.
- **Embedded finance conversion economics:** The offer engine monetization is unproven publicly. What is the average revenue per conversion, and what percentage of engaged borrowers convert on embedded products?
- **Founder departure risk:** Nipun Kant LinkedIn bio indicates he moved to DoorDash after Haven, suggesting he may have left an active operating role. Clarity on current founder involvement and leadership team depth is essential.

---

## 11. Founder Interview Questions

1. Nipun, your LinkedIn describes your Haven role in the past tense and references leading SaaS at DoorDash -- what is your current operating role at Haven, and how is the founding team structured today?

2. You reference 1.4M+ borrowers on platform and 11+ clients -- what is the total contracted ARR today, and what was the growth rate year-over-year for the last two fiscal years?

3. Mortgage servicers are notoriously slow buyers. What is the typical sales cycle length from first contact to signed contract, and what has been your most effective pipeline generation motion?

4. The central economic value proposition to a servicer is improving recapture rates. Can you share anonymized data on the delta in recapture rate before and after Haven deployment for your two or three largest clients?

5. Black Knight (now ICE) and Sagent control the core servicing system relationships. How do you navigate situations where a servicer incumbent system vendor positions a competing engagement module, and have you ever lost a deal to a bundled offering?

6. Your offer engine presents personalized financial products to homeowners. Walk me through the unit economics of a HELOC referral -- what does Haven earn per closed loan, and what conversion rates are you seeing from impression to application to close?

7. Mortgage servicing is a highly regulated environment (CFPB, state regulators). How do you handle compliance review for the personalized offers your platform surfaces, and have you encountered any regulatory friction in your go-to-market?

8. A meaningful share of the servicer market has been consolidating (Lakeview, Mr. Cooper bulk acquisitions). How has M&A activity among your clients affected your revenue -- have you gained or lost loan volume from portfolio transfers?

9. The behavioral data flywheel is your stated moat. What is the minimum borrower engagement volume needed before your prepayment prediction models outperform a standard credit bureau trigger, and how long does it take a new client to generate that signal density?

10. If ICE Mortgage Technology decided to build and bundle a borrower engagement module at zero marginal cost to servicers, what is Haven response strategy, and how long does your current integration and data moat buy you before that threat becomes existential?
