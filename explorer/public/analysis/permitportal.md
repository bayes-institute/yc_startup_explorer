# PermitPortal -- VC Investment Memo

**Batch:** F24 | **Stage:** Pre-seed / YC | **Location:** San Francisco, CA | **Team:** 2
**Sector:** Real Estate / Construction Tech -- AI Pre-Construction Platform
**Website:** permitportalapp.com | **YC Partner:** Pete Koomen

---

## 1. Industry Reality and Underlying Pain

Real estate development is fundamentally a game of time and risk. The interval between identifying a potential development site and breaking ground -- the pre-construction phase -- is where the most capital-intensive, most opaque, and most high-stakes decisions are made. A developer must simultaneously evaluate site suitability, understand zoning and entitlement constraints, assess local approval sentiment, model financial feasibility, and navigate a permitting process that varies dramatically by jurisdiction.

This pre-construction phase is driven by information asymmetry. The developer who can identify a viable site faster, understand entitlement risk more accurately, and navigate the approval process more efficiently than competitors captures the deal and builds the project. The developer who misreads zoning flexibility, underestimates community opposition, or misjudges permitting timelines faces costly delays, redesigns, or outright project failure.

The research and analysis work underpinning these decisions is currently done by humans -- development analysts spending weeks reviewing zoning codes, attending public hearings, mapping comparable projects, and phone-interviewing planning departments. For a data center, industrial facility, or mixed-use development, this pre-construction analysis can consume months and tens of thousands of dollars before the developer even knows whether a site is viable. The opportunity cost of this timeline is enormous in a market where interest rates, construction costs, and site availability all move in the background.

---

## 2. Why This Problem Deserves a Company Now

The pre-construction AI opportunity opened specifically because large language models can now process and synthesize unstructured regulatory text -- zoning ordinances, environmental reports, planning commission records, community feedback databases -- at a scale and speed impossible for human analysts. The research that previously took a junior analyst two weeks can be synthesized in hours if the AI system is correctly grounded in primary regulatory sources.

Simultaneously, three development verticals are experiencing unprecedented demand that makes pre-construction efficiency acutely valuable:

**Data centers:** the AI compute boom has created demand for data center capacity that outstrips the ability of development teams to evaluate and entitle sites quickly enough. Power availability, fiber proximity, zoning flexibility, and community/regulatory sentiment must all be assessed rapidly.

**Industrial and logistics:** e-commerce-driven logistics infrastructure and reshoring of manufacturing are creating strong demand for industrial sites with specific characteristics.

**Energy infrastructure:** solar, wind, battery storage, and EV charging infrastructure have complex multi-agency permitting requirements and face strong community opposition in many jurisdictions.

In all three verticals, the cost of a delayed or failed entitlement process is measured in millions of dollars. AI that can compress the pre-construction research timeline by 80% or more has a compelling ROI argument.

---

## 3. What Customers Did Before

Before PermitPortal, pre-construction site analysis and permitting research was conducted through:

- **In-house development analysts:** junior staff at developer organizations who manually review zoning documents, pull public records, and prepare feasibility reports; time-intensive, expensive, and not scalable during deal-heavy periods
- **Planning and entitlement consultants:** specialized consultants who know specific jurisdictions deeply; expensive (typically several hundred dollars per hour), geographically limited, and not available on short notice
- **GIS and data platforms (CoStar, ESRI, Reonomy):** provide parcel data, ownership information, and demographic overlays; strong on the geographic data layer but not designed for entitlement analysis or planning sentiment assessment
- **Manual permit research:** calling planning departments, attending public meetings, reviewing recorded minutes; extremely time-consuming and dependent on human availability on both sides

The status quo workflow is defined by sequential, human-driven steps that cannot be parallelized and cannot scale with deal volume. A developer evaluating 20 sites simultaneously has no good option other than hiring more analysts.

---

## 4. Product Mechanics

PermitPortal is building an AI analyst that covers the pre-construction workflow from site identification through permit approval:

**Site Selection:** AI-driven analysis of potential development sites based on configurable criteria -- power availability, zoning flexibility, transportation access, environmental constraints, land cost. The system filters a large universe of potential parcels to a curated short list for human review.

**Entitlement Analysis:** For identified sites, the AI synthesizes the applicable zoning code, overlay districts, design standards, and variance history to assess entitlement risk and flexibility. The system identifies what uses are permitted by-right versus what requires discretionary approval.

