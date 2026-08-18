# Investment Memo: Deepnight

**Prepared:** August 2026
**Batch:** YC W24
**Stage:** Seed (Post-YC)
**Location:** San Francisco, CA
**Website:** https://www.deepnight.ai

---

## 1. Executive Summary

Deepnight is building software-defined, AI-powered night vision technology that replaces expensive legacy analog image intensifier hardware with deep neural networks running on commodity sensors. The company raised a $5.5M seed round in February 2025 and is actively deploying with defense and counter-UAS customers, including a publicly announced partnership with Circle Optics across U.S. Air Force installations. With a 13-person team, the company is at an early but credible inflection point in a defense technology market that has historically been slow to modernize.

The core thesis: the global night vision market is dominated by hardware unchanged since the Vietnam era, prohibitively expensive ($10K-$40K+ per unit for Gen 3 image intensifiers), and requiring export-controlled components. A software-first approach could deliver comparable performance at a fraction of the cost, opening premium defense verticals and broader commercial markets.

**Preliminary View:** Cautious Conviction. The differentiation is real and the timing favorable, but the business is pre-revenue scale and dependent on defense relationships with significant execution risk. Track for a Series A entry with demonstrable contract backlog.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2024 |
| Batch | YC W24 |
| Team Size | 13 |
| Funding | $5.5M Seed (Feb 2025) |
| YC Partner | Pete Koomen |
| Customer Reference | U.S. Air Force (via Circle Optics integration) |

Deepnight was founded in 2024 by Lucas Young and Thomas Li with the explicit goal of replacing legacy analog night vision with AI-driven digital alternatives. The company publicly announced deployment at U.S. Air Force installations through an integration with Circle Optics, positioning it in the counter-UAS (cUAS) mission space. It will present at the 2026 AUSA Annual Meeting and Exposition in October 2026.

---

## 3. Problem and Market Opportunity

**The Problem:** Night vision technology has not fundamentally advanced in decades. Current Generation 3 (Gen 3) image intensifier tube (IIT) technology is prohibitively expensive, subject to ITAR export restrictions, fragile, and unable to leverage AI inference for threat identification. Drone proliferation has created acute demand for affordable, sensor-dense night vision at scale that legacy hardware economics cannot meet.

**The Market:**
- Global military night vision market: estimated $7-10B+ growing at mid-single-digit CAGR
- Counter-UAS market: projected to exceed $5B by 2028
- Commercial adjacencies: autonomous vehicles, industrial inspection, wildlife monitoring, security systems

**Why Now:** Powerful edge inference chips at commodity prices (Nvidia Jetson, Qualcomm AI chips), large labeled datasets enabling neural network training for low-light imaging, and urgent DoD demand for affordable cUAS sensing create a uniquely attractive window for a software-first approach.

---

## 4. Product and Technology

Deepnight's core technology is a deep neural network architecture trained to reconstruct high-quality, actionable imagery from low-light and near-infrared sensor data, performing in software what analog image intensifier tubes do physically.

**Key Technical Claims:**
- State-of-the-art digital night vision in moonless, minimal-light-pollution environments
- Neural network inference at usable latency on edge hardware
- Integrated with Circle Optics wide-FOV sensor arrays for 360-degree cUAS situational awareness

**Architectural Advantages:**
- No ITAR-controlled components; core IP is model weights and training pipelines
- Over-the-air model updates, unlike hardware
- AI capabilities (object detection, classification, tracking) layered natively
- Cost structure potentially an order of magnitude below hardware equivalents at scale

**Key Gap:** Independent performance benchmarks against Gen 3 IIT under DoD evaluation conditions are not yet publicly available.

---

## 5. Business Model and Monetization

Likely revenue structure:
- **Software licensing / SaaS:** Recurring license fees per device or seat, tiered by capability level
- **Platform integration revenue:** Module licensing to hardware partners such as Circle Optics
- **Government contracts:** SBIR/STTR grants, OTA contracts, traditional procurement via prime contractors
- **Commercial licensing:** Long-term opportunity in autonomous vehicles, drones, industrial inspection

The software model is inherently high-margin once training pipelines mature. Specific ARR, pricing, or contract values have not been disclosed publicly.

---

## 6. Traction and Validation

**Green Flags:**
- Announced deployment at U.S. Air Force installations — a real, named customer reference, not a pilot
- Circle Optics selected Deepnight as the AI vision layer for a cUAS application
- AUSA 2026 presence indicates active engagement with Army acquisition community
- $5.5M seed from institutional investors
- 13 FTEs in 2 years from a 2024 founding — strong hiring velocity for a hardware-adjacent deep tech startup

**Concerns:**
- No disclosed ARR, contract values, or customer count beyond the Air Force/Circle Optics reference
- Sparse website suggests deliberate stealth mode appropriate for sensitive defense work
- No independent technical performance benchmarks under controlled evaluation conditions

---

## 7. Competitive Landscape

