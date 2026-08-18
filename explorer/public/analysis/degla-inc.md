# Investment Memo: Degla Inc

**Prepared:** August 2026
**Batch:** YC F26
**Stage:** Pre-Seed
**Location:** Boston, MA
**Website:** https://degla.ai

---

## 1. Executive Summary

Degla is building an autonomous drone fleet orchestration system controlled by natural language: tell the system what needs to happen, and it assigns aircraft, defines coverage patterns, coordinates multi-drone movement, and adapts the mission in real time without manual intervention. The initial focus is on search and rescue, emergency response, and infrastructure inspection operations where mission-critical coordination is currently performed by trained operators with specialized knowledge of waypoint programming and flight planning software.

The founding team is small (2 people, including founder/CEO Aziz Hanafi), the company was founded in 2026, and it is in the YC Fall 2026 batch — making this the earliest-stage company in this review cohort. The group partner is Garry Tan (YC President), which is notable and suggests high conviction from YC leadership.

**Preliminary View:** Early-Stage Speculative. Degla is building on a real problem and a clear technical trend. The company is too early (2-person team, no disclosed traction or revenue) to assess with confidence. The concept is sound but technically ambitious, and defense/public safety procurement introduces significant complexity. Watch for first customer deployment.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2026 |
| Batch | YC F26 |
| Team Size | 2 |
| Funding | YC Standard ($500K) |
| YC Partner | Garry Tan |
| Target Markets | Search and Rescue, Emergency Response, Infrastructure Inspection |

Degla is an exceptionally early-stage company — 2 people, founded in 2026, still in its YC batch as of this writing. Based in Boston, which positions it near Northeastern University, MIT, and a cluster of robotics and defense technology companies.

---

## 3. Problem and Market Opportunity

**The Problem:** Deploying an autonomous drone fleet for a complex real-world mission — search and rescue in an urban environment, wildfire monitoring, or infrastructure inspection — currently requires: specialized operators trained in flight planning software; manual coordination across multiple aircraft; real-time replanning when conditions change; and post-mission review and documentation.

This creates a dual bottleneck: the operator training requirement limits who can run drone operations, and the cognitive load on operators limits effective fleet size (typically 2-4 drones per operator team). For emergency response, these constraints are acute — a search and rescue operation needs to deploy quickly, cover large areas, and adapt to evolving information.

**The Market:**
- Commercial drone services market: $55B+ by 2030 (estimated), growing at 20%+ CAGR
- Search and rescue / emergency response drone segment: smaller but high-value and mission-critical
- Infrastructure inspection (power lines, pipelines, bridges): $5B+ growing market
- Defense and security surveillance: large budgets, long procurement cycles, high ACV

**Why Now:** Three converging trends create enabling conditions: FAA BVLOS regulatory progress is enabling larger-scale autonomous drone operations; large language models are now capable of interpreting mission objectives and coordinating multi-agent systems; and drone hardware commoditization has driven fleet deployment costs down.

---

## 4. Product and Technology

**Natural Language Mission Interface:**
- Operator states goal in plain language ("Search a 10-block radius for a missing child last seen at 9th and W54")
- System interprets intent, identifies mission parameters (coverage area, priority zones, fleet composition, altitude constraints)
- No waypoint programming, flight plan specification, or specialist training required

**Autonomous Fleet Orchestration:**
- Assigns aircraft to coverage zones based on battery state, position, sensor loadout
- Defines coverage patterns (grid search, expanding ring, sector sweep)
- Coordinates inter-drone communication and handoff (relay positioning, communication bridges)
- Updates assignments dynamically as conditions change

**Real-Time Adaptation:**
- Receives field updates (survivor confirmed at location X) and replans automatically
- Handles degraded conditions (fading light: switches to thermal sensors, maintains coverage)
- No manual coordination required during mission execution

