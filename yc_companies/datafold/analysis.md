# Investment Memo: Datafold

**YC Batch:** S20 | **Stage:** Active | **Location:** New York City, NY | **Team:** 30
**Tagline:** Automating manual and repetitive data engineering tasks with AI

---

## 1. Executive Summary

Datafold is a data engineering automation platform that uses agentic AI to eliminate manual, repetitive work across the data engineering lifecycle -- from day-to-day tasks like testing and code review, to large-scale one-off projects like cloud platform migrations. The company has raised $20M, counts Perplexity and Disney among its customers, and has pivoted its positioning from data observability/reliability (original S20 framing) to AI-powered migration services and an MCP-native context layer for data engineering agents -- a sharp and timely evolution given the explosion of agentic AI tooling. With a team of 30 and a mature product suite, Datafold sits at the intersection of two major enterprise spending categories: data infrastructure and AI agents.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Datafold |
| Founded | 2020 |
| Batch | YC S20 |
| Headquarters | New York City, NY |
| Team Size | 30 |
| Funding | $20M raised (Nov 2021) |
| Customers | Perplexity, Disney, CHG Healthcare (named) |
| Website | datafold.com |
| Founders | Gleb Mezhanskiy, Alex Morozov |

Datafold launched out of YC S20 as a data reliability and observability platform, pivoted through several product iterations, and has landed on a compelling current positioning: AI-powered data engineering automation with particular emphasis on platform migrations delivered as a managed service, and an MCP-native knowledge graph layer that makes AI coding agents reliable for data engineering tasks.

---

## 3. Problem & Market Opportunity

**The Problem**

Data engineering is the backbone of every data-driven company, yet the work is dominated by low-leverage, manual activity:

- Migrating legacy data pipelines to new platforms (e.g., Redshift to Snowflake, legacy SQL to dbt, Spark to Databricks) takes months to years and fails frequently
- Code reviews for data transformations require domain experts who deeply understand business logic layered on top of raw code
- Testing data pipelines for regressions is manual, inconsistent, and often skipped under deadline pressure
- AI coding agents applied to data engineering produce unreliable output because they lack context about data lineage, business logic, and organizational ontology

Each of these problems is well-understood by data teams, and each one has historically required expensive senior engineering time to address. The total addressable market spans every company with a modern data stack -- effectively every mid-to-large enterprise.

**The Market**

The data engineering tools market is large and growing. The market for data integration alone is projected at $18B+ by 2027. The migration services market is enormous: cloud data platform migrations are a perennial multi-hundred-million dollar spend category for enterprises, and agentic AI is beginning to compress the cost and timeline dramatically. Datafold is positioning itself as the picks-and-shovels layer that makes AI agents reliable for data engineering, which aligns with one of the highest-velocity spending categories in enterprise software today.

---

## 4. Product & Technology

**Core Products**

1. **Migration as a Service:** The company's highest-value offering. Datafold provides AI-powered code translation (legacy SQL/pipeline code to modern platforms) combined with automated data validation, delivered as a managed outcome. Pricing is based on the number of objects (tables, views, pipelines) migrated, with timeline and quality contractually guaranteed. Customer quote: "The Datafold process... is how I'd recommend every migration be done. It's faster, more accurate, and eliminates many sources of human error." -- Data Engineering Manager, CHG Healthcare.

2. **Data Knowledge Graph (DKG):** A context layer for AI agents that captures lineage, business logic, usage patterns, ontology, and organizational knowledge. Exposed via MCP (Model Context Protocol), enabling AI coding agents to understand what data means, not just what it looks like. This is the product's defensible architectural moat -- the DKG accumulates institutional knowledge about a company's data assets over time, creating a network effect within each account.

3. **Data Diff & Monitors via MCP:** Datafold's original technical innovation (data diffing) is now exposed as an MCP tool, enabling AI agents to validate their own output, reconcile data across sources, and debug production issues autonomously.

4. **CI/CD Data Quality Tools:** Automated data testing integrated into deployment pipelines, catching regressions before they reach production.

**Technical Architecture**

Datafold can be deployed in customer VPCs (AWS, GCP, Azure), using the customer's own LLM inference endpoints (including Snowflake Cortex, Databricks Model Serving, or customer-controlled cloud LLMs). This architectural flexibility is critical for enterprise security compliance and significantly de-risks the sales cycle with security-conscious buyers.

---

## 5. Business Model

Datafold likely operates a hybrid revenue model:

1. **Migration Services (Project/Outcome-Based):** One-time or multi-phase engagements priced by scope (number of objects, complexity). High ACV, typically $100K-$1M+ for large migrations. Potentially very high margin if the AI automation ratio is high.

2. **SaaS Platform (Annual Subscription):** The DKG, CI/CD testing, and MCP tool integrations are sold as an ongoing SaaS subscription, creating post-migration recurring revenue. This is the key expansion motion: land with a migration, retain with the platform.

3. **MCP Tooling Distribution:** As agentic coding workflows mature, the MCP integration surface becomes a distribution channel. IDEs and coding agents that adopt Datafold MCP servers create a bottom-up acquisition vector.

The migration-to-platform land-and-expand model is strategically sound: migrations create urgency and budget, while the DKG creates long-term stickiness.

---

## 6. Traction & Milestones

- $20M raised (Series A equivalent, closed November 2021 per VentureBeat)
- Named enterprise customers: Perplexity, Disney, CHG Healthcare -- spanning tech-native, media/entertainment, and healthcare
- Team of 30 -- meaningful scale for a B2B SaaS/services company
- MCP integration positions Datafold on the cutting edge of agentic AI tooling infrastructure
- Active enterprise security and governance positioning indicates late-stage enterprise deals are in flight
- YC Group Partner: Aaron Epstein

