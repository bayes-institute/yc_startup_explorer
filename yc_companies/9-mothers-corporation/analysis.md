# 9 Mothers — VC Analyst Investment Memo

**YC Batch:** P26 (Spring 2026)  
**Headquarters:** Austin, TX  
**Category:** Defense Tech / Counter-UAS / AI Weapon Systems / Hard Tech  
**Team:** 19 employees  
**Founded:** 2024  
**Website:** https://9mothers.com  
**Traction:** $1.6M in DoD sales; multiple systems delivered  
**Data Confidence:** Very High — website fully crawled with detailed product specifications, technical claims, and market context

---

## The Industry Reality and Underlying Pain

The modern battlefield has been restructured by a weapon system that costs $500 and defeats systems costing $5 million. FPV (first-person view) suicide drones — small, fast, inexpensive unmanned aircraft loaded with an explosive charge and guided by a radio-controlled operator — have become the defining weapon of the Ukraine conflict and are reshaping military planning globally. In 2023-2024, both Ukraine and Russia were producing and losing drones at rates of tens of thousands per month. These weapons account for a growing fraction of battlefield casualties, vehicle losses, and infrastructure damage in active conflict zones.

The characteristics of Group 1 UAS (unmanned aerial systems under 20 pounds, particularly FPV-type suicide drones) that make them so effective:

**Cost asymmetry:** A DJI-derived FPV drone with an RPG warhead costs $500-$3,000 to build. The weapons systems designed to stop aircraft — Patriot missiles ($2-4M per interceptor), Stinger missiles ($50,000+ per missile), even the Coyote interceptor ($250,000+) — were not designed for this cost bracket. Defending against a $1,000 drone with a $250,000 interceptor is economically unsustainable at scale.

**Sensor limitations of legacy systems:** Traditional air defense relies on radar to detect incoming threats. Group 1 FPV drones are too small, fly too low, and move too erratically to be reliably detected and tracked by radar systems designed for fixed-wing aircraft, cruise missiles, and ballistic missiles. The threat has outpaced the sensor architecture of the defense systems.

**Speed and maneuverability:** FPV drones can travel at 30+ m/s and navigate tight corridors, duck below obstacles, and change direction rapidly. Human operators attempting to manually track and engage them on a fire control screen cannot react fast enough.

**Swarm potential:** Multiple drones can be launched simultaneously toward the same target. A defense system that can stop one drone may be overwhelmed by three.

The US military recognized this problem late. Existing counter-UAS programs (LASSO, IFPC, M-SHORAD) were initiated before the FPV threat matured at scale. They are variously too heavy, too expensive per engagement, too slow to respond, or too dependent on a dedicated human operator to be deployable across the broad front lines and logistics corridors where the FPV threat operates.

The 9 Mothers homepage provides the most direct articulation of the gap: "The battlefield changed faster than the defense industry could respond. One-way FPV attack drones — assembled for hundreds of dollars, flown at 30 m/s, swarmed in volume — now account for the majority of casualties in active conflict zones. Legacy C-sUAS systems were engineered for a different threat: large, slow, RF-dependent platforms at kilometer-scale ranges. They are too expensive, too heavy, and too slow for the fight that's actually happening at 50 meters."

9 Mothers is building the system that works at 50 meters.

---

## The Edda System: Technical Architecture

9 Mothers' first product, Edda, is described in detail on the website — unusually transparent for a defense company. This transparency is itself a signal: 9 Mothers is competing for DoD attention partly on the basis of demonstrable technical capability, and publishing technical specifics is how a small company builds credibility with military buyers who cannot easily evaluate vendors through standard procurement processes.

**Kill chain design:** The website describes Edda as comprising four systems that together form "one kill chain":

**System 1: Acoustic Detection**
"Zero-RF, signature-quiet detection. Coarse tracking from intrinsic drone acoustics — feeds the rest of the kill chain."

This is the detection layer. Rather than radar (large, power-hungry, detectable) or RF signal detection (defeated by frequency-hopping drones), Edda uses the acoustic signature of the drone's motors and propellers. Every electric drone produces a characteristic acoustic signature — the sound of its motors at specific RPM. Passive acoustic detection has zero electromagnetic emissions, meaning Edda does not reveal its own position by operating. The acoustic detection provides coarse targeting — "that drone is in that general direction."

**System 2: Visual Tracking**
"Coarse acoustic tracking from the drones' own intrinsic signature, refined to fine targeting by an onboard in-house developed visual model — all totally passive, with zero RF signature."

The acoustic coarse track feeds an onboard computer vision system that identifies the drone visually and provides precision tracking. The visual model is described as "in-house developed" — not an off-the-shelf computer vision library but a trained model specific to FPV drone visual characteristics. The "occluded targets" reference in the whitepaper description suggests the model can track drones even when they are partially hidden behind terrain, structures, or visual clutter.

**System 3: Kinetic Engagement (the Turret)**
"An ultra-fast, ultra-light, ultra-accurate motion platform — 5° in under 15 ms at 1.5 arcminute precision — paired with a shotgun effector designed for small drones at 10-100m."

