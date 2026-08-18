# Humance -- VC Investment Memo

**Batch:** W21 | **Status:** Active | **Founded:** 2021 | **Team:** 3 | **Location:** Unlisted
**Tagline:** AI that keeps complex construction projects on schedule
**Website:** https://www.humance.tech

---

## 1. Industry Reality and Underlying Pain

Construction is one of the largest industries in the global economy -- approximately $13 trillion in annual output -- and one of the least digitized. Large construction projects (infrastructure, commercial real estate, industrial facilities) routinely exceed budget and schedule. McKinsey analysis estimates that 98% of megaprojects exceed budget by over 30%, and 77% are at least 40% late. The root cause is not incompetence; it is the inherent complexity of coordinating dozens of interdependent workstreams -- civil, structural, MEP, finishes, commissioning -- across hundreds of contractors, subcontractors, and suppliers operating on a single physical site under dynamic conditions.

The dependency problem is acute. In a large project, a concrete pour in Level 12 cannot proceed until the rebar installation is complete, which depends on steel delivery, which depends on the steel fabricator's schedule, which depends on shop drawing approval, which requires the structural engineer's sign-off. A single delay in any upstream activity propagates through the dependency chain in ways that are difficult to model and almost impossible to track manually. Project managers spend disproportionate time on administrative coordination -- tracing dependency chains, updating Gantt charts, notifying affected parties -- rather than on the judgment-intensive decisions that their experience uniquely qualifies them to make.

The tools that exist do not solve the problem. Microsoft Project, Primavera P6, and Procore provide scheduling and project management frameworks, but they are passive systems of record that require manual updating. They do not automatically propagate delays through dependency trees, do not notify affected parties in real time, and do not surface the downstream consequences of a single schedule change.

---

## 2. Why This Problem Deserves a Company Now

Construction project management software has been promised and partially delivered for 20+ years. Why does an AI-native approach deserve a fresh company now?

**AI makes dependency propagation tractable.** The core technical problem -- maintaining a live model of interdependent construction activities and automatically propagating changes through the dependency graph -- is a natural fit for AI systems capable of reasoning over complex relational structures. Prior software solutions required human operators to maintain this model; AI can automate the maintenance and reasoning layers.

**Labor shortages create urgency.** The construction industry faces an acute skilled labor shortage, particularly in project management. With experienced project managers increasingly scarce and expensive, tools that multiply the effectiveness of individual project managers are more valuable than in periods of labor abundance.

**IoT and digital documentation create a data foundation.** Modern construction sites increasingly have sensors, drones, BIM systems, and digital work logs that generate structured data about actual site progress.

**The cost of delays justifies premium software pricing.** A one-day delay on a $500M construction project can cost $500K-$1M in carrying costs, liquidated damages, and cascading contractor claims. Software that prevents even a small number of avoidable delays has a straightforward ROI argument that justifies enterprise pricing.

---

## 3. What Customers Did Before

Before an AI-native construction PM tool, project managers on large projects relied on:

**Primavera P6:** The enterprise standard for large construction and engineering projects. Extremely powerful but designed for experienced schedulers. Updates require manual input; dependency propagation requires manual recalculation. Heavily used for baseline scheduling; rarely maintained in real-time.

**Microsoft Project:** More accessible than Primavera but similar limitations -- a scheduling tool, not an active dependency manager.

**Procore:** The dominant construction management platform for document management, RFIs, submittals, and daily reporting. Strong at managing information flows, but not a dependency-aware schedule management tool.

**Spreadsheets and whiteboards:** Despite the sophistication of available tools, many project teams manage day-to-day coordination through shared spreadsheets and in-person lookahead planning sessions.

**Manual stakeholder notification:** When a delay occurs, project managers individually notify affected parties via phone or email chains -- creating communication gaps and accountability ambiguity.

**The actual before state:** An experienced project manager sitting at the center of a web of human relationships, maintaining a mental model of dependencies, making judgment calls about which delays matter and who to call. The tool landscape supports record-keeping; the project manager is the actual dependency engine.

---

## 4. Product Mechanics

Public information on Humance's specific product is sparse. The company description and website together suggest the following architecture:

**Core premise:** AI handles the mechanical work of dependency tracking and schedule coordination, freeing project managers to exercise judgment on higher-order decisions. This is explicitly framed as an augmentation tool -- the AI amplifies the project manager's expertise rather than attempting to replace it.

**Dependency tracking automation:** The platform likely ingests project schedule data (from Primavera, MS Project, or native input), models the dependency relationships between activities, and automatically propagates changes through the dependency graph when updates occur -- notifying affected parties without requiring manual PM intervention for each downstream consequence.

