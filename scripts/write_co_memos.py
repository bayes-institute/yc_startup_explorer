#!/usr/bin/env python3
import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

analyses = {}

analyses["codes-health"] = """# Investment Memo: Codes Health

**Batch:** S24 | **Stage:** Early | **Location:** New York City, NY | **Industries:** Health Tech, LegalTech, B2B, AI

---

## 1. Executive Summary

Codes Health automates medical record retrieval for plaintiff personal injury law firms using AI. Records today are scattered across EHRs, provider portals, and fax systems, requiring paralegals and staff to manually chase, compile, and summarize documents before a case can be evaluated or settled. Codes replaces that process end-to-end: retrieving documents, detecting missing records, running AI-powered analysis, and producing settlement-ready medical chronologies. The company launched in YC S24, has grown its team to 25 people in under two years, and has posted four open roles. With nationwide 50-state coverage and HIPAA-compliant infrastructure, Codes operates at the intersection of two large, inefficient industries: healthcare and legal services.

---

## 2. Problem and Market Opportunity

Personal injury law is a document-intensive industry. A single case may require records from dozens of providers delivered by fax, patient portal exports, and paper. Retrieving these records is slow (weeks to months), error-prone, and expensive. Law firms employ paralegals and record retrieval vendors for this work. Errors or gaps in records can undermine settlements or create malpractice exposure.

There are approximately 60,000 to 80,000 plaintiff personal injury law firms in the US, handling millions of cases annually. Medical record retrieval is a recurring workflow cost on every case. The adjacent opportunity extends to providers, insurers, and claims processors who face similar document fragmentation. The total addressable market for AI-powered medical record processing likely exceeds $5B when including legal, payer, and provider verticals.

---

## 3. Product and Technology

Codes Health operates across the full retrieval-to-analysis workflow:

- **Retrieval:** Connects to EHRs, provider portals, and fax systems; claims integrations streamline request-to-receipt.
- **Automated error checking:** Identifies missing or inconsistent records before they surface during litigation.
- **AI analysis:** Extracts clinically relevant facts, surfaces case-critical findings, and produces comprehensive medical chronologies grounded in the specific case context.
- **Security:** HIPAA-compliant with encryption at rest and in transit, SSO and access controls, penetration testing, BAA support, and formal legal agreements.

The product is positioned as a nurse, paralegal, and assistant all-in-one. The tagline "zero human error" is a bold quality claim that, if backed by evidence, differentiates them sharply from incumbent retrieval vendors.

---

## 4. Business Model and Revenue

Codes Health operates as a B2B SaaS and services hybrid targeting law firms. Pricing is not publicly disclosed, but the model likely follows a per-case or per-request structure, potentially layered with monthly platform access fees. The existing industry charges law firms $25 to $150+ per records request through incumbent vendors. An AI-powered platform delivering faster, more accurate results creates a defensible pricing story with strong gross margins at scale.

---

## 5. Traction and Validation

- Team grown to 25 people within approximately 18 months of founding — unusually rapid expansion for an S24 company, suggesting meaningful revenue or strong fundraising.
- 50-state coverage is live, indicating provider and fax integrations built at national scale.
- HIPAA compliance, BAA agreements, and penetration testing infrastructure in place — signals serious enterprise customer commitments.
- Four active job postings at time of data collection.
- YC group partner Brad Flora assigned (background in ad tech and B2B SaaS).

---

## 6. Competitive Landscape

The medical record retrieval space is served by legacy vendors including MRO Corp and Datavant, and smaller regional retrieval companies still relying heavily on manual processes.

| Dimension | Traditional Vendors | Codes Health |
|---|---|---|
| Retrieval method | Manual/fax-heavy | AI + integrations |
| Turnaround | Weeks | Days |
| Error rate | High (human) | Claims zero error |
| Analysis output | Raw documents | Chronologies and insights |
| Coverage | Variable | All 50 states |

Codes' legal-specific positioning creates a defensible niche that enterprise health data companies are unlikely to prioritize. The main risk is well-funded players like Datavant building adjacent capabilities over time.

---

## 7. Team

**Cody Durr** — Co-founder and CTO. Technical leadership over the platform's AI and integration infrastructure.

**Austin Mills** — Co-founder. The founding team has built a 25-person company in under two years — a strong execution signal. The HIPAA compliance and 50-state coverage achievements demonstrate operational depth.

---

## 8. Go-to-Market Strategy

The initial wedge is plaintiff personal injury law firms — a concentrated buyer segment with a clearly defined pain point. Key GTM levers include direct sales to mid-size and large PI law firms, referrals within the plaintiff bar community, integration partnerships with case management software vendors such as Filevine, Clio, and MyCase, and eventual expansion into provider and payer record retrieval.

The 50-state coverage removes a key objection from multi-office or national firms and is a direct competitive moat in the sales process.

---

## 9. Risks and Mitigations

**Regulatory and compliance risk:** Handling PHI at scale requires ongoing HIPAA compliance investment. A breach could be existential. Mitigation: Investment in penetration testing, encryption, and BAA infrastructure is already underway.

**Integration fragility:** EHR systems frequently change APIs and access policies. Mitigation: Fax as a fallback channel provides redundancy, though it limits automation upside.

**Quality liability in a legal context:** If errors occur in records used in litigation, exposure is significant. Mitigation: Human-in-the-loop verification is explicitly part of the product ("AI insights, verified by humans").

**Competition from incumbents:** Legacy vendors could add AI features. Mitigation: Legal-specific workflow depth is hard to replicate quickly.

---

## 10. Investment Thesis

Codes Health is attacking a genuinely broken workflow at the intersection of healthcare and legal — two industries notorious for clinging to manual, fax-based processes. The AI opportunity is not speculative: structured document extraction, missing record detection, and medical chronology generation are tractable with today's LLM and OCR capabilities. Rapid team growth to 25 people and 50-state coverage suggest real traction and enterprise commitment. If Codes can establish itself as the default medical record retrieval platform for plaintiff law firms, it has a durable wedge from which to expand into provider, insurer, and pharma record workflows. The market is large, the status quo is poor, and the team is executing.

---

## 11. Key Metrics to Track

- Number of law firm customers (active accounts)
- Cases processed per month and growth rate
- Average turnaround time per records request
- Record retrieval accuracy and error rate
- Revenue per case processed
- Gross margin across services and SaaS components
- Net revenue retention and expansion within existing accounts
- Number of EHR systems integrated
- Employee headcount growth and composition

---

## Founder Questions

1. What is the current revenue run rate, and what has monthly growth looked like over the past six months?
2. How do you define and measure "zero human error" in practice, and has there been any case where an error in retrieved or analyzed records created downstream legal issues for a customer?
3. What does the typical law firm sales cycle look like from first contact to signed contract and first case processed?
4. How are EHR and provider integrations built and maintained, and what percentage of retrieval today relies on fax vs. direct API integration?
5. What is the unit economics structure — per case, per record, or platform subscription — and what does gross margin look like at the case level?
6. Which adjacent markets (payers, providers, pharma) are you actively evaluating for expansion, and on what timeline?
7. What does your competitive differentiation look like in head-to-head evaluations against incumbent retrieval vendors like MRO Corp or Datavant?
8. What has driven team growth to 25 people — primarily engineering, sales, or operations — and what does the composition look like?
9. How do you handle situations where a provider refuses to release records or access is contested?
10. What would cause you to lose a law firm customer once they have processed their first several cases on the platform?
"""

