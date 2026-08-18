# Investment Memo: Typewise

**Company:** Typewise
**YC Batch:** S22
**Stage:** Growth (post-seed, enterprise customers, 12-person team)
**Sector:** AI customer service platform / Enterprise B2B SaaS
**Team Size:** 12
**Location:** Zurich, Switzerland
**Founders:** David Eberle (CEO, ex-Booz & Company), Janis Berneker (CTO, ex-Lead Data Science at Swiss National Broadcaster SRF)
**Notable:** ISO 27001 certified, EU-hosted, Fortune 500 customers including Unilever and DPD

---

## 1. Industry Reality and Underlying Pain

Customer service is the largest labor category in most consumer-facing businesses, and it is structurally broken. Enterprise contact centers routinely operate at 70-80% capacity with agents spending the majority of their time on repetitive, low-judgment tasks: answering the same fifteen questions about orders, shipping, refunds, and account changes that collectively represent 60-70% of all inbound volume. Average handle time (AHT) is the primary operating metric, and it is almost entirely determined by how quickly an agent can locate information, compose a response, and action a resolution in the CRM.

The pain is threefold: cost (enterprise contact centers spend 1-3 USD per ticket resolved, with high-volume operations running 100M+ USD annually in agent labor); quality (inconsistent responses, off-brand language, errors in policy interpretation, and high agent turnover producing institutional knowledge loss); and scalability (demand spikes at product launches, holidays, or crisis events cannot be absorbed by human teams on a 30-day hiring lag). Traditional automation via rigid flowcharts and decision trees partially addresses this but breaks immediately when customer inputs deviate from scripted paths, which they do constantly.

---

## 2. Why This Problem Deserves a Company Now

Three structural shifts have converged to make 2022-2025 the right time to build a full-stack AI customer service platform:

First, large language models are now capable of reading a customer message, understanding intent with high reliability, querying a CRM or ERP for relevant account state, and composing a compliant, on-brand response -- a workflow that previously required specialized NLP pipelines and rule engines that cost millions and took months to deploy.

Second, enterprise buyers have shifted from skepticism to urgency. COVID-era volume spikes, post-pandemic attrition in contact centers, and wage inflation have created board-level pressure to automate customer operations. The question is no longer "should we automate?" but "which platform do we trust to do it correctly?"

Third, agentic AI architecture -- systems that can take multi-step actions across connected APIs rather than just generating text -- has matured to the point where it is deployable in production environments with the guardrails enterprises require (human-in-the-loop review, audit trails, role-based access controls). Typewise is building at exactly this architectural layer.

---

## 3. What Customers Did Before

Enterprise customer service teams before Typewise (and current competitors still relying on legacy tooling) operated as follows:

- **Tier-1 agents** as human search-and-respond engines: reading tickets, navigating CRM/ERP in multiple browser tabs, copying account data, typing or pasting responses, and manually tagging/routing cases
- **Rigid chatbot flows** (Intercom, Drift, Zendesk bots) that handled only the most predictable question patterns and failed on anything outside the decision tree -- often worsening CSAT through frustrating dead-ends
- **Macro/template libraries** that agents scrolled through to find the closest match, then manually edited for context -- faster than typing from scratch but still high-friction
- **Knowledge base search** as a resolution crutch -- agents searching internal wikis mid-conversation, further extending handle time
- **Zendesk / Freshdesk AI Assist** features that are shallow autocomplete, not autonomous agents capable of taking actions

The core dysfunction: agents were forced to context-switch between communication, information retrieval, and action-taking across 3-5 different systems for every ticket. Typewise collapses that into a single agent-driven workflow.

## 4. Product Mechanics

Typewise has evolved from a keyboard/text-prediction tool into a full-stack AI customer service platform. The current product architecture, based on available public information:

**AI Agent Layer:** Orchestrated AI agents that resolve customer requests end-to-end. Agents are configured in natural language -- a manager describes desired outcomes (e.g., when a customer requests a refund under a threshold amount, approve it, update the CRM, and send a confirmation email) and the platform compiles those instructions into working automations without flowcharts or code. This is meaningfully different from legacy rule-based systems.

**Hybrid Intelligence Controls:** The platform supports partial hand-offs, review-before-send workflows, and context-preserving resumption when a case needs human input. This is critical for enterprise adoption -- full automation of every case is a liability; controlled automation with clear human override is the enterprise-safe model.

**200+ Native Integrations:** The platform reads from and writes to CRM (Salesforce, Zendesk, Freshdesk), ERP, ITSM, and other systems. This is not a chat widget -- it is an orchestration layer that takes real actions across the customer's stack.

**Company-Specific AI Language Model:** Typewise trains or fine-tunes a language model on each customer's specific communication style, product catalog, and policy documentation. This produces on-brand responses and creates switching costs.

