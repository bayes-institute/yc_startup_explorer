# AI Market Cartography Report

**Industry:** AI (Artificial Intelligence)
**Company count:** 2,603
**Generated date:** 2026-08-18
**Prior cartography:** 1,310 companies (2026-08-18)
**Expansion:** +1,293 companies from updated YC corpus
**Depth:** L1 / L2 / L3
**Primary axis:** Customer and market locus

---

## Executive Summary

This cartography covers 2,603 YC-backed AI companies and extends the validated 1,310-company taxonomy built in a prior pass. The five-primary structure — Enabling AI, Horizontal Work, Vertical Intelligence, Personal AI, and Embodied AI — is fully preserved. After reviewing the 1,293 additional companies, no case for a new primary segment emerged; the axis of "customer and market locus" continues to produce the sharpest competitive boundaries, the cleanest buyer-persona distinctions, and the most coherent view of data moats and regulatory exposure across the corpus.

The most material structural change introduced by the expanded corpus is the formalization of **Voice & Speech Infrastructure** as a new L3 node within Enabling AI > Build & Orchestrate. Approximately 50 companies are now clearly in the business of selling voice-stack primitives — speech-to-text APIs, text-to-speech synthesis engines, real-time audio processing, and voice agent platforms — to developers and enterprises building voice experiences. In the 1,310-company corpus these companies were spread across several nodes; in the 2,603-company corpus their critical mass and competitive coherence warrant a dedicated leaf segment. A second structural signal is the growth of agent authorization and access-control companies within Enabling AI > Deploy & Control > AI Security, Safety & Governance, a cluster that should be monitored for potential L3 splitting if it reaches 15+ dedicated companies in a future expansion.

The most crowded competitive zones in the 2,603-company corpus are Financial Services AI (~200 companies), Healthcare AI (~255 companies), Revenue and Sales functions (~235 companies across Horizontal Work > Revenue), and Coding / Developer Tools (~160 companies). The sharpest white spaces relative to market opportunity are edge compute infrastructure, consumer robotics, government technology, agricultural AI, and consumer personal-finance AI — all areas where the YC portfolio is thin despite clear addressable markets.

---

## Candidate Axes Analysis

| Axis | Structure | Why It Works | Why It Fails |
|------|-----------|-------------|--------------|
| **Customer and market locus** *(chosen)* | Enabling AI / Horizontal Work / Vertical Intelligence / Personal AI / Embodied AI | Competitive boundaries, buyer personas, deal size, sales motion, and regulatory exposure are all distinct across the five zones. An enabling-layer company competes on developer experience; a vertical AI company competes on domain data and specialist distribution — these never directly compete. | A small number of companies genuinely straddle two zones (e.g., a voice platform that is both infrastructure and a consumer app), requiring a "best home" rule. |
| Infrastructure vs. Application | Infrastructure / Horizontal Application / Vertical Application | Matches classic software-stack thinking and separates builders from users. | Collapses the crucial Horizontal vs. Vertical distinction. A sales AI and a hospital billing AI are both "applications" but face completely different competition, distribution, and regulatory dynamics. Also misses the Consumer / Embodied AI distinction. |
| Modality of AI output | Language / Image / Video / Audio / Code / Multimodal / Robotic Action | Matches model-architecture differences; useful for technology adoption tracking. | Most commercial products use multiple modalities, making classification unstable over time. Does not reflect competitive boundaries (a voice sales agent and a voice infrastructure API share the audio modality but compete in completely different markets). |
| Deployment model | API / SaaS / On-Premise / Embedded | Reflects pricing, security, and enterprise vs. SMB procurement distinctions. | Deployment model is a product decision, not a market boundary. The same market (e.g., legal AI) contains SaaS, API, and on-premise players competing directly with each other. |
| B2B vs. Consumer | B2B Enterprise / B2B SMB / B2C | Cleanly reflects sales motion and unit economics. | Too coarse; merges enabling infrastructure (sold to AI engineers) with vertical SaaS (sold to hospital CFOs) and horizontal SaaS (sold to CMOs) — all B2B but facing entirely different markets. |

---

## Taxonomy

### Primary Axis Rationale