analyses["codeviz"] = """# Investment Memo: CodeViz

**Batch:** S24 | **Stage:** Early | **Location:** San Francisco, CA | **Industries:** AI, Developer Tools, Productivity

---

## 1. Executive Summary

CodeViz builds interactive, living architecture maps of software codebases — enabling engineers to understand, navigate, and collaborate on code without the chronic overhead of reading through unfamiliar files. Founded by ex-Tesla distributed systems engineer Will McCall, CodeViz automatically generates C4/UML-standard architecture diagrams from any codebase, keeps them synchronized as code changes, and enables natural language queries such as "how does the auth system work?" The product has gained adoption among engineers at OpenAI, Anthropic, Google, Microsoft, Amazon, Netflix, Apple, and Nvidia. The company is a 2-person team as of the data collection date, reflecting its early stage, but is already shipping a multi-tier product (Free, Pro, Teams, Enterprise) with integrations into VS Code, GitHub, Jira, Slack, and Figma.

---

## 2. Problem and Market Opportunity

Software engineers spend the majority of their time reading and understanding existing code rather than writing new code. CodeViz estimates this represents 75% of development time. This is especially acute during onboarding, code review, incident response, and cross-team collaboration. The traditional solution — documentation — is notoriously stale. Architecture diagrams drawn in tools like Confluence or Miro are created once and abandoned as the codebase evolves.

There are approximately 30 million software developers globally. Enterprise software teams commonly have 50 to 5,000 engineers, each paying for a suite of productivity tools. Developer tooling is a category where bottoms-up adoption can scale to significant ARR quickly. The total addressable market for code comprehension and architecture tooling likely exceeds $3B annually.

---

## 3. Product and Technology

CodeViz's core technical capability is automatic architecture model generation from source code:

- **Automatic Architecture Modeling:** Analyzes large codebases across all major languages to build a complete, editable architecture model with stakeholder-ready views.
- **On-Demand Contextual Views:** Natural language queries generate end-to-end views showing dependencies, data movement, and source code locations.
- **Shared and Versioned Models:** One architecture model shared across the team, with Git-integrated versioning so changes are reviewable and traceable.
- **Standards-Based Output:** C4 + UML notation, so diagrams follow industry conventions without requiring engineers to learn proprietary formats.
- **IDE and Tool Integrations:** VS Code, GitHub (PR visualization), Jira (ticket-to-code linking), Slack, and Figma.

The technical moat lies in the quality of the static analysis and AI inference that converts raw code into semantically correct, navigable architecture graphs — particularly for large, polyglot monorepos or microservice architectures where off-the-shelf tools fail.

---

## 4. Business Model and Revenue

CodeViz operates on a freemium SaaS model with four tiers: Free (individual, drives adoption), Pro (individual paid), Teams (multi-seat), and Enterprise (custom with SSO and governance). This is a classic developer-led growth motion: individual engineers adopt the free tier, find value, then champion the product internally for team and enterprise purchases. Comparable developer tools typically range from $10 to $30 per seat per month at Pro tier to $50 to $150 per seat per month at Teams and Enterprise.

---

## 5. Traction and Validation

- Adopted by engineers at OpenAI, Anthropic, Google, Microsoft, Amazon, Netflix, Apple, and Nvidia — an elite user base that serves as both credibility signal and reference channel.
- YC S24 alum with a public launch titled "Visual map and GPS for your codebase."
- Documented use cases: up to 60% reduction in developer onboarding time, 30 minutes per day saved per developer.
- GitHub integrations live (PR visualization), suggesting active investment in the code review workflow.
- YC group partner David Lieb assigned — creator of Google Photos, a strong product-focused partner for a developer tools company.

---

## 6. Competitive Landscape

| Player | Approach | Gap |
|---|---|---|
| Confluence / Miro | Manual documentation | Always stale, no code linkage |
| Structurizr / C4 tools | Standards-based but manual | Requires manual updating |
| Sourcegraph | Code search and navigation | No visual architecture layer |
| GitHub Copilot / Cursor | AI code generation | Reads and writes code, does not map it |
| CodeViz | Auto-generated, living, AI-queryable | Competitive differentiation |

The key differentiator is diagrams that stay synchronized with the actual codebase. The main competitive risk is GitHub or Sourcegraph extending into this territory, or Copilot evolving to surface architectural context natively.

---

## 7. Team

**Will McCall** — Founder. Former distributed systems engineer at Tesla; CS and Design double major at Dartmouth. The dual CS and Design background is directly relevant: code visualization is as much a UX problem as a technical one. Tesla distributed systems experience implies familiarity with large, complex codebases.

The team is 2 people at time of data collection — both a risk (execution bandwidth) and an opportunity (low burn, fast iteration). No active job postings suggests pre-scale-up stage.

---

## 8. Go-to-Market Strategy

CodeViz follows a bottoms-up developer-led growth model: (1) individual adoption via free tier, (2) team expansion via shared architecture models, (3) enterprise upsell via SSO and governance features, and (4) distribution via VS Code Marketplace and GitHub integrations.

The presence of engineers from Tier-1 tech companies is itself a GTM asset — these credible enterprise logos lower sales friction with engineering leaders at comparable organizations.

---

## 9. Risks and Mitigations

**2-person team execution risk:** Building and selling a developer tool with 2 people is extremely difficult. Mitigation: YC batch provides network support; freemium model reduces direct sales burden.

**Platform risk:** Microsoft (GitHub), Atlassian, and JetBrains all have distribution and engineering resources to build this feature. Mitigation: First-mover advantage with elite-company adoption creates switching costs.

**Code access and security:** Enterprise customers are sensitive about granting code access to third-party tools. Mitigation: The presence of Anthropic and Google in the user base suggests this concern has been navigated.

**Monetization timing:** Free individual developers may delay converting to paid tiers. Mitigation: Teams-level shared models create natural conversion pressure.

---

## 10. Investment Thesis

Software complexity is compounding. Codebases grow, teams turn over, and microservice architectures multiply the surface area any single engineer must understand. The tools used today — manual Confluence wikis, ad hoc diagrams — are fundamentally broken because they are disconnected from the code they describe. CodeViz's bet is that AI-generated, automatically synchronized architecture maps can become the single source of truth for engineering teams. Adoption by engineers at OpenAI, Anthropic, Google, and Amazon is the strongest possible validation that the product solves a real problem. The developer-led growth model with a free tier and deep tool integrations is the right motion for this category. The principal risk is competitive response from GitHub or Copilot, but the specific focus on architectural comprehension (vs. code generation) is defensible as a distinct value proposition.

---

## 11. Key Metrics to Track

- Monthly active users (free and paid tiers)
- Free-to-paid conversion rate
- Seats per account at Teams and Enterprise tiers
- Net revenue retention
- Number of codebases connected
- GitHub PR visualization adoption rate
- Time-to-value (how quickly new users generate their first architecture diagram)
- Average contract value at Teams vs. Enterprise
- Developer NPS and qualitative feedback on diagram accuracy

---

## Founder Questions

1. What is the current monthly revenue, and what does the free-to-paid conversion funnel look like?
2. How does CodeViz handle code access security for enterprise customers — is analysis run locally or in the cloud, and what data leaves the customer environment?
3. Which of the named enterprise users (OpenAI, Anthropic, Google, etc.) are paying customers vs. individual engineers using the free tier?
4. What is the biggest accuracy challenge in auto-generating architecture models, and how do you handle codebases with dynamic dependency resolution such as dependency injection?
5. Have you had any conversations with GitHub, Atlassian, or JetBrains about partnership or acquisition, and how do you think about the competitive risk from these platforms?
6. What does the typical enterprise sales motion look like — who is the buyer (engineering manager, VP Engineering, CTO), and how long is the sales cycle?
7. What is the roadmap for expanding beyond software architecture visualization — do you see CodeViz evolving toward a broader knowledge graph of the engineering organization?
8. How do you plan to grow the team, and what are the next two or three hires that would most accelerate the business?
9. Can you share data on developer time savings — have you been able to instrument and measure actual time reductions in onboarding or PR review in customer environments?
10. What is the primary reason developers who try CodeViz do not convert to paid, and what have you done or plan to do to address that?
"""

