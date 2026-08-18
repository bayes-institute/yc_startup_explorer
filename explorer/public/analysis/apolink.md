# Apolink — VC Analyst Investment Memo

**YC Batch:** F24 | **Location:** San Francisco, CA | **Category:** Space Infrastructure / Defense / Deep Tech
**Team:** 7 | **Founded:** 2024 | **Website:** https://apolink.space
**Data Confidence:** Medium — YC profile with strong news coverage, website crawled but content is sparse; significant detail from press releases and partnership announcements

---

## Industry Reality and Underlying Pain

Satellites in low Earth orbit (LEO) have a fundamental connectivity problem: they can only communicate with ground stations when physically overhead, which for any given station happens for only 10-20 minutes per orbital pass. Between those windows, data from Earth observation satellites, intelligence assets, and commercial payloads accumulates in onboard storage, waiting. Operators are flying blind during anomalies. Time-sensitive imagery reaches analysts hours after capture. Command links for retasking require waiting for the next ground contact. As SpaceX Starlink and OneWeb have proliferated LEO constellations, and as commercial Earth observation companies like Planet and Maxar have scaled their satellite fleets, this ground-contact bottleneck has become the primary constraint on operational responsiveness.

The consequences are concrete and economically significant. A wildfire detection satellite that cannot downlink imagery for six hours because it missed its ground station window fails its core use case. A defense intelligence satellite that needs to be retasked in response to a developing situation but cannot receive commands until the next pass loses mission-critical flexibility. Constellation operators managing hundreds of satellites need to orchestrate complex scheduling around ground station availability, creating operational complexity that grows superlinearly with fleet size.

The existing solution — ground station networks — is geographically sparse and inherently limited by physics. Ground stations must be distributed globally to provide adequate coverage, and even large networks like Amazon Ground Station or Kongsberg Satellite Services leave significant orbital coverage gaps over oceans, polar regions, and areas without ground station infrastructure. The alternative, inter-satellite link networks for data relay, exists at scale only in specialized government programs (NASA TDRSS) and Starlink own internal mesh, neither of which is available as commercial infrastructure to third-party operators.

## Why This Problem Deserves a Company Now

Three structural changes have converged to make this the right moment for a commercial LEO data relay network. First, the commercial LEO satellite market has grown dramatically — Planet Labs, Spire Global, HawkEye 360, and dozens of smaller operators now have fleets that would benefit immediately from continuous connectivity. The customer base that would not have existed at sufficient scale five years ago is now present and paying for ground station time. Second, optical inter-satellite link technology has matured and miniaturized. SpaceX demonstrated that optical ISLs can work at scale in LEO with Starlink. The component costs have declined enough that a startup can build a relay demonstration mission without the budgets previously required. Third, Apolink founder Onkar Batra was 19 years old when he raised $4.3 million (per TechCrunch, July 2025) — a signal not just of the capital availability in the sector but of how accessible the enabling technology has become.

Partnership announcements in late 2025 and early 2026 — with GomSpace for the RF subsystem of their LEO relay demonstrator, with RBC Signals, and with Galaxia — suggest Apolink is executing on the technology and commercial development simultaneously. The MOU with Space Compass and JSAT International for multi-orbit optical data relay (April 2026) extends the commercial scope to geostationary relay architecture as well.

## What Customers Did Before

Commercial LEO satellite operators currently rely on one or more of the following approaches: proprietary dedicated ground station networks (expensive to build and operate, geography-limited), commercial ground-station-as-a-service providers such as Amazon Ground Station, Leaf Space, or Atlas Space Operations (available and scalable but still constrained by orbital geometry and ground station distribution), or accepting the data latency inherent in store-and-forward operations where data waits in onboard memory until the next ground contact. Some operators with sufficient resources have begun experimenting with inter-satellite links, but doing so requires either proprietary hardware development or reliance on Starlink mesh connectivity that is not available to third parties.

The workaround costs are high. Ground station time is priced per minute of contact, and operators may need to book multiple stations globally to ensure adequate coverage, especially for high-revisit Earth observation missions. Scheduling complexity has operational labor costs. The fundamental value destroyed by latency — intelligence delayed, commercial imagery stale before delivery — is harder to quantify but represents the primary reason customers would pay a premium for continuous connectivity.

## Product Mechanics

Apolink is building a data relay network in LEO using a hybrid RF and optical inter-satellite link architecture. The core product is a constellation of relay satellites positioned to provide continuous visibility to customer satellites in LEO. When a customer satellite needs to downlink data or receive commands, instead of waiting for a ground station pass, it connects to the nearest Apolink relay satellite via RF or optical ISL. The relay satellite then routes the data through the network to a ground station for delivery.

The hybrid RF-optical architecture is a deliberate design choice. RF links provide robust connectivity in adverse weather and for customers without optical ISL terminals already on their satellites. Optical links provide higher bandwidth and lower interference for high-data-rate applications. By supporting both, Apolink can serve a wider range of existing satellites (which have RF radios) while providing premium service to newer satellites equipped with optical terminals.

As of mid-2026, Apolink appears to be in the demonstrator phase. The GomSpace partnership (December 2025) is for the RF subsystem of the LEO relay demonstrator, suggesting the first demonstration satellite has not yet launched. The partnership cadence — GomSpace, RBC Signals, Galaxia, Space Compass/JSAT — indicates both technology development partnerships and early commercial relationships for eventual service delivery.