The chosen axis — **Customer and market locus** — won over the alternatives because it produces segments where:
1. **Competitive boundaries are real.** Companies within the same L3 mostly compete with each other, not with companies in adjacent L3s.
2. **Buyer personas are distinct.** An AI engineer buying inference infrastructure, a CMO buying a marketing AI, a hospital CFO buying revenue-cycle AI, and a consumer downloading a tutoring app are four entirely different buyers with different procurement processes, willingness to pay, and switching costs.
3. **Data moats are category-specific.** Financial-services AI is moated by regulated data access and audit trails; clinical AI by EHR integration and clinician trust; enabling AI by developer adoption and model performance benchmarks.
4. **Regulatory exposure differs.** HIPAA, SOC 2, FedRAMP, financial regulations, and consumer data protection laws all cut differently across the five primaries.

---

### L1: Enabling AI
**Estimated companies: ~471 (18% of corpus)**

**Definition:** Products bought to create, train, connect, deploy, evaluate, secure, or operate AI systems. The direct customer is an AI builder — a developer, data scientist, ML engineer, or AI product team.

**Boundary in:** Infrastructure, platforms, tooling, and services whose value proposition is building or running AI rather than using AI for a business outcome.

**Boundary out:** AI-powered applications that use enabling-layer tools but whose primary value is a business outcome (belongs in Horizontal Work, Vertical Intelligence, Personal AI, or Embodied AI).

**Fuzzy edge:** Products like low-code AI platforms or AI app-builder tools straddle Build & Orchestrate and Horizontal Work. Classification goes to Enabling AI if the primary buyer is a developer/engineer; to Horizontal Work if the primary buyer is a business user with no technical background.

---

#### L2: Compute & Silicon (~35 companies)

Hardware, cloud resources, and distributed systems that provide raw computational capacity for AI training and inference.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| AI Accelerators & Semiconductors | Custom chips, accelerators, interconnects, and silicon design tools purpose-built for AI workloads. | ~12 |
| Cloud, GPU & Distributed Compute | Cloud platforms, GPU marketplaces, schedulers, and distributed systems for scalable AI training and inference. | ~18 |
| Edge & Specialized Compute | On-device and workload-specific AI compute for low-latency or resource-constrained environments. | ~5 |

---

#### L2: Models & Training (~75 companies)

Companies whose core product is a model itself (sold as API or license) or tooling that adapts, optimizes, and improves models.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Foundation & Domain Models | General-purpose or domain-native model providers whose model is the primary commercial product. | ~30 |
| Training, Fine-tuning & Optimization | Tooling and services for training from scratch, fine-tuning, compression, quantization, and adaptation. | ~30 |
| AI Research & Reasoning Systems | Research labs and systems advancing model reasoning, learning, planning, and autonomous cognition. | ~15 |

---

#### L2: Data & Context (~85 companies)

Platforms and services that create, manage, store, and retrieve the data and contextual knowledge that AI systems need to learn and operate.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Data Acquisition & Labeling | Human-in-the-loop or automated data sourcing, annotation, preference collection, and RLHF-grade feedback pipelines. | ~20 |
| Synthetic & Multimodal Data | Generated or transformed datasets — synthetic text, images, video, sensor data — for model development and testing. | ~22 |
| Retrieval, Memory & Knowledge | Vector stores, RAG pipelines, memory layers, knowledge graphs, and search infrastructure grounding AI responses. | ~25 |
| Data Pipelines & Transformation | ETL, data integration, feature engineering, and data-operations tooling for AI workloads. | ~18 |

---

#### L2: Build & Orchestrate (~185 companies)

Frameworks, runtimes, APIs, and execution environments that developers use to create, compose, and run AI applications and agents.

| L3 | Definition | Est. Count | Notes |
|----|-----------|------------|-------|
| Agent Frameworks & Orchestration | Frameworks, runtimes, protocols (including MCP), and multi-agent orchestration systems. | ~55 | Grew from ~27 in 1,310-company corpus; now one of the denser L3s. |
| AI App Builders & APIs | SDKs, APIs, low-code/no-code environments, and component libraries for building AI-powered applications. | ~55 | Remains the largest Build & Orchestrate segment. |
| Browser & Computer-Use Infrastructure | Execution environments and interface layers for AI agents operating software, websites, and desktop applications. | ~25 | Steady growth with expansion of computer-use capabilities. |
| **Voice & Speech Infrastructure** | Platforms, APIs, and models for STT, TTS, real-time audio processing, and voice agent development. | **~50** | **NEW L3 added in this expansion.** See evolution note below. |

