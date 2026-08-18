# Basalt — VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** Satellites / Aerospace / Defense / AI
**Team:** 6 | **Founded:** 2023 | **Website:** https://basalt.space
**Data Confidence:** Medium — website, YC profile, and scraped pages provide coherent product picture and pricing; on-orbit performance data for Spirit-EEL is not publicly available; revenue and customer counts are not disclosed. Inferences labeled throughout.

---

## Industry Reality and Underlying Pain

The commercial satellite market has been built almost entirely on a shared-access model. Operators like Planet Labs, BlackSky, Maxar, and Satellogic own the satellites; customers subscribe to imagery datasets pulled from shared orbital assets they have no control over. For most use cases this is adequate, but for a significant and growing segment — persistent surveillance of a fixed geography, dedicated data security for sensitive missions, guaranteed revisit windows, and customized sensor payloads — shared imagery is a fundamental architectural mismatch. You do not own the asset, you cannot task it dynamically, and you compete for acquisition time with every other subscriber pointed at the same region.

On the government and defense side, the alternative has historically been custom satellite programs procured through defense primes or directly through DoD, each costing hundreds of millions of dollars and taking five to ten years from requirements to on-orbit capability. The proliferated LEO commercial movement of the 2020s showed that satellites could be small, cheap, and launched frequently — but no one has yet built the operational layer that lets a non-aerospace organization actually own and operate a private constellation without hiring a team of aerospace engineers. The operational complexity — orbital mechanics, telemetry monitoring, command uplink scheduling, ground station coordination, power and thermal management, anomaly response — has remained the exclusive domain of specialists.

The pain is sharpest in three areas: government agencies (state, federal, international) that need persistent monitoring capabilities but lack acquisition vehicles or expertise; defense-adjacent commercial enterprises needing private sensor networks for national security applications; and well-funded commercial operators (energy, insurance, agriculture at scale) who need dedicated coverage of specific regions on a guaranteed cadence. All three groups are either paying for an inferior shared product or going without.

## Why This Problem Deserves a Company Now

Three structural shifts have converged to make this moment uniquely viable. First, launch costs have collapsed. SpaceX's Transporter rideshare program and similar services from RocketLab and ISRO have driven small satellite launch prices to roughly $6,000 per kilogram or below — down from over $50,000/kg two decades ago — making it economically rational to put a constellation of small satellites in orbit for a per-customer use case rather than an industry-wide one. Second, smallsat and CubeSat hardware has matured dramatically. The 3U and 16U form factors Basalt uses for its Observer and Lantern platforms leverage a well-developed supply chain of commercial off-the-shelf components, enabling faster manufacturing cycles and lower unit costs than traditional spacecraft programs.

Third — and most relevant to Basalt's specific differentiation — onboard and ground-segment AI has reached a level of reliability where autonomous satellite operations are credibly achievable. The traditional reason dedicated constellation operations required a team of aerospace engineers was that human judgment was required at every step of mission planning, health monitoring, and anomaly response. If AI can replace or substantially augment that judgment, the operational cost of running a constellation collapses, and the service can be delivered as a subscription rather than a staffed program office.

The defense technology market has also structurally shifted. Anduril, Palantir, Shield AI, and SpaceX itself have demonstrated that non-traditional defense contractors can win significant DoD programs by offering faster, more software-centric solutions at lower cost than legacy primes. The timing is favorable: the defense budget environment has shown explicit interest in proliferated LEO commercial imagery and communications assets.

## What Customers Did Before

Before a service like Basalt, an organization wanting a dedicated satellite capability faced a narrow and expensive set of options. The most accessible path was purchasing a subscription to shared commercial imagery from Planet Labs, Maxar, BlackSky, or equivalent — receiving data aggregated from a shared constellation, often not tasked specifically for the customer's region of interest, with revisit rates and resolution tiers fixed by the provider's fleet architecture rather than the customer's needs. For sensitive applications, this meant trusting a third party with access to the same data, which was often disqualifying.

