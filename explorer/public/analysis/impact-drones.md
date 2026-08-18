# Investment Memo: IMPACT Drones

**Batch:** S26 (Summer 2026)
**Stage:** Early-stage (YC)
**Category:** Defense Tech / Counter-UAS / Hardware-as-a-Service
**Location:** San Francisco, CA
**Team Size:** 2
**Website:** impact-drones.com

---

## 1. Industry Reality and Underlying Pain

The proliferation of commercial drones has created a threat vector that legacy air defense systems were never designed to handle. Military-grade threats -- ballistic missiles, fighter jets, cruise missiles -- are addressed by multi-billion-dollar radar networks, Patriot batteries, and naval vessels. But a $30,000 consumer or commercial drone operated by a hostile actor faces essentially no resistance over critical civilian infrastructure.

The asymmetry is severe and worsening. A single drone can halt airport operations for hours, as repeated incidents at Gatwick, Dubai, and Newark have demonstrated. A coordinated swarm of drones could destroy a major power substation, disable a data center, or breach the perimeter of a nuclear facility. These attacks require minimal technical sophistication and commercially available components.

The market is responding, but the response is mismatched. Electronic countermeasures (jamming) require FCC waivers in civilian contexts, can interfere with adjacent radio systems, and are ineffective against drones using optical navigation. Kinetic hard-kill options -- the military standard -- cost $500,000 to $2,000,000+ per intercept for systems like the Phalanx CIWS or Stinger missiles. Using a million-dollar missile to destroy a $30,000 drone is economically absurd and operationally unsustainable against swarms.

The structural problem: no system designed for civilian infrastructure deployment currently exists that is (a) economically matched to the threat cost, (b) operationally viable without a standing crew, (c) effective against GPS-jamming environments, and (d) structured as a subscription service rather than a capital purchase requiring specialized DoD contracting.

---

## 2. Why This Problem Deserves a Company Now

Several forces have converged in 2025-2026 to open this market.

**The threat is no longer hypothetical.** Russian drone attacks on Ukrainian infrastructure, Houthi strikes on Red Sea shipping, and domestic incidents at airports and energy facilities have shifted the conversation from theoretical risk to operational necessity. Insurance premiums, regulatory pressure, and board-level risk discussions are forcing critical infrastructure operators to act.

**NDAA 2024 and FAA Reauthorization 2024** expanded authorities for counter-UAS operations to designated critical infrastructure operators, giving DHS and FAA clearer frameworks for approving kinetic solutions at non-military sites. This regulatory unblocking is essential -- the legal pathway for a civilian site to deploy kinetic interceptors now exists in nascent form.

**GPS denial is a real-world condition.** Electronic warfare in contested environments has made GPS-dependent drone navigation unreliable. A counter-UAS system that relies on GPS for its interceptors is itself vulnerable. Vision-based autonomous navigation is the correct technical answer.

**The SaaS model resolves the capital problem.** Critical infrastructure operators (utilities, airports, data center operators) are not defense primes. A subscription model that includes hardware, reloads, and monitoring eliminates the need for specialized procurement and maintenance expertise, dramatically expanding the addressable market.

---

## 3. What Customers Did Before

Critical infrastructure operators addressing drone threats historically had four options:

**Electronic jamming systems:** Companies like Dedrone and DroneShield offer detect-and-defeat systems using RF jamming or spoofing. These require FCC authorization for transmission, are ineffective against optical-navigation drones, and cannot work in GPS-denied environments. They cannot destroy a drone -- they can redirect or confuse it, but a determined operator can defeat many countermeasures.

**Physical security patrols:** Guards with rifles or shotguns are the current de facto solution at many facilities for drone threats. This is operationally impractical at scale, legally ambiguous (shooting down a drone in airspace is federally regulated), and completely ineffective against swarms.

**Legacy hard-kill military systems:** DoD-grade systems like the Phalanx CIWS, C-RAM, or man-portable Stingers are priced for military budgets, require cleared operators and maintenance teams, are not designed for civilian site deployment, and cannot be procured through standard commercial channels.

**Doing nothing:** Many operators currently lack any counter-drone capability because no commercially available, legally deployable, economically viable option exists. They rely on detection systems to alert them and on law enforcement response times -- which are measured in minutes while a drone attack unfolds in seconds.

---

## 4. Product Mechanics

IMPACT Drones builds a two-interceptor system deployed in a sealed, autonomous launch box:

**HUNTER (close-range point defense):** A multirotor interceptor designed for slow, low threats -- the commercial quadcopters and hexacopters that represent the majority of hostile drone incidents. HUNTER launches autonomously from its container within seconds of a threat cue, uses onboard visual navigation (not GPS), and physically rams the target. The frangible lid of the container is pierced on launch -- no human in the loop between threat detection and intercept.

**SABLE (high-speed pursuit interceptor):** A turbine-powered delta-wing airframe designed to run down fast movers -- fixed-wing FPV drones, VTOL attack systems, and longer-range threats approaching from beyond the immediate perimeter. SABLE's turbine power gives it the speed required to overtake threats that HUNTER cannot catch.

Both interceptors use onboard visual navigation calibrated to work in GPS-denied environments -- a direct response to the electronic warfare conditions observed in active conflict zones.

**Deployment model:** The system ships as a sealed box. It sits at the protected site with no crew on the pad. Sensors (radar, acoustic, optical) cue the system when a hostile drone is detected. The box opens, the interceptor launches, and the engagement is autonomous. After intercept, the operator receives telemetry and the box is restocked as part of the subscription.

**Air Defense as a Service:** Customers subscribe to protection rather than buying hardware. The subscription covers the hardware (the launch box and interceptors), reloads after engagement, software updates and autonomous operation, and 24/7 monitoring.

---

## 5. Key Wedge and Differentiation

**Economic matching:** IMPACT interceptors are priced to match the threat, not exceed it by a factor of 30. This makes economic sense for sustained operations against high-volume threats and swarms. The subscription model further smooths economics by converting capital expenditure into operating expenditure.

**GPS-denied operation:** Visual navigation that works when GPS is jammed is a genuine technical differentiator. Most commercial detect-and-defeat systems assume GPS availability. In a real-world attack scenario by a sophisticated actor, GPS jamming would be expected.

**Civilian deployment readiness:** The system is designed for non-military sites with no crew requirement. It can be deployed by a data center operator, utility company, or airport authority without hiring defense specialists or obtaining a DoD contract.

**Two-airframe system:** Pairing HUNTER (slow/close threats) with SABLE (fast/distant threats) in one subscription addresses the full threat envelope. Single-airframe systems are vulnerable to threats outside their flight envelope.

**Prior relationship (AeroIntel):** Co-founder Jasper Lortije co-founded AeroIntel, where the team built visual navigation for long-range ISR drones and co-secured the NATO Summit 2025 -- a credibility signal unusual for a 2-person YC company.

---

## 6. Customer Profile

**Primary targets:**

- **Data center operators:** Hyperscale facilities concentrate billions of dollars of compute in single locations. A drone strike on cooling infrastructure or power feeds could cause catastrophic outages. These operators have security budgets, risk management teams, and motivation.
- **Power grid operators:** Substations and transformer yards are high-value, exposed nodes. The US grid has thousands of substations, many in remote locations with minimal physical security.
- **Airports:** FAA data shows drone incursions near airports occur daily. Even non-malicious incursions cost millions in delays; a hostile actor with a weaponized drone represents a catastrophic risk.
- **Military bases and government facilities:** Though IMPACT frames itself as civilian-focused, the adjacency to DoD customers (where budget and procurement capacity are highest) is obvious.

**Buyer persona:** Chief Security Officer, VP of Physical Security, or Risk Officer at large infrastructure operators. These buyers have budget authority and are facing board-level questions about drone preparedness.

---

## 7. Business Model and Pricing

IMPACT operates on a subscription model ("Air Defense as a Service"). Pricing is not publicly disclosed. For reference, detection-only systems (Dedrone, DroneShield) are priced at $50,000-$500,000 per site per year for enterprise contracts. IMPACT's kinetic system, which requires hardware refresh after engagements, would likely price above detection-only alternatives. At $100,000-$300,000 per site per year for a dual-airframe system with reloads, the unit economics can support the hardware cost per interceptor at scale.

The key financial question is reload economics: how many engagements per year does an average site require, and what is the per-interceptor cost vs. the reload revenue included in the subscription? This determines whether the model is profitable at current engagement frequencies.

---

## 8. Competitive Landscape

**Detection and electronic defeat:**
- **Dedrone (acquired by Axon 2022):** RF detection and electronic mitigation. No kinetic capability. Large installed base but GPS-dependent and legally limited in many jurisdictions.
- **DroneShield:** ASX-listed Australian company, offers detection, jamming, and directed-energy options. Primarily defense-focused; large platforms not designed for unmanned civilian deployment.

