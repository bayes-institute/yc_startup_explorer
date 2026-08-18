# Forerunner AI — Investment Memo

**YC Batch:** F24 | **Stage:** Pre-seed | **Team Size:** 2 | **Location:** San Francisco, CA

---

## 1. Industry Reality and Underlying Pain

Aircraft maintenance, repair, and overhaul (MRO) is a $100+ billion global industry operating under conditions of extreme regulatory constraint, chronic labor shortage, and documentation complexity that has no analog in other industrial sectors. Every maintenance action performed on a commercial or military aircraft must be documented, tracked, and signed off against a precise technical standard — Federal Aviation Regulations (FAR), European Union Aviation Safety Agency (EASA) requirements, original equipment manufacturer (OEM) service bulletins, and airline-specific maintenance programs that can span hundreds of thousands of pages.

The core problem: MRO technicians and engineers spend a disproportionate share of their time navigating documentation rather than performing maintenance. Identifying the correct procedure for a given repair requires searching across multiple technical manuals, cross-referencing applicable airworthiness directives, checking service bulletin status, and confirming that approved parts and tools are available. This research task — which must be performed with zero tolerance for error — can consume hours per maintenance action, and is typically done manually against PDFs, legacy databases, and institutional memory held by senior engineers.

Aircraft are grounded for longer than necessary not primarily because of parts unavailability or technician shortage, but because the administrative and documentation burden slows every decision. Airlines measure aircraft availability in fractions of a percent — each hour of unplanned ground time costs a narrow-body carrier $10,000-$30,000 or more in direct costs, diversions, and customer compensation.

---

## 2. Why This Problem Deserves a Company Now

**Large language models have reached the threshold where retrieval over technical documentation produces useful, citable answers.** Aviation technical manuals are highly structured text — procedures, specifications, limits, tolerances — that maps well onto what retrieval-augmented generation does best. The challenge is not capability but compliance: answers must be traceable to authoritative sources, and the system must handle conflicting or superseded guidance correctly.

**The MRO workforce is aging without replacement.** Senior engineers who carry decades of institutional knowledge about where to look and how to interpret ambiguous guidance are retiring faster than new engineers are being trained. Organizations need a way to capture and distribute that knowledge. An AI system that can approximate the lookup behavior of an expert engineer makes junior technicians meaningfully more productive and reduces dependence on scarce senior staff.

**Defense and commercial aviation are both under pressure to increase operational tempo.** Military operators face readiness mandates; commercial airlines face route expansion and fleet growth with the same or smaller maintenance headcount. Both customer segments will pay meaningfully for tools that reduce aircraft-on-ground (AOG) time.

---

## 3. What Customers Did Before

Without a platform like Forerunner, MRO engineers and technicians:

- **Navigate multi-thousand-page PDFs manually**, using embedded search that returns keyword hits without understanding procedural context or regulatory hierarchy
- **Rely on experienced colleagues** to know which manuals apply, where superseding directives are located, and how to interpret ambiguous specifications — creating single points of failure as senior staff retire
- **Use legacy maintenance information systems** (Trax, AMOS, Mxi Maintenix, SAP PM) that track work orders and task cards but provide no intelligent navigation of the underlying technical content
- **Maintain binder-based or intranet-based reference libraries** for commonly referenced procedures, which become outdated as OEM revisions and airworthiness directives accumulate
- **Hire technical records specialists** whose job is almost entirely documentation management — a significant overhead cost
- **Accept extended AOG events** when the answer to a technical question requires escalating to the OEM or a third-party engineering consultant

---

## 4. Product Mechanics

Forerunner is described as an AI-powered platform for aircraft MRO. Based on the YC launch positioning as a Copilot for aerospace engineers, the likely core functionality is:

1. **Technical documentation retrieval:** Natural language querying across aircraft maintenance manuals, structural repair manuals, component maintenance manuals, airworthiness directives, and service bulletins — returning specific procedures with citations to source documents.
2. **Procedural guidance:** Step-by-step maintenance procedure retrieval with applicability filtering (by aircraft model, serial number range, modification status).
3. **Cross-reference resolution:** Automatic identification of relevant airworthiness directives and service bulletins that modify or supersede a baseline procedure.
4. **Engineering decision support:** Helping engineers scope repairs, identify acceptable repair data, and determine certification pathways for damage findings outside standard limits.