The next option was purchasing a custom satellite from an integrator or prime contractor, a process that typically took two to five years and cost $20M to $500M depending on mission complexity, not counting launch. A middle path — hosted payloads on third-party buses (e.g., Loft Orbital) — existed but required significant engineering input and still did not give customers an autonomous, software-defined operational layer they controlled end-to-end. In all cases, operating the asset post-launch required either hiring aerospace engineers internally or contracting mission operations at additional cost and complexity.

The counterfactual for Basalt's target customer is: go without the capability, accept an inferior shared product, or spend 10–100x more and wait years. Basalt positions at $9,490–$14,330/month per satellite — within reach of a mid-sized government agency, well-funded enterprise, or defense contractor that would otherwise staff an entire satellite operations team.

## Product Mechanics

Basalt's core product is Constellations as a Service (CaaS), built around two satellite platforms and an AI operational layer. The Observer platform is a 3U CubeSat offering 10-meter-per-pixel optical resolution at $9,490/month; the Lantern is a 16U smallsat offering 90-centimeter-per-pixel resolution at $13,330/month. A Lantern Custom variant at $14,330/month accepts a customer-supplied payload, indicating Basalt has built a bus-as-a-service capability separate from its standard imaging payloads. Future Gateway products in the ESPA size class offer 30–50cm resolution, encrypted communications, and multi-orbit options.

The operational layer is called Diamond AI. It provides a control center interface with real-time orbit visualization, telemetry monitoring, command uplink, and an AI prompter for tasking the constellation. The promise is that a customer can task their satellites and receive data without specialized aerospace training. Spirit-EEL is the demonstration constellation proving out this AI-controlled autonomy, described as "the world's first space mission built by a private company to fly without dedicated human operators." If substantiated, this represents a genuine operational moat — eliminating the expertise tax that has historically made dedicated satellite operations prohibitively expensive.

The vertical integration of bus manufacturing, AI operations software, and customer-facing SaaS interface is a meaningful long-term moat if Basalt can sustain it across a 6-person team.

## Key Wedge and Differentiation

Basalt's primary wedge is the operational abstraction layer — the Diamond AI system and the "no aerospace experience required" promise. Every other player in the commercial satellite market either requires significant expertise to operate, delivers data from assets the customer cannot control, or offers mission operations as a costly professional services engagement. If Basalt can deliver a genuinely self-flying, customer-controlled constellation accessible through a software interface, they occupy white space that none of the incumbents currently fill.

The dedicated, named-constellation model is also structurally differentiating. Planet Labs sells access to a pool of satellites; Basalt sells the constellation itself. This means the customer's data never co-mingles with another customer's imagery feed, the customer's tasking schedule is not negotiated against other subscribers, and the customer has a persistent, predictable asset. For defense and national security buyers, a dedicated architecture that can be operated under the customer's security protocols is categorically different from a shared commercial service.

## Customer Profile

The ideal early Basalt customer is an organization with a persistent, geographically bounded monitoring need, sufficient budget for a monthly satellite subscription, and a requirement for data security or dedicated access that shared commercial imagery cannot satisfy. In practical terms, this points first to government agencies — defense and intelligence-adjacent offices at the state, federal, and allied-government level that need surveillance capabilities but are not equipped to run a classified national program.

A second high-probability early adopter is the defense technology ecosystem: primes and emerging non-traditional contractors that need organic space-based ISR capability to complement their own systems. A third profile is commercial enterprises with high-stakes asset monitoring needs: large-scale agricultural operators, oil and gas pipeline operators, forestry organizations, and maritime domain awareness providers.

## Business Model and Pricing

Basalt's pricing — $9,490/month for Observer, $13,330/month for Lantern, $14,330/month for Lantern Custom — positions the product as a premium dedicated infrastructure subscription. On an annualized basis, a single Observer satellite runs approximately $113,880/year, and a Lantern constellation of three satellites roughly $480,000/year. The monthly subscription model is SaaS-like in revenue predictability and creates durable ARR as the fleet scales.