The $20M raise was in 2021; no subsequent round has been publicly announced. The current team of 30 five years after a $20M raise suggests either a capital-efficient operation with meaningful ARR, or a company that has needed to be disciplined with burn. Understanding current ARR and revenue trajectory is the primary diligence question.

---

## 7. Competitive Landscape

| Competitor | Category | Differentiation vs. Datafold |
|---|---|---|
| Monte Carlo | Data observability | No migration capability; data quality focused, not agentic |
| Atlan | Data catalog / lineage | Context/lineage play but not migration or agentic tooling |
| dbt Labs | Data transformation | Platform, not automation layer; complementary to Datafold |
| Fivetran / Airbyte | Data integration/ELT | Pipeline ingestion, not transformation migration or validation |
| AI-native startups | General coding agents | No data-specific context graph or validation capability |
| Consulting firms (Accenture, Slalom) | Migration services | Human-intensive, 3-5x the cost and timeline |

Datafold's moat: The combination of the Data Knowledge Graph (accumulated institutional data context), validated data diffing (automated output verification), and MCP-native integration creates a platform that generic coding agents cannot replicate without the same depth of data-specific context. The migration services business creates the initial wedge that seeds the DKG with customer-specific knowledge, making the product increasingly sticky over time.

---

## 8. Team

**Gleb Mezhanskiy -- Co-Founder**

Gleb built data platforms at Autodesk, Lyft, and Phantom Auto -- spanning a large public company, a high-growth marketplace, and an early-stage startup. He has direct, repeated personal experience with the problems Datafold solves: poor data quality, lack of observability, and the manual overhead of data engineering. He built internal tools at these companies before commercializing. This is the canonical YC founder archetype: built it for myself, now selling it to the world.

**Alex Morozov -- Co-Founder**

Limited public information available. Diligence should explore Alex's technical role and contributions to the platform.

**Team of 30** -- A 30-person team with $20M raised over 5 years suggests a lean, disciplined operation. The key question is the distribution of engineering vs. commercial headcount, and whether the current team is sized appropriately for the migration services business.

---

## 9. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Market timing -- migrations are lumpy | Medium | Ongoing SaaS subscription (DKG/testing) smooths revenue; MCP distribution creates inbound |
| LLM commoditization of migration | High | DKG as proprietary context layer is the defensible moat; commodity LLMs without context still fail |
| dbt Labs or Snowflake building native migration tooling | High | Large platforms have attempted this and failed; domain expertise and validation quality are hard to replicate |
| Enterprise sales cycle length | Medium | Migration urgency compresses cycle; outcome-based pricing reduces procurement friction |
| No public ARR data since 2021 round | High | Critical diligence gap; need to understand revenue trajectory |
| Services component margins | Medium | If migration requires heavy human labor despite AI, margins could compress |

---

## 10. Investment Thesis

**Bull Case:** Datafold has built the most defensible position in agentic data engineering: a proprietary context graph (DKG) that makes AI agents reliable for data work, combined with a high-ACV migration services business that funds the platform and seeds the graph. Named customers like Perplexity and Disney validate enterprise demand. The MCP integration positions Datafold as infrastructure for the agentic AI wave sweeping enterprise software. If ARR is $5-15M+ with healthy growth, this is a Series B candidate at strong multiples.

**Bear Case:** The company raised $20M in 2021 and has not publicly disclosed subsequent funding. If ARR is flat or the business is primarily services-heavy with limited SaaS, the unit economics may not support venture-scale returns. The migration market is episodic, and the DKG moat requires ongoing investment to stay ahead of LLM-native tools being built by Snowflake, dbt, and others.

---

## 11. Verdict

**Preliminary Rating: High Interest -- Pursue Diligence**

Datafold has made a sharp and timely strategic pivot from data observability (crowded) to AI-powered migration services and agentic data infrastructure (emerging category with real urgency). The combination of a high-ACV service entry point and a sticky SaaS platform with a network-effect context graph is a compelling architecture. Named enterprise customers across diverse verticals and a team of 30 give this real signal. The primary diligence question -- current ARR and growth trajectory since the 2021 raise -- must be answered before conviction. If ARR is growing, this is a strong follow-on or Series B opportunity.

---

## 10 Questions for the Founders

1. What is Datafold current ARR, and what has the revenue trajectory looked like since the $20M raise in November 2021 -- specifically, what percentage is recurring SaaS versus project-based migration services?

2. How does the migration services business scale -- what is the ratio of human engineering hours to AI-automated work per migration engagement, and how has that ratio changed over the past 12 months?

3. What does the typical Datafold customer journey look like -- do they start with a migration and expand to the DKG platform, or do customers adopt the monitoring/testing tools first?

4. How is the Data Knowledge Graph built for a new customer -- what is the time-to-value, and what does the onboarding process look like for the DKG to become genuinely useful for their AI coding agents?

5. Perplexity and Disney are very different companies. What are the two or three most common use cases among your current customer base, and which segment has the highest retention and expansion rates?

6. How are you thinking about the competitive threat from dbt Labs, Snowflake, or Databricks building native migration and data validation tooling -- and what is your IP or data moat against these platform players?

7. The MCP integration is a forward-looking distribution bet. How many active MCP-connected agent sessions are running against Datafold tooling today, and what does that usage data tell you about where agents are succeeding and failing in data engineering workflows?

8. What does your go-to-market motion look like -- is this primarily outbound enterprise sales, inbound from the developer community, or partnerships with system integrators who run migrations?

9. Gleb, how has the company thesis evolved since YC S20 -- what did you get wrong in the original data reliability framing, and what caused the pivot toward migrations and agentic tooling?

10. What does the next capital raise look like -- what milestones are you targeting, what is the burn rate, and how long does the current runway extend?