**Evolution note — Voice & Speech Infrastructure (new L3):**
The 1,310-company corpus had voice-layer companies distributed across AI App Builders, Agent Frameworks, and various vertical segments. The expanded corpus reveals ~50 companies whose primary product is voice-stack infrastructure sold to developers: speech-to-text APIs (AssemblyAI), text-to-speech synthesis (Miso Labs, Lyrebird, Uberduck), voice agent platforms (PlayAI, Vocode, Vogent, Dialogus, Samora AI), on-prem voice models (Kugelaudio), voice hardware (Button Computer), and audio data specifically for AI labs (David AI, Panels, Specific Labs). These companies compete with each other and with the voice APIs of large model providers (OpenAI Realtime API, Google Cloud TTS). They do not compete with downstream voice applications (e.g., AI-powered sales dialers belong in Horizontal Work > Revenue > Sales & Prospecting). The critical mass and competitive coherence warrant a dedicated leaf.

---

#### L2: Deploy & Control (~91 companies)

Tools and services that take AI systems into production and maintain quality, reliability, cost, and safety once deployed.

| L3 | Definition | Est. Count | Notes |
|----|-----------|------------|-------|
| Inference, Serving & MLOps | Model deployment, serving infrastructure, scaling, caching, and production ML operations. | ~20 | |
| Evaluation, Observability & FinOps | LLM evaluation, quality testing, tracing, monitoring, benchmarking, and cost management. | ~50 | Largest and fastest-growing Deploy & Control segment. |
| AI Security, Safety & Governance | AI-specific security, red teaming, guardrails, policy enforcement, agent authorization, access control, and compliance. | ~21 | Scope expanded to explicitly include agent authorization and access control (e.g., Multifactor, Clawvisor, Wato). Monitor for potential L3 split at 15+ dedicated agent-security companies. |

---

### L1: Horizontal Work
**Estimated companies: ~808 (31% of corpus)**

**Definition:** Cross-industry software that improves a broadly shared business function or knowledge workflow using AI. The buyer is a functional leader or knowledge worker — not an AI engineer, and not an industry specialist.

**Boundary in:** AI tools sold to roles that exist in most companies — sales, marketing, legal, finance, HR, IT, operations — where the core value is workflow acceleration, not industry-specific knowledge.

**Boundary out:** Tools requiring deep industry-specific data, regulatory knowledge, or specialist distribution (Vertical Intelligence). Tools for AI builders (Enabling AI). Consumer tools (Personal AI).

**Fuzzy edge:** Vertical applications of horizontal functions (e.g., healthcare billing AI). Classification goes to Vertical Intelligence if the product would lose most of its value outside the target industry.

---

#### L2: Software Engineering & IT (~160 companies)

AI tools for software developers, QA engineers, security teams, DevOps, and IT operations.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Coding, Build & Documentation | AI code generation, developer copilots, code understanding, automated documentation, and software-development acceleration. | ~75 |
| Testing, Quality & App Security | AI-powered software QA, test generation, code review, vulnerability scanning, and application security. | ~55 |
| DevOps, SRE & IT Operations | AI for incident response, on-call automation, cloud operations, IT support, and infrastructure reliability. | ~30 |

---

#### L2: Revenue (~235 companies)

AI tools for the commercial engine — finding, winning, and retaining customers across sales, marketing, and support.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Sales & Prospecting | AI for lead generation, prospect research, outbound outreach, SDR automation, CRM enrichment, and deal execution. | ~95 |
| Marketing, Advertising & Growth | AI for campaign creation and management, SEO/GEO optimization, advertising creative, and growth analytics. | ~80 |
| Customer Support & Success | AI for contact-center automation, helpdesk triage, onboarding, churn prevention, and customer health scoring. | ~60 |

**Note on voice sales agents:** AI-powered outbound voice dialers and inbound support bots (e.g., Avoca, Acrely, Struct, Telli, Atlog) are classified in Sales & Prospecting or Customer Support respectively, not in Voice & Speech Infrastructure. The distinguishing test: if the company sells the voice application to an end-user business, it belongs here; if it sells the voice infrastructure to a developer, it belongs in Enabling AI > Build & Orchestrate > Voice & Speech Infrastructure.

---

#### L2: Knowledge & Creation (~175 companies)

AI tools for knowledge workers who need to find, synthesize, and produce information.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Search, Research & Analytics | Enterprise search, AI research assistants, business intelligence, competitive intelligence, and decision support. | ~70 |
| Meetings, Documents & Collaboration | AI for meeting transcription/summarization, document creation, inbox management, and team communication. | ~70 |
| Content, Design & Media Production | Professional-grade AI for marketing content, design assets, audio, images, and video for business use. | ~35 |