**Schedule coordination:** Real-time visibility into which activities are at risk, which are blocked, and what the critical path implications of current delays look like.

**Stakeholder notification:** Automated notification workflows alerting subcontractors, suppliers, and internal teams when their scheduled activities are affected by upstream changes -- replacing the manual phone-and-email chain.

**Judgment amplification design philosophy:** The website's framing ("AI BUILT AROUND PEOPLE -- Intelligence that amplifies the human") and the company description's explicit acknowledgment that experienced project managers carry deep knowledge that no tool can replicate suggests a design philosophy that avoids full autonomy in favor of decision support.

---

## 5. Key Wedge and Differentiation

**AI-native dependency propagation.** Not another scheduling tool that requires manual maintenance, but a system that actively models and updates dependency consequences in real time.

**Project manager-centric design.** The explicit framing of augmenting rather than replacing human expertise is strategically astute. Construction project managers are protective of their role and skeptical of tools that claim to automate their judgment.

**Niche focus.** Complex construction projects is a specific enough segment that a small team can build deep domain expertise and product-market fit before attempting to expand. Large infrastructure and commercial projects are high-value enough to justify enterprise pricing from day one.

**High switching costs once embedded.** If the platform ingests and maintains the live project schedule, replacing it mid-project is extremely high-risk. A tool embedded in the dependency model of an active project becomes critical infrastructure with near-zero mid-project churn.

---

## 6. Customer Profile

**Target buyer:** Owner's representatives, general contractors, and construction management firms managing large, complex projects -- commercial construction (office buildings, data centers, hospitals), infrastructure (rail, highways, airports), and industrial (manufacturing facilities, energy projects).

**Economic buyer:** Project Director, Project Executive, or VP of Operations at a general contractor or construction management firm. These buyers have P&L accountability for project outcomes and direct exposure to the cost of delays.

**User:** Project Managers and Schedulers who currently spend time on manual dependency tracking and stakeholder notification.

**Characteristics of the ideal customer:**
- Projects over $50M in construction value (high enough that software ROI is immediate relative to delay costs)
- Projects with 20+ active subcontractors (high enough dependency complexity that manual tracking is visibly failing)
- Project managers who are technically capable of adopting software tools

**Market size context:** ENR tracks the top 400 US construction contractors with combined revenue exceeding $300B. The addressable market is the project management software spend of this segment -- estimated at $2-4B annually when including scheduling, PM, and coordination software across complex projects.

---

## 7. Business Model and Pricing

**Expected model:** B2B SaaS with project-based or company-based pricing. Construction software is typically priced per project (for smaller firms) or as enterprise licenses (for large GCs managing many projects simultaneously).

**Pricing signals:** No public pricing information available. Construction project management software comparable to Humance's positioning would likely command $500-$5,000 per project per month at the SMB/mid-market level, or $50K-$200K annual enterprise contracts with large GCs.

**Revenue model risks:**
- Construction projects have defined end dates. Unlike SaaS with indefinite subscriptions, project-based pricing means constant need for new project wins or expansion within existing customer project portfolios.
- Sales cycles for construction software are long (6-18 months) and often require pilot projects before full commitment.

**Team of 3:** This is a very small team for a construction-focused enterprise sale. The W21 batch placement (early 2021) and a 2026 scrape date showing team size still at 3 raises questions about growth trajectory.

---

## 8. Competitive Landscape

**Incumbent project management platforms:**
- **Primavera P6 (Oracle):** The gold standard for large project scheduling. Oracle has begun adding AI features but the core product is a scheduling tool, not an active dependency management system. Distribution moat is enormous.
- **Microsoft Project:** Widely used at mid-market, but passive scheduling only.
- **Procore:** Dominant construction management platform ($3B+ revenue run rate) focused on document management, financials, and compliance. The most significant competitive threat given scale and integration breadth.

**Construction-specific AI startups:**
- **Alice Technologies:** AI-based construction scheduling optimization -- uses AI to generate optimized schedules, closer to automated scheduling than active dependency management.
- **Buildots:** Computer vision for construction progress tracking using 360-degree cameras. Different wedge (visual progress monitoring vs. schedule dependency management).
- **Aphex (UK-based):** Short-term lookahead planning tool for construction with collaboration features. Closer competitor to Humance's coordination focus.

**Key competitive dynamic:** Procore is the most dangerous long-term competitor. They have 1M+ users, an open API platform, and are actively building or acquiring new capabilities. Humance's window is to establish a position in complex project dependency intelligence before Procore builds or acquires into this specific capability.

---

## 9. Expansion Path

