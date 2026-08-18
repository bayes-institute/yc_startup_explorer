# AmpUp -- VC Analyst Investment Memo

**YC Batch:** W19 (Winter 2019) | **Location:** San Francisco, CA | **Category:** Climate, Electric Vehicles
**Team:** 1 founder listed (Thomas Sun) | **Founded:** 2018 | **Website:** ampup.io
**Data Confidence:** Low -- website crawled but only cookie consent loaded; YC profile provides primary data

---

## Industry Reality and Underlying Pain

Commercial EV charging presents a fundamentally different infrastructure challenge than residential charging. A homeowner who installs a Level 2 charger in their garage faces a simple problem: plug in at night, full battery in the morning. But a workplace, multi-unit dwelling (MUD), or fleet depot faces a far more complex set of challenges: multiple vehicles competing for charging simultaneously, varying dwell times and charging needs, cost allocation across multiple users or cost centers, billing and payment processing, real-time monitoring for outages, and load management to avoid demand charge spikes on commercial electricity bills.

The EV charging market for commercial locations in the US was, as of AmpUp's founding in 2018, dominated by ChargePoint and Blink -- companies that had built network infrastructure for public fast charging but whose software and hardware were not well optimized for the specific characteristics of workplace and MUD charging. The specific pain at commercial locations was: unreliable charging sessions that required staff intervention to resolve, lack of real-time visibility into charger status, absence of cost allocation tools for multi-user environments, and difficulty managing the load across multiple chargers to avoid utility demand charges.

AmpUp's tagline -- "as simple and reliable as LED lights" -- captures the aspiration precisely. LED lights require no management, no IT staff, and no maintenance beyond occasional bulb replacement. Commercial EV charging in 2018 required all three.

## Why This Problem Deserves a Company Now (Historical Context)

AmpUp was founded in 2018 and joined YC W19, which was ahead of the mainstream EV adoption curve. The enabling conditions at that time were: Tesla had demonstrated that EVs were desirable for mainstream consumers (Model 3 was shipping in volume); California mandate for zero-emission vehicles was driving commercial fleet electrification; and the commercial EV charging market was large enough to build a business but not yet so crowded that the window was closed. The W19 timing was advantageous in retrospect -- AmpUp had several years to build product and acquire market share before the EV charging space became intensely competitive in 2021-2023.

## What Customers Did Before

Before AmpUp and similar software platforms, commercial EV charging site owners had two options. First, deploy ChargePoint or Blink hardware with their proprietary network software, accepting the limitations of those platforms (high hardware cost, limited customization, mediocre reliability). Second, deploy "dumb" Level 2 EVSE hardware with no network connectivity, which was cheap but provided no monitoring, no billing, and no load management. The result was either expensive network hardware with mediocre software or cheap hardware with zero management capability.

## Product Mechanics

Based on the YC profile and the limited website content that loaded, AmpUp operates as an OCPP-certified EV charging management software platform (confirmed from the crawled website description). OCPP (Open Charge Point Protocol) is the industry standard that allows AmpUp's software to work with any OCPP-compatible hardware, not just AmpUp-branded chargers. This is a critical architectural choice: by being hardware-agnostic, AmpUp can be deployed on existing installed chargers rather than requiring hardware replacement.

The target segments are workplaces, multi-unit dwellings (MUDs), and fleet depots -- specifically locations where vehicles dwell for six or more hours. This dwell time profile is important: it allows for smart load management (staggering charging sessions to flatten the load curve and avoid demand charges) that is not possible at fast-charging stations where vehicles park for 20-30 minutes.

The YC profile mentions AmpUp achieved 8th in market share in the commercial Level 2 charging sector in the US within two years -- which is a meaningful market position given the number of companies competing in this space. The "dominant growth channel in the commercial lighting vertical" mentioned in the profile suggests AmpUp had identified an unusual distribution channel: selling EV charging infrastructure through commercial lighting contractors who were already selling LED lighting to commercial facilities -- a channel that competitors were not using.

## Key Wedge and Differentiation

