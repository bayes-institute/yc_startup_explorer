import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

def write_file(slug, content):
    path = os.path.join(BASE, slug, "analysis.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Written: {slug}/analysis.md")

# ============================================================
# screenpipe
# ============================================================
screenpipe = """# Investment Memo: screenpipe

**Batch:** S26 (Summer 2026)
**Stage:** Pre-seed / Seed
**Location:** San Francisco, CA
**Website:** https://screenpipe.com
**Analyst Date:** August 2026

---

## 1. Executive Summary

screenpipe is building a local-first, open-source AI memory layer that continuously records a user's screen and audio, makes everything searchable, and powers AI agents that can act on that context. The company sits at the intersection of three converging trends: the proliferation of agentic AI workflows, the enterprise need for deep work context, and growing demand for privacy-preserving AI infrastructure. With a sole technical founder carrying an unusually high-signal background and a YC S26 backing with Gustaf Alstromer as partner, screenpipe represents an early-stage bet on persistent AI context becoming as foundational as cloud storage. The risk profile is elevated given team size and product maturity, but the upside case -- becoming the memory substrate for enterprise AI agents -- is substantial.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | screenpipe |
| Founded | 2024 |
| Batch | YC S26 |
| Team Size | 2 |
| Stage | Early-stage |
| Revenue Model | SaaS (B2B / Enterprise) |
| Deployment | macOS, Windows, Linux; local-first with optional cloud |

screenpipe captures everything a user sees, hears, and does on their computer, stores it in a local database, and surfaces it through a search interface and SDK that AI agents can query. It positions itself as the context and memory layer that enterprise AI agents have been missing -- a private, auditable, open-source alternative to closed cloud memory systems. The product supports individual power users as well as enterprise-wide rollouts with admin controls, MDM deployment, and audit trails.

---

## 3. Problem and Market Opportunity

**The Problem**

AI agents are increasingly capable, but they operate without persistent memory of what actually happened at work. Every conversation with an LLM starts from scratch. Knowledge is siloed across Zoom calls, Slack threads, browser sessions, and handoffs -- none of it searchable by an agent in real time. Reconstructing work context wastes hours and makes agents fundamentally unreliable for complex, multi-step enterprise tasks.

**Why Now**

The agentic AI wave (2024-2026) has created millions of AI agent deployments that share one critical weakness: no persistent, private, on-device context layer. Cloud-based memory solutions create HIPAA, GDPR, and enterprise data-residency problems. Rewind.ai demonstrated consumer demand for screen-record-as-memory but closed-source architecture precluded enterprise adoption. screenpipe fills the gap with a local-first, source-available alternative that IT teams can audit.

**Market Opportunity**

- Knowledge workers globally: approximately 1 billion
- Enterprise AI agent software market: projected to exceed $50B by 2028
- Adjacent vertical: HIPAA-compliant healthcare documentation, regulated-industry AI context
- Platform play: if screenpipe becomes the standard local AI memory layer, it can expand into agent marketplaces, enterprise data connectors, and verticalized agent products

---

## 4. Product and Technology

**Core Product**

- Continuous screen and audio capture running locally on the user device
- OCR and speech-to-text processing on-device (no data sent to cloud in local-only mode)
- A local SQLite/vector database accessible via REST API and SDK
- AI agents that query this context layer to answer questions, draft summaries, and trigger follow-up workflows

**Key Capabilities**

- Search: Ask what happened in a meeting last Tuesday and get a grounded answer from recorded context
- Agent execution transparency: Full audit trail of what triggered an agent, what context it used, and what it did
- App exclusions and redaction: Users can exclude specific apps, windows, or URLs and redact sensitive fields on-device before storage
- Connections: Integrates with Obsidian, HubSpot, Slack, and other tools via a connector SDK
- Enterprise workspace: Centralized device management, identity, policies, storage, and audit trails

**Technical Differentiation**

- Source-available (open-core): enterprise IT can audit the codebase before deployment -- a meaningful advantage in regulated verticals
- Local-first architecture: eliminates the cloud-processing surface that makes HIPAA, SOC 2, and GDPR compliance costly
- Open API and SDK: enables a third-party ecosystem of agents and integrations
- Cross-platform: macOS, Windows, Linux -- rare among consumer-grade AI recall tools

**Healthcare Vertical Signal**

screenpipe has published specific healthcare positioning around HIPAA-compliant local-only PHI capture. This represents a deliberate vertical wedge into a high-willingness-to-pay segment where closed-source cloud tools are structurally blocked.

---

## 5. Business Model

**Current Model**

- SaaS subscription for individual and team tiers
- Enterprise workspace tier with admin controls, MDM, and audit trails (higher ACV)
- Open-core model: free/open-source core drives distribution; enterprise features are proprietary

**Revenue Drivers**

- Per-seat or per-device licensing for enterprise workspace
- Potential future revenue from agent marketplace and connector ecosystem
- Healthcare and regulated-industry verticals command premium pricing

**Unit Economics Thesis**

Enterprise AI tooling typically commands $20-100+ per seat per month at scale. With a land-and-expand motion from individual to team to enterprise, CAC should be efficient given the open-source community channel. Gross margins should exceed 80% given the local-compute architecture avoids large cloud infrastructure costs.

---

## 6. Traction and Milestones

- YC S26 acceptance (highly selective; Gustaf Alstromer as partner signals quality bar)
- Product shipping across macOS, Windows, and Linux
- Published GitHub repository indicating open-source community traction
- Active developer community (Discord referenced on site)
- Healthcare use-case page published, suggesting pipeline or customer conversations underway
- Integration ecosystem includes Obsidian, HubSpot, Slack -- signals enterprise-readiness thinking
- 1 engineering job posting active

Note: As an S26 company, revenue and customer numbers are not yet public. Traction metrics should be requested directly from the founder.

---

## 7. Competitive Landscape

| Competitor | Approach | screenpipe Advantage |
|---|---|---|
| Rewind.ai | Screen capture plus AI search; macOS only; closed-source | Local-first, open-source, cross-platform, enterprise workspace |
| Microsoft Recall | Windows 11 built-in; limited API surface | Open API/SDK, cross-platform, auditable, full agent layer |
| Notion AI / Confluence AI | Document-focused; no screen/audio capture | Captures implicit work context, not just explicit documents |
| Mem.ai / Obsidian AI | Note-taking plus AI search | Captures all work context automatically, not just what user writes |
| Cloud AI agent memory products | Cloud memory with privacy risks | On-device privacy; suited for regulated industries |

**Key Moat Drivers**

1. Open-source community creates distribution and ecosystem lock-in
2. Local-first architecture addresses a structural enterprise compliance need that cloud tools cannot easily replicate
3. Agent SDK creates developer adoption flywheel
4. Enterprise workspace features create organizational switching costs

---

## 8. Team

**Louis Beaumont -- Founder**

- Former French intelligence (DGSE/equivalent) -- signals high operational security awareness, directly relevant to the privacy-first thesis
- Turned down early offers from OpenAI, Cursor, and Mercor -- demonstrates credibility and optionality judgment
- Built a five-figure video game bots business at age 14 -- technical ability and entrepreneurial instinct from early age
- Survived leukemia at 13 -- personal resilience signal often correlated with founder durability

Assessment: Unusually high-signal solo founder. The intelligence background aligns strategically with the privacy and security positioning. The team of 2 is the primary risk; a co-founder or early engineering hire with enterprise GTM experience would meaningfully de-risk execution.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Tiny team (2 people) | High | YC network; open-source community as force multiplier |
| Microsoft Recall commoditizes core capture feature | High | SDK/agent ecosystem, enterprise compliance layer, open-source moat |
| Enterprise sales requires GTM expertise not evident in team | Medium | Gustaf Alstromer as advisor/partner; early GTM hire |
| Privacy backlash from employees over always-on recording | Medium | Opt-in architecture, granular exclusions, redaction controls |
| Open-source fork risk | Low-Medium | Enterprise workspace remains proprietary; network effects in connector ecosystem |
| HIPAA/GDPR compliance complexity | Medium | Local-only architecture structurally avoids most compliance scope |

---

## 10. Financial Overview

| Metric | Detail |
|---|---|
| Funding Round | YC S26 (standard $500K SAFE plus pro-rata) |
| Prior Funding | Unknown |
| Revenue | Pre-revenue or early revenue (S26 is very early stage) |
| Burn Rate | Estimated low given 2-person team |
| Use of Funds | Engineering headcount, enterprise GTM, ecosystem development |

The company is at the earliest stage of commercialization. The investment thesis depends on the founder's ability to scale past the open-source community phase into a repeatable enterprise motion.

---

## 11. Investment Recommendation

**Recommendation: Conditional Interest -- Request Diligence Meeting**

screenpipe addresses a real and growing enterprise need with a technically differentiated, privacy-first approach that is structurally defensible against both cloud competitors and Microsoft Recall. The founder's background is exceptional for a privacy-infrastructure product. The open-source GTM is efficient and the enterprise workspace feature set demonstrates commercial intent.

Primary concerns are team size (effectively a solo technical founder), early commercial stage, and Microsoft's potential API expansion of Recall. The healthcare vertical is a credible high-ACV wedge if pursued with appropriate compliance resources.

Suggested Terms: Participate in YC standard SAFE at the S26 valuation cap. Follow-on reserved for Series A contingent on enterprise revenue traction (target: greater than 10 paying enterprise customers or greater than $500K ARR within 18 months).

---

## 10 Questions for the Founder

1. **Traction:** What is the current number of active users (free and paid), and do you have any enterprise customers or pilots under contract? What is MRR today?

2. **Microsoft Recall:** Windows 11 Recall occupies a similar space on Windows. How do you think about that competitive dynamic, and what does your user breakdown look like across OS platforms?

3. **GTM motion:** You are a solo technical founder. How are you acquiring enterprise customers today -- is it inbound from the open-source community, outbound sales, or partnerships? Who handles commercial conversations?

4. **Open-source monetization:** What percentage of GitHub users convert to paid plans, and what drives conversion? Where exactly does the open-core line sit today?

5. **Healthcare strategy:** You have published healthcare-specific positioning. Do you have active healthcare customers or pilots? What does the HIPAA compliance roadmap look like and what resources does it require?

6. **Team building:** You are a team of 2. What are the next 2-3 hires and what is the sequencing -- engineering first, or commercial/GTM?

7. **Data architecture:** What happens to the local database if a user leaves the company? How does the enterprise workspace handle portability, device offboarding, and retention policy enforcement at scale?

8. **Agent ecosystem:** Do you have third-party developers building on your SDK today? What is the current state of the connector/agent marketplace?

9. **International and regulated markets:** Beyond US healthcare, which regulated verticals or geographies are you actively pursuing? How must the product evolve for GDPR-compliant EU enterprise deployments?

10. **Founder story:** You turned down early-stage roles at OpenAI, Cursor, and Mercor. What was the insight that made you believe the memory/context layer was a bigger opportunity, and how has that thesis evolved since you started building?
"""