This is the physical engagement system. The key specifications: 5 degrees of angular movement in under 15 milliseconds at 1.5 arcminute precision. To understand why these specs matter: an FPV drone traveling at 30 m/s and approaching at 50 meters gives the system approximately 1.7 seconds to detect, track, acquire, and engage before the drone reaches the defended asset. The 15ms movement speed means the turret can slew and track accurately faster than the drone's approach speed demands.

The effector is a shotgun — specifically because at 10-100 meter ranges, a kinetic shotgun pattern provides a probability-of-kill that a single-projectile weapon cannot achieve against a small, fast, maneuvering target. This is an engineering choice: not the most elegant solution, but likely the most reliable one for the specific threat profile.

**System 4: A fourth system**
The website lists four systems forming one kill chain but does not provide full details on the fourth — "A clean answer to one-way attack drones and Group 2 UAS. Cost-per-shot under $10K. Details on request." This is likely an effector system for larger Group 2 UAS targets (20-55 lbs), with additional details restricted for security or competitive reasons.

**23 kg turret specification:** The full system is described as a 23 kg turret — vehicle-portable and installation-adaptable. A 23 kg system can be mounted on military vehicles, installed at forward operating bases, or carried by a small team. This is meaningfully lighter and smaller than most radar-based C-sUAS systems.

---

## Commercial Traction: $1.6M in DoD Sales

The most important single fact about 9 Mothers is not the product specification — it is the $1.6M in closed sales to the Department of Defense with multiple systems delivered.

This is the threshold that matters for defense hardware startups. The US DoD's procurement system is notoriously slow (multi-year acquisition cycles, detailed requirements documents, competitive procurement processes) and deeply risk-averse (preferring contractors with established track records over unproven startups). Getting any sale to the DoD as a 2024-founded startup with 19 employees is hard. Getting multiple systems delivered and evaluated is very hard.

The mechanism by which 9 Mothers achieved this quickly is almost certainly OTA (Other Transaction Authority) contracting. OTA contracts bypass the standard Federal Acquisition Regulations, allow rapid prototyping and testing contracts with non-traditional defense vendors, and can be executed in weeks rather than years. The DoD has aggressively expanded OTA contracting for rapid capability acquisition, particularly for counter-UAS and AI-enabled weapons systems.

The media coverage confirms the market attention:
- **Janes (July 2026):** "US Army to experiment with C-UAS for autonomous breaching vehicles" — directly applicable to Edda's vehicle-mounted deployment capability
- **TechCrunch (June 2026):** "The 11 standout startups from YC's Demo Day, according to VCs" — 9 Mothers specifically named
- **Inc. Magazine (June 2026):** "5 Companies to Watch From Y Combinator's Spring Batch" — included 9 Mothers

YC group partner Garry Tan (the CEO of YC) is the listed primary group partner — an indication of YC's institutional view that defense tech is a priority investment area.

---

## Why Austin, TX

Austin is a strategic choice for a defense tech startup:

**Military proximity:** Fort Hood (now Fort Cavazos), one of the largest military installations in the world, is 100 miles north. This provides proximity to active military units who can serve as pilot customers and test partners. The Texas A&M and UT Austin engineering programs provide recruiting pipeline.

**Defense tech ecosystem:** Austin has become a defense tech hub, partially driven by relocations from California (Palantir, Tesla) and partially by the state's active support for defense contractors. SpaceX's Starbase is in Texas; Oracle has its corporate headquarters in Austin.

**Manufacturing cost structure:** Austin's real estate and manufacturing costs are significantly lower than the Bay Area, which matters for a hardware company that needs shop floor space.

**Regulatory environment:** Texas's regulatory environment is generally more favorable for defense and weapons systems development than California.

---

## Founding Team

**Russell Smith (CEO):** Bio: "Making AI weapon systems." Simple, direct, and indicative of a founder who is focused on the mission and not on personal branding. Prior background in tech (Twitter presence suggests software/tech background). The choice to focus on AI-enabled defense from a software background is consistent with the new wave of defense tech founders who apply software engineering practices to hardware development.

**Roman Khomenko:** Previously a data scientist at Rainforest QA (YC S12). Background in software, data engineering, and quality assurance. The transition from software QA to counter-drone systems is unusual but the underlying skill — building reliable automated systems that detect failures — is directly applicable to building autonomous detection and engagement systems.

**Bogdan Pyzh (COO):** "Building Counter-Drone Systems." Operational background, likely handling the business development, logistics, and compliance complexity of government contracting.

The founding team is software engineers applying software-development practices to the hardware problem of counter-drone systems. This is explicitly the 9 Mothers philosophy: "We are a focused team building counter-drone systems out of Austin. Software discipline applied to hardware — fast iteration, real deployment, no decade-long acquisition cycles."

The "Bias to ship. Hardware in the field beats hardware in a deck. Range time over roadmaps" positioning on the website is a direct criticism of how the traditional defense industry operates — and a statement of how 9 Mothers operates differently.

---

## Business Model: Defense Contracting