The hardware-agnostic approach (OCPP-certified software that works with any hardware) is the first differentiation: it allows AmpUp to sell into sites that already have installed chargers rather than requiring a rip-and-replace sale. The lighting contractor distribution channel (inferred from the "commercial lighting vertical" mention) is the second differentiation: commercial lighting contractors have trusted relationships with facility managers at exactly the target customer type (workplaces, MUDs) and are selling services adjacent to EV charging. This channel is not obvious and represents a genuine distribution insight.

## Customer Profile

The buyer is the facility manager, property manager, or fleet manager at a commercial location with long vehicle dwell times -- workplace campuses, apartment complexes with parking garages, and fleet depots. The user is the facilities or operations staff who monitor the charging network and the EV-driving employees or residents who use the chargers. The B2B2C dynamic is important: AmpUp sells to the site owner/manager, who then provides charging as a benefit to employees or residents.

## Business Model and Pricing

AmpUp's business model is software-as-a-service (inferred: OCPP management software subscription fee per charger or per site, plus potentially a transaction fee on billing-enabled sessions). The "Book a demo or see pricing today" language on the crawled website confirms pricing is available upon request, which suggests enterprise/mid-market sales rather than self-serve. No confirmed pricing data is available from public sources.

## Competitive Landscape

The primary competitors are: ChargePoint (dominant commercial charging network, public company NASDAQ: CHPT), Blink Charging (public company, primarily hardware-focused), Enel X (enterprise fleet charging), EV Connect (commercial and fleet charging software), and Driivz (European CPMS platform). The Tesla Destination Charging network is a competitor for Tesla-specific sites. OCPP-based software competitors include EV Cloud and Greenlots (acquired by Shell). AmpUp's 8th market share position suggests it has meaningful commercial traction but is competing against significantly larger players with more capital.

## Expansion Path

The logical expansion for AmpUp is: geographic expansion beyond the US to international markets with aggressive EV adoption mandates (EU, UK, Canada); expansion into the medium and heavy-duty fleet electrification market (transit buses, trucks, delivery vans) which requires different charging infrastructure; and potential expansion into energy management services, where AmpUp's load management capability for EV charging is extended to broader building energy management (demand response, solar integration, battery storage). The commercial lighting channel, if it works at scale, could also be extended to other commercial facilities that are electrifying (HVAC, forklifts).

## What Is Missing from Public Data

Revenue, customer count, and market share details are not available from public sources beyond the two-year market share claim in the YC profile. The company has 45 employees (from YC profile) which suggests meaningful scale, but ARR is not disclosed. The "commercial lighting vertical" distribution channel is intriguing but not detailed -- whether this is a significant contributor to growth or an experiment is not clear. The current state of the OCPP hardware ecosystem (which manufacturers AmpUp integrates with) is not detailed.

## Founder Interview Questions

1. The YC profile mentions AmpUp achieved 8th in market share in commercial Level 2 charging in the US within two years -- what is your current market share position, and what is your ARR?

2. The commercial lighting contractor distribution channel is an unusual go-to-market strategy -- how significant is this channel as a percentage of new customer acquisition, and what specifically makes lighting contractors effective EV charging resellers?

3. ChargePoint has been losing market share and has struggled financially since going public -- how does their competitive weakness create opportunities for AmpUp?

4. OCPP hardware-agnostic software means you can deploy on any installed charger -- what percentage of your deployments are on existing hardware versus new hardware installations?

5. Fleet depot electrification is a massive market with large contract values -- are you serving fleet customers, and if so, what is the typical contract size versus a workplace or MUD deployment?

6. Load management to avoid demand charges is a key value proposition -- can you quantify the average demand charge savings for a typical AmpUp customer, and does this saving materially affect ROI calculations for the charger installation?

7. The EV charging infrastructure market received significant IRA funding in 2022 -- have you accessed any federal or state incentive programs, and how does this affect your go-to-market and pricing?

8. The team is 45 people -- what is the headcount breakdown between sales, engineering, and customer success, and what is the ratio of recurring software revenue to one-time implementation revenue?

9. California has aggressive EV adoption mandates -- what percentage of your customer base is California-based, and what is the timeline for significant market expansion to other states?

10. What is the average payback period for a commercial AmpUp deployment, and how does this compare to ChargePoint or Blink deployments that customers might otherwise choose?