**Jurisdiction Risk Scoring:** Assessment of local planning department processing times, approval rates, and political/community disposition toward specific project types. This is the hardest piece to systematize because it requires synthesis of public meeting records, permit outcome data, and political signals.

**Approval Tracking:** Once a project enters the entitlement or permitting phase, the system monitors filing status, tracks hearing schedules, captures agency comments, and surfaces required responses.

The website positions the product as an "AI analyst" that completes work "in hours, with every claim cited to a primary source" -- the citation-grounding architecture is explicitly part of the value proposition, addressing the trust problem that has limited adoption of AI in due diligence contexts.

Target verticals explicitly include data centers (hyperscale, colocation, edge), industrial, energy, and mixed-use developments.

---

## 5. Key Wedge and Differentiation

The wedge is jurisdiction risk scoring and entitlement analysis -- the qualitative, judgment-intensive part of pre-construction research that is hardest to systematize but most valuable to get right. Getting zoning analysis wrong is recoverable; getting jurisdiction risk wrong (misjudging community opposition or political dynamics) can sink a project after significant sunk cost.

Key differentiators:
- **Primary source citation:** every claim in the analysis is traced to a verifiable primary source (planning codes, public records, permit databases); this is critical for due diligence documents that must withstand legal and investor scrutiny
- **Vertical specificity:** the product is explicitly designed for data centers, industrial, and energy -- high-complexity, high-value segments where the ROI of faster pre-construction is largest and where generic real estate data platforms are least effective
- **Integrated workflow:** site selection through approval tracking in a single platform rather than stitching together GIS data, a planning consultant, and a project management tool

The founder's background is directly relevant: Radu Mazilu developed 700MW of clean energy projects in Europe, which requires the exact type of multi-jurisdiction entitlement navigation and permitting work PermitPortal automates. This is founder-market fit grounded in operational experience.

---

## 6. Customer Profile

Primary customers are real estate developers and their project development teams in the data center, industrial, energy, and mixed-use verticals. These are organizations that evaluate dozens to hundreds of sites per year and execute multiple concurrent development projects.

Secondary customers include:
- **Infrastructure investors and private equity:** conducting site due diligence as part of acquisition underwriting
- **Development consultants and site selectors:** who manage site assessment on behalf of developer clients and charge premium fees for faster, more accurate analysis
- **Utilities and municipalities:** who have their own interest in understanding permitting bottlenecks and approval patterns

The buyer is typically a VP of Development, Director of Site Acquisition, or Chief Development Officer -- someone accountable for deal flow and project pipeline velocity.

---

## 7. Business Model and Pricing

PermitPortal offers "analyst sessions" as the product entry point -- suggesting a usage-based or session-based pricing model at the AI analysis layer, with potential evolution to:

- **Per-site or per-project analysis fees:** paying for each site assessment or entitlement analysis report
- **Platform subscription:** recurring access for teams evaluating a continuous pipeline of sites
- **Enterprise contracts:** for large developers or infrastructure investors managing high-volume site evaluation programs

Given the 2-person team and F24 vintage, the company is in early revenue or pre-revenue stage. The data center and energy infrastructure verticals have large deal sizes and strong ROI for pre-construction efficiency, suggesting premium pricing potential.

Comparable services: planning consultants charge $150-$400/hour; a comprehensive entitlement analysis from a consultant costs $10,000-$50,000+ depending on complexity. An AI system delivering equivalent quality in hours at a fraction of the cost has a clear price anchor.

---

## 8. Competitive Landscape

**Data and GIS Platforms:**
- **CoStar, Reonomy:** strong on market data and parcel information; do not provide entitlement analysis or AI synthesis of regulatory documents
- **ESRI (ArcGIS):** the underlying spatial data infrastructure; a tool rather than an application for developers

**Planning and Entitlement Software:**
- **Giraffe (Australia), Envelope (NYC):** zoning analysis tools for architects and planners; limited to specific geographies; do not cover the full pre-construction workflow
- **VyperSystems, Bluebeam:** document management and review tools; not intelligent

**Consulting Services:**
- **CBRE, JLL, Cushman & Wakefield:** large commercial real estate services firms with site selection practices; human-delivered, expensive, not scalable; potential partners or disintermediaries depending on how the market evolves

**Closest Competitor:**
- **PermitFlow (YC W22):** focused on active permit submission and management after pre-construction decisions are made; PermitPortal is upstream (site selection and entitlement) where PermitFlow is downstream (permit application and issuance). They are more complementary than competitive.
- **Siteselect.ai, Gridline:** emerging AI site selection tools; less established than PermitPortal