## Key Wedge and Differentiation

The key insight is that LEO data relay is a network business with strong winner-takes-most dynamics once coverage is established. The first commercial relay network to achieve meaningful LEO coverage will have a structural advantage because customers need to integrate their satellites with one relay network — switching costs are high once the ISL hardware and protocols are designed in. Apolink is positioning for this first-mover advantage by moving quickly through the demonstrator phase and accumulating commercial partnerships before a funded competitor can achieve the same coverage.

The hybrid RF-optical architecture is also strategically important for adoption. Pure optical relay requires customers to design in optical terminals at satellite design time — a multi-year lead time. RF compatibility means Apolink can address the existing installed base of LEO satellites immediately, creating a revenue bridge to fund the long-term optical build-out.

## Customer Profile

The primary customers are commercial LEO satellite operators needing continuous telemetry, command, and data downlink: Earth observation companies (Planet, Maxar, Satellogic), maritime and aviation tracking services (Spire Global, HawkEye 360), defense and intelligence operators (both US government and allied militaries), and emerging LEO IoT connectivity providers. The buyer is typically a VP of Mission Operations or CTO at the operator organization, with procurement involving both technical evaluation and national security clearance requirements for defense customers. The description explicitly mentions commercial, federal, and defense applications.

## Business Model and Pricing

Apolink pricing is not publicly disclosed. The business model is likely (inference) a combination of capacity-based contracts (GB of data relayed per month) and potentially subscription-based connectivity guarantees for mission-critical operators. Defense and government customers may require fixed-price long-term service agreements. Commercial operators are more likely to use consumption-based pricing. The economics of relay networks favor high-margin, recurring revenue once the constellation is built — the marginal cost of relaying additional data is low once the satellite hardware and ground infrastructure are deployed.

## Competitive Landscape

The primary institutional competitor is NASAs Tracking and Data Relay Satellite System (TDRSS), which serves NASA and some government payloads but is not commercially available to general customers. SpaceX Starlink operates an internal mesh network but does not offer this as a commercial relay service to third parties. In the commercial space, Amazon (through its Kuiper program) has not announced relay services. Intelsat and SES operate GEO relay satellites (including the commercial extension of TDRSS-like capabilities) but GEO relay introduces latency that is unsuitable for some applications. The most direct emerging competitor is Kepler Communications, which is building a LEO relay network out of Canada with similar architectural goals. Rivada Space Networks is also building a mesh LEO network. The race is to be first to demonstrate sustained commercial service with adequate coverage before a well-capitalized competitor locks up the market.

## Expansion Path

The natural expansion path is from relay-as-a-service toward a broader space networking platform — offering edge computing on relay nodes (processing data in orbit rather than downlinking everything), providing inter-constellation connectivity for formation-flying missions, and eventually extending the architecture to serve cislunar missions as the Moon economy develops. The Space Compass/JSAT MOU for multi-orbit optical data relay suggests Apolink is already thinking about GEO as a relay hop in addition to LEO-to-LEO links.

Defense and intelligence customers represent a significant expansion opportunity: these customers have higher willingness to pay, longer contract durations, and can fund the constellation build-out through anchor contracts. The transition from commercial-first to defense-capable is a common trajectory for space infrastructure companies.

## What Is Missing from Public Data

The technical specifications of the demonstrator satellite — orbit, link budget, supported data rates — are not publicly available. Pricing for commercial relay services is undisclosed. The timeline to operational coverage sufficient for commercial service is not stated. There is no public information on how many customer satellites Apolink has under contract or MOU for relay service. The $4.3 million seed round (per TechCrunch) is very small for a space hardware company — the path to the capital required for a full constellation build is not described. Whether Apolink is pursuing export licenses and ITAR compliance for defense customers is not addressed publicly.

## Founder Interview Questions

1. What is the launch date and orbit for your first demonstrator satellite, and what specific technical milestones does it need to achieve before you begin commercializing the relay service?
2. The $4.3 million seed round is small for space hardware — what is your capital plan to reach operational constellation coverage, and have you had substantive conversations with defense prime contractors or government anchor customers about long-term service contracts?
3. The GomSpace partnership is for the RF subsystem — are you designing the optical ISL terminal in-house or partnering for that as well, and what is the optical terminal cost and mass target?
4. What specific data rate does your relay service need to support to meet the threshold requirements of your target Earth observation customers?
5. Kepler Communications is building a similar LEO relay network — how do you assess your relative timeline and what is your competitive differentiation against a company that has been building longer?
6. The MOU with Space Compass and JSAT for multi-orbit relay suggests GEO involvement — how does that architecture work technically and commercially, and what does it mean for your coverage timeline?
7. What is your go-to-market strategy for defense customers specifically, given the export control, ITAR, and security clearance requirements that would be involved?
8. What is your current monthly burn rate and runway, and what milestones do you need to hit to justify a Series A at a valuation that makes sense for investors?
9. RBC Signals is a ground station operator — what does that partnership mean commercially? Is RBC Signals a customer, a technical partner, or a distribution channel?
10. How do you think about the transition risk from demonstrator to operational constellation — specifically the gap between a single relay satellite and the number needed to provide adequate coverage for commercial service?