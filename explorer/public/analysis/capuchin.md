# Capuchin — VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** San Francisco, CA | **Category:** Manufacturing / Defense / AI
**Team:** 4 (Jackson Roberts, Founder) | **Founded:** 2021 | **Website:** https://capuchin.ai
**Data Confidence:** Medium — detailed product website with feature depth, integration list, and competitive comparison; no ARR, customer names, or pricing publicly available

---

## Industry Reality and Underlying Pain

Engineer-to-order (ETO) manufacturing companies — particularly those serving aerospace, defense, and precision hardware markets — operate on institutional knowledge that lives almost entirely in human heads, legacy file systems, and PDM vaults that no one has fully navigated in years. These companies bid on and execute complex programs where the difference between a winning quote and an unprofitable contract often hinges on whether the estimator remembered that a similar program was delivered in 2019 with certain material costs, test configurations, and lessons learned.

The problem has two compounding dimensions. First, **knowledge fragmentation**: engineering data lives in SolidWorks PDM, Windchill, network drives with CDR/PDR packages, ERP systems (SAP, Epicor, Global Shop), test reports in proprietary formats, meeting notes in Teams channels, and email threads in Outlook. No single person or system holds the complete picture, and the tacit knowledge of senior engineers — who can mentally cross-reference a Ka-band antenna design from 2018 with a current RFQ requirement — is essentially unmapped and non-transferable.

Second, **institutional memory erosion**: when a senior engineer leaves, decades of pattern-matched engineering judgment leave with them. New hires spend months interrupting the engineers who remain, re-discovering solutions to problems that were solved before their tenure. Companies repeatedly re-derive answers that exist somewhere in their own archive, pay for re-testing qualification scenarios that they already passed, and lose proposal opportunities because they could not surface relevant heritage data in time.

For a company bidding on defense programs with MIL-SPEC requirements and ITAR restrictions, these are not productivity inconveniences — they are existential cost centers. A single missed heritage match on a quote can mean underbidding by 20%, and a single failure to surface relevant test data means paying for qualification runs that the company already owns.

## Why This Problem Deserves a Company Now

The AI timing argument here is specific and defensible. The technical capability that Capuchin requires — reading engineering drawings, decomposing test reports into structured measured values, normalizing engineering shorthand, understanding revision history (Rev C supersedes Rev B) — was simply not practical with keyword search, standard vector databases, or LLMs alone. What has changed is the combination of multimodal models capable of reading PDFs with embedded engineering notation, ontology-based memory architectures that can represent structured engineering facts rather than document fragments, and on-premises deployment options (Azure Government, AWS GovCloud/Bedrock) that satisfy ITAR/CMMC constraints without requiring cloud data egress.

The defense spending environment also provides a demand-side tailwind. ITAR/CMMC compliance requirements have tightened significantly, creating real procurement barriers for commercial cloud AI tools at exactly the companies that need AI most. Capuchin's on-premises deployment model is not a limitation — it is a product requirement that disqualifies most competitors.

## What Customers Did Before

Before Capuchin, ETO companies solved this problem through a combination of tribal knowledge, manual search, and brute force. A new RFQ arrived and the BD or engineering lead would email or walk the floor asking whether anyone remembered a program like this. Senior engineers would spend hours pulling drawings from PDM vaults and searching network drives. Cost estimators would manually compare BOM structures and material costs from memory or from physical printouts. Lessons-learned documents — when they existed — were filed in SharePoint folders no one could navigate. The institutional knowledge question was asked and answered informally, with recall that degraded as time passed and headcount turned over.

For companies bidding on multiple programs simultaneously, this created a genuine bottleneck: proposal throughput was limited by senior engineer availability, not by the number of opportunities worth pursuing.

## Product Mechanics

Capuchin builds what it calls an ontology-based memory from a company's engineering artifacts. This is meaningfully different from a vector database RAG approach:

- **Structured decomposition**: documents are not chunked into text fragments; they are parsed into structured engineering facts. A drawing becomes a database record with aperture, material, revision, part number, and test history. A test report becomes structured measured values with pass/fail against spec limits and test conditions.
- **Revision awareness**: the system understands that Rev C supersedes Rev B and answers from the current revision unless explicitly queried for history — a capability that standard enterprise search tools entirely lack.
- **Engineering-aware normalization**: indexes engineering shorthand specific to each company's domain, so a search for Ka-band returns results tagged 26.5–40 GHz even when the document uses the frequency specification rather than the band name.
- **Native PDM and ERP connectors**: SolidWorks PDM, Windchill, Microsoft 365, Network Drives (SMB/NFS), Teams, Outlook, ERP systems — with permission inheritance from source systems so every user sees only what they should.

The deployment model is fully on-premises or private cloud (Azure Government, AWS GovCloud), with no external API calls. Every integration engineer is a US person.

Use cases currently documented:
1. **Quoting**: reads incoming RFQ, matches against heritage programs, pulls cost actuals from ERP, drafts ready-to-edit quote with citations
2. **Contract compliance**: checks deliverables against contract requirements, flags gaps, traces every clause to archive evidence
3. **Knowledge transfer / onboarding**: new hires can ask the questions they would have asked a senior engineer, without interrupting them

## Key Wedge and Differentiation

The wedge is the quoting use case, which has a direct, measurable ROI: faster quotes, better heritage utilization, and improved win rates on programs where the company has relevant past performance. This is a revenue-generating activity (won programs) rather than a cost center (knowledge management), which makes the business case self-evident and the budget conversation straightforward.

