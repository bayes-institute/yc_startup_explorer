# Clidey -- VC Analyst Investment Memo

**YC Batch:** P25 (Spring 2025) | **Location:** San Francisco, CA | **Category:** Developer Tools / SaaS / B2B / AI
**Team:** 5 | **Founded:** 2025 | **Website:** https://clidey.com
**Data Confidence:** Medium -- YC profile, founder blog posts, and product documentation available; no public revenue figures, customer traction metrics, or funding details disclosed.

---

## 1. Industry Reality

Enterprise organizations operate across fragmented data landscapes -- CRMs, ERPs, data warehouses, operational databases -- yet business decisions still rely on ad-hoc SQL queries, manually maintained dashboards, and tribal knowledge encoded in spreadsheets. The cost is not infrastructure inefficiency alone; it is decision latency and decision opacity. The global business intelligence and analytics software market exceeds $30B. The deeper opportunity is in the decision layer -- the logic layer between raw data and organizational action -- which remains almost entirely unaddressed by existing tooling. Most tools answer what happened; none enforce what should happen next in a transparent, auditable, self-hosted manner. Clidey is attacking this gap with WhoDB, an open-source, declarative decision platform at the intersection of data modeling, governance, and AI-native operations.

## 2. Why Now

Several converging forces make this the right moment: (1) LLMs have made natural-language interfaces to data credible but have simultaneously made the governance and auditability gap more acute -- enterprises worry about unverifiable AI outputs. (2) The sovereign AI conversation is accelerating in regulated industries, government, and financial services -- there is genuine market pull for self-hosted, air-gappable AI infrastructure. (3) Open-source infrastructure tools (dbt, Airbyte) have primed the developer market to accept infrastructure-as-code approaches to data pipelines. (4) Post-pandemic digitization has created an explosion of operational data that organizations cannot yet act on systematically. (5) Data residency laws (GDPR, India DPDP, China PIPL) are creating structural demand for on-premises AI decision systems in non-US markets.

## 3. What Came Before

Before WhoDB, teams in this space relied on: BI platforms (Tableau, Looker, Power BI) for reporting but not decision enforcement; internal tooling built on Retool or custom React apps for operational workflows; dbt for data transformation with no decision layer on top; and heavy BPM/workflow platforms (Camunda, Appian) designed for process orchestration rather than data-driven decisions. None offered a unified, auditable, real-time decision engine that organizations could self-host, extend in code, and integrate with any LLM provider. The browser-based database UI space was similarly unserved for embedded enterprise use cases, with incumbents like pgAdmin and DBeaver being desktop-only and disconnected from the broader platform context.
## 4. Product Mechanics

WhoDB allows teams to define a data ontology -- core entities (customers, accounts, assets), their relationships, and the rules and objectives governing decisions. The platform continuously ingests operational data, evaluates declared decision logic as data changes, and produces actions, recommendations, or state updates automatically. All outputs are auditable and inspectable. The product is delivered as open-source software deployable via Docker or Kubernetes, including air-gapped environments for classified deployments. WhoDB Agent supports multiple model providers (OpenAI, Anthropic, AWS Bedrock, Google Vertex, Ollama, and any OpenAI-compatible API), making the model layer swappable while keeping data and governance infrastructure on-premises. Separately, Clidey commercializes WhoDB as an embeddable browser-based database UI for third-party B2B SaaS platforms -- demonstrated through a documented integration with a Privileged Access Management company that needed a non-technical-user-friendly database interface embedded inside its own product.

## 5. Key Wedge

The open-source database UI component is the distribution wedge: it solves a concrete, immediate pain (database access UX for non-technical users within enterprise SaaS platforms), builds brand recognition among infrastructure developers, and creates an organic pathway to the broader decision-layer product. The sovereign AI positioning differentiates from cloud-first competitors by addressing a structural buyer need -- organizations in finance, defense, healthcare, and government that cannot send sensitive operational data to external LLM providers. Air-gapped deployment support is rare and creates a durable competitive filter.

## 6. Customer Profile

Primary target: mid-to-large enterprises in regulated industries -- financial services, healthcare, government, defense contractors -- with (a) significant operational data sprawl, (b) requirements for auditability of AI-driven decisions, and (c) data residency or sovereignty constraints. Secondary target: developer-facing B2B SaaS companies that need to embed a database UI into their own platforms. Primary buyer: VP of Engineering, CTO, or Chief Data Officer. Internal champion: data engineering or platform team lead.