The market is nascent for AI-native pre-construction platforms. First-mover advantage in the data center and energy verticals -- where deal velocity is currently highest -- is meaningful.

---

## 9. Expansion Path

**Phase 1 (current):** Data centers, industrial, and energy -- the highest-urgency, highest-ROI segments for pre-construction AI.

**Phase 2:** Expansion into mixed-use residential and commercial development, which has higher deal volume but lower per-deal urgency. The regulatory complexity problem is equivalent; the buyer profile shifts toward more traditional real estate developers.

**Phase 3:** International markets. Radu's background in European clean energy development gives the company a natural entry point into European jurisdictions, where permitting complexity is similarly high and developer tooling is similarly underdeveloped.

**Phase 4:** Government and utility partnerships. Planning departments and utilities have their own interest in understanding and improving permitting throughput. PermitPortal's analysis capabilities could be licensed as a government-facing tool, creating a two-sided data advantage.

**Data moat:** Every site analysis and entitlement outcome adds to a proprietary database of jurisdiction characteristics, approval rates, and risk signals. This dataset compounds over time and is not replicable from public data sources alone.

---

## 10. What Is Missing from Public Data

- **Revenue and customers:** as a 2-person F24 company, PermitPortal is almost certainly pre-revenue or in very early revenue; no disclosed customers or deal sizes
- **Data coverage:** the system must be grounded in primary regulatory sources (zoning codes, planning records, permit databases) -- what is the current coverage of jurisdictions, and how is the database maintained as codes are updated?
- **Accuracy of jurisdiction risk scoring:** the qualitative assessment of community and political sentiment toward specific project types is the hardest AI problem in the stack; what is the current performance, and how is it validated?
- **Relationship to PermitFlow:** both companies are in the YC portfolio attacking adjacent problems in the construction permitting space; understanding whether they coordinate or compete on the margin is important
- **Founder team completeness:** Radu Mazilu is listed as the sole founder; a 2-person company implies a co-founder or early technical hire who is not publicly identified
- **Regulatory exposure:** entitlement analysis AI that produces incorrect assessments could expose users to material financial loss; how is liability managed, and are there disclaimers or professional review requirements built into the product?

---

## 11. Founder Interview Questions

1. You developed 700MW of clean energy projects in Europe, which involved exactly the multi-jurisdiction entitlement and permitting work your platform automates. What specific bottlenecks from that experience directly informed the product design, and which problems proved harder to solve with AI than you initially expected?

2. The "AI analyst" framing implies the system produces substantive analysis rather than just aggregating data. How do you handle jurisdictions where primary sources are not fully digitized -- paper records, unrecorded meeting minutes, informal planning staff guidance -- which are often the most important signals for entitlement risk?

3. Jurisdiction risk scoring -- assessing community opposition and political disposition toward specific project types -- is qualitatively different from parsing a zoning code. How does your system learn the sentiment and political dynamics of a jurisdiction, and what is its current accuracy in predicting approval outcomes?

4. Every claim is cited to a primary source. Who is responsible when a cited primary source is ambiguous or the AI draws an incorrect inference from correct data -- and how are you managing liability for analyses that underpin multi-million-dollar investment decisions?

5. Data centers and energy infrastructure are your stated focus. What is your current customer count in those verticals, and can you describe a specific site analysis that a customer has used to make a real investment decision?

6. PermitFlow (YC W22) automates the downstream permitting process after pre-construction decisions are made. Are you in contact with PermitFlow, and do you see a partnership opportunity or potential product overlap as both products expand?

7. The comparison to human planning consultants suggests a price anchor in the range of $10K-$50K per site analysis. What are you actually charging, and what does customer willingness-to-pay look like compared to the cost of a human consultant?

8. Who is your technical co-founder or lead engineer, and what is their background? Building an AI system that synthesizes unstructured regulatory documents at the accuracy level required for investment due diligence is a hard technical problem.

9. Pete Koomen is your YC group partner. What has his guidance been on go-to-market -- direct developer sales, infrastructure investor partnerships, or consulting firm channels?

10. What does success look like at the 18-month mark? How many sites analyzed, what ARR, which customer segments, and what is the minimum dataset size at which the jurisdiction risk scoring model becomes reliably better than an experienced human consultant?
