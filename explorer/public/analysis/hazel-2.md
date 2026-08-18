# Investment Memo: Hazel

**YC Batch:** W24
**Stage:** Early Growth (team of 6, founded 2024)
**Location:** New York City, NY
**Tagline:** AI-enabled procurement for government
**Website:** hazelai.com

---

## 1. Industry Reality and Underlying Pain

Government procurement -- the process by which public agencies acquire goods and services -- is one of the most inefficient, costly, and consequential administrative processes in the United States. Federal, state, local, and tribal governments collectively spend approximately $3.5 trillion annually in the US, of which procurement represents a significant portion -- federal procurement alone exceeds $700 billion per year. Despite this scale, the procurement process is notoriously slow, paper-heavy, compliance-intensive, and prone to outcomes that are neither cost-effective nor mission-aligned.

The structural pain points are deep and well-documented:

**Time:** A major government procurement -- an RFP (Request for Proposal) for a significant IT system, infrastructure project, or service contract -- can take 12-24 months from initial requirements identification to contract award. This pace is partly regulatory (competitive bidding requirements, protest periods, public comment periods) and partly operational (each step involves significant manual document creation, review, and approval cycles).

**Cost:** The administrative cost of procurement is high on both sides. Government procurement officers spend weeks or months drafting solicitations, conducting market research, evaluating proposals, and managing the process. Vendors spend enormous resources preparing responses to solicitations, many of which they will not win. Industry estimates suggest that the administrative cost of the procurement process itself (not the goods/services purchased) runs to 10-20% of contract value.

**Quality:** Despite the time and cost, procurement outcomes are often suboptimal. Requirements are frequently poorly specified, leading to contracts that do not actually satisfy the underlying need. Market research is incomplete, missing innovative vendors or better-priced alternatives. Proposal evaluations are inconsistent, with evaluators applying different standards to different submissions. Post-award disputes and contract modifications are common.

**Access:** Small and innovative businesses are systematically disadvantaged in government procurement. Navigating solicitation requirements, teaming arrangements, certifications, and proposal formats requires specialized expertise that small companies either lack or must hire consultants to provide. The barrier to entry keeps better solutions out of the market.

The result is a system that spends enormous public resources to produce procurement outcomes that are slower, more expensive, and lower quality than the private sector equivalent -- and that systematically excludes the innovative companies that might offer the best solutions.

---

## 2. Why This Problem Deserves a Company Now

Three factors make 2024 the right moment for AI-powered government procurement software:

**AI capability:** LLMs are now capable of generating high-quality structured documents (requirements specifications, solicitation drafts, evaluation criteria) from unstructured inputs (agency goals, program descriptions, stakeholder interviews). They can conduct comprehensive market research across public databases (SAM.gov, FPDS, USASpending.gov) and commercial vendor databases. They can evaluate proposals against defined criteria with consistency that human reviewers cannot match. Each of these capabilities was not reliably available before 2023.

**GovTech receptivity:** Federal and state governments have accelerated their AI adoption following executive orders and guidance from OMB, NIST, and agency-level AI policies. The political environment for AI in government -- particularly for administrative efficiency rather than autonomous decision-making -- has improved significantly. Procurement is explicitly called out in federal AI guidance as an area for automation.

**Founder-market fit:** August Chen (Palantir, Harvard MechE/CS) and Elton Lossner (BCG Aerospace and Defense and Public Sector, Harvard EE) bring directly relevant expertise. Palantir is the canonical example of a company that builds software for government clients and knows how to navigate the procurement and deployment process. BCG Public Sector practice means Lossner has worked on government procurement cases as a consultant. They understand the regulatory environment, the decision-makers, and the procurement workflows from the inside.

The City of Dallas partnership (July 2025) provides concrete proof that government agencies will pay for this and that Hazel can execute against real government contracts.

---

## 3. What Customers Did Before

Government procurement officers dealt with the workflow through:

- **Manual document creation:** Procurement officers wrote requirements documents, market research reports, solicitations, and evaluation scorecards using Word and Excel templates, often starting from prior procurements and editing manually.
- **Procurement consultants:** Agencies hired specialized consultants or law firms to help with complex procurements -- an expensive option used for high-value contracts.
- **Legacy procurement software:** Systems like Ariba (SAP), Periscope (DemandStar), and various state-specific platforms that automate workflow routing and record-keeping but do not assist with document quality or analysis.
- **GSA and state cooperative contracts:** Some agencies avoided competitive procurement for certain categories by purchasing through pre-competed contract vehicles (GSA Schedules, NASPO ValuePoint), which reduces the procurement burden but limits options.
- **Underqualified staff:** The procurement workforce is frequently understaffed and under-trained, particularly at state and local levels where competition with private-sector compensation is most difficult. The result is high error rates, slow timelines, and poor outcomes.

None of these approaches addressed the core problem: the intellectual work of procurement (writing good requirements, understanding the market, evaluating proposals) was done by humans with limited time and resources, producing inconsistent quality.

---

## 4. Product Mechanics

Hazel automates the full procurement process for government agencies across four major stages:

