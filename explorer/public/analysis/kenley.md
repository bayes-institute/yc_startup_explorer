# Kenley — Investment Memo

**Batch:** S24 | **Location:** London, UK | **Team:** 6 | **Status:** Active | **Founded:** 2024
**Tagline:** AI Agents for Advisory & Financial Services

---

## 1. Industry Reality and Underlying Pain

Professional services — management consulting, financial advisory, investment banking, and related disciplines — are structurally labor-intensive. The industry business model rests on the arbitrage between the price at which it sells expert judgment and the cost of junior talent that produces the underlying work. Analysts and associates spend the majority of their billable hours on tasks that are procedurally intensive but not genuinely intellectual: gathering data, synthesizing research across sources, drafting slide decks and memos, formatting deliverables, and chasing internal knowledge that already exists somewhere in the firm.

The pain has two dimensions. The first is economic: the junior analyst headcount required to support senior delivery creates enormous cost pressure. The second is quality consistency: output quality varies by individual, by fatigue, and by time pressure. Clients are paying for senior judgment but receiving junior execution filtered through senior review — a fragile model when the junior layer is underpaid, overworked, and increasingly expensive to hire.

The problem has intensified as clients demand faster turnarounds, more data-backed recommendations, and greater customization. A firm that can compress three weeks of analyst work into three days gains structural competitive advantage — both on margin and on the ability to take on more engagements.

---

## 2. Why This Problem Deserves a Company Now

Several forces have converged to make AI-native professional services tooling viable for the first time.

Large language models crossed a capability threshold in 2023-2024 where they can reliably synthesize large document corpora, maintain multi-document context, produce client-grade prose, and reason across financial datasets. The professional services use case requires that bar to be met — a single materially wrong number in a client deliverable is a reputational catastrophe.

Enterprise AI adoption in financial services has accelerated dramatically. The early skepticism from compliance-heavy organizations has softened as leading firms (Goldman Sachs, JPMorgan, McKinsey) have publicly demonstrated AI pilots. The conversation has shifted from whether to adopt to which tools to adopt. This creates a commercial window.

The regulatory environment in the UK and EU is becoming clearer. UK financial services firms have more regulatory clarity on AI use in advisory workflows than they did in 2021-2022. This reduces procurement friction for enterprise buyers.

The founders' specific backgrounds — ML infrastructure for fixed-income markets at Bloomberg and enterprise deployments at Palantir — give Kenley access to a buyer community that trusts technical credibility, not just product surface.

---

## 3. What Customers Did Before

Before purpose-built AI tools for professional services, firms stitched together inadequate workarounds:

- **Junior analyst armies:** The dominant model remains hiring cohorts of analysts to produce deliverables at the cost of long hours and high attrition. This is expensive, slow, and quality-inconsistent.
- **Generic productivity tools:** Microsoft Copilot for M365 and ChatGPT Enterprise offer general-purpose AI but lack the domain-specific workflows and output standards required for consulting.
- **Internal knowledge bases:** Firms built internal portals (often SharePoint-based) to surface prior work. These required manual querying, suffered from poor search, and rarely integrated into active workflows.
- **Research vendors:** Firms like PitchBook, Bloomberg, or Gartner provide structured data, but synthesizing their outputs into tailored client deliverables remains entirely manual.
- **Offshore research teams:** Some firms reduced cost by offshoring research to lower-cost geographies. This introduces quality variance, communication overhead, and IP concerns.

None of these approaches solved the core problem: turning diverse, unstructured information sources into consulting-grade deliverables at speed without sacrificing quality.

---

## 4. Product Mechanics

Kenley positions itself as a platform of AI agents tailored for consulting and professional services workflows. The product references three core capabilities:

**Enterprise search:** A firm-wide knowledge retrieval layer that indexes internal documents, prior work, client data, and external research. Unlike generic enterprise search, this layer is tuned for professional services document types — pitch books, due diligence reports, client memos.

**AI research agents:** Agents that can be delegated specific research and synthesis tasks. Senior practitioners define the task scope and the agents handle execution — sourcing, reading, synthesizing, and drafting output.

**Business-critical automation tools:** Workflow automation specific to advisory processes — client communication templates, engagement tracking, and compliance documentation.

The product interface emphasizes delegation: users define tasks and agents execute them, with humans reviewing and refining rather than doing primary production work. This mirrors how a senior consultant would direct a junior team.

---

## 5. Key Wedge and Differentiation

Domain specialization within a market dominated by horizontal tools. Generic AI tools require significant configuration to produce professional services-grade output. Kenley bets that purpose-built agents for consulting workflows — agents that know what a pitch book needs, what a due diligence memo looks like, and what compliance requirements apply — will consistently outperform horizontal tools on output quality and workflow integration.

The founders' backgrounds reinforce this: Bolu Ben-Adeola's work building ML infrastructure for fixed-income markets at Bloomberg gives Kenley credibility with financial services buyers. Noah Ohrner's Palantir background in Security and Governance means the product is likely architected with enterprise data security requirements from the ground up — a critical consideration for clients who cannot expose client data to shared inference endpoints.

The London positioning is also a wedge. London is the second-largest financial services hub globally, home to a dense cluster of advisory firms, PE houses, and consulting practices underserved by US-centric AI tooling. European data residency requirements create additional switching costs that benefit a locally-originating player.

---

## 6. Customer Profile

**Primary buyers:** Heads of Research, Chief Knowledge Officers, Managing Partners, and Operations leaders at consulting firms, boutique investment banks, and financial advisory practices.