The platform likely ingests an operator specific document library rather than indexing all aviation documentation generically — this is necessary because applicability is highly specific and incorrect information in this domain has safety consequences.

---

## 5. Key Wedge and Differentiation

The wedge is documentation retrieval accuracy in a domain where accuracy is not merely commercially important but legally and safety-critical. This creates a natural moat: an AI system that gets aviation procedures wrong cannot be used, regardless of price, so the barrier to entry is demonstrated reliability at a standard competitors cannot easily clear.

Differentiation from generic AI tools (ChatGPT, Copilot) is absolute — those systems cannot cite specific revision-controlled documents, do not know which guidance supersedes which, and carry no regulatory pedigree. Differentiation from legacy MRO IT systems is on intelligence: existing platforms track work, they do not answer questions.

The founding team background is a meaningful differentiator. Both founders have hands-on aerospace engineering experience (SpaceX, Anduril, NASA) — they understand the technical content they are indexing, speak the language of MRO customers, and have credibility in a domain where customers are deeply skeptical of software from outsiders.

Long-term moat: data network effects from correction feedback (when a technician flags an incorrect or inapplicable suggestion, that signal improves the system), proprietary document ingestion pipelines for airline and MRO operator libraries, and regulatory relationships if Forerunner pursues certification or advisory circulars that formally recognize AI-assisted maintenance guidance.

---

## 6. Customer Profile

**Primary buyers:**
- **Commercial MRO shops:** Third-party MRO providers (Lufthansa Technik, AAR, ST Engineering, HAECO) performing heavy maintenance on airline fleets. These shops compete on turnaround time and labor efficiency; anything that reduces hours per check is directly margin-accretive.
- **Airline in-house maintenance:** Carriers with internal MRO operations (Delta TechOps, United MRO, American Airlines Technical Operations) that face the same documentation burden at larger scale.

**Secondary buyers:**
- **Business aviation and charter operators:** Smaller fleets with less maintenance infrastructure; high willingness to pay for on-demand expert guidance without retaining full-time engineering staff.
- **Defense aviation maintenance:** Military operators (US Air Force, Navy, allied military aviation) with unique documentation challenges and extreme readiness pressure. Procurement cycles are long, but contract values are large and churn is near zero.
- **Regional carriers and ACMI operators:** Fleet size too small to justify large technical records departments but operating aircraft types with complex maintenance requirements.

**Buyer characteristics:** Technical operations directors, directors of maintenance, and quality assurance managers are the decision-makers. They are deeply skeptical of unproven technology but highly motivated by AOG cost and regulatory compliance risk. Purchasing cycles are typically 3-12 months with legal and regulatory review.

---

## 7. Business Model and Pricing

No public pricing disclosed. Expected model based on enterprise software comparables:

**SaaS subscription** tiered by number of aircraft types, active users, or documents indexed. Enterprise MRO software (Trax, AMOS) is priced at $1-5M per year for large airline customers. Forerunner would likely enter at a lower initial price point ($100K-$500K annually for a mid-sized MRO shop) to reduce evaluation friction, with pricing that scales with fleet or user count.

**Potential value-based pricing:** Given that a single AOG event at a major carrier costs $10,000-$30,000/hour, even modest reductions in documentation time have ROI that supports aggressive pricing. A system that saves 30 minutes per maintenance task across a shop performing 500 tasks per week generates significant recoverable value.

**Expansion revenue:** Consulting and implementation fees for document ingestion and configuration, custom integrations with existing MRO IT systems, and analytics products (compliance trend analysis, engineering decision pattern analysis).

---

## 8. Competitive Landscape

| Competitor | Strengths | Weaknesses vs. Forerunner |
|---|---|---|
| Trax / AMOS / Mxi Maintenix | Deep MRO workflow integration; existing customer relationships | Not AI-native; document navigation remains manual |
| Airbus Skywise / Boeing AnalytX | OEM data access; direct customer relationships | Fleet-specific; limited cross-OEM applicability |
| Govini / other defense tech AI | Established defense procurement relationships | Not MRO-specific; limited technical documentation capability |
| IFS Aerospace | Full ERP with MRO module | Generic enterprise software; no AI documentation layer |
| Palantir Warp Speed | Strong DoD relationships; operational data infrastructure | Not MRO documentation-specific; very high implementation cost |
| ChatGPT / Copilot generic AI | Broad capability; no procurement friction | Cannot cite revision-controlled regulatory documents; no applicability filtering |