**1. Requirements Generation:** Translating a program manager description of what the agency needs into well-structured procurement requirements. Good requirements are specific, measurable, and technology-neutral -- qualities that are hard to achieve through manual drafting.

**2. Market Research:** Identifying vendors capable of meeting the requirements, researching their capabilities, pricing, and past performance, and producing the market research report required before most competitive procurements. Hazel can access public databases (SAM.gov, FPDS, vendor websites) and structure the findings in the format required by the relevant acquisition regulations.

**3. Solicitation Drafting:** Producing the actual solicitation document -- the RFP, RFQ, or IFB -- including all required regulatory clauses, evaluation criteria, submission requirements, and contract terms. Federal solicitations must comply with the Federal Acquisition Regulation (FAR); state solicitations with state procurement codes. The compliance overlay makes document drafting exceptionally time-consuming for humans.

**4. Proposal Evaluation:** Scoring submitted vendor proposals against the stated evaluation criteria, flagging inconsistencies, risks, and missing information, and supporting the creation of the official evaluation record. This is the step where AI can provide the most leverage on consistency and auditability.

The product is described as covering the "full procurement process," which is differentiated from point solutions that address only one stage (e.g., only market research, or only proposal evaluation).

---

## 5. Key Wedge and Differentiation

**Wedge:** State and local government agencies, which have the most acute procurement pain (understaffed procurement offices, high error rates, limited access to consultants) and lower security and compliance barriers to adopting new software than federal agencies.

**Differentiation:**

- **Full-process coverage:** Most procurement tools address one or two stages. Hazel end-to-end coverage means a procurement officer can use a single system from requirements through award, rather than context-switching between tools.
- **Regulatory compliance embedded:** FAR, state procurement codes, and agency-specific policies are extraordinarily complex. Hazel value proposition includes ensuring that AI-generated documents comply with applicable regulations -- a capability that requires deep regulatory knowledge, not just general writing ability.
- **Founder background in government:** The combination of Palantir (government software deployment), BCG Public Sector (government procurement consulting), and Harvard technical training is an unusually strong preparation for this specific problem. Hazel founders understand both the technical and the bureaucratic dimensions.
- **City of Dallas validation:** A named government customer with a press release provides social proof that is essential in GovTech, where agencies want to know others have gone first.

---

## 6. Customer Profile

**Primary:** State and local government procurement offices -- cities, counties, state agencies, school districts, and special districts. These entities have procurement requirements comparable to federal agencies in complexity but fewer resources and less access to specialized help. The total addressable market (89,000+ state and local governments in the US) is vast.

**Secondary:** Federal civilian agencies (non-defense), particularly smaller agencies with procurement offices that are understaffed relative to their contracting volume. Federal sales require FEDRAMP authorization and longer sales cycles.

**Tertiary:** Defense agencies and departments (DOD, DHS) -- largest potential contracts but highest security requirements and longest procurement cycles for the software itself.

**Decision-makers:** Chief Procurement Officer, Director of Contracting, or City Manager / Administrator at the appropriate level. Technology adoption in government often requires both a procurement champion and an IT/CISO endorsement.

**The City of Dallas partnership** is a meaningful reference customer -- Dallas is the 9th largest city in the US, and a successful implementation there provides a replicable model for other large city procurement offices.

---

## 7. Business Model and Pricing

No detailed pricing is public, but government SaaS typically follows:

- **Annual subscription** (SaaS) based on number of procurement officers (seats) or procurement volume (number of solicitations managed per year).
- **Platform fee plus implementation:** A recurring platform fee plus one-time implementation and configuration cost, which is common in GovTech where agencies require customization for local regulations and workflows.
- **Contract-value-based pricing:** Some procurement software vendors charge a percentage of total procurement volume managed -- aligning price with value but creating variability.

The government buyer has specific requirements: annual budgeting (contract must fit into the fiscal year procurement cycle), multi-year contract options (to amortize implementation cost), and sometimes preference for pilots or phased implementations before full commitment.

Pricing benchmarks from comparable GovTech procurement software: similar platforms (Bonfire, Periscope S2G) charge $30,000-$200,000 per year for mid-to-large government agencies. Hazel AI-native value proposition -- measuring impact in time savings and error reduction -- should support pricing at the higher end or above this range.

---

## 8. Competitive Landscape

**Existing procurement software (incumbents):**
- **Bonfire (now part of Periscope/DemandStar):** Procurement management for government, focused on workflow and evaluation support. Limited AI capability.
- **Periscope S2G / DemandStar:** Solicitation management and vendor marketplace for government. Workflow-focused, not AI-native.
- **Ariba (SAP) and Coupa:** Enterprise procurement platforms used by some government agencies. Better suited for commercial procurement than government-specific regulatory requirements.
- **Procurant, Cobblestone, Bonfire:** Various government-specific procurement tools with varying degrees of capability.

**Emerging AI competitors:**
- **Gainwell Technologies, Guidehouse, ICF:** Large government IT services firms that are adding AI capabilities to their procurement consulting offerings. Not software-first, but have deep government relationships.
- **Other YC/VC-backed GovTech startups:** No well-funded direct competitor with the same full-process, AI-native positioning has emerged as a clear market leader.