analyses["codyco"] = """# Investment Memo: Codyco

**Batch:** F25 | **Stage:** Early | **Location:** Germany (Munich) | **Industries:** AI, Conversational AI

---

## 1. Executive Summary

Codyco is an AI phone operations platform for hotel groups that converts missed reservation calls into confirmed bookings written directly into the hotel's property management system (PMS). The product answers incoming calls around the clock, resolves routine guest questions, collects booking details, processes payments, and writes the confirmed reservation into systems including Oracle OPERA Cloud, Sihot, and Apaleo — without requiring hotel staff involvement. Founded by three former Motius engineers with enterprise AI and data infrastructure backgrounds, Codyco launched in YC F25 and has already signed hotel groups including GSH Hotels, Great2Stay, Revo Munich, Sunway Hotels and Resorts, Flemings Hotels, and Elaya Hotels. Their documented outcome — EUR 5,000 in incremental bookings in 4 weeks for a 53-room hotel — demonstrates direct, measurable revenue impact for customers.

---

## 2. Problem and Market Opportunity

Hotels lose an estimated 5% of calls even with dedicated call centers and central reservation departments. For a mid-size hotel group with EUR 10M in annual revenue, a 5% call loss translates to a seven-figure annual revenue leak. The problem is structural: staffing phone lines 24/7 is expensive, high-turnover, and inconsistent in quality. Peak periods, after-hours, and multilingual inquiries create gaps that cannot be economically filled with human agents.

The hotel industry is large and globally distributed. Europe alone has hundreds of thousands of hotels and hotel groups. The global hotel market revenue exceeds $500B annually. Traditional solutions are either human call centers (expensive, inconsistent) or IVR systems (impersonal, limited). The total addressable market for AI voice reservation management in European hotel groups is likely EUR 500M to EUR 2B, with a global opportunity significantly larger.

---

## 3. Product and Technology

Codyco's platform covers the full call-to-booking workflow:

- **Answer:** Codyco picks up incoming calls immediately, 24/7, in the hotel's brand voice and language.
- **Resolve:** Handles reservations, modifications, cancellations, guest questions, payments, and invoice requests in natural conversation.
- **Finish:** Writes the confirmed reservation and payment directly into the hotel's PMS — confirmed end-to-end integrations with Oracle OPERA Cloud, Sihot, and Apaleo.
- **Escalation:** Hotels configure which call types Codyco completes and which trigger a live transfer, structured handover, or follow-up by a human agent.
- **Staged rollout:** Hotels can begin with missed-call coverage and FAQ handling before enabling the full PMS-connected booking workflow.

The OPERA Cloud integration is particularly significant: Oracle OPERA Cloud is the dominant enterprise PMS globally. Having a confirmed, production-ready OPERA Cloud integration is a meaningful technical achievement that creates a real barrier for competitors.

---

## 4. Business Model and Revenue

Codyco's pricing model is not publicly disclosed, but AI voice platforms in hospitality typically monetize through per-call pricing, per-booking commission, monthly platform subscription per property, or a combination. The economic case for the customer is straightforward: if a 53-room hotel recovers EUR 5,000 per month in previously lost bookings, even a EUR 500 to EUR 1,500 per month platform fee represents an obvious ROI. For larger hotel groups with 10 to 50 properties, ACV could reach EUR 60,000 to EUR 300,000+.

---

## 5. Traction and Validation

- Multiple named hotel group customers live: GSH Hotels, Great2Stay, Revo Munich, Sunway Hotels and Resorts, Flemings Hotels, Elaya Hotels — suggesting five or more paying customers or pilots as of F25.
- Documented outcome: EUR 5,000 in incremental bookings in 4 weeks for a 53-room hotel — a concrete, independently verifiable claim.
- Customer testimonial from a Cluster Manager at GSH Hotels: "You could feel the relief across the whole team from day one."
- Production integrations live with Oracle OPERA Cloud, Sihot, and Apaleo.
- YC group partner Andrew Miklas assigned — co-founder of PagerDuty, a strong signal for a reliability-critical enterprise operations product.

---

## 6. Competitive Landscape

| Player | Focus | Gap vs. Codyco |
|---|---|---|
| Traditional call centers | Human agents | Expensive, inconsistent, not 24/7 |
| Generic AI voice (Bland AI, Vapi, Retell) | API-level voice infrastructure | No hospitality-specific PMS integration |
| Jurny | Hospitality AI broadly | Different workflow focus (guest messaging) |
| HiJiffy | Hospitality chatbot and voice | Primarily digital channels, less PMS depth |
| Codyco | End-to-end voice + PMS booking | Hospitality-specific, fully integrated |

Codyco's defensible advantage is the combination of hospitality domain knowledge and production PMS integrations. Generic voice AI platforms require hotels to build their own PMS integration logic — a significant technical burden that most hotels cannot execute.

---

## 7. Team

**Stefan Schaff** — Co-founder. Head of Data and AI at Motius (2020-2025), led a EUR 2M rebuild of Siemens global invoice analytics platform (10M invoices/month, 1,000+ users), cloud migrations from SAP to Snowflake/AWS/Glue.

**Endrit Bytyqi** — Co-founder. Senior Tech Specialist at Motius, led a Siemens supply-chain reporting platform integrating 100+ SAP systems; rebuilt analytics pipelines cutting ML runtimes from days to hours; BCG knowledge management platform. Co-founded Open Data Kosovo.

**Alexander Schober** — Co-founder. AI, knowledge graphs, and product background; grew a single EUR 60k PoC into a EUR 500k+ enterprise initiative with more than EUR 1M in pipeline across 17 business units.

Three technical co-founders with complementary strengths — data infrastructure, AI systems, and enterprise product — is an unusually strong founding team for an AI voice startup. All three have delivered complex, high-stakes enterprise technology for DAX-listed companies.

---

## 8. Go-to-Market Strategy

Codyco's current GTM is European hotel groups, with a "hear it before you buy it" motion — personalized test numbers delivered within 48 hours create a low-friction, high-trust evaluation experience. Key GTM elements include no-demo-required trial (test number in 48 hours), staged onboarding (start with coverage, expand to full PMS booking), PMS-led distribution reach via OPERA Cloud/Sihot/Apaleo ecosystems, and focus on hotel groups with 5 to 50 properties.

---

## 9. Risks and Mitigations

**PMS integration fragility:** Hotel PMS systems are notoriously complex and customized per property. A PMS API change could break live booking flows. Mitigation: Staged rollout model allows fallback to coverage mode without losing the customer.

**Voice AI quality in multilingual settings:** Hotel guests call from many countries with diverse accents and languages. Mitigation: European hotel groups already operate multilingual; modern voice AI handles this well.

**Sales cycle length:** Enterprise hotel groups involve IT, operations, and finance sign-off. Mitigation: The 48-hour test number is specifically designed to compress evaluation time.

**Guest experience risk:** If a guest has a bad interaction with the AI, it reflects on the hotel brand. Mitigation: Human escalation paths are configurable; the hotel controls which call types Codyco handles.

---

## 10. Investment Thesis

Codyco is solving a concrete, measurable revenue problem for hotel groups: the 5% of calls lost even when staff and call centers are in place. The product delivers a direct, documented ROI (EUR 5,000 in incremental bookings in 4 weeks) that makes the buy decision straightforward for hotel GMs and revenue managers. The technical moat is the production-ready PMS integration stack — particularly Oracle OPERA Cloud — which is a significant barrier that generic voice AI platforms cannot replicate without hospitality domain expertise. The three-person founding team brings enterprise data and AI delivery credentials from the Siemens and BCG ecosystems. The F25 YC batch placement with Andrew Miklas (PagerDuty co-founder) as group partner adds further signal.

---

## 11. Key Metrics to Track

- Number of properties live (connected to PMS) vs. pilots (coverage only)
- Monthly booking value processed through the platform
- Revenue per property per month
- Missed-call recovery rate (incremental bookings attributed to Codyco)
- Average handle time per call
- Escalation rate (calls handed to humans)
- Guest satisfaction score for AI-handled interactions
- PMS integration coverage (number of supported PMS platforms)
- Net revenue retention as hotel groups expand Codyco to more properties
- Average days from test number to signed contract

---

## Founder Questions

1. What is the current monthly revenue and how many properties have live PMS-connected booking vs. coverage-only mode?
2. The documented EUR 5,000 in 4 weeks for a 53-room hotel — can you share the methodology? Is this confirmed bookings that would otherwise have been lost calls, and is this typical across your customer base?
3. How do you handle OPERA Cloud customizations — each property has different room type codes, rate plans, and business rules. How do you configure and validate these per-property?
4. What languages does Codyco support today, and what is the roadmap for multilingual coverage across European markets?
5. What is your pricing model — per property, per call, per booking, or a combination — and what is the average contract value per property?
6. Beyond European hotel groups, what is the expansion roadmap — US market, other segments such as restaurants or healthcare scheduling, or additional PMS platforms?
7. How do you handle situations where a guest is frustrated or the AI makes an error in a booking — what is the recovery workflow and how does it affect the hotel relationship?
8. What is the competitive landscape in Germany and Europe specifically — are there local players you are competing against in head-to-head evaluations?
9. Have any of your hotel group customers deployed Codyco across all their properties, and if so, what was the rollout timeline and what blocked faster expansion?
10. What is the single biggest reason a hotel group evaluates Codyco and then does not move forward?
"""