**Incumbent Hardware Players:** L3Harris, Elbit Systems, BAE Systems are heavily invested in hardware supply chains with limited software agility. Photonis and Harder Digital are European alternatives with ITAR adjacency.

**Digital/AI Night Vision:** Owlchemy Labs and Owl Autonomous Imaging attack similar spaces primarily in automotive/commercial. FLIR/Teledyne (thermal imaging) competes for defense budget via a different sensor modality.

**Deepnight Moat:** First-mover advantage in pure-software enhancement; proprietary training data from operational deployments; defense certifications (ATO, FedRAMP, CAGE code) as ongoing barriers. Key risk: large primes can acquire any promising startup or replicate internally if the concept proves viable. Speed to programs of record is the key defense.

---

## 8. Team Assessment

**Lucas Young (Founder):** Bio states "Solving night vision with software." Background not fully disclosed publicly. Successful $5.5M seed fundraise and rapid team building to 13 people are positive execution signals.

**Thomas Li (Founder):** Bio states "something new." Similarly sparse public profile.

**Assessment:** The team has demonstrated ability to recruit and fundraise in a demanding domain. The primary concern is the absence of clearly documented defense procurement experience, photonics expertise, or sensor physics credentials in public bios. Deep learning is the core competency, which is appropriate, but go-to-market execution in the defense channel requires distinct skills. Pete Koomen (YC) partnership and institutional seed backing validate that the team passed professional investor diligence.

---

## 9. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Performance gap vs. Gen 3 IIT in operational DoD evaluation | High | Active Air Force deployment suggests initial threshold was met |
| Defense procurement timeline (18-36+ month cycles) | High | OTA pathways, SBIR, and existing Air Force relationship can accelerate |
| Large prime competition or acquisition | Medium | First-mover in software-only category; operational training data as moat |
| Regulatory and security clearance requirements | Medium | U.S.-focused; no ITAR concerns in software-only approach |
| Team depth in defense channel | Medium | 13-person team suggests some functional coverage |
| Commercial market timeline | Low | Defense provides near-term revenue path while commercial develops |

---

## 10. Investment Thesis

**Bull Case:** Deepnight establishes itself as the AI inference layer for digital night vision across the DoD, capturing program-of-record status on multiple platforms (ground vehicles, ISR drones, fixed surveillance). Recurring software revenue at scale reaches $50M+ ARR while IP translates into a commercial automotive/drone licensing business. Outcome: acquisition by L3Harris, Palantir, or Anduril at 10-15x revenue, or independent growth to $500M+ in contracted ARR.

**Bear Case:** Performance benchmarks fail DoD evaluations, procurement timelines extend beyond runway, and large primes replicate the concept internally. Exit is a distressed acqui-hire.

**Key Variables to Monitor:** Formal DoD contract awards beyond partnership announcements; independent performance benchmarks vs. Gen 3 IIT; Series A raise and investor quality; SBIR/OTA contract wins.

---

## 11. Recommendation

**Rating:** WATCH — Do Not Lead at Current Stage

Deepnight represents a genuinely differentiated technical approach to a large, underserved defense market with real urgency. The Air Force deployment and AUSA presence are positive early signals. However, the company is too early (2024 founding, no disclosed revenue) and the public information base is too thin for a lead position.

**Recommended Action:** Request a technical deep-dive focused on (1) performance benchmarks under operational conditions, (2) current contract backlog, (3) 12-month revenue trajectory, and (4) the team's path to navigating defense procurement. Re-evaluate for Series A participation if the company demonstrates a funded program of record and/or $1M+ ARR by mid-2026.

---

## Founder Questions

1. What specific night vision performance metrics (SNR, resolution, detection range) does your neural network achieve vs. Gen 3 image intensifier tubes under MIL-SPEC conditions, and what independent validation exists?

2. How did the Circle Optics partnership and U.S. Air Force deployment come together — was this a paid contract, a funded evaluation, or an unfunded pilot — and what is the path to a program of record?

3. What is the defensibility of your model architecture and training data — specifically, how long would it take a well-resourced competitor to achieve comparable image quality?

4. What does your current revenue trajectory look like (ARR, contract backlog), and what is the milestone that unlocks your Series A raise?

5. Who on the team has the defense procurement relationships and contracting expertise to navigate the path from proof-of-concept to funded program of record?

6. What is your sensor hardware strategy — are you hardware-agnostic, and how does your software perform across different low-light sensor types (CMOS, SPAD, sCMOS)?

7. What is your classification strategy — do you pursue a cleared facility (FCL), and how does that affect your hiring and operational model?

8. What commercial markets beyond defense are you pursuing, and what is your expected revenue mix between government and commercial over the next 3 years?

9. What is the biggest remaining technical risk — pure inference performance, latency on edge hardware, or something else — and how close are you to resolving it?

10. If Anduril or Palantir decided to build this capability internally tomorrow, what would prevent them from outcompeting you within 18 months?