The differentiation from generic enterprise search (Glean, Microsoft Copilot) is substantial and documented in their own comparison table: PDM/PLM native indexing, revision awareness, engineering-aware normalization, and full on-premises deployment are all capabilities Capuchin offers that direct competitors do not. The comparison also calls out Onyx (open-source enterprise search), which offers on-premises deployment but lacks engineering-specific features.

The structural moat is data specificity: Capuchin's engineering database for a given customer is built from decades of that company's own engineering data, normalized and structured. This is not a feature a generic search tool can replicate by adding on-premises deployment. The institutional knowledge graph is the asset.

## Customer Profile

The ideal customer is an ETO manufacturer with 100–5,000 employees serving aerospace, defense, space, or precision hardware markets. They have significant program heritage (5+ years of completed programs), multiple engineers who each hold specialized knowledge, and active quoting operations (responding to 10+ RFQs per year). They are subject to ITAR or CMMC compliance requirements, which disqualifies commercial cloud AI tools from their consideration set.

The buyer is most likely the VP of Engineering, Director of Programs, or COO — someone who owns both the quoting function and the engineering knowledge base. Capuchin's comparison to Microsoft Copilot (a tool most companies already have) signals that they are positioning for displacement or overlay of tools the customer already pays for.

## Business Model and Pricing

No public pricing is available. Given the on-premises deployment model and engineering services component (each deployment requires building the initial database and ensuring accuracy before enabling automation), this is almost certainly a contract value in the range of $50K–$500K per year, depending on company size and integration scope. The deployment-as-phased-service model (Phase 1: Build Engineering Database; Phase 2: Ensure Accuracy; Phase 3: Automate) suggests a professional services component alongside the platform license. The Dassault Systemes logo in the materials raises an interesting partnership or channel question.

## Competitive Landscape

- **Microsoft Copilot**: deployed at most target companies already; lacks revision awareness, PDM indexing, and on-premises capability; the easiest conversation Capuchin's prospects have already had, and Capuchin's explicit counterposition
- **Glean**: enterprise search with strong commercial adoption; lacks PDM/PLM native support and on-premises deployment
- **Onyx**: open-source enterprise search with on-premises option; lacks engineering-specific features
- **SharePoint search / PDM native search**: the default state for most companies; keyword-only, no cross-system correlation, no LLM reasoning
- **Arena PLM, Windchill, Teamcenter**: PLM platforms have search functionality but it is bounded to the PLM data model; no cross-system integration, no natural language querying

The CMMC/ITAR constraint is a genuine moat: it eliminates most commercial AI tools from the consideration set at defense-serving manufacturers, which is Capuchin's primary target.

## Expansion Path

The three initial use cases (quoting, compliance, onboarding) are entry points into a broader engineering intelligence platform. Natural expansions include:

- **Supply chain intelligence**: surfacing qualified supplier relationships from historical programs to inform new program sourcing
- **Configuration management automation**: tracking changes across drawing revisions and propagating compliance documentation requirements
- **Automated test data analysis**: identifying qualification reuse opportunities across programs, reducing re-testing cost
- **Cross-program design reuse**: actively recommending design elements from prior programs when a new design requirement matches historical performance data

The government/defense market is both the constraint (ITAR/CMMC compliance requirements) and the opportunity (defense prime subcontractors are a large, underserved market for this capability).

## What Is Missing from Public Data

- Customer names and testimonials (no public case studies despite detailed product documentation)
- ARR and growth trajectory (four-year-old company, W22 batch — the absence of customer evidence is a yellow flag)
- Whether the Dassault Systemes relationship is a partnership, investor relationship, or customer
- Pricing structure and average contract value
- Number of production deployments versus pilots
- Whether the ontology-based memory architecture is proprietary or built on existing frameworks
- Team composition beyond the founder: who are the three non-founder employees?
- The narrative of the four years from W22 to the current product state

## Founder Interview Questions

1. You graduated from YC in Winter 2022. Walk us through the four years since: what iterations did the product go through, where did early attempts fail, and what is fundamentally different about the current product?

2. You have four people on the team — what does each person do, and what is the specific hiring bottleneck that four years later you are still a four-person company?

3. The Dassault Systemes logo appears in your materials. Is that a customer, a partner, a channel relationship, or a technology license, and what does that relationship look like?

4. The comparison table explicitly calls out Onyx (open-source enterprise search) as a competitor. How often do you see Onyx in competitive deals, and what is the deal outcome when you do?

5. The ontology-based memory architecture is a deliberate choice over vector database RAG. Can you explain the technical tradeoffs — specifically, what does the structured engineering fact representation enable that vector embedding cannot achieve, and where does it break down?

6. ETO manufacturers are deeply skeptical organizations. How do you get past the objection that their data is too sensitive and their engineers will not trust it, and what does a typical sales cycle look like from first conversation to signed contract?

7. The deployment model requires building an engineering database before the customer sees value. How long does Phase 1 take on a typical deployment, what does it cost, and what is your abandonment rate before reaching Phase 2?

8. The quoting use case has a measurable ROI — have you quantified the win rate improvement or quote cycle time reduction at any of your customers, and can you share that data?

9. The CMMC Level 2 and ITAR compliance requirements eliminate most commercial AI tools at your target customers. How are you using that as a go-to-market advantage — are you finding customers through CMMC consulting firms, defense industry associations, or another channel?

10. What is the expansion motion within an existing customer — how much of your ARR growth comes from seat expansion versus new logos, and are there products you could build that would allow you to cross-sell into the same company beyond engineering?