analyses["cognitio-labs"] = """# Investment Memo: Cognitio Labs

**Batch:** S23 | **Stage:** Early | **Location:** San Francisco, CA | **Industries:** AI, B2B, AIOps, Data Science

---

## 1. Executive Summary

Cognitio Labs (product: CoAsync) is the AI back office for food product quality and compliance teams. The company automates document-intensive workflows that food manufacturers must complete before products can ship — starting with Certificates of Analysis (COAs), a critical compliance document that today requires manual extraction across PDFs, emails, spreadsheets, and disconnected ERP systems. CoAsync reads supplier documents, extracts lab data, validates product specifications, applies compliance requirements, drafts compliant COAs, and organizes audit-ready documentation. An initial deployment with a mid-market food processor produced an 85% reduction in QA administrative work, 4x more COAs processed per shift, and 1 to 2 hours saved per document. Founded by Diva Avaya Sharma — a Stanford alum with prior experience at Ancestry, Facebook, Johnson and Johnson, and Stanford Medicine — the company was backed by YC S23.

---

## 2. Problem and Market Opportunity

Food quality compliance is a document-intensive, mission-critical function. Before any food product ships, quality teams must verify supplier compliance through COAs, manage supplier audit questionnaires, review lab reports, track specification changes, and maintain audit-ready records for FDA, USDA, and international regulatory bodies. This work is performed manually across disconnected systems — PDFs emailed by suppliers, spreadsheets for tracking, ERP systems that do not communicate with each other.

The food manufacturing industry in the US generates approximately $900B in annual revenue. Quality and compliance operations represent a meaningful cost center — mid-market food processors typically employ 5 to 20 full-time quality team members. No AI-native solution has specifically automated the document workflow layer between suppliers, labs, and quality teams. The total addressable market for AI workflow automation in food quality compliance is likely $2B to $5B in the US alone, with further potential in adjacent regulated industries including pharma, cosmetics, and medical devices.

---

## 3. Product and Technology

CoAsync automates the COA and quality document workflow through six core steps:

1. **Read supplier documents:** Ingests PDFs, emails, and structured data from supplier COAs, lab reports, and specification sheets.
2. **Extract laboratory data:** Uses AI to extract numerical values, units, test names, and results from unstructured supplier documents.
3. **Validate product specifications:** Compares extracted lab values against the manufacturer's required specifications and tolerance ranges.
4. **Apply compliance requirements:** Maps extracted data to regulatory requirements such as FDA and FSMA standards.
5. **Draft compliant COAs:** Generates finished COAs in the manufacturer's required format, ready for human review and approval.
6. **Organize audit-ready documentation:** Structures records for regulatory inspection readiness.

The platform operates 24/7, enabling quality teams to process documents during off-hours without staffing overhead. The workflow extends to supplier audit questionnaires, production schedules, lab reports, specification changes, and quality records — with COA processing as the initial beachhead.

---

## 4. Business Model and Revenue

Cognitio Labs operates as a B2B SaaS company targeting mid-market and enterprise food manufacturers. Pricing details are not publicly disclosed, but the value proposition supports a meaningful price point. If CoAsync saves 1 to 2 hours per document and processes 4x more COAs per shift, the labor cost savings for a quality team processing hundreds of COAs per month are substantial. A typical QA specialist earns $50,000 to $80,000 per year; if CoAsync saves 40% of a QA team of 10 specialists, it is worth $200,000 to $320,000 per year in labor savings — justifying a $30,000 to $100,000 ACV SaaS subscription with strong ROI.

---

## 5. Traction and Validation

- Deployment results from a mid-market food processor: 85% reduction in QA administrative work, 4x more COAs processed per shift, 1 to 2 hours saved per document, and new product onboarding completed in under one day.
- Backed by Y Combinator (S23 batch).
- Three public YC launches showing iterative product evolution: from food traceability to food quality to the AI back office positioning.
- Founder Diva Avaya Sharma has presented at the World Economic Forum Centre for Advanced Manufacturing and Supply Chains SmartStart initiative and the ITU AI for Good Global Summit organized in partnership with the United Nations.

---

## 6. Competitive Landscape

| Player | Approach | Gap vs. CoAsync |
|---|---|---|
| SafetyChain / Alchemy | QMS for food compliance | Workflow-focused, not AI-native document extraction |
| TraceGains | Supplier document management | Data entry-heavy, no AI drafting |
| Veeva Vault QMS | Pharma-first, food adjacency | Expensive, complex, not food-specific |
| Generic ERP modules (SAP, Oracle) | Broad QMS within ERP | Requires extensive configuration, no AI extraction |
| CoAsync | AI extraction + COA drafting | AI-native, food-specific, affordable |

Existing QMS vendors focus on workflow routing and record-keeping, but still require humans to manually extract and enter data from supplier documents. CoAsync attacks the extraction and drafting layer — the most labor-intensive step. This AI middleware positioning allows CoAsync to integrate with existing systems rather than competing directly with them.

---

## 7. Team

**Diva Avaya Sharma** — Founder. Stanford University (BS). Prior experience at Ancestry.com, Facebook, Johnson and Johnson, and Stanford School of Medicine. Inventor of a patented remote patient monitoring device. Founded Flair Telehealth (previous company). Presented at WEF and ITU AI for Good summits.

The founder's background spans consumer tech, healthcare, and prior startup experience. The pivot from healthcare to food quality compliance reflects finding a more tractable initial beachhead — regulated industry document workflows are structurally similar across healthcare, food, and pharma. The team size of 3 is lean but appropriate for early-stage SaaS.

---

## 8. Go-to-Market Strategy

Cognitio Labs' initial GTM focus is mid-market food processors. Key GTM elements include: COA workflow as beachhead (near-universal, repeatable entry point), compliance urgency as motivation (FDA/FSMA requirements create genuine urgency — failures result in recalls and warning letters), case study-driven sales (85% reduction in admin work is a powerful proof point), WEF and ITU network for executive reach, and adjacent expansion into pharma, cosmetics, and medical devices.

---

## 9. Risks and Mitigations

**Document format diversity:** Supplier COAs arrive in hundreds of different formats. AI extraction accuracy is the core technical risk. Mitigation: Machine learning improves with volume; initial deployments include human review as a quality gate.

**Regulatory liability:** If CoAsync produces an incorrect COA that leads to a compliance failure or product recall, the liability exposure is significant. Mitigation: Human-in-the-loop approval workflow (AI drafts, humans approve).

**Small team execution:** 3-person team selling to enterprise food manufacturers with long sales cycles is challenging. Mitigation: YC network and the documented case study provide credibility.

**Pivot history:** The company has pivoted from healthcare (Flair Telehealth) to food quality. Mitigation: The S23 batch and documented case study results suggest meaningful product-market fit has been found.

---

## 10. Investment Thesis

Food quality compliance is a mandatory, recurring workflow for every food manufacturer. COA processing is the clearest, most universal entry point: every shipment requires a COA, and the current process is manual, slow, and error-prone. CoAsync's documented results (85% reduction in admin work, 4x throughput improvement) are among the most concrete outcome metrics seen in the AI workflow automation space. The founder's regulated-industry background (J&J, Stanford Medicine, patented medical device) gives her credibility and domain knowledge that is hard to replicate. The AI middleware positioning — augmenting rather than replacing existing QMS systems — is the right go-to-market approach for an early-stage company selling into a risk-averse, compliance-driven industry. The expansion path from food to pharma, cosmetics, and medical devices is a natural adjacency that could multiply the addressable market.

---

## 11. Key Metrics to Track

- Number of food manufacturing customers (active paying accounts)
- COA volume processed per month (platform throughput)
- Accuracy rate of AI-extracted data vs. manual verification
- Average time saved per COA vs. manual baseline
- Customer gross revenue retention
- Expansion revenue from additional document types per customer
- Average contract value and ARR growth
- Time from customer onboarding to first COA processed
- Number of ERP and QMS integrations live
- Pipeline by industry vertical (food vs. pharma vs. cosmetics)

---

## Founder Questions

1. What is the current ARR and how many paying customers are live with CoAsync?
2. The 85% reduction in QA administrative work — how was this measured, and does it reflect a specific customer or an average across the customer base?
3. What percentage of supplier COAs arrive as machine-readable PDFs vs. scanned images vs. proprietary formats, and how does extraction accuracy differ across these categories?
4. How do you handle the liability question when a QA team approves a CoAsync-drafted COA that contains an AI extraction error — what is your contractual and operational approach?
5. What is the ERP and QMS integration roadmap — which systems do your current customers use, and how is CoAsync embedded in their existing workflow?
6. The company originally launched as Flair Telehealth — what caused the pivot to food quality, and is any technology from the original product reused in CoAsync?
7. What does the typical sales cycle look like for a mid-market food manufacturer — who is the buyer (VP Quality, VP Operations, CIO), and how long from first contact to contract?
8. Have you had any customer conversations in pharma or medical devices, and what are the differences in the document workflows and regulatory requirements?
9. What is your current team structure — who handles product and engineering vs. sales and customer success, and what are the next hires you are prioritizing?
10. What would it take to 10x the number of COAs processed per month — is the bottleneck sales, onboarding, or engineering capacity?
"""

