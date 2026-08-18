# Florin — Investment Memo

**Batch:** S26 | **Stage:** Early (Seed) | **Location:** San Francisco, CA | **Team:** 3
**Website:** https://florin.inc | **Sector:** Commercial Insurance / AI / Fintech

---

## 1. Industry Reality and Underlying Pain

Commercial insurance underwriting is one of the last major financial services functions still operating on manual craft. When a broker submits a risk — a robotics manufacturer seeking general liability or a space startup seeking launch coverage — an underwriter manually reads ACORD forms, pulls supplementary documents, reviews loss runs, and uses intuition built over years of experience to price the risk. This process takes days to weeks and is plagued by information asymmetry: applicants disclose only what is asked, leaving enormous exposure gaps hidden in plain sight.

The consequences are systemic. Loss ratios in commercial specialty lines routinely exceed 70-80%. Carriers struggle to differentiate on risk quality because the data-gathering infrastructure does not exist at submission time. Brokers play carriers against each other using opacity as a lever. Binding timelines are so slow that time-sensitive industries — emerging tech hardware, defense contractors, autonomous robotics fleets — frequently go underinsured or pay dramatically above market because so few carriers will touch them quickly. The talent bottleneck is severe: experienced underwriters take 7-10 years to develop genuine pricing instincts, creating a structural scarcity no incumbent has solved.

Simultaneously, the data to underwrite these risks with far greater precision now exists — satellite imagery, permit databases, social media, public records, geospatial hazard layers, regulatory filings — but no traditional carrier has built the infrastructure to ingest it at submission time. The result is a market that systematically misprices risk, is too slow for modern customers, and profits on opacity rather than rigor.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge in 2025-2026 to make a new entrant viable where none was before.

First, multimodal foundation models can now read and interpret ACORD forms with high accuracy, extract structured data from unstructured documents, and reason across heterogeneous data sources — satellite, permits, social media — in a single workflow. This capability did not exist at production quality two years ago.

Second, the addressable market for specialty tech risk is growing rapidly. Robotics, autonomous vehicles, space commercialization, advanced energy, and defense tech are all scaling from niche to mainstream. These are hard-to-place risks with thin incumbent underwriting expertise, making them natural entry points for a carrier willing to build custom models per vertical.

Third, MGA and carrier-lite licensing structures have matured. A new entrant can operate as a full-stack carrier by obtaining appropriate state licenses and leveraging reinsurance capacity — Florin operates under GLARIS INC. as the legal entity — without needing the legacy IT infrastructure of a Hartford or Chubb. The surplus and excess lines (E&S) regulatory framework also allows significant pricing flexibility for novel risks without rate filings in every state.

---

## 3. What Customers Did Before

Brokers placing commercial risk for robotics, space, and defense tech companies had extremely limited options: submit to a handful of specialty carriers or Lloyd's syndicates with multi-week turnaround times, receiving either a declination or a manual quote that may not reflect actual risk quality; use surplus lines markets at premium prices (often 2-5x standard market rates) for anything that looks non-standard; or leave significant coverage gaps for emerging tech risks that incumbents lack actuarial history to price.

Insureds — the tech companies themselves — relied on brokers to navigate this opacity. The best-in-class experience was still weeks-long, expensive, and often incomplete. Smaller robotics or space startups frequently went underinsured not because they did not want coverage but because no carrier would quote them quickly at a rational price.

---

## 4. Product Mechanics

Florin replaces the human underwriter with an AI model that performs the full underwriting workflow autonomously:

1. **Ingestion:** ACORD form parsing extracts structured fields — entity names, locations, revenue, operations descriptions, prior losses — from submitted documents.
2. **Autonomous investigation:** The model proactively researches the risk using external sources: satellite imagery (facility conditions, expansion activity), permit records (construction, zoning), public records (litigation, regulatory actions), and social/web presence (customer complaints, operational incidents). This active due diligence catches exposures applicants omit or understate.
3. **Monte Carlo simulation:** The system simulates tens of thousands of policy-year scenarios, modeling frequency and severity distributions across the identified exposure profile.
4. **Pricing and binding:** The model returns a bindable quote — fully priced — in under a minute. No back-and-forth, no waiting for senior underwriter review.