**Revenue model:** US government contract sales. Primarily through OTA mechanisms for rapid prototyping and fielding. The sales cycle, while faster than traditional defense procurement, still involves:
1. Technical demonstration to a military unit or program office
2. OTA or SBIR agreement for funded prototype development
3. Evaluation and testing
4. Production contract for additional units

**Pricing (inferred):** At $1.6M in sales with "multiple systems delivered," unit pricing is likely in the $200K-$500K range per deployed system — consistent with vehicle-mounted or installation-based counter-drone systems that require sensor hardware, effector hardware, onboard compute, and integration.

**8 open job postings** (from YC profile at time of research) — across hardware engineering, software engineering, and likely BD/contracting roles. Active hiring suggests funded growth and increasing delivery capacity.

**Pipeline expansion:** "Three more products with demand in various stages of development" — indicating the company is already planning its next capabilities based on customer (DoD) pull, not technology push. This is the right sequencing: let operational customer needs drive product development rather than building technology looking for a market.

---

## The Defense Tech Startup Model: Anduril's Playbook

9 Mothers is following the template established by Anduril Industries — the defense tech company founded by Oculus co-founder Palmer Luckey in 2017 that has grown to 3,000+ employees and $1B+ in government contracts.

Anduril's thesis, now shared by 9 Mothers: apply Silicon Valley software engineering practices to defense hardware — rapid iteration, aggressive shipping timelines, autonomous systems focus — to deliver capabilities faster and at lower cost than traditional defense primes (Raytheon, Northrop, Lockheed). The defense primes are structured for 10-year programs of record, not 6-month development cycles. The FPV drone threat is evolving faster than a 10-year program can respond to. 9 Mothers exists because the threat has outpaced the traditional procurement system.

The competitive threat from large primes is real but manageable: large defense companies will eventually build competing counter-FPV systems. But their timelines are 3-5 years. 9 Mothers has systems in the field now. In the defense acquisition context, an operationally proven system has a permanent advantage over an unproven one from a large prime — program offices want to buy systems that are known to work, not promises.

---

## What Is Missing from Public Data

- The specific detection modality of the acoustic system (what frequency range, what range capability)
- The kinetic effector's round type and probability-of-kill against FPV drones at 50-100 meters
- The four-system kill chain description — which system is the undescribed fourth one
- ITAR (International Traffic in Arms Regulations) status and whether the company can sell to allied militaries
- Specific contract details (which programs, which military units)
- Whitepaper content — mentioned on the website but available only on request

---

## Competitive Landscape

| Company | C-sUAS Approach | Current Status |
|---|---|---|
| Dedrone (Axon acquired) | RF detection and classification | Detection only; no kinetic engagement |
| DroneShield | RF detection, jamming, laser options | Detection + some engagement; Australian company |
| Liteye | AUDS system (RF + kinetic) | Larger, heavier system; slower response |
| Anduril | Lattice AI platform + various C-sUAS | Larger system; higher cost; less focused on close-in FPV threat |
| Fortem Technologies | Radar detection + drone interceptors | Interceptors are expensive; not optimized for FPV |
| RF-Systems / SRC | Electronic warfare | Defeated by frequency-hopping FPV drones |

9 Mothers' specific advantage: a system explicitly designed for the close-in (10-100 meter) FPV suicide drone threat, with passive (non-RF) detection to survive in electronic warfare environments, at a cost-per-engagement that is economically sustainable against a $1,000 drone threat.

---

## Founder Interview Questions

1. The website publishes remarkable technical specificity — 5° in 15ms, 1.5 arcminute precision, 23 kg total weight. What is the probability-of-kill against an FPV drone at 50 meters and 30 m/s, and how does that Pk change at 100 meters?

2. The acoustic detection system operates passively and without RF emissions. What are the range limitations of acoustic detection, and how does wind noise, background noise, and engine noise from friendly vehicles affect detection performance?

3. $1.6M in DoD sales with multiple systems delivered — what are those systems being used for operationally, and what is the feedback from the military units that have evaluated them?

4. The counter-drone market is moving toward layered solutions — acoustic detection feeding visual tracking feeding kinetic engagement. What is the competition doing right now, and what is 9 Mothers' specific advantage that prevents them from building what you built?

5. The FPV drone threat is evolving rapidly — frequency-hopping radios to defeat jamming, faster flight speeds, smaller form factors, swarm coordination. How does your system architecture stay ahead of a threat that is being actively evolved by adversaries?

6. Three additional products are in development with demand. What problems are those products solving, and are any of them software/AI products that would have higher margin than the hardware systems?

7. ITAR compliance for a weapons system is non-trivial. What is your compliance architecture, and are you already engaged with the State Department for export license discussions for potential allied nation sales?

8. The Austin location and proximity to Fort Cavazos — what is the relationship with that installation specifically? Is it a test site, a first customer, or something else?

9. Garry Tan (YC CEO) is your listed group partner, which is unusual — most YC companies have a regular partner. What does that relationship look like in practice, and has it opened any specific government or investor relationships?

10. The 10-year defense contractor risk is that a program of record gets cancelled, funding cycles create revenue lumps, and the large primes crowd out smaller contractors when programs scale. What is your strategy for creating a sustainable, growing government revenue stream rather than episodic contract wins?