**Firm size:** Mid-market firms (50-2,000 employees) are the likely initial target. Large enough to have the research workflow problem acutely; small enough to lack dedicated AI engineering teams to build internally. Large-cap consulting firms (McKinsey, BCG, Bain) are building in-house. Boutiques and independents lack budget.

**Industries within the target:** Management consulting, strategy consulting, restructuring advisory, sell-side research, private equity due diligence, and commercial real estate advisory.

**Buying trigger:** Pressure on analyst headcount, competition from AI-enabled rivals, or a specific engagement that exposed the limitations of the current workflow.

---

## 7. Business Model and Pricing

Kenley's pricing is not publicly disclosed. The professional services vertical and enterprise sales motion suggest:

- **SaaS subscription:** Seat-based or team-based licensing, likely annual contracts.
- **Consumption component:** Usage-based overlay on inference costs that scale with query volume.
- **Pilot-first sales:** Enterprise financial services buyers require proof of concept before committing firm-wide.

ACV expectations for professional services AI tooling range from $30K to $300K+ depending on firm size and scope. The London financial services market has enterprise buyers capable of premium pricing.

---

## 8. Competitive Landscape

**Harvey:** The most comparable and best-funded competitor. Harvey started in legal AI and is expanding into financial services and consulting. It has raised over $100M and has deep law firm penetration. Harvey is the benchmark competitor Kenley will be measured against by investors.

**Glean:** Enterprise search layer used by professional services firms. Does not include purpose-built consulting workflow agents but competes for enterprise search budget.

**Microsoft Copilot for M365:** Default choice for firms already on Microsoft stack. High distribution advantage but weak domain specialization. Kenley needs to be materially better on consulting-specific tasks to displace this incumbent.

**Palantir AIP:** Where the founders came from. Palantir sells deeply integrated AI workflow platforms to large enterprises, generally not competing in the mid-market consulting segment, but the product philosophy overlaps.

**Vertical AI startups:** Several early-stage companies are building AI for specific consulting sub-verticals (financial due diligence, restructuring advisory). Kenley's horizontal positioning within professional services means it will encounter vertical specialists as it expands.

---

## 9. Expansion Path

**Phase 1 (current):** Consulting and advisory firms in London. Enterprise search and agent delegation for research and document production workflows.

**Phase 2:** Expand to financial services adjacents — private equity back-office, wealth management, and sell-side research desks. These workflows are structurally similar and share the same document types.

**Phase 3:** Continental Europe. The EU professional services market is large, and Kenley's London base and likely GDPR-compliant architecture position it well for expansion. German and French consulting markets are underserved.

**Phase 4:** Embed deeper into the client engagement lifecycle — from research production into client-facing deliverable automation, relationship management, and engagement billing analytics.

The platform play is firm-wide knowledge management: as Kenley indexes more of a firm's institutional knowledge, it becomes increasingly difficult to displace without significant operational disruption.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No ARR or customer numbers are publicly disclosed. Critical for assessing whether this is a product with real traction or a well-framed YC application.
- **Specific agent capabilities:** The product description is high-level. What specific tasks can the agents perform? What is the workflow integration depth with PowerPoint, Excel, and internal DMS systems?
- **Output quality benchmarks:** How does agent output compare to junior analyst work on real consulting tasks? No structured evaluations are documented.
- **Data security architecture:** Client data handling, on-premise options, and dedicated vs. shared inference are undisclosed. For financial services buyers, this is often the first and most critical question.
- **Integration ecosystem:** Bloomberg Terminal, FactSet, internal DMS, and email integrations are not detailed publicly.
- **Sales motion and cycle length:** Top-down enterprise sales vs. bottom-up adoption is unclear. Typical sales cycle length in financial services is unknown.
- **Regulatory positioning:** FCA compliance posture for UK financial advisory clients is not addressed in public materials.

---

## 11. Founder Interview Questions

1. You built ML infrastructure for fixed-income at Bloomberg and ran enterprise deployments at Palantir — what specific gap did those experiences reveal that convinced you this company was the right move in 2024 specifically, rather than 2022 or 2026?

2. Consulting firms are notoriously risk-averse about client data. What does your data security architecture look like — are you running dedicated inference per client, and how are you addressing data residency and FCA expectations in UK financial services?

3. Harvey is the well-funded generalist in adjacent professional services AI. Where have you directly competed with Harvey for a deal, what happened, and what creates a durable advantage against a company with far greater capital?

4. Walk me through a specific client engagement Kenley has run end-to-end — what was the task, what did the agents produce, what did a senior practitioner have to correct, and what was the time saving?

5. Your tagline is "Advisory and Financial Services" but your product description emphasizes consulting. Are these the same buyer and workflow, or are you serving two distinct segments? Which is your primary beachhead?

6. What does your current pipeline look like — how many live customers, how many in pilot, and what is the conversion rate from pilot to annual contract?

7. What is the weakest point of your product today — the task or document type where agent output most frequently requires substantial human correction — and what is the roadmap to address it?

8. Consulting firm partners are the economic buyers but analysts are the primary users. How are you navigating the dynamic where partners want efficiency gains but analysts may resist tools that threaten their role?

9. You are a team of six in London. What is the thesis for staying London-based versus relocating to New York, the largest financial advisory market globally, and how does the YC network help you from a London base?

10. If you had to describe the single biggest non-obvious insight about how consulting workflows actually function that your competitors have wrong, what would it be?
