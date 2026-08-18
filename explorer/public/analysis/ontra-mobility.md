# Investment Memo: Ontra Mobility

**Batch:** S24 | **Status:** Active | **Founded:** 2023 | **Team:** 2 | **Location:** New York City, NY

---

## 1. Industry Reality and Underlying Pain

Public transit in the United States is in structural decline. Ridership on bus and rail systems never fully recovered from the COVID-19 shock, and many mid-size and smaller transit agencies are caught in a death spiral: fewer riders justify service cuts, which drive away more riders, which justify further cuts. The operational tools available to most transit agencies are archaic -- spreadsheets, proprietary legacy systems from vendors like Trapeze and Optibus, and manual planning processes that can take months to produce service change recommendations.

The core problem is a mismatch between the complexity of modern urban mobility and the analytical capacity of transit agencies. Planning a bus network correctly requires solving a combinatorial optimization problem across dozens of variables: route coverage, frequency, transfer timing, demand distribution, vehicle availability, and labor constraints. Most agencies simply lack the technical staff or tools to do this rigorously. They rely on institutional memory, historical patterns, and occasionally expensive consulting engagements -- none of which is adaptive or data-driven.

On the operations side, demand-responsive and paratransit services are particularly poorly served. Algorithmic dispatching for flexible-route services can dramatically reduce operating cost per trip and improve on-time performance, but most agencies still dispatch manually or use outdated systems that do not incorporate real-time conditions.

The result is a sector that spends roughly $80 billion annually on public transit in the US alone, much of it on service designs that are not optimized, and suffers preventable ridership loss because the planning and operational layer is underdeveloped.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make this moment right for a transit optimization software company.

First, the post-COVID ridership crisis has created genuine urgency. Agencies that previously tolerated inefficiency are now facing political and financial pressure to demonstrate that public investment in transit yields ridership outcomes. This pressure is generating budget and institutional willingness to try new approaches.

Second, the maturity of operations research and AI tools has reached the point where it is practical to deploy travel demand modeling, network optimization, and real-time dispatching that was previously only accessible to large agencies with sophisticated internal teams. The founders built these systems before starting Ontra; they are not speculating about feasibility.

Third, there is a clear federal policy tailwind. The Infrastructure Investment and Jobs Act directed substantial new capital to transit agencies, including for technology modernization. Agencies have grant funding to spend, and software platforms that can be justified as improving service outcomes are well-positioned to capture it.

The Transit Tech Lab selection for a 2026 proof of concept with MTA NYCT and LIRR validates that even the most demanding buyers are open to evaluating new vendors.

---

## 3. What Customers Did Before

Before Ontra, transit agencies handled planning and operations through a patchwork of inadequate alternatives:

- **Manual planning processes**: Network redesigns led by internal staff using spreadsheets and GIS tools, often taking 12-18 months and producing suboptimal outcomes because the analyst capacity to explore multiple scenarios did not exist.
- **Consulting engagements**: Agencies hired firms like WSP, HNTB, or Kimley-Horn for major planning studies. These engagements are expensive (often $500K-$2M for a network redesign study), slow, and produce point-in-time recommendations rather than adaptive, ongoing optimization.
- **Legacy software vendors**: Companies like Trapeze, Optibus, and IBI Group sell transit management systems, but these tend to be operations-focused rather than planning-focused, expensive to implement, and not designed for data-driven network optimization.
- **Academic partnerships**: A handful of larger agencies engaged university operations research groups for custom modeling. This is not scalable and depends on faculty interest and student availability.

None of these alternatives delivered what Ontra offers: an integrated, continuously usable platform that spans the planning-to-operations lifecycle with AI-powered optimization at each stage.

---

## 4. Product Mechanics

Ontra Mobility is a three-layer platform:

**Planning Platform**: The core analytical product. It ingests local travel demand data (Census data, origin-destination studies, agency ridership data, GTFS feeds) and applies operations research methods to model travel demand, test route and schedule scenarios, and generate optimized service designs. The workflow produces concrete, actionable recommendations -- specific route modifications, frequency changes, stop placements -- along with projected ridership impact.

**Operations Platform**: Real-time algorithmic dispatching for flexible and on-demand services. This is the product that powered MARTA Reach in Atlanta and CAT SMART in Savannah -- both on-demand microtransit programs where a static route structure does not apply and dispatching must respond to real-time trip requests. This layer includes analytics, reporting, and real-time vehicle tracking.

**Rider-Facing App**: A white-labeled trip planner with agency branding, real-time service alerts, and cross-agency routing. This gives agencies an owned, customizable rider experience rather than dependence on Google Maps or third-party aggregators. The white-label model means agencies maintain their brand relationship with riders.

The platform defensibility comes from the integrated data flywheel: as agencies use the planning tools and accumulate operational data, the demand models improve, and optimization recommendations become more accurate over time.

---

## 5. Key Wedge and Differentiation

The primary wedge is founder credibility combined with live proof points. The founders are not a startup that has theorized about transit optimization -- they built and deployed these systems in live public transit programs (MARTA Reach, CAT SMART) before founding the company. This is an exceptionally rare combination in a sector where procurement risk aversion is high and whether you have done this before is the first question every agency asks.

The differentiation against legacy vendors is the integrated planning-to-operations scope. Trapeze or Optibus can manage scheduling and dispatching; they cannot design your network. Consultants can design your network; they cannot operate your dispatch. The full lifecycle in one platform creates compounding value -- better network design reduces operational burden, and operational data feeds back into better planning.

The white-labeled rider app is a meaningful moat. Agencies that deploy the rider-facing product create a dependency that makes switching expensive -- the brand investment, app store presence, and rider familiarity all compound over time.

---

## 6. Customer Profile

**Primary buyer**: Mid-sized transit agencies (annual operating budget $20M-$500M) in US cities. These agencies are large enough to have the budget and organizational structure to procure software, but small enough that they lack sophisticated internal planning teams and are underserved by legacy enterprise vendors.

**Secondary buyer**: Large agencies seeking to modernize specific service types. MARTA (Atlanta) and the MTA are in this category -- they have internal planning teams but are willing to bring in specialized tools for demand-responsive services or specific network modernization challenges.

**Decision-maker**: The planning director or COO of the agency, with procurement typically requiring board or executive director approval for contracts above a certain threshold (often $50K-$100K).

**Budget source**: Operating budgets, federal grants (FTA), and increasingly, climate and equity-focused state and local funding streams.

---

## 7. Business Model and Pricing

Ontra operates on a SaaS subscription model, likely structured as annual contracts priced by agency size (ridership, fleet size, or service area). Existing vendor contracts for comparable functionality range from $100K to several million dollars per year for mid-to-large agencies.

The business model has strong characteristics: government contracts are sticky, contract values are high relative to CAC, and there is a natural expansion path (planning to operations to rider experience) that allows upsell within existing customers.

Key risk is the length and complexity of the public sector sales cycle. A typical transit agency software procurement can take 12-24 months from first contact to signed contract, consuming significant capital before revenue materializes.

---

## 8. Competitive Landscape

**Optibus**: Israeli company, well-funded (~$140M raised), focused on scheduling and service planning for fixed-route transit. Strong in Europe and growing in the US. Direct competitor on the planning side, but less focused on demand-responsive operations.

**Spare Labs**: Canadian company focused specifically on demand-responsive and paratransit operations. Direct competitor on the operations and dispatching side. Has significant traction with Canadian agencies.

**Via Transportation**: Well-funded ($800M+) mobility platform with a transit technology division. Has deployed on-demand services with numerous transit agencies globally. The most resourced direct competitor; Via also acquired Remix, a leading transit planning tool, making them a broad competitor across planning and operations.