**Deployment Options:** Native Typewise Ticketing system OR embedded within existing CRM/helpdesk (Zendesk, Salesforce, Freshdesk integration). The second option lowers enterprise adoption friction by not requiring migration away from existing systems.

**Onboarding speed:** "Launch your first AI agents in 15 minutes" -- suggesting the platform is designed for rapid time-to-value, important in enterprise sales cycles where POC timelines are a frequent adoption blocker.

---

## 5. Key Wedge and Differentiation

Typewise's primary wedge into enterprise accounts appears to be operational measurability at deployment -- they can demonstrate a 30-50% reduction in handle time within weeks using existing customer data, which converts skeptical enterprise buyers more reliably than abstract product demos.

Key differentiators:

1. **Natural language automation authoring:** Eliminating the IT/flowchart dependency for automation creation is a meaningful workflow unlock. Operations managers can modify automations without engineering tickets -- this drives adoption depth and reduces churn.

2. **Hybrid intelligence architecture:** The review-before-send and partial hand-off model is not just a safety feature; it is a change management tool. Enterprises can incrementally trust the AI by expanding automation scope as accuracy is demonstrated, rather than committing to full automation on day one.

3. **EU hosting plus ISO 27001:** For European enterprise buyers (and increasingly for US multinationals with EU data obligations under GDPR), data residency and security certification are table-stakes requirements that eliminate most AI-native startups from consideration. Typewise has these; most competitors built outside Europe do not.

4. **Company-specific model:** A language model trained on a brand's specific policies, products, and tone is materially better than a generic model for that brand's use case. This also creates switching costs -- the trained model is an asset that lives within the customer relationship.

5. **Fortune 500 reference customers:** Unilever and DPD are not SMB logos -- they are proof of enterprise-grade reliability and procurement process survivability. These names unlock conversations with peers in similar industries.

---

## 6. Customer Profile

**Primary ICP:** Large European enterprises with high-volume customer service operations -- logistics, e-commerce, retail, financial services, utilities. Characteristics:
- 50+ full-time agents in customer service
- High ticket volume (10,000+ tickets/month) with significant repetitive-request percentage
- Operating in regulated environments where response accuracy and audit trails matter
- EU-domiciled or with EU data residency requirements
- Existing helpdesk infrastructure (Zendesk, Salesforce, Freshdesk) they prefer to keep

**Named customers:** Unilever (global FMCG), DPD (parcel delivery logistics), BRACK.CH (Swiss e-commerce), Planzer (Swiss logistics), STEF (European temperature-controlled logistics)

The customer pattern is notably logistics-heavy (DPD, Planzer, STEF), which makes sense: logistics customer service is extremely high-volume, heavily repetitive (where is my package? can I reschedule? why was my delivery delayed?), and timing-sensitive in ways where AI speed creates direct business value.

## 7. Business Model and Pricing

No public pricing is available. Based on product positioning and customer profile, the business model almost certainly involves:

**Enterprise SaaS with seat/outcome-based pricing:** Likely a combination of a platform fee plus per-seat or per-resolution pricing. For enterprise accounts like Unilever and DPD, annual contract values (ACVs) in the 100k-500k+ USD range are plausible given team size and impact metrics.

**Indicators of pricing sophistication:**
- Demo-booking rather than self-serve signup is the primary CTA -- indicating high-touch enterprise sales, not PLG
- "Start free trial" option suggests there may be a mid-market tier with lighter sales motion
- The 15-minute onboarding claim and integration depth both suggest a land-and-expand model: initial deployment on one team/queue, then expansion across the organization as results are demonstrated

With 12 people and a strong European enterprise customer base, Typewise is likely in the 1-5M USD ARR range -- meaningful but still early relative to the market opportunity.

---

## 8. Competitive Landscape

| Competitor | Positioning | Relative Strength vs. Typewise |
|---|---|---|
| **Zendesk AI** | Native AI within the dominant CS helpdesk | Distribution advantage; 170k+ customers; AI is improving rapidly |
| **Salesforce Einstein / Agentforce** | CRM-native AI agents for enterprise service | Massive installed base; backed by unlimited resources |
| **Intercom Fin** | AI-first CS built on GPT-4 | Strong product; US-focused; less EU data residency focus |
| **Freshdesk Freddy AI** | CS AI within Freshdesk | Mid-market focus; less enterprise-grade than Typewise's positioning |
| **Kustomer (Meta-owned)** | AI-native CRM for high-volume CS | Well-resourced; US-centric |
| **Forethought / Talkdesk** | CS AI platforms, US-focused | Competitors for the same buyer; neither has EU data residency as a native strength |
| **Ada** | Conversational AI for CS, Canada-based | More consumer-facing chatbot; less agentic action-taking |

