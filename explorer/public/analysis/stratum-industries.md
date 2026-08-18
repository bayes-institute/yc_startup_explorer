# Investment Memo: Stratum Industries

**Batch:** S26 | **Status:** Active | **Team:** 2 | **Location:** New York City, NY
**Website:** https://stratumindustries.co | **YC Profile:** https://www.ycombinator.com/companies/stratum-industries

---

## 1. Industry Reality and Underlying Pain

The United States government processes tens of millions of applications annually across federal,
state, and local agencies -- permits, licenses, patents, drug approvals, benefits claims, and more.
The review process for these applications was designed in an era of paper files and is administered
using software built before AI existed. The result is endemic backlogs that impose measurable
economic and humanitarian costs.

Veterans wait an average of 100+ days for VA disability ratings. Building permit timelines in
major cities routinely exceed 12-18 months, adding significant carrying costs to development
projects. FDA drug approval timelines stretch years even with expedited pathways. Patent
examination averages 23 months. These are not policy failures -- they are process failures. The
rubrics for adjudication exist. The criteria for approval or denial are defined. What is missing
is the ability to apply those criteria at scale, in parallel, faster than one human reviewer
reading one file at a time.

The adjudicator side of this equation is staffed by an aging federal workforce using software
that predates modern web technologies. Legacy case management systems cannot be queried
intelligently, cannot route work dynamically, and cannot summarize a 200-page application file in
seconds. A government reviewer spending 4-6 hours on a file that could be pre-analyzed in seconds
is not failing -- they are simply using the wrong tools.

---

## 2. Why This Problem Deserves a Company Now

The timing is driven by two convergent forces. First, AI capability has crossed the threshold
where document understanding, reasoning against a rubric, and structured output generation are
reliable enough to assist (not replace) government adjudicators. The human-in-the-loop framing
-- a person still approves every decision -- is precisely the design that makes AI deployment
politically and legally viable in a government context where full automation would face
insurmountable political and legal objections.

Second, there is an explicit political mandate. The 2025-2026 U.S. administration has focused
heavily on government efficiency as a policy priority, creating an environment where federal
agencies and state governments are actively seeking solutions to operational bottlenecks. DOGE-era
efficiency mandates are creating procurement urgency that did not exist 3 years ago.

Third, the government technology market is undergoing a generational replacement. Systems built
in the 1980s and 1990s are reaching end-of-life. Agency modernization budgets are real and
growing, and the AI layer is increasingly being specified as a requirement in new procurements.

---

## 3. What Customers Did Before

Government adjudicators have worked the same way for decades:

- **One reviewer, one file, sequential processing.** A reviewer is assigned a case, opens the
  physical or digital file, cross-references the application against the applicable rubric (often
  a physical binder or a PDF), manually checks for missing documents, writes a determination, and
  either approves, denies, or sends a deficiency notice. This process takes hours per file.
- **Paper-based or early-generation digital case management systems** (often built on Oracle, IBM,
  or custom government software from the 1990s-2000s) that store documents but provide no
  intelligent analysis.
- **Shared email inboxes and physical mail** for correspondence between applicants and agencies --
  creating significant tracking and coordination overhead.
- **Batched processing models** that accumulate queues rather than processing applications as they
  arrive, creating structural backlog even when reviewer capacity is theoretically available.

The applicant experience mirrors this: fill out a form, wait, receive a deficiency letter asking
for documents already submitted, resend them, wait again.

---

## 4. Product Mechanics

Stratum builds AI agents that operate inside the government review workflow. The core product flow:

1. **File ingestion:** The system reads every page of an application file -- documents,
   attachments, supporting evidence.
2. **Rubric-based analysis:** The file is checked against the agency-specific rubric the reviewer
   already uses. Stratum is not replacing the rubric; it is applying it faster and more
   consistently.
3. **Intelligent routing:** Each step of the analysis routes to the model that reviews it most
   accurately at the lowest cost -- a multi-model orchestration approach optimizing across speed,
   accuracy, and cost.
4. **Deficiency identification:** If something is missing, the system generates a specific, single
   request back to the applicant rather than a vague deficiency notice.
5. **Reviewer summary:** The reviewing officer receives the full file summarized with every
   citation behind it -- enabling a decision in seconds rather than hours.
6. **Human decision:** The officer approves or denies. The decision belongs to a person. This is
   non-negotiable in the product design.