---

#### L2: Business Operations (~238 companies)

AI for back-office and administrative functions — finance, legal, HR, and cross-functional workflow automation.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Finance, Accounting & Procurement | AI for corporate finance, AP/AR, accounting, spend management, and procurement workflows. | ~55 |
| Legal, Compliance & Risk | AI for legal work, contract review/drafting, regulatory compliance, audit, and enterprise risk management. | ~65 |
| HR, Recruiting & Workforce | AI for talent acquisition, candidate screening, people operations, and workforce planning. | ~40 |
| General Workflow & Back Office | Cross-functional workflow automation, RPA, and administrative process AI spanning multiple functions. | ~60 |
| Enterprise Agents & AI Coworkers | Broad-purpose AI digital workers designed to handle multiple enterprise functions autonomously. | ~18 |

---

### L1: Vertical Intelligence
**Estimated companies: ~975 (37% of corpus) — largest primary**

**Definition:** AI products whose primary value derives from deep integration with the workflows, data, regulations, and distribution channels of a specific industry. The buyer is a domain professional, not a generic functional leader.

**Boundary in:** Products that would lose most of their value outside the target industry; products requiring industry-specific datasets, regulatory credentials, or specialist sales motion.

**Boundary out:** AI tools bought by generic roles (legal, HR, finance) that work equally well across industries (those belong in Horizontal Work).

---

#### L2: Healthcare Delivery (~185 companies)

AI for clinicians, care teams, hospitals, and health systems delivering direct patient care.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Clinical Care, Diagnostics & Documentation | Clinical decision support, medical imaging AI, diagnostic assistance, and ambient/EHR-integrated documentation. | ~95 |
| Administration, RCM & Patient Access | AI for scheduling, patient intake, prior authorization, medical billing, and revenue cycle management. | ~90 |

---

#### L2: Life Sciences (~70 companies)

AI for pharmaceutical, biotech, and research organizations advancing therapeutic discovery and laboratory science.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Drug Discovery & Biological R&D | AI for therapeutic discovery, protein structure prediction, genomics, molecular design, and computational biology. | ~42 |
| Labs, Trials & Biomanufacturing | AI for laboratory operations, clinical trial management, biomanufacturing, and life-science quality systems. | ~28 |

---

#### L2: Financial Services & Insurance (~200 companies)

AI for banks, lenders, insurers, asset managers, and other regulated financial institutions.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Banking, Lending, Payments & Investing | AI for core banking, credit underwriting, payments, wealth management, trading, debt collection, and capital-markets workflows. | ~105 |
| Insurance Distribution & Operations | AI for insurance underwriting, brokerage, policy administration, claims processing, and insurance-specific customer operations. | ~55 |
| Fraud, Identity & Financial Compliance | AI for AML, KYC, fraud detection, identity verification, and regulated financial controls. | ~40 |

---

#### L2: Industrial & Natural World (~95 companies)

AI for physical production industries — manufacturing, energy, agriculture — and for materials science.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Manufacturing, Quality & Maintenance | AI for production planning, process control, visual inspection, predictive maintenance, and factory operations. | ~30 |
| Energy, Climate & Utilities | AI for energy systems optimization, grid management, climate intelligence, emissions tracking, and utility operations. | ~35 |
| Agriculture & Food Systems | AI for crop management, farm operations, livestock monitoring, and food-supply chain intelligence. | ~15 |
| Materials & Scientific Engineering | AI for materials discovery, simulation-driven engineering design, and scientific R&D outside of biology. | ~15 |

---

#### L2: Built World (~95 companies)

AI for the planning, construction, and management of physical built assets.

| L3 | Definition | Est. Count | Notes |
|----|-----------|------------|-------|
| Construction & Field Operations | AI for construction estimating, project management, jobsite operations, permitting, and field-service coordination. | ~55 | Nearly tripled from prior corpus; one of the fastest-growing vertical L3s. |
| Real Estate, Architecture & Property | AI for property transactions, management, architectural design, building intelligence, and land-use analysis. | ~40 | |

---

#### L2: Movement & Commerce (~130 companies)