**Website Demo Narrative:** System coordinates multiple drones confirming a survivor at 9th and W54, holding overwatch, uploading a 3D map of Midtown West, activating a relay to guide FDNY, and switching from optical to thermal sensors as light fades — all autonomously.

**Key Technical Questions (Unresolved):** Supported drone hardware platforms; communication architecture (C2 link, mesh network, cloud relay); GPS-denied environment handling; regulatory/certification status for BVLOS; and natural language intent parser safety validation.

---

## 5. Business Model and Monetization

Likely business model structures:
- **SaaS subscription:** Annual license per fleet or per agency, providing access to the mission control software
- **Consumption-based:** Per-flight or per-mission pricing with base subscription plus usage
- **Government contracts:** SBIR/STTR grants for initial development funding, then OTA contracts for deployment; full IDIQ contracts at scale

Public safety and emergency response agencies typically have technology budgets of $50K-$500K+ for mission-critical systems. Infrastructure inspection companies have similar budgets. A $25K-$100K ACV per agency seems plausible. No public pricing has been disclosed.

---

## 6. Traction and Validation

**Green Flags:**
- YC F26 with Garry Tan as group partner: high-signal YC selection; Garry Tan personally backing a 2-person company is unusual and carries conviction
- Problem clarity: the website is specific about the operational scenario and the demo sequence is operationally realistic
- Timing: BVLOS regulation is opening the market in real time; being early in hardware-adjacent markets is better than being late

**Concerns:**
- 2-person team: extremely limited execution capacity for a product requiring systems integration, safety validation, regulatory navigation, and customer acquisition simultaneously
- No disclosed customers, pilots, or LOIs: request-early-access mode suggests pre-commercial
- Regulatory complexity: multi-drone BVLOS operations at scale require FAA authorizations currently evaluated case-by-case
- Only one founder named publicly; second team member background unknown
- Thin public information — the website is effectively a landing page

---

## 7. Competitive Landscape

**Direct Competitors:**
- **Skydio:** Building AI-autonomous drones and fleet management software; U.S.-based, strong government/public safety relationships; well-funded (~$340M raised)
- **Percepto, Easy Aerial:** Automated drone-in-a-box solutions for infrastructure inspection; hardware-software integrated
- **Dedrone, Sentrycs:** Counter-UAS and airspace awareness — adjacent, not direct

**Software Orchestration Players:**
- **Auterion:** Open-source drone operating system with fleet management capabilities
- **Airspace Link, AiRXOS:** UTM platforms — regulatory compliance layer, not mission execution
- **FlytBase:** Drone fleet management SaaS covering some orchestration but not AI-native mission planning

**Degla Potential Differentiation:**
- Natural language mission intent as the interface — no competitor has a clean "state the goal, system owns the problem" interface as the core product identity
- Real-time adaptive replanning during mission execution vs. pre-planned route execution in most existing tools
- Public safety / emergency response focus gives a narrow, high-urgency wedge

**Risk:** Skydio is the most dangerous competitor — hardware control, government relationships, significant capital, and actively building autonomous fleet software. If Skydio adds natural language mission planning, the window narrows considerably.

---

## 8. Team Assessment

**Aziz Hanafi (Founder and CEO):** Limited public bio information. LinkedIn available but states only "Founder and CEO @ www.degla.ai." Background in drone/robotics, AI, or public safety is not verifiable from available public information. Boston location suggests possible academic or research affiliation (MIT, Northeastern).

**Second Founder:** Not publicly identified. Name, role, and background are unknown from available information.

**Assessment:** Highest-risk team profile in this review cohort. Two people, one named, at the earliest stage, with no disclosed background credentials. For safety-critical multi-drone orchestration, the absence of identifiable experience in robotics, aerospace, or public safety operations is a significant gap. The Garry Tan YC endorsement is the primary validator and carries weight, but it cannot substitute for team diligence.

---

