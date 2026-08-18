# JITX — Investment Memo

**Date:** August 2026  
**Batch:** YC S18  
**Stage:** Growth (Active)  
**Sector:** Hardware Automation / EDA / AI  
**Location:** San Francisco, CA  
**Team Size:** 18

---

## 1. Executive Summary

JITX is building software-defined electronics: a code-first platform that replaces the manual, error-prone process of PCB (printed circuit board) design with programmatic generation. Engineers write code to specify hardware requirements, and JITX automatically produces verified, production-ready board designs. The company targets a massive, underserved pain point in hardware engineering — the EDA (Electronic Design Automation) industry has not fundamentally changed its workflow paradigm in decades. JITX is the rare hardware-tooling company with genuine enterprise traction (partnerships with Altium, Siemens, and Keysight) and a technically defensible approach. After eight years of development since its S18 batch, the company is positioned at an inflection point as AI accelerates demand for hardware iteration speed.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Company | JITX |
| Website | jitx.com |
| YC Batch | S18 |
| Founders | Duncan Haldane (CEO), Jonathan Bachrach (Creative Director) |
| HQ | San Francisco, CA |
| Employees | ~18 |
| Industry | EDA, Hardware Automation, AI |
| Key Partners | Altium, Siemens, Keysight |

JITX was founded on a simple but radical premise: hardware design should behave like software development. Rather than using point-and-click EDA tools to manually place and route components, engineers define board behavior in code, and JITX compiles that specification into a manufacturable design — complete with automated design-rule checks and error detection.

---

## 3. Problem

PCB design is one of the most labor-intensive, error-prone, and expensive bottlenecks in hardware product development.

- **Speed:** A complex board can take weeks to months to design manually. A single revision cycle can cost tens of thousands of dollars and weeks of delay.
- **Errors:** Manual drafting introduces schematic errors, footprint mismatches, and design-rule violations caught late in the process, after fabrication.
- **Expertise bottleneck:** Expert PCB designers are scarce and expensive. Most EDA tools require years of apprenticeship before engineers can work independently.
- **Iteration cost:** Hardware companies cannot ship and iterate the way software companies can. The cost of a PCB revision forces slow, conservative design.
- **Scale mismatch:** As AI hardware, edge computing, and robotics accelerate, the number of PCBs needing design is expanding — but the pool of qualified designers is not.

The incumbent EDA market (Cadence, Synopsys, Siemens EDA/Mentor) offers powerful tools, but they are fundamentally graphical, require manual intervention at every step, and have not adopted a code-first paradigm.

---

## 4. Solution

JITX is a software-defined electronics platform. Engineers write board designs as programs — specifying components, interfaces, constraints, and design intent in a high-level language — and JITX generates the complete PCB layout, bill of materials, and supporting documentation automatically.

Key capabilities:
- **Code-driven design:** Boards described programmatically, enabling version control, reuse, testing, and modular composition.
- **Automated verification:** Design rules, electrical constraints, and mechanical checks run continuously, catching errors before fabrication.
- **Reusable design libraries:** Common sub-circuits become modular code blocks that can be tested, validated, and reused across projects.
- **AI-assisted generation:** The platform uses AI to suggest layouts, select components, and optimize routing based on constraints.
- **Enterprise integration:** Partnerships with Altium, Siemens, and Keysight lower adoption friction by interoperating with existing EDA workflows.

JITX is doing for PCB design what high-level languages did for programming — abstracting away low-level manual work and enabling hardware engineers to work at a higher level of intent.

---

## 5. Market Opportunity

The global EDA software market was estimated at ~USD 12-14B in 2025, growing at ~8-10% CAGR. The real TAM is not just EDA licenses — it is the total cost of hardware design, including engineer time, revision cycles, prototype fabrication, and time-to-market delay. Framed this way, the opportunity is multi-billion dollars annually.

Market tailwinds:
- **AI hardware boom:** LLM inference hardware, edge AI chips, robotics, and autonomous vehicles all require massive volumes of custom PCB development.
- **Hardware-as-software:** The trend toward software-defined hardware plays directly to JITX thesis.
- **Reshoring:** US and European electronics reshoring efforts increase domestic PCB design demand.
- **Defense and aerospace:** High-reliability electronics design is an under-automated segment where JITX verification capabilities are particularly valuable.

---

## 6. Business Model

JITX likely operates on a SaaS subscription model, tiered by team size, project volume, and feature access:
- **Annual contract value:** Mid-to-high five figures for enterprise teams; potentially six figures for large hardware organizations.
- **Land-and-expand:** Initial adoption by one engineering team, expanding across departments.
- **Professional services:** Onboarding, custom library development, and integration support.
- **Partnership ecosystem:** Relationships with Altium, Siemens, and Keysight likely involve revenue sharing or reseller arrangements.

