# Investment Memo: Leaping AI

**Batch:** W25 | **Status:** Active | **Team Size:** 13 | **Location:** San Francisco, CA
**Website:** leapingai.com | **Founders:** Kevin Wu, Arkadiy Telegin
**YC Partner:** Garry Tan | **Funding:** $4.7M seed

---

## 1. Industry Reality and Underlying Pain

Contact centers are one of the most operationally expensive, labor-intensive, and structurally fragile components of service businesses. A mid-sized contact center employing 100+ agents faces a constant set of problems: agents not sticking to scripts, missed calls during peak hours, insufficient speed-to-lead for inbound interest, high attrition driving perpetual retraining costs, and an inability to scale capacity without proportionally increasing headcount. For industries like home remodeling, roofing, travel, health insurance, and real estate - where lead qualification and appointment scheduling are the primary revenue drivers - every missed or poorly handled call is direct, measurable revenue loss.

The staffing model underlying most contact centers is brittle. Agents are human: they sleep, call out sick, quit, and perform inconsistently. A roofing company that generates 500 inbound leads after a storm cannot spin up 20 additional agents overnight. A health insurance carrier managing Medicare open enrollment cannot triple its scheduling capacity for six weeks and then scale back down. The entire industry has been structurally limited by the human constraint on both cost and throughput.

Voice AI, matured to the point of natural-sounding real-time conversation, directly attacks this constraint. The underlying pain - missed calls, slow response, inconsistent execution, unscalable capacity - is not going away, and the technology has finally reached the threshold where enterprise buyers will trust it for live customer interactions.

---

## 2. Why This Problem Deserves a Company Now

The voice AI moment has been anticipated for a decade but became genuinely viable only recently. Three specific changes make 2024-2026 the right window:

**Speech synthesis quality:** Text-to-speech models have crossed the uncanny valley for most use cases. Leaping AI claims the most human-like voice in the market - a claim that would have been implausible in 2018. Customers no longer immediately recognize or reject AI voices, enabling real conversations rather than scripted IVR sequences.

**Real-time language understanding:** LLM inference latency has dropped to a point where a voice agent can understand unstructured customer speech, reason about the appropriate response, and reply in a timeframe that feels natural. This is the core technical gate that prevented earlier voice AI from handling complex conversations.

**CRM and telephony integration maturity:** Enterprise sales require deep integration with existing systems (Salesforce, HubSpot, scheduling software). The API ecosystem has matured enough that a small team can build production-grade integrations without years of enterprise partnership development.

**Speed-to-lead urgency:** Research consistently shows that responding to an inbound lead within 5 minutes dramatically improves conversion. Human call centers physically cannot guarantee sub-10-second response at scale. AI agents can - Thompson Creek's optimized speed-to-lead of 7 seconds makes this concrete.

The combination of these factors creates a narrow window where well-positioned startups can establish customer relationships and data advantages before larger players commoditize the infrastructure.

---

## 3. What Customers Did Before

Before Leaping AI, contact centers in the target verticals used:

- **Human SDR and scheduling teams:** Expensive, inconsistent, capacity-constrained; cannot scale for peak demand; high attrition in home services and insurance sectors
- **Basic IVR (Interactive Voice Response):** Handled simple call routing but could not qualify leads, hold real conversations, or schedule appointments; customers dislike IVR
- **Offshore call centers / BPOs:** Lower cost but language barriers, script adherence issues, and quality inconsistency; Eurowings used Stroer-X as its BPO; Leaping AI augmented rather than replaced this relationship
- **Web forms and online scheduling:** Captured some inbound interest but could not match the conversion rate of a real-time voice conversation for high-consideration purchases
- **Outbound dialer software:** Handled outbound volume but was not conversational; could not qualify or schedule autonomously

The Thompson Creek case makes the before state concrete: thousands of daily inbound calls, manual appointment coordination, lead qualification by human agents, revenue lost from missed calls. Thompson Creek achieved close to $100K in appointments scheduled in the first 2 days post-launch and reduced call center cost structure by over 50% - quantifying the size of the inefficiency being addressed.

---

## 4. Product Mechanics

Leaping AI's platform has several distinct components:

**Core voice AI engine:** Real-time voice conversations with low latency, natural prosody, and multilingual capability. The system handles the full conversation flow - greeting, qualification, scheduling, FAQ resolution - without human involvement for qualifying calls.

**Inbound call handling:** AI agents answer immediately, understand unstructured speech in the caller's language, access company-specific FAQ and product knowledge bases, and either resolve inquiries autonomously or transfer with full context to human agents. The Eurowings deployment demonstrates 10% autonomous resolution and 82% structured transfer within six weeks of launch.