## 9. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Regulatory complexity (BVLOS at scale, type certification) | Very High | FAA regulatory evolution is positive trend; initial deployment in controlled environments can bypass BVLOS requirements |
| Team size (2 people) vs. problem complexity | High | YC cohort network, potential to recruit from Boston robotics/MIT ecosystem |
| Safety-critical misinterpretation of natural language intent | High | Requires robust intent confirmation UI, human-in-loop authority gates at key decision points |
| Skydio or well-funded competitor adds NL mission planning | High | Speed to deployment with public safety agencies as reference customers is the defense |
| Unknown team credentials in safety-critical domain | High | Diligence required on second founder and technical advisory team |
| Government procurement timelines for emergency response | Medium | SBIR/OTA pathways; FEMA/DHS pilot programs as early entry |
| Hardware dependency (DJI ban risk) | Medium | DJI-agnostic software architecture; support for Skydio and Autel platforms |

---

## 10. Investment Thesis

**Bull Case:** Degla establishes natural language mission planning as the standard interface for multi-drone emergency response operations. The first 5-10 city fire/police/EMS agencies become reference customers, enabling a government sales motion that expands across the U.S. and internationally. The mission planning software becomes the de facto OS for drone fleet operations across public safety, inspection, and eventually defense. Outcome: strategic acquisition by Skydio, Palantir, or Axon — or standalone growth to a significant drone software franchise.

**Bear Case:** BVLOS regulatory progress stalls. Skydio releases natural language mission planning within 18 months, using existing customer relationships and hardware lock-in to foreclose the market. The 2-person team cannot execute simultaneously on product development, regulatory navigation, customer acquisition, and hardware integration. The company runs out of runway before achieving reference customer deployments.

---

## 11. Recommendation

**Rating:** WATCH — Too Early, High Technical and Team Risk

Degla is pursuing a genuinely important problem with a clear technical vision. Natural language drone orchestration for emergency response is a product category that will exist and matter — the question is whether Degla will be the company to build it. At 2 people, 2026 founding, no disclosed traction, and limited public team credential information, the risk profile is too high for a lead investment.

**Recommended Action:** Track through YC F26 Demo Day. If the founders demonstrate working multi-drone orchestration in a real operational environment (not simulation), have at least one public safety agency in a formal pilot, and can credibly articulate their regulatory pathway, revisit for a small seed check as part of a Demo Day round. Key diligence: a team conversation with both founders to assess domain expertise, robotics/systems engineering depth, and regulatory strategy.

---

## Founder Questions

1. What is the technical background of both founders — specifically, what experience do you have in robotics, drone systems, flight control software, or autonomous systems, and how did you arrive at this specific product concept?

2. What drone hardware platforms does Degla support today, and what is your hardware agnosticism strategy — are you building on DJI SDK, Skydio SDK, ArduPilot, or a custom stack?

3. How do you handle the safety-critical case where natural language intent is misinterpreted — what are the failure modes, and what human authority gates exist to prevent incorrect mission execution?

4. What is your regulatory strategy for multi-drone BVLOS operations — are you pursuing FAA BVLOS authorizations today, and what is your expected timeline to legally fly 5+ drones autonomously over an urban area?

5. Have you talked to any search and rescue coordinators, fire department drone pilots, or emergency management directors — and if so, what was their reaction to the demo and what objections did they raise?

6. What does the current product actually do vs. the demo on the website — is the demo a simulation, a rendered concept, or footage from an actual multi-drone deployment?

7. Skydio is building autonomous drone fleet management software with significant resources and existing government relationships — what is your specific plan to establish reference customers before they add natural language mission planning?

8. Boston is your base — are you affiliated with MIT, Northeastern, or any government robotics lab, and are there technical advisors or research relationships you are drawing on?

9. What does a successful 12-month outcome look like for Degla — what customer deployment, regulatory milestone, or technical capability would make your Series A raise straightforward?

10. If the product works exactly as described, what is the business worth in 5 years — how many agencies or organizations would pay for it, at what price, and what is the realistic competitive moat that keeps you from being displaced by a larger player?