The product targets liability, products liability, and property lines for hard-to-place tech verticals: robotics, space, advanced energy, and defense.

---

## 5. Key Wedge and Differentiation

Florin's wedge is speed and coverage quality in verticals where incumbents are structurally slow and risk-blind. Differentiation has three layers.

**Speed as table-stakes removal:** A one-minute bindable quote eliminates broker workflow friction that pushes time-sensitive clients into surplus lines at punitive rates. Speed alone is enough to capture demand that incumbents decline to serve efficiently.

**Superior risk investigation as a structural moat:** The central claim — that Florin's model catches exposures that never make it onto the ACORD application — is the real underwriting edge. If validated, this produces lower loss ratios than competitors who price on submitted data alone. Better loss ratios mean Florin can offer more competitive premiums while maintaining margins, creating a flywheel: attract better-quality risks, accumulate loss experience, refine models, improve pricing further.

**Vertical specificity in emerging tech:** Incumbents lack actuarial tables for autonomous robotics fleets or private space launches. Florin builds per-vertical models from first principles, potentially becoming the underwriting authority for categories that will be enormous in 5-10 years.

The legal entity structure (GLARIS INC. d/b/a Florin) suggests pursuit of full carrier licensing rather than fronting on someone else's paper — which gives direct control over loss reserves, reinsurance negotiations, and pricing, avoiding the margin erosion of the MGA model.

---

## 6. Customer Profile

**Primary buyers:** Commercial insurance brokers placing coverage for tech-hardware and frontier-tech companies. Brokers are motivated by speed and quote availability — they want bindable options, not declinations.

**Insureds:** Growth-stage to Series B+ companies in robotics, space tech, advanced energy, and defense tech. These companies have real property, real product liability exposure, and real customers requiring proof of insurance — making coverage non-discretionary.

**Profile signal:** A robotics-as-a-service company operating 50 vehicles across three states needs general liability, commercial auto, and product liability. Traditional markets require 4-6 weeks and may not quote the autonomous vehicle exposure at all. Florin quotes in under a minute and explicitly targets this use case.

The customer is underserved not because they are unbankable but because the incumbent industry lacks tooling to process them efficiently. This is a demand-side market gap, not a credit-quality problem.

---

## 7. Business Model and Pricing

Florin operates as a full-stack carrier — they retain premium, bear risk, and benefit from underwriting profit when loss ratios are favorable. Revenue is gross written premium (GWP) on bound policies. Profitability is the combined ratio (losses + expenses vs. premium collected).

The unit economics are compelling if the AI underwriting thesis holds. If the model genuinely captures more exposure data than manual underwriters, loss ratios improve, which is pure margin. Operating expenses are structurally lower because underwriting staff expense is replaced by model inference compute — orders of magnitude cheaper per submission. Scale comes from processing more submissions with no marginal headcount, unlike a traditional carrier that must hire underwriters proportionally.

Pricing is risk-based per policy, with premium driven by coverage limits, deductibles, and the AI-determined risk profile. Brokers earn standard commission (typically 10-15% of premium), and Florin's economics improve as they build direct distribution over time.

---

## 8. Competitive Landscape

**Incumbent carriers:** Chubb, Hartford, Markel, and Lloyd's syndicates dominate specialty lines. They have deep balance sheets and reinsurance relationships but are structurally slow and lack AI-native underwriting stacks.

**MGA + AI overlays:** Companies like Riskbook, Qantev, and Planck build AI tools sold to existing carriers or MGAs but do not take carrier risk themselves. They improve incumbent workflows without threatening carrier economics.

**Insurtech carriers:** Coalition is the closest analog — a tech carrier that built proprietary risk models in a specialty niche (cyber) and achieved meaningful scale. Florin's model mirrors Coalition's approach applied to physical-world tech risk rather than cyber.