**Kinetic systems:**
- **Anduril Anvil:** Autonomous interceptor drone developed for DoD. Similar concept, but priced and procured for military customers, not civilian infrastructure operators.
- **Fortem Technologies:** SkyDrone net-capture interceptors. Non-destructive intercept has legal advantages but is limited against large or fast threats.

**The gap IMPACT is targeting:** No company currently offers an economically matched, GPS-independent, autonomous kinetic intercept system delivered as a subscription to civilian infrastructure operators. This gap is real and regulatory/technical barriers have kept it unfilled.

---

## 9. Expansion Path

**Near-term:** Secure pilot deployments with 2-3 anchor customers in each target vertical (data centers, utilities, airports). Build the safety record and regulatory approvals required for broader commercial deployment.

**Regulatory pathway:** Work with FAA, DHS CISA, and relevant state utility commissions to obtain site-specific authorization for kinetic counter-UAS operations. The NDAA provides the federal framework; site-level approvals are the operational requirement.

**International expansion:** Several allied nations have more permissive counter-UAS regulations for civilian infrastructure than the US. UK, Israel, UAE, and Australia are logical early expansion targets with large infrastructure footprints and active drone threat environments.

**Military adjacency:** A civilian-cleared system that works in GPS-denied environments is intrinsically interesting to DoD for forward operating base protection, logistics depot defense, and ship-based applications. An OTA (Other Transaction Authority) contract pathway exists for non-traditional defense contractors.

**Swarm defense:** As adversaries deploy coordinated drone swarms, the system architecture must evolve to coordinate multiple launch boxes for networked engagement. This is the next-generation capability that justifies continued R&D investment.

---

## 10. What Is Missing from Public Data

- **FAA/FCC authorization status.** Deploying a kinetic intercept system over civilian airspace requires federal approval that does not currently exist as a standard commercial authorization. The regulatory pathway is the single largest unknown for the business.
- **Unit economics of the interceptor.** What does each HUNTER and SABLE unit cost to manufacture? The "cost like the threat" claim implies sub-$30,000 per interceptor -- is that achievable at current production scale?
- **Customer pipeline.** The company has no publicly announced customers. For a 2-person team founded in 2026, this is expected, but the absence of any pilot announcement is a risk signal.
- **Insurance and liability.** A kinetic system that misidentifies a target (destroys a commercial delivery drone or causes falling debris that injures a person) creates significant liability exposure. How the company structures insurance and indemnification is unknown.
- **GPS-denied navigation performance data.** The claim of GPS-independent visual navigation is technically credible but no performance data (interception success rate, false positive rate, failure modes) is publicly available.
- **Team depth.** Two founders with complementary sales and engineering backgrounds. The engineering complexity of two distinct airframes, autonomous navigation, and sensor integration likely requires rapid hiring.

---

## 11. Founder Interview Questions

1. What is the current regulatory status for deploying kinetic counter-UAS systems at a private data center or utility substation -- have you received any site-specific authorizations, and what is the realistic timeline to commercialize in the US given FAA and FCC constraints?

2. Walk me through the per-unit manufacturing cost of HUNTER and SABLE at current small-batch quantities, and what the cost curve looks like at 100 and 1,000 units -- does the "cost like the threat" claim hold at production scale?

3. What happens legally when an interceptor destroys a drone that turns out to be operated by a legitimate commercial operator -- how are you structuring liability, and what does your insurance framework look like?

4. You previously co-secured the NATO Summit 2025 at AeroIntel -- what specifically did that engagement involve, and does it give you existing government relationships that could accelerate your first pilot deployments?

5. Visual navigation in GPS-denied environments: what is your tested interception success rate against a target drone flying an evasive path, and what are the failure modes you have encountered in testing?

6. Data centers, utilities, and airports are all regulated industries with complex procurement cycles. Have you engaged any of these buyers, and what is their feedback on the subscription model vs. a capital purchase?

7. The SABLE turbine airframe is a significantly different engineering challenge from a multirotor. What is your current TRL (Technology Readiness Level) for each airframe, and do you have any live-fire test results?

8. How do you think about the boundary between civilian and military customers -- are you intentionally staying on the civilian side, or is DoD a target if you can get through the regulatory hurdles faster?

9. What happens when a sophisticated attacker studies your system and designs a drone to defeat it -- either by flying outside SABLE's envelope, jamming your sensors, or swarming faster than your reload time?

10. You are two people with a highly capital-intensive hardware product. What is your 18-month hiring plan, and how much of the YC funding goes to hardware development vs. regulatory/government affairs vs. sales?
