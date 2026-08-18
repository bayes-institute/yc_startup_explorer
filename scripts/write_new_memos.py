import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

memos = {}

# ── FAZESHIFT ─────────────────────────────────────────────────────────────────
memos["fazeshift"] = """# Investment Memo: Fazeshift

**Batch:** YC S24 | **Status:** Active | **Location:** San Francisco, CA | **Team:** 8
**Total Raised:** ~$21M ($4M seed Jan 2025; $17M Series A May 2026)
**YC Partner:** Garry Tan
**Memo Date:** August 2026

---

## 1. Company Overview

Fazeshift is an AI-native Accounts Receivable (AR) automation platform that replaces fragmented, manual finance workflows with a coordinated suite of AI agents. Where legacy AR processes required teams of people working across disconnected systems, Fazeshift orchestrates the full order-to-cash cycle through eight specialized agents: Cash Application, Collections, Contract Review, Billing, Payment Portal, Credit, Payment Dispute, and Onboarding. Founded in 2023 by two HBS MBAs who experienced AR pain firsthand running a prior startup, the company joined YC S24 and has raised $21M in under two years -- a strong signal of enterprise traction.

---

## 2. Problem

Accounts Receivable is one of the most operationally painful processes in any B2B company. Finance teams reconcile payments across incompatible platforms -- QuickBooks, Stripe, NetSuite, Salesforce, HubSpot, DocuSign -- manually matching remittance data to open invoices, chasing late payers, reviewing contract billing terms, disputing incorrect charges, and managing credit exposure. Each step is labor-intensive, error-prone, and disconnected from the others. The result: extended Days Sales Outstanding (DSO), revenue leakage from billing errors, and AR departments that scale headcount rather than software.

The problem is ubiquitous -- every B2B company that invoices customers has this pain -- but has historically resisted full automation because it requires reading unstructured documents and exercising judgment that rule-based systems could not handle. LLMs change this calculus.

---

## 3. Solution

Fazeshift deploys LLM-powered agents across eight AR workflows:

- **Cash Application Agent:** Matches incoming payments to open invoices with 99% claimed accuracy, handling all payment types and parent-child account hierarchies.
- **Collections Agent:** Automates personalized outreach, optimizes contact timing, and escalates to human review only when judgment is required.
- **Contract Review Agent:** Extracts billing milestones, payment terms, and compliance requirements from contracts to prevent invoicing errors and revenue leakage.
- **Billing Agent + Payment Portal:** Automates invoice generation and provides a self-serve payment interface.
- **Credit Agent:** Automates credit risk assessment and limit management.
- **Payment Dispute Agent + Onboarding Agent:** Handle exception workflows end-to-end.

The platform is SOC 1 and 2 Type II certified, GDPR compliant, and supports SSO and enterprise-level permission controls.

---

## 4. Market Size

The global AR automation software market is estimated at $3-4B growing at 12-14% CAGR, projected to reach $7-9B by 2030. The broader order-to-cash automation opportunity -- including contract review, credit management, and dispute resolution -- extends this to $15-20B. The ICP appears to be mid-market to enterprise businesses with $50M+ in revenue and material invoice volumes; there are an estimated 200,000+ such companies in the US alone.

---

## 5. Business Model

Enterprise SaaS with pricing likely structured around invoice volume or a platform fee plus consumption model. The modular eight-agent architecture enables land-and-expand: customers start with the highest-pain workflow (typically cash application or collections) and expand to the full suite, increasing ACV naturally over time. SOC compliance signals selling into procurement-rigorous environments with deal sizes that justify the sales investment.

---

## 6. Traction

The fundraising trajectory is the key traction signal: $4M seed in January 2025, followed by a $17M Series A in May 2026 -- roughly 18 months apart. This pace implies meaningful ARR growth between rounds. SOC 1 and 2 Type II compliance signals live enterprise deployments with real audit obligations. Customer testimonials are visible on the product site. The company has grown to 8 people from a standing start in 2023. Series A coverage in fintech media signals institutional co-investors alongside YC.

---

## 7. Team

**Caitlin Leksana (CEO):** HBS MBA; BCG consultant advising tech companies on product, operations, and pricing strategy; prior CEO of a B2B crypto marketing automation startup selling to global enterprises (Square Enix, dYdX, founder of Marvel Studios). She has personal, direct experience with the AR pain Fazeshift solves.

**Timmy Galvin (CTO):** Two CS degrees from MIT; HBS MBA; seven years as a US Navy nuclear submarine officer; taught cybersecurity at the US Naval Academy; holds a software patent for data algorithms; prior fintech startup using AI to automate bank operations. The combination of rigorous engineering, operational discipline, and fintech AI experience is unusually strong at this stage.

The founders met at HBS and co-founded a startup together before Fazeshift, de-risking the co-founder relationship. Caitlin owns enterprise sales and GTM; Timmy owns core technical infrastructure and AI systems.

---

## 8. Competitive Landscape

Established players include **HighRadius** ($600M+ raised, ~$1B ARR, enterprise ERP-native), **Billtrust** (public via SPAC, now private), **Versapay** (mid-market), **YayPay** (acquired by Quadient), and **Tesorio** (YC-backed, collections focus). Fazeshift differentiates on: (1) LLM-native architecture versus rule-based legacy systems; (2) full-suite coverage versus point solutions; (3) a modern integration layer avoiding expensive custom ERP development. The central risk is that HighRadius builds equivalent LLM capabilities with its existing distribution and capital. Oracle, SAP, and NetSuite are also adding AI-native AR to their finance suites.

---

## 9. Go-to-Market Strategy

Direct enterprise sales targeting CFOs and AR Directors at mid-market companies ($50M-$1B revenue). The eight discrete agents allow departmental champions to build business cases around specific pain points before full-suite expansion. The Garry Tan and YC network likely opens doors to portfolio company customers as early reference clients. Content and SEO around AR automation terms supplement the outbound motion.

---

## 10. Key Risks

1. **Incumbent response:** HighRadius has enterprise relationships, capital, and motivation to build LLM-native AR. The window for Fazeshift to build switching costs may be 18-24 months.
2. **Integration complexity:** Every enterprise has a unique ERP configuration. Production-grade integrations with NetSuite, SAP, and Oracle are expensive to build and maintain.
3. **Trust and change management:** Finance teams are risk-averse. Convincing a CFO to hand AR workflows to an AI requires robust fallback mechanisms and clear audit trails.
4. **Long sales cycles:** Enterprise AR deals involve finance, IT, legal, and procurement -- cycles of 6-12 months constrain deal velocity.
5. **ERP vendor encroachment:** Oracle Fusion, SAP S/4HANA, and NetSuite are adding AI-native AR capabilities that could crowd out the integration wedge for customers in those ecosystems.

---

## 11. Investment Thesis

Fazeshift is a compelling Series A-stage bet on AI-native AR automation. The founders have genuine domain pain, technical depth (Timmy's MIT and fintech AI background is rare at this stage), and demonstrated execution (raised $21M, achieved SOC compliance, built to 8 people in under three years). The full-suite agent approach is architecturally correct -- AR is a connected workflow, not a collection of isolated tasks -- and LLMs genuinely unlock automation that rule-based systems could never achieve.

The primary uncertainty is competitive timing: can Fazeshift build sufficient switching costs before HighRadius or ERP vendors respond in earnest? The $17M Series A gives the company capital to move fast. The next 18 months of enterprise wins will be determinative.

---

## 10 Questions for the Founders

1. **Revenue and ARR:** What is current ARR, net revenue retention, and average ACV? What specific metrics drove the Series A at the valuation achieved?

2. **Cash application accuracy:** The 99% accuracy claim is striking -- what constitutes an exception, what does the human-in-the-loop workflow look like, and what is the actual error rate in live production?

3. **Integration depth:** Which ERPs are in production today, what is the typical implementation timeline, and have you encountered any ERP configurations that defeated your integration layer?

4. **Competitive displacement:** Have you won deals against HighRadius or Billtrust? What was the deciding factor, and how long did those sales cycles take?

5. **Agent reliability in production:** How do you ensure agent outputs in financial contexts are auditable and reversible? What is your process when an agent makes a material mistake?

6. **ERP vendor risk:** Oracle, SAP, and NetSuite are building AI-native AR features. Has this appeared in competitive conversations, and how do you think about displacement risk over three to five years?

7. **Land-and-expand dynamics:** Which agent do customers typically buy first, and what is the time-to-second-agent? What is the ACV ceiling for a fully deployed customer?

8. **Collections compliance:** FDCPA obligations and customer relationship sensitivity are real. How do you handle compliance guardrails in the AI outreach layer, and have you seen enterprise hesitation around AI-driven collections?

9. **Series A use of funds:** What specific milestones are you targeting with the $17M, and what does the Series B look like in terms of revenue threshold and timeline?

10. **Prior startup context:** The prior B2B marketing automation venture brought you to the AR problem -- how did that company end, and what did you learn from it that directly shaped how you built Fazeshift differently?
"""