The unit economics question not answerable from public data: what it costs Basalt to manufacture and launch each satellite relative to monthly subscription revenue. For a 3U Observer CubeSat, manufacturing and launch costs might range from $120,000–$350,000 total, suggesting payback within one to three years at $9,490/month — reasonable unit economics if satellite lifetime is 3+ years. (Inference.)

## Competitive Landscape

The current competitive field segments by approach. Shared imagery incumbents — Planet Labs, BlackSky, Maxar, Satellogic — offer the most established alternative but do not provide dedicated, customer-controlled constellations. Hosted payload operators like Loft Orbital provide more control over payloads but require customer payload engineering. Bus manufacturers (GomSpace, EnduroSat) build hardware but not operational services. Mission operations software companies (Cognitive Space, Slingshot Aerospace) automate fleet management but do not manufacture or fly the satellites themselves.

No current player competes with Basalt on the full-stack dedicated constellation product. The most credible competitive threat is a hyperscaler or large defense prime that decides to vertically integrate into dedicated constellations — but their cost structures make sub-$1M constellation contracts unattractive near-term.

## Expansion Path

The most natural expansion is vertical: move up the satellite size class from 3U/16U CubeSats to ESPA-class and eventually full-sized mission spacecraft as Diamond AI matures. The Gateway product family on the roadmap — with GEO and Cislunar orbit options, sub-meter imaging, and encrypted communications — represents the next price tier and customer tier (major DoD programs, NATO allies, intelligence-community-adjacent).

Horizontal expansion into additional payload types — SAR, RF monitoring, hyperspectral imaging — would expand the addressable market. Each additional payload type requires new supply chain and engineering capacity but the Diamond AI operational platform could support new payloads without reinvention.

A third expansion, speculative but logically consistent: licensing Diamond AI as a standalone software platform to other satellite operators wanting autonomous operations capability without being Basalt customers for hardware.

## What Is Missing from Public Data

Current revenue and customer count are entirely opaque. Technical performance of Spirit-EEL in orbit has not been publicly disclosed in quantitative terms — the gap between "AI-assisted" and "fully autonomous" in satellite operations is large. Unit economics and manufacturing cost structure are unknown. Government contract pipeline is opaque despite the national security focus.

## Founder Interview Questions

1. Spirit-EEL is described as the world's first AI-controlled constellation flown without dedicated human operators — what specific level of autonomy has been demonstrated, how many hours has it operated fully autonomously, and what has triggered any human intervention since launch?

2. What is your current ARR and how many paying external customers are operating constellations on the platform today versus satellites you are operating internally for demonstration?

3. Walk me through the unit economics of a single Observer satellite: all-in manufacturing, integration, test, launch, and operations cost for one year, and the gross margin at $9,490/month?

4. What is the government contract pipeline — are there active OTAs, SBIRs, or programs of record in progress, and what is the realistic path to a defense program of record contract?

5. What is your satellite manufacturing approach — in-house, outsourced, or hybrid — and how are you managing supply chain and lead time risk at a six-person team size?

6. Have you flown a customer-supplied payload under the Lantern Custom offering yet, and what does payload integration look like in terms of lead time, interface documentation, and ITAR compliance?

7. Diamond AI is described as making Basalt's constellation self-operating — what specifically does it do that a human mission operations team cannot, and have you had any scenario in space where the AI made a decision you would have made differently?

8. How are you thinking about the competitive response if Planet Labs or Maxar decides to offer a dedicated constellation tier — what is your sustainable moat once a well-resourced incumbent tries to replicate CaaS?

9. The Gateway products target GEO and Cislunar orbits with ESPA-class spacecraft — what is the capital requirement to reach that tier, and is this round funded to reach Gateway or requiring a subsequent raise?

10. How are you navigating ITAR, EAR, and FCC licensing across your current and planned product lines, and have regulatory constraints shaped which customers you can serve or which orbits you can use?