analyses["cognition-ip"] = """# Investment Memo: Cognition IP

**Batch:** W18 | **Stage:** Growth | **Location:** San Francisco, CA | **Industries:** Legal, AI, B2B

---

## 1. Executive Summary

Cognition IP is a technology-powered intellectual property law firm founded through YC W18. The firm offers flat-fee patent and trademark filing, prosecution, and portfolio management with a documented 91% patent approval rate — competitive with top-20 US law firms against an industry average of approximately 55%. The firm has served hundreds of fast-growing companies from YC, TechStars, a16z, 500 Startups, and Founder Institute, plus Fortune 500 enterprises including Apple, Salesforce, Hewlett Packard, AstraZeneca, and Texas Instruments. With 12 team members including attorneys with 15+ years at AmLaw 50 and Vault 20 firms, Cognition IP has grown almost entirely through word of mouth since 2018.

---

## 2. Problem and Market Opportunity

Intellectual property protection is a strategic priority for technology startups but the traditional law firm model creates significant barriers: hourly billing is unpredictable and expensive (senior partner rates at top firms exceed $1,000 per hour), timelines from engagement to filing are measured in months, and small startups lack negotiating leverage to demand responsiveness from large firms. Meanwhile, using low-quality IP counsel produces inferior applications — the 55% average USPTO approval rate across US law firms reflects the quality gap in the market.

The US patent filing market involves approximately 650,000 applications annually. At typical legal fees ranging from $10,000 to $25,000 per non-provisional application at premium firms, the addressable market for patent filing and prosecution services alone is $6B to $16B annually. The trademark market adds further volume.

---

## 3. Product and Technology

Cognition IP's product is an optimized outside IP counsel service, differentiated by three technology-driven capabilities:

- **Proprietary case management portal:** Reduces administrative overhead, enabling attorneys to focus on substantive legal work rather than billing and status tracking.
- **AI-enabled patent search tools:** Used for patentability searches and prior art analysis, enabling faster and more comprehensive landscape analysis.
- **AI-assisted patent drafting templates:** Accelerate the drafting process while maintaining quality standards derived from Fortune 5 best practices.

All legal work is handled by qualified patent attorneys — AI augments speed and efficiency but does not replace attorney judgment. The model supports competitive flat-fee pricing, 4 to 6 week filing timelines (vs. months at traditional firms), and a 91% historical USPTO approval rate.

---

## 4. Business Model and Revenue

Cognition IP operates on a fixed-fee model: provisional patent applications, non-provisional applications, trademark filing, Freedom to Operate searches, and IP strategy engagements. Standard communications are included at no extra charge; USPTO fees are paid separately by clients; payment is collected upfront before work begins. With 12 team members and a multi-year client base, the firm likely operates in the $2M to $5M ARR range.

---

## 5. Traction and Validation

- **91% historical patent approval rate** vs. approximately 55% industry average — the firm's primary sales credential.
- **Hundreds of clients** served since 2018, including companies from YC, TechStars, a16z, 500 Startups, and Founder Institute, and enterprise clients including Apple, Salesforce, HP, AstraZeneca, and Texas Instruments.
- **7+ years of operation** with team grown to 12 members — achieved almost entirely through word-of-mouth referrals.
- **Media presence:** TechCrunch, VentureBeat, Today's General Counsel, Harrity and Harrity Top 400 US Firms, Law.com, and TEDx.
- **Case studies:** Synvivia (biotech patent and patentability search), Rejuvenation Technologies (pre-fundraise patent filing), Tradewind BioScience (freedom-to-operate for investor pitch).
- Competitive with top 20 US law firms in USPTO results: low average office actions, high efficiency scores with USPTO examiners.

---

## 6. Competitive Landscape

| Category | Examples | Gap vs. Cognition IP |
|---|---|---|
| AmLaw 50 IP firms | Finnegan, Fish and Richardson | Expensive (hourly), slow, inaccessible to startups |
| Boutique IP firms | Numerous | Variable quality, often still hourly |
| Document mills | LegalZoom, Inovia | Low quality, high rejection rates, no attorney guidance |
| In-house IP tools | Anaqua, CPA Global | Patent management, not drafting and prosecution |
| AI-native IP startups | PatSnap, Specifio | Drafting assistance, not full-service counsel |
| Cognition IP | Full service, flat-fee, tech-powered | Top-firm quality at startup accessibility |

Cognition IP occupies a genuinely underserved position: few firms have credibly closed both the quality gap and the pricing gap simultaneously. The 91% approval rate is the quantitative proof that quality is not being sacrificed for affordability.

---

## 7. Team

**Andrew Tjang** — Co-founder and CEO. Serial entrepreneur background, technical co-founder. YC W18 alum. Built and scaled the firm from inception.

**Ed Steakley** — Managing Shareholder and COO. Former Senior Patent Counsel at two Fortune 5 companies including Apple, with a software engineering background. Joined as Managing Shareholder in 2020.

**Rajesh Fotedar** — Managing Shareholder (Trademarks and Copyright). IP attorney specializing in trademark and copyright.

**Additional attorneys:** Saleh Kaihani, Nashaat T. Nashed, Justin White, Rafael Bustamante — each with 15+ years at prestigious firms.

The combination of a tech-focused CEO with a Fortune 5 patent counsel as legal leader is the right organizational pairing for a tech-powered law firm. Ed Steakley's Apple background is a meaningful credibility anchor in conversations with tech startup founders.

---

## 8. Go-to-Market Strategy

Cognition IP's GTM has been primarily word-of-mouth and community: YC network (continuous pipeline of IP-ready startups), accelerator partnerships (TechStars, 500 Startups, Founder Institute, On Deck), VC network referrals (a16z portfolio), media and speaking (TechCrunch, VentureBeat, TEDx), and complimentary consultation as a zero-friction engagement entry point.

The fixed-fee transparency website messaging is itself a marketing differentiator — founders research IP counsel online, and predictable pricing is a highly searched topic.

---

## 9. Risks and Mitigations

**AI disruption of legal drafting:** Generative AI is improving at patent claim drafting, which could compress the quality premium Cognition IP commands. Mitigation: The firm already uses AI as an internal tool; attorney judgment for office action responses and claim strategy is harder to automate.

**Attorney retention:** The firm's quality depends on its attorneys. A departure of a key attorney would be a significant risk. Mitigation: Team has expanded to 12, reducing key-person concentration.

**Scalability ceiling:** A law firm model scales with attorney headcount, not software. Mitigation: AI-assisted drafting and case management tools improve attorney productivity.

**Startup market cyclicality:** Startup IP spend contracts in funding downturns. Mitigation: Enterprise clients (Apple, HP, AstraZeneca) provide revenue stability.

---

## 10. Investment Thesis

Cognition IP has done something genuinely difficult: it has built a legal practice that delivers top-tier results (91% approval rate, AmLaw 50 attorney pedigree) at startup-accessible pricing and timelines. After 7+ years, the firm has grown through word-of-mouth to serve hundreds of clients across the startup ecosystem and Fortune 500, without external investment. This is a profitable, self-sustaining business with a proven model. From a VC perspective, the interesting questions are about ceiling and scalability: can the tech-powered model create enough attorney leverage to scale revenue significantly? The AI-native IP tools being developed internally could be the lever that changes the unit economics — if AI reduces drafting time by 50%, the same attorney team can service 2x the clients. Investment would focus on accelerating the technology buildout and penetrating the larger enterprise market more aggressively.

---

## 11. Key Metrics to Track

- Annual recurring revenue and YoY growth rate
- Number of patent applications filed per month
- USPTO approval rate (maintained at 91% as volume scales)
- Average revenue per client per year
- Revenue split: startup vs. enterprise clients
- Attorney utilization rate and capacity
- Client NPS and referral rate
- Average time from engagement to filing (target: 4 to 6 weeks)
- Number of office actions per application (a proxy for application quality)
- AI tool productivity impact: average drafting time per application over time

---

## Founder Questions

1. What is the current ARR and gross margin, and how has revenue growth trended over the past three years?
2. The 91% USPTO approval rate is central to the firm's positioning — how is this calculated (all applications, non-provisional only, after RCEs?), and how has it trended as the firm has scaled?
3. How much of revenue today comes from startups vs. enterprise clients, and is the enterprise segment growing faster or slower than the startup segment?
4. You mention AI-enabled patent search and drafting templates — how much has this technology reduced attorney hours per application, and what is the next investment you would make in the internal tech stack?
5. What is the primary bottleneck to scaling revenue — attorney headcount, sales and marketing, or the complexity of integrating new clients into the tech-powered workflow?
6. How does the firm handle the tension between tech-powered efficiency and the reality that some prosecution matters (complex office actions, inter partes reviews) require intensive attorney time that resists automation?
7. Have you explored productizing any of your internal technology (case management portal, AI search tools) as standalone software that other law firms could license?
8. What is the firm's geographic expansion strategy — is there appetite to file and prosecute IP in international jurisdictions directly, or will you continue partnering with local counsel internationally?
9. How do you protect against a key attorney departing, and what is the succession plan for the legal leadership of the firm?
10. What would you do with a $5M investment — would the priority be hiring attorneys to scale capacity, investing in the technology platform, or building a sales function to target enterprise clients more aggressively?
"""

for slug, content in analyses.items():
    path = os.path.join(BASE, slug, "analysis.md")
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Written: {slug}")
    else:
        print(f"Skipped (exists): {slug}")

print("Done.")