AI for the physical and digital movement of goods, vehicles, and commerce.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Logistics, Supply Chain & Fleet | AI for freight brokerage, warehousing, fleet routing, supply-chain visibility, and last-mile delivery operations. | ~45 |
| Automotive & Mobility Services | AI for automotive retail, vehicle service, dealership operations, and mobility-as-a-service workflows (excluding autonomous machines). | ~15 |
| Retail & E-commerce Operations | AI for merchandising, pricing, catalog management, marketplace operations, and in-store and online retail intelligence. | ~45 |
| Restaurants, Hospitality & Travel | AI for restaurant management, hotel operations, hospitality workflows, and travel booking and planning. | ~25 |

---

#### L2: Public Sector (~45 companies)

AI for government agencies, defense organizations, aerospace programs, and public-safety bodies.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Government & Public Administration | AI for civic services, permitting, benefits administration, public records, and government operations. | ~22 |
| Defense, Aerospace & Public Safety | AI for defense mission software, intelligence analysis, space operations, emergency response, and law enforcement. | ~23 |

---

#### L2: Education & Training (~95 companies)

AI for institutions, educators, and employers delivering learning — from K-12 classrooms to professional upskilling.

| L3 | Definition | Est. Count | Notes |
|----|-----------|------------|-------|
| Institutional Learning & Teaching | AI for schools, universities, and teachers — curriculum design, student assessment, and institutional learning management. | ~60 | Segment more than tripled from prior corpus (~19 → ~60); fastest-growing in Education. |
| Workforce & Skills Training | AI for employer-led training programs, skill assessment, coaching, and simulation for professional development. | ~35 | |

---

#### L2: Media & Entertainment (~60 companies)

AI for the commercial media and entertainment industries.

| L3 | Definition | Est. Count |
|----|-----------|------------|
| Media, Creator & Entertainment Operations | AI for professional media production, content distribution, rights management, and creator monetization. | ~38 |
| Gaming & Sports Industry Tools | AI for game development studios, esports operations, and professional sports analytics. | ~22 |

---

### L1: Personal AI
**Estimated companies: ~217 (8% of corpus)**

**Definition:** AI products whose primary value is adopted and experienced by an individual consumer or prosumer in their personal life — not their professional role in an organization.

**Boundary in:** Consumer-facing applications where the end-user pays directly or is the primary beneficiary; tools marketed to individuals rather than companies.

**Boundary out:** Professional tools used by individual employees (Horizontal Work or Vertical Intelligence). Business productivity tools with individual licenses but enterprise distribution.

| L2 | L3 | Est. Count |
|----|-----|------------|
| Assist & Discover | Personal Assistants & Search | ~25 |
| Create & Produce | Personal Creation & Productivity | ~45 |
| Learn & Advance | Learning, Tutoring & Career | ~50 |
| Health & Wellbeing | Personal Health, Fitness & Wellness | ~35 |
| Relate & Belong | Social, Companionship & Communication | ~25 |
| Play & Experience | Games & Entertainment | ~25 |
| Manage Life | Personal Finance, Shopping & Home | ~12 |

---

### L1: Embodied AI
**Estimated companies: ~90 (3.5% of corpus)**

**Definition:** AI whose core product value requires sensing, deciding, or acting in the physical world through a machine — robots, drones, autonomous vehicles, and AI-native physical hardware.

**Boundary in:** Products where the physical hardware and its AI autonomy are inseparable from the value proposition; companies that must manufacture or certify physical machines.

**Boundary out:** Software used to manage physical assets (fleet management belongs in Vertical Intelligence > Movement & Commerce). Simulation software without a physical product (Enabling AI > Data & Context).

| L2 | L3 | Est. Count |
|----|-----|------------|
| Robotics Platforms | General Robotics & Enabling Hardware | ~15 |
| Industrial Autonomy | Industrial, Warehouse & Field Robots | ~30 |
| Autonomous Mobility | Vehicles, Drones & Navigation | ~20 |
| Medical & Care Robotics | Medical, Surgical & Care Robots | ~8 |
| Defense & Space Autonomy | Defense, Aerospace & Space Systems | ~10 |
| Consumer Robotics | Home & Consumer Robots | ~7 |

---

## Density Analysis

### Crowded Areas (most competitive, high founder entry)