**New entrants:** Several well-funded insurtechs are attempting AI underwriting. The differentiator is whether the model performs autonomous external data investigation (Florin's claim) versus simply digitizing the submission workflow.

The structural barrier to entry is carrier licensing + reinsurance relationships + loss data accumulation. Florin is running the hard path (full carrier), which is expensive and slow to establish but creates durable moats once operational.

---

## 9. Expansion Path

**Near-term:** Establish loss credibility in 2-3 specialty verticals (robotics, space, energy) and prove the loss ratio thesis. The first 18-24 months are about accumulating bound premium and a clean loss-development track record to negotiate better reinsurance terms.

**Medium-term:** Expand verticals (defense tech, climate tech, autonomous vehicles broadly) and policy lines (workers comp, commercial auto). Each expansion leverages the same AI infrastructure with incremental vertical-specific training data.

**Long-term:** Florin's real prize is becoming the primary insurance infrastructure for the next generation of physical-world tech companies — the way AWS became compute infrastructure for software. The proprietary loss data accumulated over years becomes a moat that new entrants cannot replicate, compounding the underwriting advantage. Broker distribution builds naturally as word spreads that Florin will quote quickly on risks others decline.

---

## 10. What Is Missing from Public Data

- **Loss ratio performance:** No public data on whether Florin's model actually produces better loss ratios than incumbent underwriters. This is the entire thesis and is unknowable until they accumulate meaningful policy-years of experience.
- **Reinsurance structure:** Full-stack carrier operation requires reinsurance capacity. Who the reinsurer is, on what terms, and at what quota-share are critical to understanding margin structure and capital efficiency.
- **Carrier licensing status:** GLARIS INC. is the legal entity, but which states have active carrier licenses? Operating as a surplus lines carrier is faster to license but limits market access.
- **Revenue and GWP figures:** No public figures on bound premium volume, number of policies, or revenue.
- **Model validation:** The claim that the AI catches exposures that never make it onto the application is central to the thesis. No independent validation is publicly available.
- **Broker pipeline:** Which brokers are actively submitting to Florin? Broker relationships are critical distribution infrastructure in commercial insurance.
- **Actuarial signoff:** Commercial carriers typically require actuarial certification of pricing models. Whether Florin has an external actuary validating the AI pricing model is unconfirmed.

---

## 11. Founder Interview Questions

1. You describe the AI as catching exposures that never make it onto the application — can you walk through a specific example of an exposure your model identified from satellite imagery or public records that a traditional underwriter would have missed, and how it changed the pricing or bind decision?

2. What is your current carrier licensing structure — admitted carrier, surplus lines carrier, or fronting on a third party's paper — and how does that affect pricing flexibility and reinsurance terms?

3. Who are your reinsurers, at what quota-share, and how did you establish those relationships as a brand-new carrier with no loss history?

4. What is your target combined ratio, and what assumptions about AI-driven loss ratio improvement underpin that target relative to the incumbent market benchmark?

5. How do you handle model error — specifically, what happens when the AI misprices a risk that produces a large loss, and what is your maximum per-occurrence net retained exposure?

6. Which brokers are actively submitting today, and what was the key to getting the first few to trust a one-minute quote from a three-person company over a Lloyd's syndicate?

7. Your three founders come from chip design (TPU team at Google), robotics perception (Tesla), and construction robotics (TerraFirma) — where does insurance domain expertise live on the team, and how are you building actuarial credibility with regulators and reinsurers?

8. The robotics, space, and defense verticals are relatively small today in terms of insurable GWP — what is your estimate of the addressable premium in these categories, and what is the path to $100M in GWP?

9. If an incumbent like Markel or Coalition decides to build a similar AI stack in the next 18 months, what is your sustainable competitive advantage at that point beyond time-to-market?

10. What triggers would cause you to pivot from a full-stack carrier model to an MGA or technology-licensing model, and have you stress-tested that scenario?
