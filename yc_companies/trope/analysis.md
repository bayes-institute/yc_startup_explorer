# Trope — Investment Memo

**Batch:** S26 | **Stage:** Pre-seed / YC | **Location:** San Francisco, CA | **Team:** 2 founders | **Website:** trope.ai

---

## 1. Industry Reality and Underlying Pain

Enterprise Resource Planning (ERP) implementations are among the most expensive, failure-prone, and time-consuming IT projects a mid-market company can undertake. The professional services market for ERP implementation — dominated by global systems integrators (SIs) like Accenture, Deloitte, and hundreds of regional boutiques — operates almost entirely on hourly or time-and-materials billing. Projects routinely run 6 to 18 months and habitually blow past budget. According to industry surveys, more than half of ERP implementations exceed their original cost and timeline estimates; a significant minority fail outright or are abandoned.

The work itself is largely mechanical: configuring chart-of-accounts mappings, migrating legacy data, writing test scripts, producing sign-off documentation, fielding client questions about system behavior. These tasks require process expertise and ERP familiarity but are not cognitively irreplaceable — they are repetitive, rule-bound, and time-intensive. That combination — high billing rates, low cognitive ceiling — is precisely where AI agents deliver the sharpest cost-to-quality ratio.

Microsoft Dynamics 365 Business Central has emerged as the dominant cloud ERP for companies in the 10–500 employee range, accelerated by mass retirements of on-premise predecessors Dynamics GP and Dynamics NAV. Microsoft has effectively forced thousands of customers off these platforms by sunsetting support, creating a compressed, non-discretionary migration wave. The addressable services TAM for Business Central alone is in the billions globally, with heavy concentration among SMBs that have been historically underserved by premium SIs.

---

## 2. Why This Problem Deserves a Company Now

Three forces are converging in 2025–2026. First, LLMs have crossed the capability threshold to perform structured configuration work, automated testing, and documentation generation at acceptable quality — tasks that would have required expensive junior consultants two years ago. Second, Microsoft's GP and NAV end-of-life timelines are forcing tens of thousands of customers to migrate within a defined window, creating a demand spike that existing SIs cannot absorb. Third, the fixed-price / outcome-based services model was previously unviable because the cost of labor was too variable to underwrite; AI changes that unit economics fundamentally.

The historical SI model required armies of consultants billing by the hour precisely because no one could bound the cost of the mechanical work. AI agents can now bound it. A firm that has already built the automation stack can quote fixed prices with confidence because it knows its own cost floor. That structural inversion — from variable labor cost to fixed capital cost — is the business model innovation that makes Trope possible.

---

## 3. What Customers Did Before

Mid-market companies migrating off GP or NAV faced two unappetizing options. They could hire one of the large regional Microsoft partners, pay $200–$400+ per hour across a team of 4–8 consultants, accept 9–18 month timelines, and absorb significant project management overhead and scope creep risk. Or they could attempt smaller boutique shops, which often lacked depth for complex migrations and carried key-person risk when the one expert consultant left mid-project.

Customers lived with scope changes billed at full rate, documentation that arrived late or never, manual data migration scripts that required weeks of reconciliation, and post-go-live stabilization phases that stretched for months. The inability to predict total cost made budget planning nearly impossible, and the monthly billing cadence meant poor performers could string projects along with limited accountability.

---

## 4. Product Mechanics

Trope delivers three distinct service engagements, each underwritten by proprietary AI delivery tooling:

**ERP Implementation:** Trope scopes a full Business Central deployment end-to-end. AI agents handle the configuration work (chart of accounts setup, module configuration, workflow design), generate documentation automatically, build and execute test scripts, and flag exceptions for human review. Principal consultants with 20+ years of ERP experience define the scope, make architectural decisions, and sign each project gate. The quote is fixed at scoping. Go-live is conditioned on passing test evidence, not on calendar time.

**Cloud Migration:** Trope moves companies off GP or NAV to Business Central, carrying historical data, ISV extensions, and customizations. AI agents handle the data extraction, transformation, and validation cycle — tasks that traditionally consumed weeks of consultant time in manual reconciliation. The business continues operating through the migration, and the financial numbers are proven to match before cutover.