**Outbound multi-channel campaign engine:** Customers can configure outbound call-and-text sequences that run over defined time periods. If a lead calls or texts back, the AI agent handles the conversation autonomously - scheduling appointments, answering service questions, or routing to humans.

**CRM integrations:** Native integrations with Salesforce, HubSpot, MarketSharp, AccuLynx, JobNimbus, LeadPerfection, Google, and others - critical for home services verticals that run on niche CRM tools.

**Number health monitoring and DNC compliance:** Proprietary tooling for maintaining calling number reputation and honoring Do Not Call lists - a meaningful operational detail that enterprise buyers require.

**Concurrency at scale:** The system supports 100+ simultaneous conversations - the core operational advantage over human-only staffing. A single deployment can handle a storm-chasing peak for a roofing company that a human team could not staff for.

**White-glove onboarding:** In-person onboarding for larger accounts - a deliberate GTM choice that trades early speed of sale for customer success and initial contract retention.

---

## 5. Key Wedge and Differentiation

Leaping AI's wedge is industry-specific depth in verticals that have been underserved by generic voice AI platforms. Their stated target markets - home remodeling, roofing, pay-per-call, travel, retail, health insurance, Medicare, and real estate - share a common characteristic: high-value inbound leads requiring real-time qualification and appointment scheduling, handled by mid-market companies with 50-500 agent contact centers.

**Differentiation drivers:**
- **Voice quality:** The most human-like voice claim - if substantiated in competitive evaluations - is the most immediately legible differentiator for enterprise buyers conducting demos
- **CRM integration depth for home services:** Integrations with MarketSharp, AccuLynx, JobNimbus, and LeadPerfection are niche tools used specifically by home services companies - competitors targeting broader markets have not prioritized these integrations
- **Self-improving agents:** Co-founder bio references "the only platform for self-improving voice AI agents" - suggesting a feedback loop where call data improves agent performance over time
- **DNC and number health:** Operational infrastructure that enterprise legal and compliance teams require
- **White-glove onboarding:** Creates stickier initial deployments and better performance data, which feeds back into the self-improvement loop
- **Enterprise case studies:** Eurowings is a named reference customer - having a major European airline in production changes the sales conversation for other mid-market enterprise buyers

---

## 6. Customer Profile

**Primary buyers:** VP of Operations, VP of Sales, or CX/Contact Center Director at mid-market companies with 50-500 seat contact centers in:
- Home remodeling, roofing, windows/doors, HVAC, landscaping
- Travel and hospitality (Eurowings as reference)
- Health insurance and Medicare (enrollment seasons)
- Real estate

The sweet spot appears to be companies employing 50-200 human agents where Leaping AI can demonstrate clear cost reduction (Thompson Creek: over 50% call center cost reduction) and revenue uplift (speed-to-lead, no missed calls) within a short time-to-value window.

Buyer motivation is primarily economic: if Leaping AI costs $X/month and saves $Y in agent labor while generating $Z in recovered leads, the deal closes. The Thompson Creek case shows ROI realized by Day 2 post-launch.

Named customers include Eurowings (German airline) and Thompson Creek Window Company (regional home improvement). The combination of a European enterprise and a U.S. mid-market service company suggests the platform is proving out across different buyer types.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed - the website directs to a "get a quote" flow, indicating a custom deal structure. Based on industry norms for voice AI platforms and the customer profile, the likely model includes:

- **Per-minute pricing:** Voice AI platforms commonly charge per conversation minute, which aligns usage cost to value generated
- **Platform fee:** Monthly or annual subscription for platform access, integrations, and support
- **Volume tiers:** Enterprise accounts likely negotiate volume discounts against committed usage
- **Professional services:** White-glove onboarding and custom integration work likely carry a services fee for larger accounts

At 13 people, the company is still in early commercial growth. Revenue is likely pre-$5M ARR but growing rapidly given the W25 batch timing, the named enterprise customers, and the $4.7M raise. Unit economics are favorable if minutes-based pricing captures a meaningful fraction of the value delivered - a $40K window sale closed by the AI agent in one call is a compelling numerator.

---

## 8. Competitive Landscape

The conversational AI and voice AI space is competitive and moving quickly.

**Direct voice AI competitors:**
- **Bland AI:** Offers voice AI agents; competes on price and self-serve; less enterprise-focused
- **Retell AI:** Voice AI platform; similar positioning; strength in developer-centric deployment
- **Vapi:** Developer-first voice AI infrastructure; competes for the same use cases at a lower level of abstraction
- **Synthflow AI:** European voice AI platform; potentially overlapping for airline and European enterprise customers
- **Air.ai:** Voice AI specifically for sales and customer service; direct competitor