## 7. Business Model

Open-core: WhoDB is open source on GitHub; commercial revenue likely flows from enterprise features (advanced access controls, audit logging, air-gapped deployment support, managed hosting), embedded UI licensing for B2B SaaS partners, and potentially professional services for complex integrations. Pricing structure is not publicly disclosed. The open-source foundation creates high distribution velocity at low customer acquisition cost, but requires a deliberate and well-gated commercial conversion strategy to translate community usage into revenue.
## 8. Competitive Landscape

Direct competitors in the decision logic layer: none with identical positioning at this stage. Adjacent competitors include dbt (transformation layer, not decisions), Retool (internal tools builder, not decision logic), Metabase/Looker (BI and reporting, not action generation), Camunda/Appian (BPM, heavier and process-centric), and emerging AI governance tools such as Aporia and Arthur AI (model monitoring rather than decision logic). In the embedded database UI space, incumbents (pgAdmin, DBeaver, TablePlus) are desktop-first and not designed for embedded B2B SaaS deployment. Palantir represents the high-end analog for the sovereign AI decision platform market but targets federal agencies at a price point and complexity level inaccessible to most organizations.

## 9. Expansion Path

Phase 1: Land in regulated enterprise via the sovereign AI and self-hosted positioning, using the embedded database UI as the proof-of-value beachhead. Phase 2: Expand the ontology and decision logic layer into specific verticals -- supply chain decision automation, credit underwriting rules engines, compliance incident management. Phase 3: Build a marketplace of decision templates and integrations to create network effects across the open-source community. Phase 4: Geographic expansion to EU markets (strong data sovereignty demand under GDPR and the EU AI Act) and government markets requiring on-premises AI infrastructure.

## 10. What Is Missing

Several gaps represent meaningful investment risk: (a) No disclosed customer traction, ARR, or pilot data -- the thesis is compelling but commercially unproven. (b) The team of 5 (2 founders) is thin for simultaneously executing open-source community development, enterprise sales, and platform product development. (c) The pivot history is notable -- from cloud IDE to documentation tool (Docucod) to decision platform (WhoDB) in under two years; the current direction must be validated through sustained customer commitment. (d) The monetization pathway from open-source to paid commercial tiers requires disciplined feature gating that has not been publicly articulated. (e) Enterprise sales cycles in regulated industries are typically 12-18 months, making runway management critical at this stage.

## 11. Founder Interview Questions

1. The company has moved from a cloud IDE to a documentation tool (Docucod) to a decision platform (WhoDB) in under two years. What specific customer insight drove each pivot, and what gives you conviction that the current direction is the right long-term bet?
2. You have a documented customer in the PAM space embedding WhoDB as a database UI. How many such embedded platform deployments are live or in active pipeline, and what is the ACV on a typical embedded licensing arrangement?
3. The sovereign AI positioning is compelling, but enterprise sales cycles in regulated industries are notoriously long. How are you managing runway with a team of 5 and YC-stage funding while pursuing customers with 12-18 month sales cycles?
4. WhoDB is open source. Which specific capabilities sit behind the commercial tier, and what is the conversion rate from open-source deployments to paid enterprise licenses today?
5. Hemang's Palantir background is directly relevant -- Palantir is known for deep embedding in customer operations, long implementation cycles, and high switching costs. How does that playbook influence the GTM strategy, and where does it deliberately diverge?
6. The declarative decision logic layer requires customers to invest in defining their entities, relationships, and rules -- a significant onboarding commitment. What is the typical time-to-first-value, and have you observed churn or stalling at this onboarding step?
7. Have you closed any purely commercial (non-embedded) enterprise deals for the WhoDB decision platform itself, and who is the actual signing buyer at those accounts?
8. Support for multiple model providers is a stated differentiator for sovereign AI. Have any customers actually exercised model-switching in production, or does this remain primarily a positioning feature at this stage?
9. Air-gapped deployment for classified environments is a strong and specific claim. Have you deployed in any classified or IL-certified environment, and what does the formal certification path (FedRAMP, IL4, IL5) look like on the roadmap?
10. If Palantir, Databricks, or a major hyperscaler launched a self-hosted decision intelligence layer with comparable open-source foundations tomorrow, what is the durable moat -- open-source community, customer data lock-in, specific vertical depth, or something else?