7. **Parallel processing:** Hundreds of agents run simultaneously, so a backlog that previously
   required weeks of sequential review can be cleared in the time it used to take to process one
   file.

The platform targets both the reviewer side (the government agency) and eventually the applicant
side -- with a long-term vision of agent-to-agent filing where the applicant's AI agent
communicates directly with the agency's AI agent.

---

## 5. Key Wedge and Differentiation

Stratum's primary wedge is **rubric-native, agency-specific workflow design**. The insight is
that government adjudication is not a judgment problem -- it is a rubric-application problem at
massive scale. Every permit has defined criteria. Every disability rating uses a defined rating
table. Every patent claim is reviewed against prior art using defined standards. Stratum is not
asking AI to make subjective judgments; it is asking AI to apply defined criteria consistently
and at speed.

The secondary wedge is **the human-in-the-loop architecture** as a compliance and trust feature.
By designing the product so that a human officer makes every final decision, Stratum has addressed
the most significant political and legal objection to AI in government: accountability. The AI
summarizes and recommends; the human decides. This architecture makes Stratum deployable in
contexts where fully automated AI decision-making would be politically or legally impossible.

The third differentiator is **founder execution DNA**. Vihaan Jagiasi was founding engineer at
Cadastral (acquired by Legora), a legal technology company -- directly adjacent domain experience
with document understanding and workflow automation for adjudicative processes. Raj Jagiasi
averaged 220% of quota at Deel, ranking top 5 globally out of 1,000+ reps -- precisely the
go-to-market muscle needed to navigate government procurement.

---

## 6. Customer Profile

**Primary buyers:** Government agency CIOs, operations directors, and department heads at:
- Federal agencies with large adjudication volumes: VA, USPTO, FDA, SSA, USCIS, SEC
- State agencies handling permits, licenses, and benefits: DMV, state health departments,
  building and planning departments
- Local government permitting offices in major metros with measured permit backlogs

**Secondary buyers:** Vendors and contractors serving government (systems integrators like
Accenture Federal, Booz Allen, SAIC) who could white-label or integrate Stratum into broader
government modernization engagements.

**Pain severity signals:** Agencies with measured backlog metrics, Congressional scrutiny, or
media coverage of processing delays are highest urgency. The political salience of backlogs --
veterans waiting on disability ratings, families waiting on survivor benefits -- makes this a
problem where agency leadership has both political pressure and budget justification to act.

---

## 7. Business Model and Pricing

Government technology pricing typically follows one of several models:

- **Per-case or per-application processed:** Directly tied to backlog clearance -- agencies pay
  for each application reviewed, with a clear ROI comparison to reviewer labor cost per case.
- **Platform subscription with volume tiers:** Annual SaaS subscription with pricing based on
  application volume, providing revenue predictability for Stratum and budget predictability
  for agencies.
- **Professional services + software:** Common in government technology, where implementation,
  rubric configuration, and legacy system integration generates upfront services revenue
  alongside ongoing SaaS fees.

At S26 vintage (Summer 2026) with a two-person team, Stratum is in early customer development
-- likely in active conversations with pilot agencies but pre-revenue at significant scale.
Government pilot contracts are often in the $50K-$500K range, providing early validation
revenue while building toward full deployment contracts.

---

## 8. Competitive Landscape

**Existing government technology vendors:**
- **Tyler Technologies, Granicus, OpenGov:** Established GovTech platforms with large footprints
  in state and local government. Focused on case management and workflow software, not AI-native
  adjudication. Potential acquirers or partners rather than direct competitors.
- **Palantir, Booz Allen AI, Accenture Federal Services:** Large defense and government
  contractors with AI capabilities. Compete for enterprise government AI contracts but are not
  product companies -- they deliver custom implementations at high cost and long timelines.

**AI-adjacent competitors:**
- **General document AI platforms (Instabase, Hyperscience, Eigen Technologies):** Document
  understanding platforms that could be adapted for government use cases. Lack the rubric-native
  workflow layer and government-specific compliance design.
- **Microsoft, Google (government cloud offerings):** Large platforms with AI capabilities and
  FedRAMP authorization, but require extensive customization for specific adjudication workflows.