**Larger platform players (future threat):**
- **Salesforce Agentforce:** Building AI agent capabilities into its CRM; could become a competitive threat as it matures
- **Amazon Connect + Lex:** AWS's contact center platform with AI conversation capabilities; large enterprise distribution
- **Google CCAI:** Google's enterprise contact center AI; strong language model backing

Leaping AI's advantage in the near term is the combination of voice quality, vertical-specific CRM integrations, and enterprise customer success infrastructure that self-serve developer platforms cannot match. The risk is that well-funded horizontal platforms commoditize core voice AI infrastructure before Leaping builds the vertical moat.

---

## 9. Expansion Path

**Near-term expansion:**
- Additional verticals sharing the same appointment-scheduling profile: healthcare (patient scheduling), financial services (loan origination), automotive (service appointments)
- Geographic expansion into European mid-market (Eurowings gives a German-language beachhead)
- Additional language support - already proven multilingual; adding Spanish, French, and other European languages expands the addressable market

**Medium-term platform evolution:**
- **Outbound campaign orchestration:** Evolving from inbound handling into full lead nurturing campaigns positions Leaping as a GTM execution platform, not just a call center tool
- **Agent performance analytics:** As conversation data accumulates, analytics that benchmark agent performance, identify winning scripts, and surface coaching insights create a data product layer
- **Self-improving agent flywheel:** If the self-improving claim is substantiated, call data from one customer improves agents for all customers in the same vertical - a compounding moat that improves with scale

**Long-term vision:**
- Full contact center replacement for mid-market companies (100+ agent equivalents handled entirely by AI)
- Vertical-specific AI workforce marketplace (trained agents for roofing, Medicare, real estate available on day one)

---

## 10. What Is Missing from Public Data

- **Actual ARR and growth rate:** No revenue metrics disclosed; the W25 batch and $4.7M raise suggest early-stage commercial traction but the scale is unknown
- **Customer count and retention:** Beyond Eurowings and Thompson Creek, the customer base size and churn rate are unknown
- **Voice quality benchmark data:** The "most human-like voice" claim is not substantiated with third-party testing or blind evaluation data
- **Self-improving agent mechanism:** The nature of the feedback loop - what data is used, how quickly it improves performance, whether improvements generalize across customers - is not publicly described
- **Gross margins:** The cost structure of serving real-time voice AI at scale (inference costs, telephony infrastructure) is not disclosed; understanding unit economics at current ACV levels is essential
- **Competitive win/loss data:** In a crowded voice AI market, the win rate against Bland AI, Retell AI, and Vapi in competitive evaluations is a critical signal

---

## 11. Founder Interview Questions

1. Eurowings is resolving 10% of inbound calls autonomously six weeks post-launch. What is your model for where that number goes over 12 months, and what is the specific product roadmap that gets you there - more FAQ coverage, better disambiguation logic, or something else?

2. You describe Leaping AI as the only platform for self-improving voice AI agents. Concretely, what is the feedback mechanism - are you using conversation data to fine-tune models, update retrieval systems, or something else - and how does improvement on one customer's calls benefit another customer in the same vertical?

3. Thompson Creek reduced call center cost structure by over 50% and hit ROI on Day 2. Walk me through the unit economics of that deployment - what are they paying monthly, what was the pre-Leaping labor cost, and what is your gross margin on that contract?

4. Your CRM integration list includes home services niche tools (MarketSharp, AccuLynx, JobNimbus). How did you decide to go deep on these niche integrations versus broader platforms, and has that specificity been the decisive factor in competitive evaluations against Bland AI or Retell AI?

5. Kevin, you left BCG to build this after struggling to raise in Germany. What did you learn in that fundraising attempt that changed how you positioned the company for YC and Silicon Valley investors - and how different is the customer conversation in the U.S. versus Europe?

6. You mention number health monitoring and DNC software as differentiating features. How significant is this operationally - are customers being blocked or penalized on outbound campaigns before they come to you, and is this a technical moat or table stakes?

7. Garry Tan is your group partner. Beyond introductions, what has the YC relationship unlocked in terms of enterprise customer access, and which named YC companies have become customers or warm leads through the network?

8. What does white-glove onboarding look like at the moment a mid-market roofing company with 80 agents signs? Who goes on-site, how long does the implementation take, and what is the internal resource cost of that onboarding versus the ACV of the contract?

9. Your stated target markets span home services, insurance, travel, and real estate. Which vertical has the best unit economics - highest ACV, fastest onboarding, lowest churn - and are you making a deliberate choice to concentrate there, or staying broad?

10. At 13 people and $4.7M raised, what does your runway look like, and what is the specific milestone - ARR figure, customer count, autonomous resolution rate - that you are building toward before a Series A conversation?
