# Spark -- VC Investment Memo

**Batch:** W24 | **Founded:** 2023 | **Team:** 5 | **Location:** Remote (US)
**Stage:** Early (YC W24) | **Category:** Energy Infrastructure / AI / Climate Tech

---

## 1. Industry Reality and Underlying Pain

Developing a solar farm, battery storage project, or data center in the United States requires navigating one of the most fragmented regulatory environments in the world. Every county -- and there are over 3,000 of them -- has its own zoning ordinances, setback requirements, noise thresholds, visual impact rules, decommissioning requirements, and community sentiment dynamics. A developer assessing 100 potential sites must review thousands of pages of PDF documents across dozens of jurisdictions, attend county commission meetings, monitor local news, and track regulatory changes -- all before spending a dollar on actual construction.

The cost of getting this wrong is catastrophic. Missing a county moratorium on utility-scale solar can kill an 0M project after 18 months of development work and hundreds of thousands in sunk costs. Underestimating community opposition can result in a project being denied at the final permit hearing. Failing to identify a fatal zoning flaw early -- a minimum lot size, an incompatible land use designation, a proximity restriction to residential areas -- means investing in diligence on a site that was never viable.

This problem has historically been solved by expensive human expertise: land use attorneys, permitting consultants, local lobbyists, and junior analysts who perform text searches on hundreds of pages of complex policy documents. The process is slow, inconsistent across geographies, and does not scale to the portfolio sizes that modern infrastructure developers need to maintain.

---

## 2. Why This Problem Deserves a Company Now

Four forces make 2023-2026 the right moment.

**Energy transition has created unprecedented development volume.** Solar, storage, and wind projects are being developed at rates that dwarf historical precedent. The IRA and subsequent clean energy policy have fueled a pipeline of projects that far exceeds the capacity of traditional permitting consultants to serve.

**Data center demand from AI infrastructure is a new and growing vertical.** The AI buildout requires massive data center expansion -- each facility requiring siting, permitting, and community approval processes nearly identical to large-scale energy projects. This is a new customer segment with enormous capital urgency and high willingness to pay.

**LLMs can now read and reason over unstructured regulatory documents.** Before 2022, automating the extraction of permit requirements from a county zoning ordinance would have required building custom classifiers for each document type. Large language models can now do this across arbitrary document formats at scale -- enabling a small team to process 1 million+ documents that would require hundreds of analysts working full time.

**Regulatory volatility is increasing.** Counties are actively updating moratoria, ordinances, and sentiment positions as energy development scales. The value of a monitoring product that tracks changes across all 3,000+ US counties in real time grows as the landscape becomes more dynamic.

---

## 3. What Customers Did Before

**In-house permitting specialists:** Large developers employ permitting teams, but these specialists can only cover a limited number of jurisdictions deeply. Scaling the team to match portfolio ambition is expensive and slow.

**Land use attorneys:** Deep expertise but billed at 00-00 per hour. Using attorneys for initial site screening is economically irrational at scale. They are reserved for contested permit applications, not screening.

**Local permitting consultants:** Geographically concentrated expertise; must be assembled state by state. Coordination overhead is significant. Knowledge does not transfer across jurisdictions.

**Manual document review:** Analysts reading PDF ordinances with text search tools. Inconsistent, slow, does not scale, and knowledge is not retained in reusable form.

**Tribal knowledge:** Senior development professionals carry jurisdiction-specific knowledge in their heads. When they leave a firm, the knowledge leaves with them.

**Competitive intelligence gaps:** Tracking competing developers permit applications, community opposition movements, or regulatory changes required attending meetings or hiring local informants. Most firms operated largely blind on competitive dynamics.

---

## 4. Product Mechanics

Spark has indexed over 1 million zoning, permitting, and project-related documents across nearly every US jurisdiction. The platform delivers four primary capabilities:

**Planning and Zoning Reports:** For a given project site, Spark extracts and synthesizes the applicable zoning ordinance requirements -- setbacks, height limits, land use compatibility, noise restrictions, decommissioning requirements, conditional use permit requirements -- and returns a structured report that would have previously taken a consultant days to produce. Fatal flaws are surfaced immediately.

**Document Diligence:** For M&A transactions, portfolio acquisitions, or project financing, Spark automates the review of data room documents -- permit applications, agency correspondence, environmental studies, community hearing transcripts -- identifying risks and inconsistencies that human reviewers might miss.

**Bulk Screening:** Developers can filter hundreds or thousands of prospective sites simultaneously against regulatory criteria. A developer can screen parcels for specific zoning conditions across an entire state in seconds rather than weeks.

**Monitoring and Alerts:** Spark monitors changes in zoning ordinances, moratoria, community sentiment (from local government statements, town hall meeting transcripts, and social media), and competitive activity across 3,000+ US counties. Development teams receive real-time alerts when conditions change near their active projects or target markets.

---

## 5. Key Wedge and Differentiation

**Proprietary document corpus as the primary moat.** One million+ documents already indexed represents years of collection, processing, and structuring work. New entrants face a cold-start problem: they can access the same LLM APIs, but they cannot replicate the document corpus without equivalent time and resources.