# ============================================================
# scritch
# ============================================================
scritch = """# Investment Memo: Scritch

**Batch:** W24 (Winter 2024)
**Stage:** Seed / Early Series A
**Location:** San Francisco, CA
**Website:** https://www.scritchai.com
**Analyst Date:** August 2026

---

## 1. Executive Summary

Scritch is building an AI-native voice and communication platform purpose-built for veterinary practices, starting with an AI receptionist named Emily that handles appointment scheduling, client phone calls, and pet care communication 24/7. The company occupies a clear white space: veterinary clinics are chronically understaffed, face high call volumes of repetitive nature, and have been systematically underserved by healthcare software incumbents focused on human medicine. The founding team is technically exceptional -- a Princeton ML engineer from Tesla Autopilot and a Cornell CS engineer from Amazon -- and the domain specificity creates a defensible wedge against horizontal AI voice agents. The stated ambition to build the AI operating system for veterinary care signals a deliberate platform play that extends well beyond receptionist automation.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Scritch |
| Founded | 2023 |
| Batch | YC W24 |
| Team Size | Not disclosed |
| Stage | Seed |
| Revenue Model | B2B SaaS, per-practice subscription |
| Target Customer | Veterinary practices (independent clinics to multi-location groups) |

Scritch automates the front desk of veterinary practices with a fully customizable AI voice agent. The agent, branded as Emily, handles inbound calls, books appointments, manages reminders, and communicates with pet owners around the clock. The product is designed to reduce staff burden on high-volume, low-complexity calls while maintaining the warm, practice-specific tone that veterinary clients expect.

---

## 3. Problem and Market Opportunity

**The Problem**

Veterinary practices face a persistent staffing crisis. Front-desk staff handle an overwhelming volume of routine calls -- appointment scheduling, prescription refills, follow-up care questions, after-hours inquiries -- that consume time and drive burnout. Missed calls translate directly to missed revenue: a clinic that cannot answer the phone at 7pm loses the booking. Meanwhile, the average practice cannot afford to hire additional reception staff at prevailing wages.

**The Veterinary Market**

- Approximately 30,000 veterinary practices in the US
- Veterinary services market: approximately $60B in the US, growing at roughly 7% CAGR driven by post-COVID pet ownership trends
- Average practice revenue: $1-5M per year depending on size and specialty
- Staff turnover in veterinary front-desk roles is high industry-wide
- Veterinary software incumbents (Cornerstone, ImproMed, AVImark) are legacy systems with poor AI integration

**Platform Expansion**

Once Scritch owns the front desk, natural adjacencies include post-visit follow-up automation, pet care education messaging, prescription refill management, multi-location group coordination, and deeper EHR/PMS integration. The AI operating system framing signals intentional platform architecture.

---

## 4. Product and Technology

**Core Product: Emily, AI Veterinary Receptionist**

- Voice agent purpose-built for veterinary communication, not a horizontal voice AI with a veterinary skin
- Handles inbound calls 24/7 with practice-specific customization (greetings, protocols, appointment types)
- Books appointments directly into the practice management system
- Manages client phone communications and pet care messaging
- Positioned as an all-in-one solution for client communication

**Technical Differentiation**

- Domain-specific training on veterinary terminology, appointment types, triage protocols, and pet care communication
- Deep integration with practice management systems required for real-time calendar access
- Per-practice customization addresses the fragmentation of the veterinary market
- Voice quality and natural conversation flow are critical in a healthcare-adjacent setting where client trust is paramount

**Why Veterinary-Specific Matters**

Horizontal AI voice agents can theoretically be configured for veterinary use, but the configuration burden, domain knowledge gap (medical terminology, triage logic, controlled substance questions), and PMS integration work create a substantial moat for a domain-native solution. Veterinary practices do not have the technical resources to configure general-purpose agents.

---

## 5. Business Model

**Current Model**

- Monthly SaaS subscription per practice
- Estimated pricing in the range of $200-600 per month per location (comparable to human answering service costs of $300-800 per month)
- Potential usage-based components (minutes handled, appointments booked)
- Multi-location group practices represent a higher-ACV segment

**Revenue Drivers**

- Clear ROI: replacing or augmenting a $18-22 per hour front-desk employee with an AI agent at a fraction of the cost
- Expansion into multi-location veterinary groups (private equity consolidation is accelerating; PE-backed groups now own approximately 25% of practices)
- Upsell into additional product lines (post-visit comms, reminder automation, client education)

**Unit Economics Thesis**

If average ACV is approximately $4,800 per year per clinic across 30,000 US clinics, the addressable revenue is approximately $144M at full US penetration. Multi-location group expansion and international markets extend the opportunity further. CAC should be moderate given the tight-knit veterinary community, strong word-of-mouth, and trade show effectiveness. Churn should be low given workflow integration depth.

---

## 6. Traction and Milestones

- YC W24 acceptance -- one of the most competitive batches in recent years
- Live product with demo-available AI receptionist (Emily)
- 1 active job posting -- suggests active growth phase
- Inbound demo request pipeline evident from website
- No public customer count or revenue figures available

Note: As a W24 company now approximately 18 months past batch, meaningful revenue traction should exist. Specific MRR and customer counts must be confirmed in diligence.

---

## 7. Competitive Landscape

| Competitor | Approach | Scritch Advantage |
|---|---|---|
| Weave / Podium | Multi-industry practice communication | Not veterinary-specific; lacks voice agent capability |
| PetDesk / PetReach | Veterinary client engagement (messaging) | Scritch adds inbound voice/call handling |
| Bland AI / Synthflow | Horizontal AI voice agents | Not veterinary-trained; high configuration burden for practices |
| VetBadger / VetPetMD | Veterinary scheduling tools | Not AI-native; no voice agent capability |
| Human answering services | $300-800 per month, limited hours | Scritch is 24/7, lower cost, fully integrated |

**Competitive Moat**

1. Domain-specific veterinary training is difficult and slow to replicate for horizontal competitors
2. PMS integrations, once built, create switching costs
3. Tight veterinary professional community benefits first-mover word-of-mouth dynamics
4. First-mover advantage in a market where AI adoption is just beginning

---

## 8. Team

**Claire Lee -- Co-Founder and CEO**

- Princeton University: Neuroscience and Machine Learning (rare dual focus; directly relevant to the product)
- Tesla Autopilot AI team: trained neural networks on production autonomous driving -- demonstrates comfort with high-stakes, real-world ML deployment
- Domain knowledge of both AI systems and biological/clinical contexts

**Rachel Lee -- Co-Founder and CTO**

- Cornell University: Computer Science
- Amazon: Software engineer on the Amazon detail page -- one of the highest-traffic, highest-complexity surfaces in the world; signals engineering rigor and scale experience

Assessment: Exceptional founding team for this specific problem. Claire's ML/neuroscience background directly informs AI system design; Rachel's Amazon-scale engineering experience provides infrastructure credibility. The CEO/CTO pairing covers both commercial and technical leadership. The primary gap is veterinary domain expertise -- understanding how deeply they have immersed in vet practice operations is important diligence.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Horizontal AI voice agents commoditize the space | Medium | Domain specificity and PMS integration depth create durable moat |
| PMS integration complexity slows sales cycles | Medium | Build integrations with top 3-5 PMS platforms to cover more than 70% of market |
| Veterinary practices are cost-sensitive SMBs | Medium | Clear ROI: replace approximately $2K per month front-desk cost with approximately $400 per month AI |
| Team has no apparent veterinary domain background | Medium-Low | Deep customer discovery via demo pipeline; veterinary advisory board recommended |
| Platform expansion requires significant engineering resources | Low-Medium | Focus on receptionist wedge first; expand only after retention is proven |
| PE consolidation requires enterprise sales motion | Low | Opportunity as much as risk; group deals equal higher ACV |

---

## 10. Financial Overview

| Metric | Detail |
|---|---|
| Funding Round | YC W24 SAFE plus likely prior/subsequent seed round |
| Revenue | Should have meaningful MRR given 18 months post-batch |
| Target ARR (12 months) | $500K-$2M based on comparable vertical AI SaaS companies |
| Key Cost Drivers | Voice AI infrastructure (LLM plus telephony), sales, engineering |

Scritch is approximately 18 months past YC batch, which means commercial traction should be quantifiable. The benchmark for a W24 company raising a follow-on would typically be $50K-$200K+ MRR with strong month-over-month growth.

---

## 11. Investment Recommendation

**Recommendation: High Interest -- Prioritize Diligence Meeting**

Scritch is one of the cleaner vertical AI SaaS setups in this cohort: a well-defined, underserved market, a clear and quantifiable ROI proposition, a technically elite founding team, and a logical platform expansion path. The veterinary market is large enough to build a substantial standalone business, and the dynamics (fragmented, analog operations, high call volume, staffing shortage) are ideal for AI automation.

The primary diligence questions are around commercial traction (has the product achieved retention and expansion in practice?) and competitive positioning against horizontal voice AI vendors. If MRR is tracking north of $100K with strong retention, this is a compelling seed investment.

Suggested Terms: Lead or co-lead a $2-4M seed extension or Series A at market valuation, contingent on confirmed MRR and retention data. Target 10-15% ownership.

---

## 10 Questions for the Founders

1. **Traction:** What is Scritch's current MRR, number of active clinic customers, and monthly net revenue retention? How has growth trended over the last 6 months?

2. **Retention and churn:** What is the average tenure of a Scritch customer, and what are the primary reasons for churn when it occurs?

3. **Call handling edge cases:** How does Emily handle emergency triage calls, distressed clients, or calls in languages other than English? What is the escalation protocol when the AI cannot handle a call?

4. **PMS integrations:** Which practice management systems are you currently integrated with? How long does a new integration take to build, and what is the installation and onboarding experience for a clinic?

5. **Sales motion:** How are you acquiring new clinic customers today? What is the average sales cycle length, and who at the clinic makes the purchase decision?

6. **Pricing and ACV:** What is the current pricing structure and average ACV per customer? Have you experimented with usage-based pricing such as per-call or per-appointment-booked models?

7. **Competition:** Have you encountered Bland, Synthflow, or other horizontal voice AI vendors in competitive deals? How do you differentiate in those conversations?

8. **Platform roadmap:** The tagline is AI operating system for veterinary care. What are the next 1-2 product extensions beyond the AI receptionist, and what customer signals are informing the roadmap?

9. **Domain expertise:** Neither founder has a veterinary background. How have you built domain knowledge, and do you have a veterinary advisor or clinical champion who shapes the product?

10. **Group practice strategy:** Private equity consolidation is accelerating in veterinary. Are you actively pursuing multi-location group accounts? How does the enterprise/group deal motion compare to your single-clinic motion?
"""