**Moat assessment:** The genuine moat is rubric encoding and agency-specific configuration. The
company that builds the deepest library of encoded agency rubrics and validated integrations will
have a compounding advantage -- each new agency integration becomes easier as the platform learns
common patterns, and switching costs increase as agencies train workflows on Stratum.

---

## 9. Expansion Path

**Near-term (1-2 years):** Prove the model with one or two agency pilots at the state or local
level -- building permit processing or state benefits claims are the fastest procurement pathways.
Establish a documented case study with measured backlog reduction and reviewer time savings.

**Medium-term (2-4 years):** Expand to federal agencies, using state-level references to
accelerate FedRAMP authorization and agency procurement. Target high-visibility backlogs with
political salience (VA disability ratings, USCIS applications) where Congressional interest
creates procurement urgency. Establish systems integrator partnerships for broader distribution.

**Long-term (4+ years):** Build the applicant-side platform -- the vision of an agent that
files and tracks applications on behalf of citizens or businesses. As more agencies use Stratum
on the review side, the applicant-side agent becomes more valuable because it can interact with
a growing ecosystem of AI-ready agency systems. This ultimately creates a government services
OS layer with deep structural moats.

International expansion to comparable government systems in the UK, Australia, Canada, and the
EU represents a significant long-term opportunity, as all major democracies face analogous
backlog challenges.

---

## 10. What Is Missing from Public Data

- **Paying customers or pilots:** No public mention of specific agency partners, pilot programs,
  or revenue.
- **FedRAMP status:** Federal agency deployments require FedRAMP authorization, which is an
  18-24 month process. Whether Stratum has begun this process or is pursuing state/local
  agencies first is unknown.
- **Rubric encoding depth:** How many agency rubrics has Stratum actually encoded into the
  platform? The technical work of translating policy rubrics into reliable AI instructions is
  the core hard problem.
- **Accuracy benchmarks:** What is the false positive and false negative rate on the AI
  analysis compared to expert human reviewers? Government adjudication errors have real
  consequences.
- **Legacy system integration approach:** Most government agencies run legacy case management
  systems. How Stratum integrates with these systems (API, RPA, or process-layer) is critical
  for deployment feasibility.
- **Procurement strategy specifics:** Which agencies are they in active conversation with, and
  at what stage of the procurement process?

---

## 11. Founder Interview Questions

1. Walk me through your first pilot conversation with a government agency -- which agency, what
   was the specific use case, and what was the procurement pathway that made it viable at your
   stage?

2. The human-in-the-loop design is central to your positioning. What specifically does the
   reviewer see and do -- is it one-click approval based on an AI summary, or is there
   meaningful human review still happening? What is your benchmark for how long a reviewer
   spends per case with Stratum vs. without it?

3. Rubric encoding is the technical core of the product. How do you actually encode a
   government rubric -- is this manual prompt engineering, fine-tuning, structured data
   extraction, or something else? And when an agency updates its rubric, how is that change
   propagated?

4. Vihaan was at Cadastral, which was acquired by Legora. How directly does that technical
   experience translate to government adjudication AI? What from Cadastral carries over, and
   what is genuinely new territory?

5. Raj averaged 220% of quota at Deel and ranked top 5 of 1,000+ reps globally. Government
   procurement is a fundamentally different sales motion from SaaS enterprise sales. How are
   you adapting your playbook for 18-24 month procurement cycles and RFP processes?

6. What is your plan for FedRAMP authorization? Have you engaged a third-party assessor? Are
   you pursuing state and local agencies first specifically to avoid the FedRAMP requirement
   while building your reference case?

7. The most sensitive use cases -- VA disability ratings, survivor benefits, pension claims --
   have enormous consequences for the people waiting on them. How are you thinking about
   accuracy requirements, error rates, and the liability framework if the AI contributes to an
   incorrect determination?

8. What is your monetization model for the first pilot? Is it a paid POC, a free deployment
   in exchange for a case study, or a full contract? What does the path from first pilot to a
   $1M+ annual contract look like?

9. You describe a long-term vision of agent-to-agent filing where a citizen's AI agent talks
   directly to the government's AI agent. What infrastructure would need to exist for that to
   be possible, and who builds it -- you, the agencies, or a standards body?

10. DOGE-era government efficiency mandates are creating procurement urgency. But political
    environments shift. How are you building a business that is durable across different
    administrations and political priorities, rather than dependent on the current policy
    moment?