**Founder domain expertise eliminates the translation layer.** Anuj Saigal spent a decade building energy infrastructure at SunEdison, EVgo, and the Department of Energy before founding Spark. Julia Wu brings elite engineering experience from Brex, Apple, and Microsoft. This is not a software team that read about the problem; it is operators who lived it.

**Customer trust signals indicate enterprise traction.** Trusted by developers representing 90+ gigawatts of project pipeline and 0 billion in financing is a significant claim for a company founded in 2023.

**Community sentiment intelligence is a unique capability.** Tracking community opposition through town hall transcripts and local social media is non-obvious. Community opposition is frequently the fatal flaw that kills projects -- a developer who sees opposition forming 12 months early can adapt; one who learns about it at the permit hearing cannot.

---

## 6. Customer Profile

**Large-scale renewable energy developers (primary):** Companies with 1-10+ GW of active project pipeline. At this scale, avoiding one fatal flaw on a 100 MW solar project saves 00K-M in sunk development costs. These firms have professional development teams and dedicated budget for third-party diligence tools.

**Data center developers (emerging high-growth):** AI infrastructure demand is creating a wave of hyperscale and mid-size data center development projects. These developers face the same permitting complexity as energy projects but often lack the institutional knowledge that energy firms have accumulated. They are under extreme time pressure from AI buildout timelines.

**Infrastructure investors and M&A participants (secondary):** Private equity funds and infrastructure funds performing diligence on energy project portfolios. These buyers need rapid, reliable assessment of permitting risk across dozens of projects simultaneously.

---

## 7. Business Model and Pricing

**SaaS workflow software:** Per-seat or per-project subscription model, likely tiered by access level and report volume. Enterprise contracts for large developer clients include annual minimums.

**Report generation:** Possible pay-per-report model for one-time users. This creates a land-and-expand motion: a developer pays for a one-time diligence report, realizes the value, and converts to a subscription for monitoring and bulk screening.

At 5 people (likely all founding team), Spark has minimal personnel overhead and high software leverage. The 90GW pipeline and 0B financing customer reference suggests contracts with large enough customers to support meaningful ARR from a small number of accounts.

---

## 8. Competitive Landscape

| Competitor | Focus | Weakness vs. Spark |
|---|---|---|
| LandGate | Land and energy siting | Less depth on permitting and regulatory documents |
| Optera | ESG and sustainability software | Different use case (reporting, not siting) |
| Traditional consultants (SAIC, ICF) | Permitting expertise | Expensive, slow, do not scale, knowledge not retained |
| General-purpose AI (Claude, GPT-4) | Document Q&A | No proprietary corpus; developers must provide own documents |
| In-house builds | Proprietary control | Cold-start problem; stale; no monitoring capability |

The most credible risk is that a large land or energy data company (LandGate, Esri, CoStar) or a major consulting firm acquires or builds comparable document intelligence capabilities.

---

## 9. Expansion Path

**Near-term (0-18 months):** Deepen solar and storage coverage; build out the data center vertical explicitly with workflow templates tailored to data center permitting requirements. Grow from dozens of customers to the point where recurring subscription revenue supports hiring.

**Mid-term (18-36 months):** International expansion. Energy development in Europe (onshore wind, solar), Australia, and India faces similarly fragmented permitting environments. The core product architecture -- document corpus plus AI reasoning -- applies to these markets with localized document collection.

**Long-term:** Become the operating platform for the full project development lifecycle -- from site selection through interconnection queue analysis, permit approval, construction monitoring, and operational compliance. Interconnection is a natural adjacent product.

---

## 10. What Is Missing from Public Data

- ARR or revenue run rate
- Customer count beyond dozens and revenue concentration among top accounts
- Specific pricing model and average contract value
- Whether external capital has been raised beyond YC
- Headcount breakdown at 5 (founding team only, or additional hires)
- Update cadence and methodology for maintaining document freshness
- Technical architecture of the document indexing and reasoning layer
- Whether data center customers are generating material revenue or are still in early pilots

---

## 11. Founder Interview Questions

1. You describe dozens of industry-leading developers representing 90GW and 0B in financing -- can you characterize revenue concentration? What percentage of your ARR comes from your top three customers, and what is your net revenue retention?

2. The 1 million+ document corpus is your central competitive moat. What is the update cadence for maintaining document freshness across 3,000+ counties that revise ordinances irregularly?

3. Data center developers are a new vertical. Are they using Spark workflows identically to how solar developers use them, or have you had to build distinct product features?

4. Julia brings engineering and product leadership; Anuj brings energy domain expertise. How are you splitting responsibilities operationally -- who owns enterprise sales relationships?

5. With 5 people, how are you managing enterprise relationships with customers representing 0B in financing while simultaneously building product? Where is the highest capacity constraint?

6. What percentage of your revenue is recurring (monitoring, annual subscriptions) versus transactional (one-time reports, M&A diligence projects)?

7. Community sentiment tracking from social media and town hall meetings is a differentiated capability. How accurate is this signal for predicting project outcomes? Can you share a specific case where it changed a customer development decision?

8. Have any customers attempted to build an in-house version of Spark capabilities after using the product? What happened, and what did you learn about the durability of your moat?

9. Interconnection queue analysis is increasingly the binding constraint on large energy projects, not permitting. Is that an adjacent product you are considering, and what would trigger the decision to expand into it?

10. What would international expansion look like, and which market would you enter first -- Europe, Australia, or India?