# ============================================================
# seals-ai
# ============================================================
seals_ai = """# Investment Memo: Seals AI

**Batch:** S24 (Summer 2024)
**Stage:** Seed / Early Series A
**Location:** San Francisco, CA
**Website:** https://www.hireseals.ai
**Analyst Date:** August 2026

---

## 1. Executive Summary

Seals AI is building a suite of AI employees for wholesalers and distributors -- autonomous agents that handle quoting, order intake, payment collection, purchase order placement, and ERP data entry. The company targets a $100B payroll expense base across 700,000 US wholesalers and distributors whose sales and operations remain stubbornly manual, conducted via phone and email. The founding team is a rare combination: a second-time YC founder with proven operator GTM credibility (Luis Garcia, $6.3M ARR grocery delivery), a veteran enterprise software CTO (Heber Garza, 18 years of code), a prolific product engineer (Javier Gonzalez), and a senior executive with enterprise sales at scale (Fernando Huerta, grew AT&T Mexico from zero to $120M ARR). Early metrics -- sub-30-second response time, claimed plus-40-percent revenue growth for customers, 24/7 coverage -- and a live customer base across the US and LATAM make this one of the more commercially grounded vertical AI agent plays in the S24 cohort.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Seals AI |
| Founded | 2024 |
| Batch | YC S24 |
| Team Size | 4 |
| Stage | Seed / Early Series A |
| Revenue Model | B2B SaaS -- AI agents billed as software employees |
| Target Customer | Wholesalers and distributors (US and LATAM), 50-5,000 person operations |

Seals AI replaces the most labor-intensive, repetitive touchpoints in wholesale distribution sales operations with AI agents that communicate across every channel a customer uses. Six specialized AI employees each own a department -- quoting, order taking, payments, purchasing, customer support, ERP data entry -- sharing the same product catalog, ERP context, and customer history. They hand off across channels and report results in plain language to human supervisors.

---

## 3. Problem and Market Opportunity

**The Problem**

Wholesale distribution is the invisible backbone of physical commerce -- almost every product sold retail passes through a distributor. Yet the operating model is almost entirely analog: sales reps quote via phone, orders are taken by email, invoices are chased manually, purchase orders are typed into ERPs by hand. A distributor with $20M in revenue might employ 10-15 people doing work that generates no revenue but simply moves information between systems. Labor costs are the single largest operating expense, and the work is repetitive, error-prone, and difficult to scale.

**Market Sizing**

- 700,000 wholesalers and distributors in the US
- Estimated $100B in US payroll expenses addressable by automation
- LATAM distribution market is similarly underdeveloped with even lower technology adoption
- Average cost differential: a human order-taking employee costs $40-60K per year in salary plus benefits; an AI employee at $500-1,000 per month costs $6-12K per year

**Why Now**

LLM reasoning capability crossed the threshold in 2023-2024 to handle the unstructured, multi-turn conversations required in B2B sales (pricing negotiation, stock availability, custom order configurations). Prior RPA and chatbot approaches failed because they could not handle natural language complexity. Seals AI is built on the current generation of reasoning models.

---

## 4. Product and Technology

**The Six AI Employees**

1. Quoting Agent -- generates and sends quotes within less than 30 seconds of customer inquiry, 24/7
2. Order Intake Agent -- captures and confirms orders across email, WhatsApp, phone, and web
3. Payments Agent -- follows up on outstanding invoices, processes payments, reports status
4. Purchasing Agent -- places purchase orders with suppliers based on inventory triggers
5. Support Agent -- handles customer questions, order status, returns, and escalations
6. ERP Data Entry Agent -- writes confirmed transactions directly into SAP, Oracle, NetSuite, Odoo, and other ERPs

**Shared Context Layer**

All six agents share a unified view of the customer relationship, product catalog, and ERP state. This is the core technical challenge and moat: a single agent with ERP read/write access and real-time catalog context can do what previously required 3-4 human employees passing information by phone and email.

**Integration Stack**

- Native ERP integrations: SAP, Oracle, NetSuite, Odoo (covers majority of mid-market and enterprise distribution ERP)
- Multi-channel: email, WhatsApp, phone, web -- meeting customers where they already operate
- No migration required: sits on top of existing stack

**Headline Metrics**

- Response time: less than 30 seconds (versus hours for human sales reps)
- Customer-claimed revenue growth: plus 40 percent (from capturing previously-missed inbound)
- Coverage: 24/7 (eliminates after-hours lost sales)

---

## 5. Business Model

**Pricing Model**

- AI employees priced as a software subscription
- Estimated pricing: $500-2,000 per month per AI employee or per functional module
- Enterprise deployments for 50-5,000 person operations suggest higher ACV deals

**Revenue Drivers**

- Land with one agent (e.g., quoting) and expand to all six over time
- International expansion to LATAM where the team has operational experience
- Enterprise agreements with large distributor networks or buying groups

**Unit Economics Thesis**

If a mid-size distributor replaces 3 sales support FTEs at $50K per year each with Seals at $2,000 per month total, the customer saves $126K per year while Seals generates $24K ARR. Customer ROI exceeds 5x. At scale with hundreds of customers, the business model is compelling. Gross margins should be high given declining LLM inference costs and one-time integration work.

---

## 6. Traction and Milestones

- YC S24 acceptance with strong founder pedigree (Aaron Epstein as partner)
- Live customers across the USA and LATAM
- Specific operational scale mentioned: teams of 50-5,000 people handling volume
- Claimed plus-40-percent revenue growth for customers -- if auditable, a powerful sales metric
- ERP integrations with SAP, Oracle, NetSuite, Odoo live (high technical bar cleared)
- Prior combined track record: $6.3M ARR (Orchata W20), $120M ARR (AT&T Mexico)
- Team of 4 with no current open headcount -- capital-efficient operation

Note: Specific MRR, customer count, and retention data are not publicly disclosed and must be confirmed in diligence.

---

## 7. Competitive Landscape

| Competitor | Approach | Seals Advantage |
|---|---|---|
| Regie.ai / Copy.ai | AI for sales outreach content | Not agentic; not integrated into ERP or order workflow |
| Gong / Clari | Sales intelligence and forecasting | Analytics only; not workflow automation |
| Zapier / n8n | Workflow automation | Requires configuration; not AI-native; cannot handle unstructured conversations |
| Horizontal AI voice/chat agents | Bland, Synthflow, Vapi | Not distribution-specific; no ERP integration; high configuration burden |
| Internal IT / custom builds | Some large distributors may build in-house | Seals provides faster deployment, domain expertise, ongoing maintenance |

**Competitive Moat**

1. ERP integration depth (read/write access to SAP/Oracle/NetSuite) is a high barrier requiring significant build time and ongoing maintenance
2. Domain knowledge of distribution sales workflow is baked into agent design
3. Founder operational credibility in distribution (placed thousands of POs at Orchata) creates product-market alignment
4. LATAM presence and Spanish-language capability opens a large, underserved market

---

## 8. Team

**Luis Mario Garcia -- Co-Founder and CEO**

- Second-time YC founder (W20 -- Orchata grocery delivery, $6.3M revenue, 30K customers)
- Personally delivered 1,000 orders to talk to users -- deep operator mindset
- Placed thousands of purchase orders with wholesalers -- direct insight into the pain being solved
- Multi-function founder: designed software, operated warehouses, recruited engineers, fundraised

**Heber Garza -- Co-Founder and CTO**

- 18 years of coding experience
- Led engineering at a prior YC-backed startup scaled to 30,000 customers
- Track record of building enterprise-grade software at scale

**Javier Gonzalez -- Co-Founder**

- Built an app to 500,000 users solo -- extraordinary individual technical output
- Second-time YC founder; built and scaled four complex software applications
- Deep full-stack and product engineering capability

**Fernando Huerta -- Co-Founder**

- CS degree; made the first internet connection in LATAM in 1989 (regional tech pioneer)
- Launched AT&T in Mexico, grew from zero to $120M ARR as Marketing-Sales Director -- enterprise GTM at the highest level
- Operated at Orchata (W20) delivering 300K grocery orders to 30K customers

Assessment: One of the strongest founding teams in the S24 cohort. Four founders with highly complementary skills, prior collaboration (all worked together at Orchata/W20), domain expertise from Luis's direct experience placing wholesale purchase orders, and enterprise GTM credibility from Fernando's AT&T track record. The collaborative history significantly de-risks execution.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| ERP integration maintenance is expensive as ERPs update | Medium | Build on ERP-native APIs (SAP BTP, Oracle Integration Cloud); abstract integration layer |
| Distributors are conservative buyers; long sales cycles | Medium | Luis's operator credibility and warm network accelerate trust; start with SMB and expand |
| Plus-40-percent revenue growth claim needs validation | Medium | Request customer reference calls and auditable case studies in diligence |
| Horizontal AI competitors may build ERP integrations | Medium | Head start plus domain expertise plus customer relationships provide runway |
| LATAM currency and payment complexity | Low-Medium | Fernando's regional expertise directly addresses this; opportunity as much as risk |
| Dependency on LLM providers for core inference | Low | Model-agnostic architecture advisable; inference cost declining rapidly |

---

## 10. Financial Overview

| Metric | Detail |
|---|---|
| Funding Round | YC S24 plus likely seed or seed extension |
| Revenue | Should have meaningful ARR given 2-plus years of operations |
| Target ARR (12 months) | $1-3M based on customer description and team execution track record |
| Key Cost Drivers | LLM inference, ERP integration maintenance, sales and customer success |
| Gross Margin Target | 70-80% plus (software-like; LLM costs declining) |

As an S24 company with an experienced team and a live customer base, this company should have quantifiable revenue metrics. The benchmark for a Series A raise from this profile would typically be $1M+ ARR with strong month-over-month growth and demonstrable retention.

---

## 11. Investment Recommendation

**Recommendation: Strong Interest -- Fast-Track Diligence**

Seals AI presents one of the most credible vertical AI agents plays in the S24 cohort. The founding team is exceptional -- second-time founders with relevant domain expertise, prior collaboration, and enterprise GTM experience at scale. The market is large ($100B addressable payroll), the ROI is quantifiable, and the product has cleared the hardest technical hurdle (live ERP integrations with SAP, Oracle, NetSuite, and Odoo). The LATAM expansion opens a geographically differentiated opportunity that most US-focused AI startups cannot credibly pursue.

The primary diligence focus should be on validating the plus-40-percent revenue growth claim with customer references, confirming ARR and retention metrics, and understanding the competitive dynamics as horizontal AI agent platforms mature.

Suggested Terms: Lead a $3-6M Series A at a $15-25M pre-money valuation, targeting 15-20% ownership. Include pro-rata rights for follow-on given the team's track record of capital efficiency.

---

## 10 Questions for the Founders

1. **Revenue traction:** What is Seals AI's current ARR, number of paying customers, and monthly net revenue retention? How has ARR grown over the last 6 months?

2. **The plus-40-percent revenue growth claim:** This is a powerful metric. Can you share specific customer case studies with verifiable before-and-after numbers? Is this seen across most customers or driven by a few outliers?

3. **Sales cycle and ICP:** Who is the primary decision-maker in a distributor purchase (CEO, VP Sales, Operations)? What is the average sales cycle length, and what are the most common objections?

4. **ERP integrations:** Which ERPs are live today, and what is the time and cost to build a new ERP integration? What percentage of your pipeline is blocked by an unsupported ERP?

5. **Churn and expansion:** What is the annual gross churn rate and the primary reasons customers leave? What does the expansion revenue motion look like -- do customers typically expand from one AI employee to multiple?

6. **LATAM strategy:** You have customers in LATAM. What is the product and go-to-market difference versus the US? Are you using the same product, and how does pricing differ?

7. **Competitive encounters:** Have you lost deals to horizontal AI agent platforms such as OpenAI Agents or Microsoft Copilot Studio? How do you differentiate in those situations?

8. **Pricing model:** How do you price -- per agent/module, per seat, per transaction volume, or by outcome? How has the pricing model evolved since launch?

9. **Team and organizational design:** You are 4 founders with no open headcount. What is the current division of responsibilities, and what are the next key hires as you scale?

10. **Fernando's network:** Fernando grew AT&T Mexico to $120M ARR. Are you leveraging his enterprise relationships to open doors with large distributors in Mexico and LATAM? What has that network unlocked so far?
"""