The most acute competitive risk is from Zendesk and Salesforce -- they have the installed base advantage and are investing heavily in AI. Typewise's defense is execution speed, EU data residency, and the company-specific model approach. The window before Zendesk AI becomes good enough for most enterprise buyers is finite and measured in 18-36 months.

---

## 9. Expansion Path

**Near-term:**
- Deepen the logistics vertical where Typewise has multiple named customers -- build logistics-specific AI capabilities (shipment tracking integration, carrier API connections, delay communication templates) that make Typewise definitively best-in-class for this use case
- Expand geographic footprint within Europe (Germany, France, UK) leveraging existing logos as reference customers in their regional networks
- Grow ACV on existing accounts through expansion into additional business units and queues

**Medium-term:**
- Use EU footprint as a compliance differentiator to enter heavily regulated verticals where US competitors are disadvantaged: financial services, healthcare, utilities
- Develop an ISV/channel partner program where Zendesk and Salesforce implementation partners resell Typewise as an AI layer within existing helpdesk deployments (co-opetition with the incumbents rather than head-on replacement)
- Launch a formalized marketplace of pre-built industry-specific automation templates that reduce time-to-value further and create ecosystem stickiness

**Long-term:**
- Build toward becoming the AI orchestration layer for the entire enterprise customer operation -- not just reactive service, but proactive customer success, upsell identification, and churn prediction informed by support interaction patterns
- Potential to expand into adjacent enterprise communication functions: internal IT helpdesk, HR service desk (same agent workflow problem, different audience)
- US expansion targeting European multinationals with US operations as the natural bridge

## 10. What Is Missing from Public Data

- **ARR and growth rate:** No public revenue figures. With 12 employees and Fortune 500 customers, Typewise could be anywhere from 500k to 5M USD ARR; understanding the number and YoY growth rate is essential
- **Full automation rate:** What percentage of tickets are resolved end-to-end by AI with zero human intervention, versus the review-before-send workflow? The business case for enterprise buyers depends heavily on this split
- **Churn and net revenue retention:** Enterprise AI platforms face the risk of POC to production to quiet disengagement if the AI quality does not meet expectations at scale. NRR is the key health metric
- **Founder background in sales/GTM:** David Eberle's Booz & Company background is strong for enterprise relationship building; it is less clear who leads product and engineering from a depth standpoint, and how the 12-person team is allocated
- **The original product pivot story:** Typewise started as a keyboard text-prediction tool (B2C) and pivoted to B2B customer service. TechCrunch covered this pivot explicitly. Understanding what worked and did not work in the B2C phase, and whether any B2C users or data carried over into the B2B model, would inform assessment of the team's judgment
- **Funding status post-YC:** No recent funding announcements are visible. At 12 people and enterprise-grade development, the team is burning meaningfully. Understanding runway and any bridge or Series A in progress is important

---

## 11. Founder Interview Questions

1. You started as a B2C keyboard AI company and pivoted to B2B enterprise customer service. Walk me through the specific moment you decided to pivot -- what data or experience triggered it, and what did you have to throw away versus what transferred directly?

2. DPD, Planzer, STEF, and BRACK.CH are all logistics or logistics-adjacent companies. Is that vertical concentration intentional strategy or did it emerge organically? What is the risk if the logistics sector has a down cycle, and how are you diversifying?

3. You claim 50%+ reduction in support effort. Walk me through how that number is measured in a specific customer deployment -- what are the before/after metrics, over what time period, and how do you account for cases that still require human resolution?

4. Zendesk and Salesforce are both investing aggressively in native AI. What is your honest 24-month view of the risk that their AI becomes good enough to satisfy your current customers, and what specific capabilities do you need to build that they structurally cannot replicate?

5. Your natural language automation authoring is a key differentiator -- a manager can describe a workflow in plain English and the system compiles it. How robust is this in practice? What are the failure modes when the natural language instructions are ambiguous, and how do your enterprise customers manage those cases?

6. ISO 27001 certification and EU hosting are table-stakes requirements for your buyer. How long did it take to achieve ISO 27001, what did it cost, and how do you maintain it -- and is this a durable moat or does every serious competitor achieve it within 12-18 months?

7. What does your sales cycle look like from first contact to signed contract with a company like Unilever -- who is the economic buyer, who is the champion, who are the blockers, and how long does the average enterprise deal take to close?

8. The review-before-send workflow and hybrid hand-off model are positioned as control features, but they also cap full automation rate. At what percentage of automated (no human review) resolution does your pricing model and customer value case break down, and how are you moving customers toward higher automation rates over time?

9. You have 12 people and are selling to Fortune 500 companies. How are you thinking about the organizational build-out needed to service enterprise accounts at scale -- support, onboarding, customer success -- while keeping burn controlled enough to reach profitability or the next funding milestone?

10. If you had to name the single biggest thing that could kill Typewise in the next two years -- not a market risk, but an execution or product risk within your control -- what would it be, and what are you doing about it today?