---

## 7. Traction and Metrics

Specific revenue figures are not publicly disclosed, but available signals include:

- **Enterprise partnerships:** Altium, Siemens EDA, and Keysight Technologies as named partners — suggesting JITX technology has been validated at the top tier of the EDA industry.
- **Longevity:** Active and growing 8 years after YC S18 — a meaningful survival signal in a deep-tech category.
- **Press coverage:** TechCrunch coverage in September 2022 at a meaningful milestone.
- **Job postings:** 1 active posting — lean and focused.

---

## 8. Team

**Duncan Haldane — Founder & CEO:** Hardware engineering and systems design background. Eight-plus years as CEO of a deep-tech tooling company demonstrates the persistence required to navigate long enterprise sales cycles in a notoriously hard category.

**Jonathan Bachrach — Founder & Creative Director:** Brings research-level depth to the programming language and system design aspects of JITX. The Creative Director title suggests his role centers on language design and product architecture — the intellectual core of the platform. Background likely includes academic work in hardware description languages.

The founding team pairing of CEO/BD and technical architect is strong for a deep-tech tools company. The 18-person team size after 8 years indicates disciplined hiring.

---

## 9. Competition and Differentiation

**Incumbents:**
- **Cadence Design Systems** and **Synopsys** dominate high-end EDA (chip design) with limited PCB focus.
- **Altium** (Siemens company) is the dominant PCB EDA vendor — a JITX partner, suggesting complementary positioning.
- **KiCad** is the leading open-source alternative — used by makers but lacking enterprise features.

**Code-first/automation competitors:** Celus (Germany), Flux.ai, CircuitMind (acquired by ARM).

**JITX differentiation:**
1. **Language-first architecture:** Makes hardware design programmable at the language level, not by overlaying AI onto a graphical tool.
2. **Verification as core feature:** Continuous automated checking is built-in, not an add-on.
3. **Enterprise partnerships:** Embedded in Altium and Siemens workflows creates distribution and legitimacy.
4. **8 years of domain depth:** Language design, library building, and customer learning create a moat difficult to replicate quickly.

---

## 10. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Long sales cycles in enterprise hardware | High | Altium/Siemens partnerships provide warm channel access |
| Adoption friction — engineers must learn a new language | High | Programmatic design is increasingly natural for new-generation engineers |
| Slow revenue growth relative to 8-year development | Medium | Deep-tech tools often have long development arcs before scaling |
| AI-native competitors entering the space | Medium | First-mover advantage in language-level design |
| Market consolidation (Siemens acquired Altium 2023) | Medium | JITX partnerships with both suggest successful navigation |
| Hardware market cyclicality | Low | Defense, AI, and medical electronics provide counter-cyclical demand |

---

## 11. Investment Recommendation

**Recommendation: Cautious Positive — Warrants Further Diligence**

JITX is addressing a real, large, and underserved pain point with a technically differentiated approach. Enterprise partnerships with Altium, Siemens, and Keysight are strong signals of product validity and distribution potential. The founding team has demonstrated remarkable persistence over 8 years in a notoriously difficult category.

**Key condition for conviction:** Evidence of accelerating customer acquisition and revenue growth in the past 12-18 months, driven by AI hardware demand.

---

## 10 Questions for the Founders

1. **Revenue and ARR:** What is your current ARR, and what has been the growth rate over the past 12 months? How does average contract value differ between startup and enterprise customers?

2. **Customer deployment:** Can you walk us through 2-3 specific customer examples — what was the before/after in terms of design cycle time, error rates, or engineering headcount required?

3. **Partnership mechanics:** What is the commercial structure of your relationships with Altium, Siemens, and Keysight? Distribution channels, technology integrations, or revenue-sharing agreements?

4. **Language adoption:** What is the typical onboarding time for a new engineer on the JITX language? What percentage of customers who sign up successfully transition to production use?

5. **AI integration roadmap:** How is AI being incorporated into the design generation layer — component selection, routing optimization, or design intent interpretation? What accuracy bar have you achieved?

6. **Competitive response:** How are you thinking about Cadence and Synopsys potentially building or acquiring code-first design tools? What would it take for them to replicate JITX?

7. **Go-to-market motion:** What is your primary acquisition channel — direct sales, inbound, or partner referrals? What is the enterprise sales cycle length, and who is the economic buyer?

8. **Defense and regulated markets:** Given your verification capabilities, are you pursuing defense and aerospace customers? What certifications would be needed?

9. **Business model evolution:** Are you exploring usage-based pricing (per board, per design hour) in addition to subscription? How are you thinking about monetizing the reusable design library ecosystem?

10. **Capital efficiency:** What has been your total funding to date, and what would the next capital infusion specifically unlock in terms of growth levers?