# ── FEATHER-2 ─────────────────────────────────────────────────────────────────
memos["feather-2"] = """# Investment Memo: Feather

**Batch:** YC S22 | **Status:** Active | **Location:** Seattle, WA | **Team:** 8
**Total Raised:** Undisclosed (YC + angel)
**YC Partner:** Not listed
**Memo Date:** August 2026

---

## 1. Company Overview

Feather (YC S22) is an enterprise voice and AI agent platform -- "the operating system for AI agents" -- that enables businesses to deploy production-ready AI agents across customer experience, IT, sales, and legal functions. The platform, which evolves under the brand name "Amani" on its product pages, provides three integrated layers: Build (agents, knowledge bases, actions), Operate (live deployment, routing, human handoffs), and Improve (analytics, simulations, tracing) -- plus a Govern layer for compliance and audit. Founded in 2022 by two engineers with deep voice platform experience, Feather was highlighted among TechCrunch's 11 favorite YC S22 companies and has spent four years iterating toward an enterprise-grade AI agent operating system.

---

## 2. Problem

Contact centers, IT help desks, and sales teams operate at massive scale but remain dominated by human labor and rigid rule-based IVR or scripted chatbot systems. These systems cannot handle conversational nuance and require expensive human escalations. Despite widespread AI experimentation, production deployment of AI agents is blocked by four persistent obstacles: unreliable call quality at scale, poor integration with enterprise systems, insufficient governance and audit trails for regulated environments, and the absence of continuous improvement tooling that allows agents to get better over time.

---

## 3. Solution

Feather provides a four-layer AI agent platform:

- **Build layer:** Configure agents with guidebooks (instructions), grounded knowledge bases, and actions (API integrations). An Agent SDK enables code-level customization.
- **Operate layer:** Deploy agents live across voice, chat, and digital channels; route work intelligently; and hand off to humans when needed.
- **Improve layer:** Analytics dashboards, blindspot detection, simulation testing, and full conversation traces enable systematic agent improvement.
- **Govern layer:** Policy enforcement, role-based access control, audit trails, and compliance tooling for regulated industries.

The platform serves CX, IT, Sales, and Legal functions across financial services, logistics, travel and hospitality, healthcare, home services, and retail. Co-founder Aahan Sawhney's prior experience building Outreach's voice platform at 1.2 million calls per month is directly applied to the production reliability and scale infrastructure.

---

## 4. Market Size

The contact center AI market is projected to reach $20-25B by 2028. The broader enterprise AI agent market is $50B+. The global BPO market -- which AI agents directly threaten -- is estimated at $250B. Feather is positioned as platform-layer infrastructure, which could command a disproportionate share of the value stack if it becomes the de facto deployment OS for enterprise AI agents.

---

## 5. Business Model

Likely consumption-based SaaS (per call or per minute handled) combined with a platform access fee, consistent with voice AI infrastructure companies. Enterprise agreements with tiered capacity commitments are typical in this segment. The "unlimited scale" product feature suggests capacity-based enterprise licensing. The governance and compliance layer may be priced separately as an enterprise add-on for regulated industries.

---

## 6. Traction

Feather was one of 11 TechCrunch-highlighted favorites from YC S22 -- a meaningful early signal. The company has 1 active job posting (lean for a four-year-old company). The product has evolved substantially since 2022: from a voice-first calling tool to a multi-channel AI agent operating system with a distinct product brand (Amani). The blog covers enterprise AI deployment topics (BPO vs. AI agents, SLA compliance, CCaaS, average handling time), signaling active content marketing to enterprise buyers. No public revenue metrics are available, which is a meaningful information gap at the S22 vintage.

---

## 7. Team

**Aahan Sawhney (Co-Founder):** Goldman Sachs equities derivatives trading desk; Staff Engineer at Outreach.io where he led the Voice Platform team responsible for 1.2 million calls per month; CS and Finance from UT Dallas. His Outreach experience is directly relevant -- he has built and operated production voice infrastructure at enterprise scale.

**Saurabh Jain (Co-Founder):** Ex-FAANG software engineer; USC graduate. The bio is sparse, but the FAANG engineering background suggests strong product engineering capabilities.

The team of 8 after four years of operation is notably lean, which could reflect either deliberate capital efficiency or challenges with growth velocity.

---

## 8. Competitive Landscape

The enterprise voice and AI agent platform space is intensely competitive. Voice AI specialists include **Bland.ai**, **Retell AI**, **Vapi**, and **Parloa**. Higher-end enterprise competitors include **Sierra AI** (co-founded by Bret Taylor, raised $175M), **Cognigy**, and **Kore.ai**. Infrastructure players like **Twilio** have direct distribution to enterprises. CCaaS incumbents (**Genesys**, **Five9**, **NICE**) are adding AI agent capabilities to their existing platforms. Feather differentiates on: the completeness of the Build-Operate-Improve-Govern loop; enterprise governance depth; and multi-function coverage beyond CX alone.

---

## 9. Go-to-Market Strategy

Platform and horizontal approach targeting enterprises across multiple industries. The "from pilot to production" messaging suggests Feather sells to organizations that have attempted AI agent pilots but struggle to scale them into production. The multi-industry coverage (financial services, logistics, travel, healthcare, home services, retail) implies a platform sale rather than a vertical-specific solution, though a tighter vertical wedge may be needed to win efficiently against specialists.

---

## 10. Key Risks

1. **Competitive intensity:** Sierra AI, Bland, Retell, Twilio, and CCaaS incumbents are all well-funded and moving fast. The differentiation Feather claims (governance, multi-function) is real but replicable.
2. **Growth velocity:** A team of 8 after four years raises questions about revenue scale and growth rate. This information gap is significant at the S22 vintage.
3. **Brand fragmentation:** The Feather/Amani dual-branding may confuse enterprise buyers and requires clarity in GTM materials.
4. **Platform commoditization:** As model quality improves, voice AI infrastructure risks becoming a commodity. Feather must win on governance and workflow orchestration, not raw call quality.
5. **Enterprise sales complexity:** Multi-function, multi-industry platform positioning makes it harder to craft a focused sales motion vs. a vertical specialist with a clear wedge.

---

## 11. Investment Thesis

Feather has a genuinely differentiated founding team -- Aahan Sawhney built and operated exactly this product (voice platform at scale, at Outreach) before founding Feather. Four years of iteration have produced a platform with a sophisticated four-layer architecture (Build, Operate, Improve, Govern) that addresses the real reason enterprises fail to move AI agents from pilot to production. The enterprise governance angle -- policy enforcement, audit trails, compliance -- is the correct strategic bet in 2026 as regulated industries begin deploying AI at scale.

The key concern is growth velocity relative to the competitive intensity of the space. The company needs a clear answer to: where is the specific wedge where Feather wins consistently against Sierra, Cognigy, and the CCaaS incumbents? The answer to that question -- ideally a specific industry or workflow where Feather has referenceable wins -- determines whether this is a conviction investment or a pass.

---

## 10 Questions for the Founders

1. **Revenue and growth:** What is current ARR and growth rate? Why is the team still 8 people four years after YC -- is this capital efficiency by design or a reflection of growth pace?

2. **Amani brand:** The product pages reference Amani as the platform brand while the company remains Feather. Is this a full rebrand, a product line name, or something else? How are enterprise buyers experiencing this?

3. **Wedge and ICP:** Where do you win most consistently today -- which industry, function, and use case? Who is the buyer persona that converts fastest, and what does your win rate look like against Sierra or Cognigy?

4. **Production reliability:** How do you measure agent reliability in production voice calls? What is your real-world performance on task completion rate, escalation rate, and customer satisfaction versus human agents?

5. **Competitive positioning against Sierra:** Sierra AI is backed by top-tier investors and seasoned founders. Where have you beaten them in competitive evaluations, and where do you lose?

6. **Outreach reference:** Aahan built the Outreach voice platform at 1.2M calls per month -- is there a direct technology or architectural lineage from that work, and did any Outreach customers follow him to Feather?

7. **Governance differentiation:** The Govern layer (policy enforcement, audit trails, compliance) is a genuine differentiator in regulated industries. Which specific regulations are you certified or designed against, and do you have reference customers in financial services or healthcare?

8. **Pilot-to-production wedge:** Your marketing explicitly addresses the "stuck in pilot" problem. How long does it typically take a customer to go from first call to full production deployment, and what are the most common blockers?

9. **Build-vs-buy dynamics:** How do you navigate the enterprise preference to build in-house with existing CCaaS tools vs. adopting a new platform? What does your win rate look like against the "do nothing / build internally" option?

10. **Fundraising plans:** What is the current cash position and runway? Are you planning a raise, and if so, what milestones are you targeting before going to market?
"""