# ============================================================
# secoda
# ============================================================
secoda = """# Investment Memo: Secoda

**Batch:** S21 (Summer 2021)
**Stage:** Post-Acquisition (Atlassian) -- Retrospective Analysis
**Location:** Toronto, Canada
**Website:** https://secoda.co
**Analyst Date:** August 2026

---

## 1. Executive Summary

Secoda built the AI-native data intelligence platform -- combining data catalog, lineage, observability, and governance -- that enterprises needed to make their analytics stack trustworthy and accessible to non-technical users. The company raised $16.75M across seed and Series A rounds, scaled to 27 employees, and has been acquired by Atlassian. The acquisition validates the thesis that AI-powered data discovery and governance would become a critical enterprise infrastructure layer as data stacks proliferated and business teams demanded self-service analytics. This memo serves as a retrospective investment analysis and acquisition debrief.

**Acquisition Status:** Atlassian has acquired Secoda. The acquisition is announced on the Secoda homepage as of the analysis date. Financial terms are not publicly disclosed.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Secoda |
| Founded | 2021 |
| Batch | YC S21 |
| Team Size | 27 (at time of acquisition) |
| Status | Acquired by Atlassian |
| Total Raised | Approximately $16.75M ($2.75M seed + $14M Series A) |
| Revenue Model | B2B SaaS -- enterprise data intelligence platform |
| Headquarters | Toronto, Canada |

Secoda positioned itself as the AI search engine for company analytics -- a platform that unified data governance, cataloging, observability, and lineage into a single interface, making data discoverable by any employee regardless of technical background. The vision was to do for internal data what Google did for public information: make finding the right answer fast, intuitive, and reliable.

---

## 3. Problem and Market Opportunity

**The Problem Secoda Solved**

As enterprises adopted modern data stacks (Snowflake, dbt, Fivetran, Looker, Databricks), they accumulated massive volumes of data assets -- tables, dashboards, metrics, pipelines -- with no centralized way to find, understand, or trust them. Data engineers knew where things lived; everyone else did not. This created two failure modes: business teams asked data teams for every query, creating a bottleneck; and business teams found data on their own but used the wrong table, producing incorrect analysis. The cost of bad data decisions at enterprise scale is enormous.

**Market Opportunity (at time of investment)**

- Global data catalog and governance market: $2B+ in 2021, projected to $8-10B by 2026
- Total data management addressable market: $100B+
- Buyers: Chief Data Officers, data engineering teams, analytics leadership at mid-market and enterprise
- Key tailwinds: cloud data warehouse proliferation, increasing regulatory requirements (GDPR, CCPA), C-suite mandate for data-driven decision-making

---

## 4. Product and Technology

**Core Platform Capabilities**

- Data Catalog: Automated discovery and documentation of all data assets across connected sources
- AI Search: Natural language search across the entire data estate (where is our revenue metric defined?)
- Data Lineage: Visual and queryable map of how data flows from source to dashboard
- Data Observability: Automated monitoring for data quality issues, freshness, and schema changes
- Data Governance: Access controls, PII tagging, compliance workflows, approval chains
- Business Context Layer: AI enrichment of technical metadata with business definitions, owners, and usage patterns

**AI-First Differentiation**

Secoda was early in applying LLMs to the data catalog problem. Traditional catalogs (Alation, Collibra) required manual documentation by data teams -- a process that was never completed and constantly out of date. Secoda's AI layer automated metadata enrichment, generated documentation from code and schemas, and powered natural language search that made the catalog useful to non-technical business users for the first time.

**Integration Breadth**

Native connectors to Snowflake, dbt, Fivetran, Looker, Tableau, BigQuery, Redshift, Databricks, and 100+ other modern data stack tools. Broad integration coverage was essential for trust: if Secoda did not know about a data source, search results were incomplete and unreliable.

---

## 5. Business Model

**SaaS Subscription**

- Platform sold as an annual enterprise subscription
- Pricing based on seat count, data source count, or enterprise platform tiers
- Typical ACV range for data catalog and governance tools: $20K-$200K+ per year depending on organization size
- Land with a data team, expand to business users and CDO-level governance requirements

**Why Atlassian Acquired Secoda**

Atlassian owns the knowledge and collaboration layer for software teams (Confluence, Jira). Secoda extends that capability to the data and analytics layer. As enterprises increasingly treat data as a product and data teams as internal service providers, the intersection of documentation, discovery, and collaboration is a natural Atlassian expansion vector. Secoda's AI-powered catalog and search capabilities complement Confluence's document-based knowledge management with a structured data intelligence layer.

---

## 6. Traction and Milestones

**Financing History**

- December 2021: $2.75M seed round
- September 2023: $14M Series A -- demonstrating strong product-market fit and growth metrics
- Total raised: approximately $16.75M

**Key Milestones**

- YC S21 acceptance -- foundational validation
- Series A at $14M in September 2023 -- strong institutional validation
- Scaled to 27 employees -- capital-efficient growth
- Atlassian acquisition -- ultimate validation: a $70B+ enterprise software leader recognized Secoda as strategically critical
- Built 100+ data source integrations -- significant moat in integration breadth

---

## 7. Competitive Landscape

| Competitor | Position | Secoda Differentiation |
|---|---|---|
| Alation | Enterprise data catalog leader | Older architecture; less AI-native; higher implementation cost |
| Collibra | Enterprise data governance | Policy-heavy, compliance-focused; less accessible to business users |
| Atlan | Modern data catalog (direct competitor) | Secoda differentiated on UI/UX and AI feature set |
| DataHub (LinkedIn OSS) | Open-source data catalog | No commercial enterprise support; requires engineering resources to deploy |
| Monte Carlo | Data observability specialist | Observability-only; Secoda offered a broader platform |
| dbt Semantic Layer | Metrics layer in dbt | Complementary; Secoda integrated with dbt rather than competing |

**Why Secoda Won**

- Superior UX: non-technical users could actually use it, which was critical for business team adoption
- AI-first from the beginning: automated metadata enrichment before it was standard practice
- Platform breadth: catalog plus lineage plus observability plus governance in one product
- Modern data stack integration: native to Snowflake/dbt/Looker ecosystem where the market was moving

---

## 8. Team

**Etai Mizrahi -- Co-Founder**

- Deep product intuition for the data discovery problem
- Positioned Secoda as a business-user-friendly platform -- the critical insight that differentiated from engineer-focused competitors

**Andrew McEwen -- Co-Founder**

- Technical co-founder
- Built the integration breadth and technical architecture required for enterprise trust

Assessment: The co-founding team successfully navigated the challenging enterprise data tooling market, achieved Series A funding, and attracted a strategic acquisition from one of the most credible enterprise software companies in the world. The outcome validates both thesis quality and execution capability.

---

## 9. Risks (Retrospective Assessment)

| Risk | How It Played Out |
|---|---|
| Large incumbent competition (Alation, Collibra) | Managed through superior UX and AI-first differentiation; incumbents did not block growth |
| Enterprise sales cycle length | Likely a real challenge; Series A timing suggests 18 months to meaningful enterprise revenue |
| Data catalog market fragmentation | Market consolidated around modern stack tools; Secoda's positioning was correct |
| AI commoditization of search features | Risk managed via Atlassian acquisition; integration de-risked standalone vulnerability |
| Canadian talent market vs. US competitors | Managed effectively; Toronto has a strong AI and ML talent pool |

---

## 10. Financial Overview

| Metric | Detail |
|---|---|
| Total Raised | Approximately $16.75M |
| Seed Round | $2.75M (Dec 2021) |
| Series A | $14M (Sep 2023) |
| Employees at Acquisition | 27 |
| Acquisition Consideration | Not publicly disclosed |
| Acquirer | Atlassian (TEAM, NASDAQ) |

**Acquisition Multiple Analysis**

For a company of Secoda's profile (SaaS, 27 employees, $14M raised at Series A), comparable data infrastructure acquisitions in 2024-2026 ranged from 5x-20x ARR. Atlassian has historically paid 5x-15x ARR for strategic acquisitions. Without disclosed ARR figures, a rough estimate based on team size and funding history suggests acquisition consideration in the range of $40-150M, though this is speculative without confirmed revenue data.

---

## 11. Investment Recommendation

**Recommendation: Retrospective -- Acquisition Outcome Validates Initial Thesis**

Secoda represents a textbook outcome for an early-stage data infrastructure investment: clear problem with quantifiable enterprise pain, AI-first differentiation in a market populated by legacy tools, capital-efficient scaling (27 employees, $16.75M raised), and strategic acquisition by a major enterprise software platform.

For future portfolio construction, this outcome reinforces several principles:
1. AI-native data tooling has material strategic value to large enterprise software platforms
2. UX accessibility for non-technical users is a primary differentiator in data infrastructure
3. Canadian (Toronto) AI startups can compete globally and achieve marquee exits
4. Nicolas Dessaigne (YC partner) has strong pattern recognition for enterprise data infrastructure

Lesson for Future Investments: The optimal entry point was the $2.75M seed round; the Series A at $14M likely represented a 2-4x step up in valuation from seed. Future analogous opportunities should prioritize seed entry with pro-rata rights through Series A.

---

## 10 Questions (Retrospective -- for Future Founder Diligence in Analogous Companies)

1. **Catalog completeness:** How do you ensure your catalog stays current as the data stack evolves? What is the mechanism for automated discovery of new tables, schemas, and dashboards?

2. **Business user adoption:** What percentage of your users are non-technical business users vs. data engineers? How do you measure and drive business user activation?

3. **AI enrichment quality:** When AI generates data documentation or definitions, how do you handle errors or hallucinations? What is the accuracy rate and how is it measured?

4. **Integration maintenance:** You have 100+ integrations. How do you manage the ongoing maintenance burden as source tools update their APIs? What is the engineering cost per integration per year?

5. **Governance depth:** At what point does your governance feature set become adequate for regulated industries (financial services, healthcare)? What compliance certifications have you achieved?

6. **Competitive displacement:** When you replace Alation or Collibra, what is the migration experience for the customer? How long does it take and what data is typically lost in transition?

7. **Expansion revenue:** What is your net revenue retention rate, and what drives expansion within an account -- more users, more integrations, or more modules?

8. **CDO engagement:** The CDO is often the economic buyer but not the day-to-day user. How do you navigate the relationship between technical data teams (implementors) and CDO/executive buyers?

9. **Build vs. buy:** Large data stack vendors (Snowflake, Databricks, dbt) are building native catalog and governance features. How do you stay ahead of platform-native catalog capabilities?

10. **Atlassian strategic fit:** Now that Atlassian has acquired Secoda, how do you envision Secoda's capabilities integrating with Confluence and Jira? What is the combined product vision for data and knowledge management?
"""