**Managed AI Agents:** Post-go-live, Trope deploys custom AI agents to run ongoing operational processes — accounts receivable collections, payables exception monitoring, financial reconciliations, reporting. These agents run as a managed service; a named human owner at Trope is accountable when any process drifts from agreed KPIs. This is the recurring revenue layer that makes the business model highly attractive: the implementation is the land, managed agents are the expand.

The delivery engine is built in-house rather than assembled from third-party automation tools, giving Trope proprietary control over quality, cost, and iteration speed.

---

## 5. Key Wedge and Differentiation

The core wedge is the combination of fixed-price outcomes with AI-accelerated delivery in a market that has never offered either. Every existing Microsoft partner quotes time-and-materials because they cannot bound the labor cost. Trope can bound it because agents do the volume work and humans supervise — inverting the traditional staffing model.

Differentiation rests on three pillars. First, the consultant network: Trope works with consultants who have built, scaled, and sold their own practices and run Fortune 150 projects inside global SIs. These are not junior practitioners — they are the people who historically only became available to mid-market customers at premium rates through large firms. Second, the automation IP: the in-house delivery engine accumulates proprietary data about implementation patterns, common failure modes, and configuration templates across every project, creating a compounding advantage that becomes harder to replicate over time. Third, the managed service tail: competitors exit at go-live. Trope stays, becoming operationally embedded and creating high retention and expansion economics.

---

## 6. Customer Profile

**Ideal Customer Profile:** US-based companies with 20–300 employees currently running Dynamics GP or Dynamics NAV, facing a forced or urgent migration to Business Central. Secondary: growing companies implementing ERP for the first time and selecting Business Central.

**Buyer:** CFO, VP Finance, or Controller. Occasionally the CEO at smaller companies. These buyers have been burned by past ERP projects and are highly motivated by cost certainty and speed.

**Industry verticals:** Manufacturing, distribution, professional services, and non-profit — the core GP/NAV customer base that Microsoft built over 20 years. These industries tend to have moderately complex ERP requirements but not the hyper-custom configurations of large enterprise.

**Willingness to pay:** High. ERP implementations routinely cost $100K–$500K+ even at the mid-market tier. A fixed-price quote that comes in at a meaningful discount to the time-and-materials alternative, with a shorter timeline, is an easy sell to a financially-minded CFO.

---

## 7. Business Model and Pricing

Trope operates on a project revenue model with a recurring managed services tail:

- **Implementation and Migration:** Fixed-price project fees quoted at scoping. Based on publicly observed SI rates and Trope's value proposition of speed, these likely range from $50K–$300K+ per engagement depending on complexity.
- **Managed AI Agents:** Recurring monthly fee for post-go-live agent operations and oversight. This is the critical expansion vector — once the ERP is live and agents are running financial processes, monthly retention should be high given operational dependency.

The economics are compelling: AI agents compress the variable labor cost dramatically, while fixed-price pricing maintains full revenue per engagement. Margin improvement over time as the delivery engine matures should be significant. The managed services layer provides predictable recurring revenue that funds further product development.

The model also has a natural land-and-expand motion: land on implementation, expand into managed services, potentially expand into additional Microsoft ecosystem products (Dynamics 365 Sales, Finance, etc.) as those become relevant.

---

## 8. Competitive Landscape

**Incumbent Microsoft Partners:** Hundreds of regional boutiques and a handful of national firms (RSM, BDO, smaller Microsoft Gold/Solutions Partners). All operate on hourly billing with long timelines. None have built AI-native delivery engines. These firms are the primary competitive displacement target.

**Global SIs:** Accenture, Deloitte, KPMG have Microsoft practices but typically focus on enterprise deals (1,000+ employees). They are not a realistic competitive threat in the SMB/mid-market segment.

**Other AI-Native SIs:** This category is nascent. A small number of startups are attempting similar plays in other ERP ecosystems (SAP, NetSuite), but direct competition in the Business Central / Microsoft ecosystem is limited. First-mover advantage matters here in building consultant relationships and proprietary delivery IP.