# ── FELDY ─────────────────────────────────────────────────────────────────────
memos["feldy"] = """# Investment Memo: Feldy

**Batch:** YC W24 | **Status:** Active | **Location:** San Francisco, CA | **Team:** 4
**Total Raised:** Undisclosed (YC)
**YC Partner:** Gustaf Alstromer
**Memo Date:** August 2026

---

## 1. Company Overview

Feldy (YC W24) is a field-first AI platform for home service businesses -- roofing, exteriors, remodeling, painting, cleaning, landscaping, and adjacent trades. The platform digitizes the physical jobsite using mobile phone photos, videos, AI-guided walkthroughs, and 3D scans, then converts that field data into takeoffs, estimates, 3D designs, and branded signable proposals. Feldy targets the 2M+ US home service businesses operating in an $800B+ market. The product is available on iOS, Android, and web, with SaaS pricing from $100-$300/month plus per-use AI credits. Feldy evolved from a prior YC launch as "Aether Energy" (rooftop solar AI), broadening to all home services after finding stronger product-market fit in the general contractor segment.

---

## 2. Problem

Home service contractors -- roofers, painters, landscapers, remodelers -- face a fundamental operational gap between what happens in the field and what gets processed in the office. Three specific problems dominate:

1. **Measurement cost and delay:** Accurate roof measurements require either expensive aerial data services (EagleView charges $50-$150 per report, takes hours) or manual remeasurement -- a cost that erodes margins on smaller jobs.
2. **Estimating bottleneck:** Skilled estimators are scarce, expensive, and cannot scale with job volume. A single estimator becomes a choke point that limits how many jobs a business can pursue.
3. **Field-to-office data loss:** Information captured on-site -- photos, notes, damage details -- is routinely lost, mistyped, or not transferred, causing re-work, estimate errors, and billing disputes.

The result: contractors underbid jobs, lose revenue to competitors who respond faster with proposals, and burn skilled employee time on administrative work that could be automated.

---

## 3. Solution

Feldy integrates three products into a single capture-to-close workflow:

- **Feldy Field App (iOS/Android):** Contractors capture the jobsite via photos, video walkthrough, voice notes, and AI-guided walkthroughs. The app turns raw field captures into structured, estimate-ready data on-site before the contractor leaves the driveway.
- **Feldy Measurements:** Generates AI roof measurement reports in under 30 seconds from any address using aerial imagery or field captures. Two tiers: Instant AI Report (from $15.99) and Certified Human-Reviewed Report (from $54.99, production-ready for insurance claims and major jobs).
- **Feldy AI Estimator:** Converts field captures into estimates using the contractor's own pricing rules, then generates branded, multi-option (good/better/best), client-ready proposals that can be signed on-site.

The system replicates the judgment of the business's best estimators across every job and every team member.

---

## 4. Market Size

The US home services market is $800B+ annually. Roofing alone is approximately $55B with roughly 100,000 contractors. Adjacent verticals include painting ($50B), landscaping ($150B), and remodeling ($500B+). Software penetration in these segments is low -- most contractors rely on spreadsheets, phone calls, and paper. Relevant SaaS comparables include ServiceTitan ($17B valuation at IPO), EagleView ($200M+ revenue, aerial measurement), and Hover ($60M+ raised, 3D home exterior modeling). Feldy is uniquely positioned to bridge measurement, estimation, and proposal generation in a single mobile-first workflow.

---

## 5. Business Model

Hybrid SaaS plus consumption model:

- **Core plan:** $100/month for 3 users, includes 100 AI credits, unlimited projects, AI estimates, photo storage.
- **Growth plan:** $149/month, includes 300 credits, AI job walkthroughs, AI notes, pipeline management, 24/7 support.
- **Scale plan:** $300/month, includes 750 credits, API access, dedicated account representative, team permissions.
- **Enterprise:** Custom pricing, 1,000+ credits, SSO, dedicated success manager.
- **Per-project measurements:** $15.99 (instant AI) to $54.99 (certified human-reviewed), sold regardless of subscription tier.

The credit model creates consumption-based upside above the base subscription. A roofing contractor doing 100 jobs per month generates meaningful credit consumption above the Core tier, driving NRR above 100%.

---

## 6. Traction

Feldy has a live multi-platform product (iOS, Android, web) with contractor customer testimonials. The testimonial on the site ("Feldy has not let us down. The team listens to feedback, moves quickly, and their customer support is on another level...") specifically calls out team responsiveness -- a competitive signal for contractor software where support quality determines retention. The company offers a 7-day free trial, indicating a self-serve conversion motion. The prior pivot from Aether Energy (solar) to Feldy (broad home services) suggests the founders found stronger pull in the broader market. Gustaf Alstromer as YC partner is notable for his growth expertise and is particularly well-suited to the self-serve SMB model.

---

## 7. Team

**Zayne Sagar (CEO):** UC Berkeley Applied Math/CS and Philosophy; graduate school in computational science with focus on physics-grounded world models using multimodal inputs. This background directly informs the core technical challenge: converting messy, multimodal field data (photos, video, depth scans) into structured physical measurements and estimates.

**Shelby Bons (CTO):** UC Berkeley Materials Science and Engineering; ML/Physical Systems experience at Sunrun (residential solar, distributed energy) and Voltaiq (battery analytics, materials data); was on track for a Theoretical Physics PhD. Her ML background in physical systems -- specifically modeling real-world physics from sensor data -- maps precisely to the roof measurement and 3D reconstruction problem.

The two Berkeley founders bring unusually deep technical credentials for a home services software company. Their research-grade ML background in physical world modeling is a genuine technical differentiator vs. competitors who are primarily software engineers applying off-the-shelf computer vision APIs.

---

## 8. Competitive Landscape

**Aerial measurement:** EagleView (dominant, $200M+ revenue, insurance industry standard), Nearmap (aerial subscription, Australian parent), GAF QuickMeasure. Feldy competes on price ($15.99 vs. $50-150) and speed (30 seconds vs. hours) by using phone-captured field data as a primary input alongside aerial imagery.

**3D modeling:** Hover (well-funded, 3D exterior modeling from photos, insurance focus). Feldy integrates measurement directly into the estimation and proposal workflow, which Hover does not.

**Estimating software:** JobNimbus, Roofr (roofing-specific CRM/estimating), Acculynx, CompanyCam. These are workflow tools, not AI-native measurement-to-estimate platforms.

**Field service management:** ServiceTitan (enterprise FSM, $17B valuation). Feldy is complementary at the front-of-funnel (capture through signed proposal) rather than competing on scheduling, dispatching, and invoicing.

The key differentiation is end-to-end integration: Feldy is the only platform where a contractor can capture a jobsite on their phone, get measurements in 30 seconds, generate an estimate with their pricing rules, and present a branded signable proposal before leaving the driveway.

---

## 9. Go-to-Market Strategy

Self-serve with a 7-day free trial drives top-of-funnel. Contractor communities (online forums, trade associations, regional roofing guilds) are tight-knit and word-of-mouth driven -- a single champion contractor who evangelizes within their network can drive significant organic growth. The pricing tiers are designed to convert solo contractors (Core at $100) before expanding to multi-crew operations (Growth/Scale). Gustaf Alstromer's growth expertise at YC is a meaningful asset for building the self-serve funnel. The roofing vertical appears to be the current wedge before expanding to painting, landscaping, and remodeling.

---

## 10. Key Risks

1. **Team size:** Four people building a multi-platform product (iOS, Android, web) across three core modules (Field App, Measurements, Estimator) is very thin. Execution risk is high.
2. **Prior pivot:** The move from Aether Energy (solar) to Feldy (broad home services) is healthy but indicates the business model is still being refined. The credit system and pricing tiers suggest ongoing iteration.
3. **Data moat for measurements:** EagleView and Nearmap have years of high-resolution aerial imagery across the US. Feldy's phone-based measurement approach must match the accuracy of these datasets, especially for certified and insurance-grade reports.
4. **Contractor software churn:** SMB contractor software has notoriously high churn. Contractors are price-sensitive, often seasonally revenue-constrained, and adopt new tools slowly.
5. **AI accuracy in safety-critical contexts:** A measurement error in a roofing estimate can lead to a money-losing job or a structural safety issue. AI measurement accuracy at the certified tier must meet rigorous standards.

---

## 11. Investment Thesis

Feldy is attacking a genuinely underserved segment -- home service contractors who are still running on spreadsheets -- with a technically differentiated product built by founders with unusually deep ML-in-physical-systems credentials. The end-to-end workflow integration (capture to signed proposal in a single mobile session) is a compelling value proposition that competitors have not assembled. The pricing is accessible for SMBs ($100/month entry) while the credit model creates meaningful upside from heavy users.

The core risk is execution: a four-person team building across three platforms in a market that requires strong customer support is stretching thin. The company needs to demonstrate retention and expansion revenue before it can credibly scale. Gustaf Alstromer as YC partner is the right advisor for building a self-serve growth motion in contractor software. At seed stage, the question is whether the team can hire fast enough to capture the market before a better-funded competitor builds the missing integration layer.

---

## 10 Questions for the Founders

1. **Revenue and retention:** What is current MRR, customer count, and monthly churn? What is average credit consumption above the base plan, and what does LTV look like at the Growth vs. Scale tier?

2. **Measurement accuracy:** How does Feldy's instant AI measurement accuracy compare to EagleView on a matched sample of roofs? What is the error rate, and how does it perform on complex roof geometries (multiple pitches, dormers, skylights)?

3. **Certified report quality:** The certified human-reviewed report at $54.99 is positioned as production-ready. Is it accepted by insurance adjusters today, and if so, which carriers?

4. **Pivot rationale:** What specifically did you learn at Aether Energy (solar) that led you to pivot to broad home services? What worked, what did not, and how does the current Feldy model address those learnings?

5. **Team hiring plan:** With four people building across three platforms, what are the first three hires, and what does the team look like 12 months from now?

6. **Vertical expansion sequencing:** You currently lead with roofing. What is the expansion sequence to painting, landscaping, and remodeling -- and is the core measurement and estimation technology transferable across trades without significant re-architecture?

7. **Competitive response from EagleView:** EagleView has announced AI-accelerated measurement products. How do you differentiate as they bring their aerial data advantage to bear on faster turnaround times?

8. **Credit model friction:** The credit model requires contractors to track usage and purchase more when depleted. Have you seen this create churn or hesitation versus a simpler flat-rate competitor?

9. **Insurance use case:** Roofing insurance claims are a massive volume driver for measurement reports post-storm. Are insurance adjusters or public adjusters in your customer base, and is there a direct channel into the insurance ecosystem?

10. **Gustaf Alstromer engagement:** Gustaf is known for driving growth at Airbnb and advising YC companies on growth mechanics. What specific growth levers has he identified for Feldy, and which have you tested so far?
"""