# ============================================================
# seeing-systems
# ============================================================
seeing_systems = """# Investment Memo: Seeing Systems

**Batch:** W26 (Winter 2026)
**Stage:** Pre-seed / Seed
**Location:** London, United Kingdom
**Website:** https://www.seeing-systems.com
**Analyst Date:** August 2026

---

## 1. Executive Summary

Seeing Systems is building modular, AI-commanded autonomous strike drones for NATO-aligned defense forces, targeting contested combat environments where traditional drone designs fail due to cost, upgradeability, and operational complexity. The company's thesis is that hardware modularity combined with an agentic control system that reduces operator cognitive load will enable faster upgrade cycles, broader force adoption, and a greater than 2x reduction in lifecycle cost versus current alternatives. With customers and partners already active -- UK Royal Marine Commandos, multiple other UK units, and four NATO forces -- and prototypes currently in iterative field testing (including in Ukraine), Seeing Systems is one of the most operationally credible early-stage defense tech companies to emerge from YC. The comparison to Anduril -- the dominant US drone and autonomous systems prime -- is apt in ambition if nascent in scale, and the European NATO theater represents a strategically distinct and underserved market.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Seeing Systems |
| Founded | 2025 |
| Batch | YC W26 |
| Team Size | 2 |
| Stage | Pre-seed / Seed |
| Revenue Model | Defense hardware plus software (prototype contracts to production) |
| Geography | UK / NATO Europe (London HQ) |
| Sector | Defense tech, autonomous systems, AI hardware |

Seeing Systems is designing inexpensive, autonomous strike drones that operate in the most contested combat environments -- electronic warfare environments where GPS-denied navigation and anti-drone countermeasures make conventional systems ineffective. The two core innovations are: (1) true hardware modularity allowing components to be swapped, upgraded, or replaced in the field without full platform redesign; and (2) an agentic AI control system that reduces the cognitive burden on human operators, enabling faster decisions with fewer personnel.

---

## 3. Problem and Market Opportunity

**The Problem**

Modern drone warfare has revealed two structural weaknesses in current UAS (Unmanned Aerial Systems) procurement:

1. Cost and replaceability: Legacy military drones (Predator, Reaper) cost $5-30M each and are treated as precious assets -- creating a mismatch with the attritable (expendable) doctrine required for modern contested battlespace operations. Ukraine demonstrated that cheap, attritable drones are tactically decisive; the problem is that procurement cycles lag years behind battlefield learning.

2. Upgradeability: Electronics, sensors, and AI capabilities relevant to drone effectiveness evolve on a 6-18 month cycle. Current procurement cycles run 3-7 years. A drone designed today will have obsolete electronics before it enters mass production. Hardware modularity directly addresses this by allowing sub-system swap rather than full platform redesign.

**The Agentic Control System Gap**

Current drone operations require high cognitive load from operators -- monitoring telemetry, making real-time decisions, managing multiple feeds simultaneously. At scale (squadron-level drone operations), operator cognitive load becomes the binding constraint on effectiveness. An agentic AI layer that handles routine flight decisions, navigation in GPS-denied environments, and situational awareness processing directly multiplies operator capacity.

**Market Opportunity**

- Global defense drone market: approximately $20B in 2024, projected to $45B+ by 2030
- European NATO drone procurement: historically underspent; post-Ukraine spending mandates are driving significant increases (NATO members committed to exceeding 2% GDP defense spending; many accelerating to 2.5%+)
- UK defense drone budget: increasing materially post-2024 defense review
- Ukraine conflict has created an urgent, real-time operational feedback loop that is accelerating procurement of attritable autonomous systems
- The Anduril comparison: Anduril is valued at $28B (2025); the European theater represents a comparably large opportunity with less incumbent competition

---

## 4. Product and Technology

**Modular Hardware Architecture**

- Drone platform designed with standardized interfaces for payload, propulsion, battery, sensor, and communication modules
- Field-swappable components enable rapid reconfiguration for different mission profiles (strike, ISR, loitering munition, decoy)
- Standardized module design allows electronics upgrades without platform redesign -- solving the obsolescence problem
- Greater than 2x lifecycle cost reduction driven by reduced replacement cost for attritable missions and module swap vs. full platform retirement

**Agentic AI Control System**

- AI command layer handles autonomous navigation in GPS-denied environments
- Reduces operator cognitive load by automating routine flight decisions and situational awareness processing
- Enables one operator to supervise multiple drone operations simultaneously
- Human-in-the-loop architecture (operators approve, AI executes) -- consistent with current NATO autonomous weapons policy frameworks

**Operational Validation**

- UK Royal Marine Commandos as customers/partners -- among the most demanding operational users in NATO; adoption signals real operational utility
- Multiple other UK units active
- Four additional NATO forces in partnership
- Tested in Ukraine (per Ukrainian tech press, May 2026) -- the most demanding real-world validation environment currently available
- Prototypes shipping for iterative feedback -- indicates fast design-build-test cycle

---

## 5. Business Model

**Defense Procurement Path**

- Phase 1: Prototype contracts and iterative feedback from special operations forces (current)
- Phase 2: Small-series production contracts for units that have provided feedback (near-term)
- Phase 3: Framework agreements and volume supply contracts with NATO ministries of defense
- Software component: ongoing subscription or service agreement for agentic control system updates, mission planning software, and fleet management

**Revenue Model**

- Hardware: unit pricing per drone platform plus module pricing
- Software: annual licensing or subscription for agentic control system
- Services: operator training, integration support, field maintenance contracts

**Defense GTM Dynamics**

Defense procurement is relationship-intensive and slow -- but the current geopolitical environment has created exceptional urgency for rapid capability acquisition. Special operations forces procurement is faster than general military procurement; SOF adoption creates pull demand from conventional forces. The Royal Marines relationship is strategically important as an entry point to broader UK MoD procurement.

---

## 6. Traction and Milestones

- YC W26 acceptance -- signals technical and team quality (Ankit Gupta as partner)
- UK Royal Marine Commandos as active customer/partner -- exceptional operational validation for a pre-Series A company
- Four additional NATO forces in partnership -- geographic diversification of customer base at seed stage
- Ukraine field testing (May 2026) -- unmatched real-world operational validation
- Advisory board: General Wesley Clark (former NATO Supreme Allied Commander Europe) and General Sir Richard Shirreff (former NATO Deputy Supreme Allied Commander Europe) -- two of the most senior commanders in NATO history; extraordinary strategic access and credibility signal
- Press coverage: Silicon Valley Post (top robotics/drone W26), Guernsey Press, AIPressRoom, Ukrainian tech media
- 5 active job postings -- significant hiring activity relative to team size; rapid scaling underway

---

## 7. Competitive Landscape

| Competitor | Description | Seeing Systems Advantage |
|---|---|---|
| Anduril Industries | US defense tech, autonomous drones ($28B valuation) | European/NATO focus; modular architecture; lower unit cost |
| Shield AI | AI pilot for military aircraft (Hivemind) | Seeing Systems focuses on expendable strike drones, different mission profile |
| Autel / DJI (dual-use) | Commercial drone platforms | Banned from most NATO defense applications (Chinese origin) |
| Skydio | US autonomous drones | US-focused; not clearing European NATO defense procurement |
| UK/EU drone startups | Various EU drone programs | Seeing Systems has proven NATO customer relationships already established |
| Defense primes (BAE, Thales) | Large defense contractors | Slow procurement cycles; potential partner rather than pure competitor |

**Competitive Moat**

1. Advisory network (two NATO Supreme Commanders) provides unparalleled access to NATO procurement decision-makers
2. Proven Royal Marines and NATO partner relationships are extremely difficult to replicate from scratch
3. Ukrainian operational testing data is a de facto product certification that no competitor can easily claim
4. Hardware modularity creates a platform architecture that incumbent drone systems cannot easily retrofit
5. European-first positioning creates a distinct market that US defense tech companies cannot easily serve due to export controls and procurement preferences

---

## 8. Team

**Matthew Le Maitre -- Co-Founder**

- Former Jane Street Software Engineer -- one of the most competitive quantitative trading firms in the world; signals exceptional technical ability and analytical rigor
- Top-ranked Computer Science graduate from Cambridge
- Background: Physicist to Researcher to Consultant to Software Engineer to Founder
- Brings rigorous quantitative thinking and software engineering discipline to a hardware-intensive domain

**Alexander Le Maitre -- Co-Founder**

- Self-taught in embedded electronics and PCB design -- deep hardware fundamentals built from first principles
- Built Explosive Ordnance Disposal (EOD) training and diagnostic hardware for militaries -- direct defense hardware credibility
- Trained special forces in fifth-generation warfare and modern IED technology -- operational understanding of the end user that very few tech founders possess
- Built classified defense projects -- existing security clearance pathway and government relationships

Assessment: A remarkably complementary founding pair. Matthew brings world-class software engineering and quantitative rigor; Alexander brings operational defense hardware credibility and direct special forces relationships that are nearly impossible to replicate via any other path. The fraternal co-founding relationship adds interpersonal trust and alignment. The key risk is team size (2 people) against a technically demanding and capital-intensive roadmap -- the 5 active job postings suggest this is actively being addressed.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Defense procurement is slow and unpredictable | High | SOF channel (Royal Marines) is faster than conventional procurement; advisor network accelerates access |
| Hardware is capital-intensive (manufacturing, supply chain) | High | Start with low-volume prototype production; modular architecture reduces manufacturing complexity |
| Export controls and compliance | High | UK-based (outside ITAR); NATO-aligned customers; General advisors provide compliance navigation |
| Geopolitical environment could shift | Medium | NATO defense spending commitments are multi-year; structural underspend creates durable demand |
| Team of 2 against a technically demanding roadmap | High | 5 active job postings; YC network for recruiting; advisor credibility attracts key hires |
| Autonomous weapons regulatory environment | Medium | Human-in-the-loop architecture aligns with current NATO autonomous weapons policy |
| AI control system reliability in contested EW environments | Medium | Ukrainian testing is the best possible real-world validation environment |

---

## 10. Financial Overview

| Metric | Detail |
|---|---|
| Funding Round | YC W26 standard SAFE plus seed round expected |
| Revenue | Prototype contract revenue (likely less than $1M) |
| Capital Intensity | Moderate-high: hardware manufacturing, supply chain, testing |
| Burn Rate | Low current burn (2-person team); will increase rapidly with hires |
| Path to Revenue Scale | Prototype to small production contracts to framework agreements |

Defense tech companies require patient capital with longer timelines to revenue scale than software. However, once inside a procurement framework, revenue becomes highly predictable and recurring. The advisory board significantly de-risks the procurement access problem that kills most early-stage defense startups.

---

## 11. Investment Recommendation

**Recommendation: High Conviction -- Lead Seed Round**

Seeing Systems is one of the highest-conviction defense tech opportunities to emerge from YC in recent years. The combination of factors that typically take defense tech startups years to assemble -- proven operator relationships, NATO advisor network at the Supreme Commander level, real-world operational validation in Ukraine, and a technically differentiated product architecture -- is present at seed stage. The comparison to Anduril is appropriate as an aspiration: Anduril is now a $28B company; the European NATO theater represents a comparably sized opportunity with significantly less competition.

The risks are real: defense procurement timelines, capital intensity, and team size. But the mitigation factors are unusually strong for a company this early. The 5 active job postings signal urgency and growth commitment.

Suggested Terms: Lead a $3-6M seed round at a $15-25M pre-money valuation. Given the hardware nature of the business, negotiate for pro-rata rights through Series A and a board seat. Target 15-20% ownership.

---

## 10 Questions for the Founders

1. **Customer contracts:** You describe UK Royal Marine Commandos and 4 NATO forces as customers and partners. Are these paid prototype contracts, funded development agreements, or non-binding MOUs? What is the total contract value to date?

2. **Ukraine testing:** You tested prototypes in Ukraine (May 2026 press). What were the specific outcomes of those tests, and how have the results informed current product design? What operational capabilities has the drone demonstrated in live conditions?

3. **Manufacturing strategy:** For small-series production, where will units be manufactured? What is the unit cost at prototype stage vs. projected unit cost at 1,000-unit production scale?

4. **Modular architecture specifics:** What are the standardized interfaces, and which modules are currently designed and validated? What is the upgrade cycle assumption -- how often would a customer swap electronics modules?

5. **Agentic control system:** What does the AI control system handle autonomously vs. what requires human operator decision? How does the system behave in GPS-denied or heavy electronic warfare environments?

6. **Export controls:** As a UK company selling to NATO forces, what is your export control posture? Have you engaged UK Export Finance or MoD on export licensing for the non-UK NATO customers?

7. **General advisors:** General Clark and General Shirreff are on your advisory board -- exceptional access. Are they actively opening procurement doors, or serving primarily as strategic advisors? Can you share specific opportunities they have facilitated?

8. **Regulatory posture:** NATO autonomous weapons policy is evolving. How does your human-in-the-loop architecture align with current policy, and how does your design accommodate potential future restrictions on autonomy levels?

9. **Team and hiring:** You have 5 active job postings -- significant for a 2-person team. What roles are you hiring for, and what is your target team size in 12 months? How are you attracting defense-cleared engineers in the UK market?

10. **Path to scale:** Anduril is the explicit comparable. Anduril's path to scale involved US government contracts, Series B+ venture funding, and strategic government relationships. What is your equivalent path in the European NATO market -- are you targeting a UK MoD framework contract, a NATO common funding mechanism, or bilateral deals with each member state?
"""

write_file("screenpipe", screenpipe)
write_file("scritch", scritch)
write_file("seals-ai", seals_ai)
write_file("secoda", secoda)
write_file("seeing-systems", seeing_systems)
print("All 5 analysis files written successfully.")