| Segment Path | Est. Count | Competitive Signal |
|-------------|------------|-------------------|
| Vertical Intelligence > Financial Services > Banking, Lending, Payments & Investing | ~105 | Extreme competition; differentiation requires proprietary data or regulatory moat |
| Horizontal Work > Revenue > Sales & Prospecting | ~95 | AI SDR and outbound automation is deeply crowded; consolidation expected |
| Vertical Intelligence > Healthcare Delivery > Clinical Care, Diagnostics & Documentation | ~95 | High competition but also high switching costs; EHR integration is a durable moat |
| Vertical Intelligence > Healthcare Delivery > Administration, RCM & Patient Access | ~90 | RCM automation is intensely contested; payers control key leverage points |
| Horizontal Work > Revenue > Marketing, Advertising & Growth | ~80 | Commoditization risk is high; best-positioned companies own creative-performance data loops |
| Horizontal Work > Software Engineering & IT > Coding, Build & Documentation | ~75 | GitHub Copilot and cursor define the market; startups must specialize by language, domain, or persona |
| Horizontal Work > Knowledge & Creation > Search, Research & Analytics | ~70 | Enterprise knowledge-management AI is crowded but buyers are still searching for the right solution |
| Horizontal Work > Knowledge & Creation > Meetings, Documents & Collaboration | ~70 | Several clear market leaders have emerged; smaller entrants are consolidating into adjacent functions |
| Enabling AI > Build & Orchestrate > Voice & Speech Infrastructure | ~50 | New and rapidly growing; large model providers are the primary competitive threat |
| Enabling AI > Deploy & Control > Evaluation, Observability & FinOps | ~50 | Competitive; buyers are sophisticated but the segment lacks a dominant player |

### White Spaces (underrepresented relative to market opportunity)

| Segment Path | Est. Count | Opportunity Signal |
|-------------|------------|-------------------|
| Enabling AI > Compute & Silicon > Edge & Specialized Compute | ~5 | On-device AI is a structural shift; YC portfolio is thin on edge inference companies |
| Embodied AI > Medical & Care Robotics | ~8 | Surgical robots and rehabilitation exoskeletons are high-value; capital intensity limits YC-stage entry |
| Embodied AI > Consumer Robotics | ~7 | Home robotics has clear consumer demand (driven by humanoid announcements) but YC has few entrants |
| Vertical Intelligence > Public Sector > Government & Public Administration | ~22 | Vast government IT addressable market; procurement friction keeps startup count low |
| Vertical Intelligence > Movement & Commerce > Automotive & Mobility Services | ~15 | Car dealership and mobility-as-a-service AI is underpenetrated despite large TAM |
| Vertical Intelligence > Industrial & Natural World > Agriculture & Food Systems | ~15 | Agricultural economy is large globally; YC portfolio has few precision-agriculture AI companies |
| Vertical Intelligence > Industrial & Natural World > Materials & Scientific Engineering | ~15 | Materials AI and simulation-driven engineering have deep applicability but are underexplored |
| Personal AI > Manage Life > Personal Finance, Shopping & Home | ~12 | Consumer finance AI remains sparse; regulatory and trust barriers partly explain the gap |
| Vertical Intelligence > Media & Entertainment > Gaming & Sports Industry Tools | ~22 | Professional sports and game-studio AI is underdeveloped relative to the size of these industries |

---

## Market Synthesis

The 2,603-company AI corpus confirms the five-primary market structure is durable and complete. Competitive boundaries, buyer personas, and distribution dynamics remain sharply distinct across Enabling AI, Horizontal Work, Vertical Intelligence, Personal AI, and Embodied AI, and no cluster of new companies makes a compelling case for a sixth primary. The most significant structural signal from the expanded corpus is the emergence of Voice & Speech Infrastructure as a distinct supply layer — approximately 50 companies are now clearly in the business of selling voice-stack primitives to developers, large enough to warrant a dedicated L3 within Enabling AI > Build & Orchestrate.

The second structural signal is that **agentic systems have become the dominant product archetype across all five primaries** — agent frameworks in Enabling AI, enterprise AI coworkers in Horizontal Work, autonomous vertical agents in healthcare and financial services, personal AI assistants, and increasingly capable physical robots in Embodied AI. This is an architectural shift within existing segments rather than a new primary axis; agentic companies are classified by their customer and market locus, not by their agentic architecture.

Vertical Intelligence remains the most crowded zone (~975 companies, 37% of corpus), reflecting that most near-term AI monetization happens through deep integration with specific industry workflows — where the combination of proprietary data access, regulatory standing, and specialist distribution creates durable competitive positions that horizontal or enabling-layer companies cannot easily replicate. The structurally underinvested areas — edge compute, consumer robotics, government technology, agricultural AI — represent the clearest long-term opportunities for the next wave of AI company formation.