# ── FENROCK-AI ─────────────────────────────────────────────────────────────────
memos["fenrock-ai"] = """# Investment Memo: Fenrock AI

**Batch:** YC W26 | **Status:** Active | **Location:** San Francisco, CA | **Team:** 2
**Total Raised:** Undisclosed (YC)
**YC Partner:** Jon Xu
**Memo Date:** August 2026

---

## 1. Company Overview

Fenrock AI (YC W26) is building specialized AI agents for banking back offices -- positioning itself as "the Legora for traditional financial services." The platform enables bank analysts to process 20 times more volume with full, exam-ready audit logs, deployed as a plug-and-play workspace requiring no data migration. Founded in 2026 with a team of two, Fenrock is working directly with US bank CEOs to design and deploy these agents. The company is SOC 2 certified across all five trust services and targets the US commercial banking market's back office operations.

---

## 2. Problem

Bank back offices -- loan processing, KYC/AML, regulatory reporting, trade operations, reconciliation, and compliance monitoring -- are among the most labor-intensive operations in any industry. US banks employ hundreds of thousands of back-office workers. The regulatory burden (OCC, FDIC, Federal Reserve examinations) creates massive documentation requirements that further inflate headcount. Despite the clear automation opportunity, AI adoption in banking back offices has been slow due to three systemic barriers:

1. **Compliance and auditability:** Regulators require complete, immutable records of every decision and action. Generic AI tools cannot produce exam-ready audit trails.
2. **Data security and sovereignty:** Banks cannot send customer data to third-party AI APIs without rigorous controls. Privacy-preserving ML is a prerequisite, not an option.
3. **Integration complexity:** Banking core systems (FIS, Fiserv, Jack Henry) are decades old. Any AI layer must work alongside legacy infrastructure without requiring migration.

---

## 3. Solution

Fenrock AI provides an AI workspace purpose-built for banking back office operations with four core design principles:

- **Plug-and-play deployment:** No data migration or system replacement required. Fenrock connects to existing banking infrastructure and overlays an AI workspace on top.
- **20x analyst throughput:** AI agents handle the high-volume, rule-heavy components of back office workflows, allowing each analyst to process dramatically more volume with the same headcount.
- **Exam-ready audit logs:** Every AI action, decision, and output is logged with full provenance, exportable with one click for regulatory examinations (OCC, FDIC, Fed).
- **SOC 2 compliant across all five trust services:** Security, availability, processing integrity, confidentiality, and privacy -- addressing the full risk surface that bank CISOs require.

The "Legora for banking" positioning is instructive: Legora won by becoming the dominant AI workspace for law firms by deeply understanding the specific workflow needs, compliance requirements, and trust dynamics of a regulated professional services industry. Fenrock applies the same thesis to banking.

---

## 4. Market Size

The US commercial banking sector employs approximately 800,000-1,000,000 back office workers. At an average fully-loaded cost of $70,000-$90,000 per employee, the annual back office labor cost is $56-90B in the US alone. McKinsey estimates that 20-30% of banking operations costs are automatable with AI. The 5,000+ FDIC-insured banks represent potential customers at a range of sizes, from community banks to regional banks to money-center institutions. The addressable market for a platform capturing even 5% of bank AI software budget is $2-4B in the US alone.

---

## 5. Business Model

Likely enterprise SaaS with per-seat or per-workflow pricing, potentially with usage-based components tied to transaction volume processed. The "working closely with US bank CEOs" approach suggests design partnership agreements or pilot contracts as the initial commercial structure, with full platform contracts to follow. The high-touch, top-down sales motion is typical and necessary for banking software -- bank procurement involves IT, compliance, legal, and the board-level risk committee.

---

## 6. Traction

Fenrock is in the W26 YC batch -- extremely early stage. The company has 2 active job postings, suggesting active hiring. No public revenue metrics are available. The direct CEO-level relationships the founders describe suggest early design partnerships or letters of intent, but no quantified deployments can be confirmed at this stage. The traction case rests entirely on the quality of those bank relationships and the speed at which design partnerships convert to revenue-generating contracts.

---

## 7. Team

**Charu Sharma (Co-Founder):** Serial entrepreneur with two prior VC-backed companies scaled to millions of users, hundreds of employees, and tens of millions raised -- with backing from General Catalyst's Hemant Taneja. Recipient of the National Bravery Award from the Indian Prime Minister and President. Hemant Taneja is one of the most respected fintech investors in the US, and his backing of Charu's prior ventures is a strong external validation signal.

**Michael M (Co-Founder):** Ten years of ML engineering at Google and Apple. Invented privacy-preserving ML techniques. Built Apple's first privacy-preserving ML system at scale. Designed ML systems that helped a startup go public. His privacy-preserving ML background is directly relevant to the bank deployment context: banks cannot send customer data outside their perimeter, and federated or on-premise ML is a prerequisite for the most sensitive workflows.

The founding team combines serial entrepreneurship with top-tier VC relationships and proven scaling ability, paired with a deep ML engineer whose specific technical expertise (privacy-preserving ML) addresses the single biggest technical barrier to bank AI adoption.

---

## 8. Competitive Landscape

**Traditional RPA:** UiPath and Automation Anywhere have bank customers for structured process automation but cannot handle unstructured data or judgment-requiring decisions.

**Banking-specific software:** FIS, Fiserv, Jack Henry, and Temenos are the core banking vendors. They are adding AI capabilities natively but their AI is constrained to their own platform data and cannot orchestrate across the full back office.

**AI-native fintech competitors:** Eigen Technologies (document understanding for banks, backed by Goldman Sachs), Resistant AI (fraud and financial crime AI), ComplAI (compliance AI for banks), and Clearwater Analytics (investment operations automation). These are point solutions for specific workflows rather than a full back office AI workspace.

No dominant AI workspace player has emerged specifically for banking back office -- that is the market opportunity Fenrock is targeting, analogous to how Legora became dominant for law firms before any incumbent entrenched.

---

## 9. Go-to-Market Strategy

CEO-level direct engagement with US bank executives. The banking industry is relationship-driven -- decisions follow personal trust and peer referrals more than RFP processes. Charu's entrepreneurial track record and General Catalyst relationships likely provide warm introductions to bank boards and C-suites. The strategy mirrors how Legora won law firms: establish deep relationships with early-adopter partners who become reference customers that drive peer referrals across the industry. Community banks and regional banks (less complex compliance posture, more agile decision-making than money-center banks) are likely the initial ICP before moving upmarket.

---

## 10. Key Risks

1. **Extremely early stage:** Two people, W26, no disclosed revenue. The gap between a CEO relationship and a signed bank software contract can be 12-24 months of procurement, security review, and pilot validation.
2. **Bank procurement timelines:** Banking software procurement is among the slowest in any industry. Vendor due diligence, IT security review, legal review, and regulatory approval can each take months. Runway management is critical.
3. **Incumbent relationships:** FIS, Fiserv, and Jack Henry have relationships with every US bank. Their AI additions will be viewed as lower-risk defaults by bank IT departments who prefer known vendors.
4. **Regulatory compliance surface:** A compliance or security failure with a bank customer -- even in a pilot -- can be company-ending due to the regulatory reporting obligations banks carry.
5. **Workflow heterogeneity:** Banking back office operations vary enormously across institutions. Building a platform that works across loan operations, AML, trade reconciliation, and regulatory reporting -- each with its own data model and process logic -- requires significant scope management.

---

## 11. Investment Thesis

Fenrock AI is a high-risk, high-reward early-stage bet on one of the largest automation opportunities in financial services. The "Legora for banking" thesis is compelling and structurally sound: just as Legora unlocked AI adoption in law firms by addressing specific compliance, workflow, and trust requirements of legal professionals, Fenrock is designed to unlock AI adoption in bank back offices by addressing exam-ready audit trails, privacy-preserving ML, and plug-and-play deployment.

The founding team is exceptional for this problem: Charu Sharma has the entrepreneurial track record, investor relationships, and scaling experience that early-stage companies in heavily regulated markets need; Michael M has the precise technical expertise (privacy-preserving ML at Apple scale) that makes bank-safe AI deployment credible. Jon Xu as YC partner provides early-stage support.

The investment decision at this stage is entirely a bet on the founders and the thesis. For investors with a high risk tolerance and a long time horizon (banking software cycles are 3-5 years), this is a conviction-level bet if due diligence confirms: (1) the quality of current bank CEO relationships, (2) the technical differentiation of the privacy-preserving ML approach, and (3) the specific back office workflows being targeted first.

---

## 10 Questions for the Founders

1. **Bank relationships:** How many US bank CEOs are you currently engaged with, and at what stage (design partner, signed pilot, paid contract)? What is the decision timeline from first meeting to signed agreement?

2. **Specific workflow focus:** Which specific back office function are you targeting first -- KYC/AML, loan operations, regulatory reporting, trade reconciliation? What makes that the right wedge, and what does the workflow look like before and after Fenrock?

3. **Privacy-preserving ML in production:** Michael invented privacy-preserving ML at Apple. How is this implemented in Fenrock specifically -- on-premise deployment, federated learning, differential privacy, or something else? Which banks have validated this approach meets their data governance requirements?

4. **Legora analogy depth:** Legora won law firms in part because the workflows (document review, contract analysis) are relatively standardized across firms. Banking back office workflows vary enormously across institutions -- how do you handle that heterogeneity without becoming a custom services firm?

5. **Exam-ready audit logs:** What does an exam-ready audit log look like in your system, and have you had any early design reviewed by a bank regulator (OCC, FDIC, or Fed examiner)? What feedback did you receive?

6. **Revenue model:** What is the pricing structure for a community bank vs. a regional bank? Is pricing per seat, per workflow, per transaction volume, or a flat enterprise license?

7. **Prior companies:** Can you share what the two prior VC-backed companies built, and how they concluded? The arc of a prior venture -- including how it ended -- is directly informative about a founder's operating patterns and judgment under pressure.

8. **Competitive response from FIS/Fiserv:** These vendors have existing relationships with every US bank and are adding AI capabilities. When a bank CIO asks why they should choose Fenrock over waiting for their existing core banking vendor to add AI, what is your answer?

9. **Pilot to production timeline:** Given banking procurement timelines, what is your financial plan for the next 18-24 months before large contracts close? What is the minimum pilot revenue needed to extend runway, and how are you managing that?

10. **Team expansion:** You are two people targeting one of the most complex enterprise sales environments in any industry. What are the first three hires, and does Charu's track record give you access to senior banking-domain operators who can accelerate enterprise sales?
"""

# ── WRITE FILES ────────────────────────────────────────────────────────────────
for slug, content in memos.items():
    path = os.path.join(BASE, slug, "analysis.md")
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(content.strip())
        print(f"WRITTEN: {path}")
    else:
        print(f"SKIPPED (already exists): {path}")

print("Done.")