**The regulatory moat:** Deep compliance with FAR, state-specific procurement codes, and agency-specific policies is extremely difficult to replicate. A general-purpose AI tool cannot simply generate government procurement documents; it must know the specific regulatory requirements for each jurisdiction. This creates a defensible moat that requires significant domain expertise to build.

---

## 9. Expansion Path

**Near-term:** Deepen the City of Dallas relationship into a reference case with measurable outcomes (time saved, compliance improvement, cost reduction). Use Dallas as a reference to close 5-10 additional large city or state agency contracts. Build state-specific regulatory coverage for the most populous states.

**Medium-term:** Expand federal coverage -- obtain FEDRAMP authorization, build FAR compliance into the platform, and target civilian federal agencies with high procurement volume. Add vendor-side tools (helping small businesses respond to government solicitations) as a revenue expansion and market development play.

**Long-term:** Hazel as the procurement operating system for all US government agencies -- the default platform through which public procurement is conducted. At scale, Hazel accumulates the most comprehensive database of government procurement outcomes in existence: what requirements led to successful projects, which vendors perform well in which categories, which evaluation approaches correlate with good contract outcomes. This data is intrinsically valuable and creates a powerful feedback loop.

The data network effect is important: more procurement data makes Hazel AI better at every stage of the process, which makes the product more valuable to new customers, which drives more data -- a compounding advantage that pure-software competitors cannot easily replicate.

A possible regulatory evolution: if AI-generated procurement documents become the standard, there may be pressure for a certification or audit framework that Hazel could help agencies navigate, creating a compliance-as-a-service revenue stream.

---

## 10. What Is Missing from Public Data

- **Revenue and contract value:** The City of Dallas partnership is announced but no contract value is disclosed. Understanding what government agencies are paying and what the ARR looks like is the most important missing data point.
- **Implementation time:** Government software deployments are notoriously slow. How long does it take to get a new agency from contract signing to productive use of Hazel?
- **Regulatory coverage depth:** Which specific procurement regulations (federal FAR, which state codes) are currently supported? Covering all 50 states is a significant build effort.
- **Security and compliance:** Government customers, particularly at the federal level, require FedRAMP authorization or equivalent. Hazel current security posture and certification roadmap are not public.
- **AI accuracy and error rate:** Errors in procurement documents can cause protests, bid challenges, and contract voidance. What is Hazel error rate on AI-generated documents, and how does the product handle the review and approval process?
- **Competition from Palantir:** August Chen background is at Palantir, which has enormous government relationships and is actively expanding into AI-powered government workflow tools. Is Palantir a potential competitor, acquirer, or partner?
- **Sales cycle length:** Government procurement of software is itself a procurement -- how long does it take Hazel to win a new government customer?

---

## 11. Founder Interview Questions

1. The City of Dallas partnership is your most prominent public win. What is the contract structure -- annual subscription value, scope of modules deployed, and whether Dallas is using Hazel for live procurements today or still in implementation? What has the city saved in time or money so far?

2. Government procurement documents must comply with FAR, state procurement codes, and agency-specific policies that vary significantly. Which regulatory environments does Hazel currently support, and how do you handle the variation across jurisdictions? How do you stay current as regulations change?

3. Procurement officers must sign off on solicitations and evaluation decisions -- they cannot simply accept AI output without review. How does Hazel handle the human review and approval workflow, and what is the liability model if an AI-generated document contains an error that leads to a successful bid protest?

4. Federal sales require FedRAMP authorization or an agency-specific ATO (Authority to Operate). What is your current security posture, and what is the timeline and cost to achieve FedRAMP Moderate authorization? Which federal agencies are you currently able to sell to without FedRAMP?

5. Your go-to-market is clearly focused on state and local government. What does a typical sales cycle look like -- from first contact to signed contract -- for a mid-sized city or county? Who is the economic buyer, who is the champion, and who is the blocker?

6. August Chen Palantir background gives you deep familiarity with government software deployment. Palantir is also actively expanding into AI-powered government workflows and has far more resources and relationships. What is your strategy if Palantir enters this specific market directly?

7. Government procurement is a process with mandatory human decision-making at key steps (award decisions, source selection). Where is the ceiling on automation -- what percentage of the procurement workflow can Hazel eventually handle autonomously without human sign-off, and what determines that ceiling legally and practically?

8. You describe automating "requirements generation, market research, solicitation drafting, and proposal evaluation" -- the full process. Which of these four stages is currently most mature in your product, which delivers the most value to customers today, and which is hardest to get right?

9. Elton Lossner BCG background includes leading procurement cases for defense and public sector clients. Are there any defense agency customers on the roadmap, and if so, what additional requirements (clearances, CMMC, classification handling) does serving defense require?

10. At your current stage, what does the path to the next funding round look like? How many government agency customers at what ACV would constitute sufficient proof of market traction to raise a Series A, and what is the current trajectory relative to that target?