**Trapeze Group / Modaxo**: Legacy enterprise vendor with deep installed base. Slow to modernize but benefits from incumbent relationships and integration lock-in.

**Consultant ecosystem (WSP, HNTB, Jacobs)**: These firms do planning work but are not software vendors; they serve as a distribution channel and comparison point for make-vs-buy decisions.

---

## 9. Expansion Path

**Near-term (1-3 years)**: Expand from current pilot deployments into a portfolio of 15-30 paying agency relationships across the mid-market. The MTA/LIRR Transit Tech Lab engagement is a marquee reference that, if successful, opens doors at peer large agencies nationwide.

**Medium-term (3-5 years)**: International expansion, particularly to European agencies (where transit is better funded and there is appetite for sophisticated optimization tools) and Canadian agencies.

**Product expansion**: The demand modeling and travel data layer could be monetized as a standalone data product or API for urban planners, real estate analysts, and mobility researchers. The operational data generated across a network of agency customers creates a proprietary dataset of transit performance that has value beyond agency software.

**Adjacent markets**: Paratransit (ADA-mandated demand-responsive service) is a large market that is significantly underoptimized and represents a natural extension of the on-demand dispatching capability.

---

## 10. What Is Missing from Public Data

- Revenue and contract details: No public information on pricing, contract values, or recurring revenue. The existence of live deployments implies some revenue, but scale is unknown.
- Agency count and pipeline: How many agencies are currently paying customers versus pilots versus in the sales process? The Transit Tech Lab engagement is a proof of concept, not a revenue contract.
- Product depth: The planning platform is described at a high level; the specific optimization methods, data requirements, and integration architecture are not documented publicly.
- Team expansion plans: With only 2 founders and no listed job postings, it is unclear how they intend to scale both product development and the sales and customer success functions.
- Competitive win rates and deal economics: Against established vendors, what is the close rate and typical contract value?

---

## 11. Founder Interview Questions

1. You built the systems behind MARTA Reach and CAT SMART before founding Ontra. What specifically did you learn from those deployments that changed how you designed the product, and what did you discover about the procurement and adoption process that you did not expect?

2. The Transit Tech Lab proof of concept with MTA NYCT and LIRR is a significant milestone. What does success look like in that engagement, what is the realistic path from PoC to a paid contract, and what are the most likely failure modes?

3. Via Transportation has $800M in funding and has acquired Remix, making them a well-resourced competitor across both planning and operations. In a head-to-head evaluation at a mid-size agency, what is your win case and where are you most vulnerable?

4. Public sector sales cycles are notoriously long. What is your current average time from first contact to signed contract, and what are you doing specifically to compress that cycle or structure early-stage revenue while full contracts are being procured?

5. Your platform spans planning, operations, and rider experience. Is the go-to-market a single integrated sale, or do you lead with one layer and expand? Which layer has the shortest sales cycle and the strongest initial pull?

6. The optimization engine is your core technical differentiation. How much of the IP is novel research versus application of established operations research methods, and how are you thinking about the defensibility of that technical layer as larger vendors invest in their own AI capabilities?

7. Transit agencies operate under public records laws, data sharing agreements, and sometimes union contracts that constrain how operational data can be used. How do these legal and political constraints affect your data strategy and the value of your cross-agency data flywheel?

8. With only 2 people on the team today, how are you managing the competing demands of product development, customer success for existing deployments, and business development? What is your hiring plan and what functions are you prioritizing first?

9. Federal transit funding is a significant tailwind, but it also creates dependency on political and budgetary cycles. How exposed is your pipeline to changes in federal transit policy or funding availability, and what would your strategy be in a scenario where federal transit grants tighten significantly?

10. What does the end state look like for Ontra in 10 years -- is this a vertical SaaS business serving transit agencies, a platform that expands into adjacent mobility markets, or a data and analytics business that monetizes the network effects of aggregated transit data? Which path do you find most compelling and why?