The most credible competitive threat is the large OEMs (Airbus, Boeing, GE, Pratt and Whitney) building proprietary AI tools for their own technical documentation — they have the data advantage but limited incentive to build a cross-OEM solution and limited organizational agility to do so quickly.

---

## 9. Expansion Path

**Near term:** Land one or two marquee MRO shops or airline maintenance programs as design partners. These relationships generate the trust signal and reference customer needed to sell into the highly relationship-driven aviation procurement process.

**Product expansion:** Move from passive documentation retrieval to active workflow integration — generating draft task cards, pre-populating work order records, automatically flagging applicable airworthiness directives when a maintenance package is opened.

**Regulatory expansion:** Pursue recognition from FAA/EASA as an acceptable means of compliance for maintenance decision support — a long-term play (3-5 years) but one that would create an extraordinary defensible position.

**Market expansion:** Adjacent domains with similar characteristics — military aircraft, spacecraft maintenance (given founder background at SpaceX), maritime MRO, power generation turbine maintenance.

**Geographic expansion:** European MRO (EASA regulatory regime) is the natural second market. Asia-Pacific has large and growing MRO demand with less mature digital infrastructure.

---

## 10. What Is Missing from Public Data

- **Product demo or accuracy benchmarks:** No public demonstration of how the system performs on real maintenance queries. In this domain, accuracy validation methodology is essential.
- **Pilot customers:** No disclosed airline, MRO shop, or defense customer. Critical for assessing whether the team has navigated the regulatory and procurement complexity required to get into production.
- **Regulatory engagement:** No indication of whether Forerunner has engaged FAA/EASA on the question of AI-assisted maintenance guidance.
- **Document ingestion approach:** How does Forerunner ingest and maintain current versions of technical documentation, given that OEMs issue revisions continuously? This is an operational challenge as significant as the AI itself.
- **Revenue and ARR:** No financial metrics disclosed.
- **Team depth on aviation regulatory expertise:** Both founders have aerospace engineering backgrounds but SpaceX and Anduril are not FAA Part 145 regulated environments. Deep familiarity with civil aviation regulation (FAR 145, FAR 43, EASA Part 145) is a distinct competency that may require hiring.

---

## 11. Founder Interview Questions

1. Walk me through a specific real maintenance scenario — a damage finding or an unusual repair — where an MRO engineer used Forerunner to find the answer. What did they ask, what did the system return, and how was the answer validated against the source document?

2. How does your system handle conflicting guidance — for example, when an airworthiness directive supersedes a portion of an aircraft maintenance manual procedure, and a technician asks a question that spans both? How does the system know which document takes precedence?

3. Have you had any conversations with the FAA or EASA about how AI-assisted maintenance guidance fits into the regulatory framework? Are you positioning this as a decision support tool that still requires human sign-off, or something more autonomous?

4. How do you keep the document corpus current? OEMs issue AMM revisions, service bulletins, and airworthiness directives continuously — what is the ingestion and update pipeline, and who is responsible for ensuring version accuracy?

5. Your backgrounds are at SpaceX and Anduril — exceptional aerospace engineering credentials, but not FAA Part 145 MRO environments. How have you learned the specific regulatory and operational context of civil aviation maintenance, and who in your network has deep FAR 145 expertise?

6. Who are your first design partner customers, how did you land them, and what does the procurement and legal review process look like when an MRO shop or airline evaluates adding an AI tool to a safety-regulated workflow?

7. The obvious concern about AI in aviation maintenance is hallucination — a system that confidently returns a plausible-sounding but incorrect procedure. How do you architect against this, and what does your testing regime look like for catching applicability errors before they reach a technician?

8. Large OEMs (Airbus, Boeing, GE) have all the technical documentation and strong customer relationships. What is your strategy if Boeing decides to build a tool like this for 737 operators, or if Airbus bundles it into Skywise for A320 operators?

9. What is the minimum viable integration with a customer existing MRO IT system (Trax, AMOS, Maintenix) required to make Forerunner genuinely useful in a production shop, versus a standalone research tool that engineers use separately from their work order system?

10. Given the dual-use nature of aerospace AI — commercial MRO and defense readiness — have you made a decision about which market to prioritize first, and what drove that decision?