**Microsoft Themselves:** Microsoft sells Business Central licenses but relies almost entirely on partners for implementation. Their partner channel is a distribution advantage, not a competitive threat.

**Risk:** The primary competitive risk is that established Microsoft partners invest in their own AI tooling. Given the hourly billing model incentivizes labor intensity rather than efficiency, structural inertia makes rapid internal transformation unlikely over the near term.

---

## 9. Expansion Path

**Horizontal Microsoft Ecosystem:** Business Central is one product in the Microsoft Dynamics 365 suite. Natural adjacencies include Dynamics 365 Finance (larger companies), Dynamics 365 Supply Chain, and Business Applications like Power Platform. Each adjacency multiplies the addressable market while leveraging the same delivery infrastructure.

**Geography:** The GP/NAV migration wave is global — significant install bases in Canada, UK, Australia, and Western Europe. Trope's initial US focus positions it for geographic expansion with the same playbook.

**Upmarket:** Once the delivery engine is proven, Trope can attack larger implementations that were previously unavailable to a 2-person firm. AI agents enable a small team to manage projects that would have required 15-person consulting teams.

**Platform Play:** The most ambitious expansion would be to productize the delivery engine itself — selling the AI implementation acceleration toolkit to other Microsoft partners. This would shift Trope from services to software, dramatically expanding margin and valuation multiples. This option is likely 3–5 years out but represents the asymmetric upside case.

**Managed Services Expansion:** Post-go-live agents currently cover financial operations. The natural expansion is into procurement, inventory management, HR workflows, and customer-facing processes — any structured ERP workflow that benefits from automation.

---

## 10. What Is Missing from Public Data

- **Revenue and pipeline:** There is no visibility into current bookings, pipeline size, or whether the first customers have been signed and delivered. The company is newly minted from S26.
- **Actual AI delivery quality:** The extent to which AI agents genuinely reduce delivery labor vs. functioning more as a marketing narrative is unverifiable externally.
- **Consultant network depth and exclusivity:** How many consultants are engaged, on what terms, and whether they have competing obligations.
- **Pricing validation:** Whether Trope has the data needed to quote fixed prices with confidence — and whether customers will accept fixed pricing — requires customer conversation to validate.
- **Defensibility of delivery IP:** How much of the automation stack is genuinely proprietary vs. assembled from commercial tools (Power Automate, Copilot Studio, third-party RPA).
- **Founder ERP depth:** Both founders come from software engineering and tech (Tesla, Amazon, Zipline), not ERP consulting. The consultant partnerships presumably bridge this gap, but understanding the division of responsibilities matters.

---

## 11. Founder Interview Questions

1. Walk me through a recent implementation end-to-end — what did the AI agents actually do, what did the human consultants do, and where did the humans have to step in unexpectedly?

2. How do you quote a fixed price on a Business Central implementation before scoping is complete? What does your scoping process look like, and what is your contingency when a deal scope expands?

3. Who are your principal consultants, on what terms do they work with you (exclusive, fractional, referral), and how do you ensure quality control when the human expert is not your full-time employee?

4. What does your current pipeline look like, and where are your first signed customers in their implementation journey?

5. Microsoft's partner program has strict certification requirements. What is Trope's current Microsoft partner status, and what is the path to the certifications that large enterprise customers require?

6. The managed AI agents are described as running reconciliations, exception monitoring, and collections. What does the commercial arrangement look like post-go-live — fixed monthly fee, usage-based, or percentage of savings delivered?

7. How does your AI delivery engine handle the long tail of customizations and ISV extensions that many GP/NAV customers have accumulated over 15–20 years? What percentage of deals require significant custom development?

8. Who are your first 3–5 customers, how did you acquire them, and what is the NPS or qualitative feedback on the project experience?

9. How do you see the market evolving if large Microsoft SIs like RSM or BDO begin investing seriously in AI-assisted delivery? What is your moat at that point?

10. Given that both founders come from engineering rather than ERP consulting, how do you think about what Trope is ultimately building — a professional services firm with a tech edge, or a software company that happens to deliver services while capturing training data?