**Near-term:**
- Land anchor customers -- 3-5 large GCs or construction management firms -- who will provide reference customers, product feedback, and case study material.
- Build integrations with Primavera P6 and MS Project to ingest existing schedule data rather than requiring schedule rebuilding in a new tool.
- Develop a quantifiable ROI case (average project using Humance recovered X days of schedule, avoiding $Z in liquidated damages) to accelerate sales cycles.

**Medium-term:**
- Expand to related complexity problems: supply chain coordination, subcontractor financial risk monitoring, change order impact analysis.
- Geographic expansion: UK, Australia, and Middle East are large construction markets with similar complexity profiles.
- Data network effects: A platform used across many complex projects builds a proprietary dataset of construction sequence patterns, delay causes, and dependency structures -- a compounding moat.

**Long-term:**
- If Humance can establish a data layer spanning multiple GCs and owner organizations, they become the construction equivalent of a financial data platform -- providing benchmarks, risk scores, and predictive analytics that no single organization could generate from its own data alone.
- Integration with BIM tools (Autodesk BIM 360, Revit, Navisworks) to create a direct link between the digital building model and the live project schedule.

---

## 10. What Is Missing from Public Data

- **Product maturity:** Is the product in development, private beta, or generally available? The minimal website and absence of case studies, pricing, or customer testimonials suggests early-stage. A W21 company with 3 employees in 2026 raises questions about whether the product has found its form.
- **Revenue and customer count:** No public disclosure. A five-year-old company with a team of 3 may be intentionally lean, bootstrapped to profitability on a small customer base, or struggling with product-market fit.
- **Pivot history:** The company.yaml founder bios reference "R.care" -- suggesting the founders previously built a healthcare company before pivoting to construction. Understanding what R.care was and why they pivoted is critical context.
- **Customer names:** No named customers in public materials. For a construction software company, reference customer names and project credentials are essential to enterprise sales credibility.
- **Technical approach specifics:** What data sources does the platform ingest? How does it model dependencies? How does it handle chaotic, unstructured data that characterizes real construction sites?
- **Domain expertise:** The founder bios describe strong business consulting and engineering backgrounds but no explicit construction industry experience.

---

## 11. Founder Interview Questions

1. The company.yaml shows your founder bios referencing "R.care" -- what was R.care, what did you learn from that company, why did you pivot to construction project management, and how does your team's background in healthcare and enterprise software translate to credibility with construction project managers who deeply distrust technology sold by outsiders?

2. A W21 company in 2026 with a team of 3 suggests either extreme capital efficiency or a difficult early stage -- which is it? Do you have paying customers, and if so, what is the current ARR and how many active construction projects is the platform managing?

3. Procore has 1M+ users, a $3B+ revenue run rate, and is actively building or acquiring new capabilities across construction workflows. What is your strategy for avoiding being crushed by Procore's distribution advantage if and when they decide to build AI-native dependency management, and is your long-term vision to be acquired by Procore or to compete with them?

4. Construction project managers are famously conservative adopters of new technology, and most large projects have contractual requirements specifying which scheduling tools must be used (often Primavera P6). How are you getting past the institutional inertia and procurement requirements that favor incumbents, and how long is your typical sales cycle from first contact to first paid project?

5. The dependency tracking problem in construction is not new -- Primavera has been trying to solve it for 40 years. What specifically does your AI approach do that Primavera's scheduling engine cannot do, and how do you demonstrate that difference to a project manager who has used P6 for 15 years?

6. Construction is a highly regional, relationship-driven industry where software decisions are often influenced by peer recommendations among project directors who know each other. Who are your anchor customers, and what does the reference chain look like for getting from your first customer to your tenth?

7. Your website describes intelligence that amplifies the human -- at what specific point in a project does the AI generate a recommendation, and what does the project manager see and do in response? Walk me through a concrete example of the AI catching a cascade event and what the user experience looks like from detection to resolution.

8. Construction projects have finite lifespans -- a typical large commercial project runs 18-36 months. How do you structure your pricing and customer relationships to ensure revenue continuity, and what percentage of your customer relationships result in the client deploying Humance on a second project?

9. The most powerful long-term asset in construction software is proprietary project data -- sequence patterns, delay causes, cost-to-complete benchmarks. What data rights do you retain from projects run on your platform, and how are you thinking about building a proprietary data asset that compounds over time?

10. With a founding team whose bios reference BCG Digital Ventures, Google, YouTube, AWS, and a Harvard PhD -- all strong credentials, but none explicitly in construction -- how are you building the domain expertise and industry relationships required to win the trust of experienced construction project executives, and what would it take to bring on a deep industry insider as a co-founder or senior advisor?
