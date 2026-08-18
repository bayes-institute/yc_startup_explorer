# Roxels — Investment Memo

**Batch:** S22 | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 7
**Tagline:** Founder-level assistance whenever customers need it, at scale
**Website:** https://www.roxels.ai

---

## 1. Industry Reality and Underlying Pain

Enterprise and mid-market SaaS companies face a structural problem that has never been solved by documentation, help centers, or in-app tooltips: complex product flows require human-to-human explanation to complete. Customer onboarding, compliance form completion, system configuration, and similar high-stakes workflows have historically required a skilled person to sit alongside the customer on a call, sharing a screen, adapting in real time. That experience is routinely called the "Collison installation," named after Patrick Collison's willingness to personally onboard Stripe's first customers on their laptops.

The gap between companies that can deliver that experience and those that cannot is enormous. The first ten customers get the founder; the next ten thousand get a FAQ page. Customer success teams are chronically understaffed relative to the volume of inbound complexity they face. Hiring to fill that gap is expensive, does not scale linearly, and concentrates critical institutional knowledge inside a handful of heads rather than in durable systems.

The underlying pain has three components: (a) low form and flow completion rates driven by user confusion at key junctures, (b) customer success bandwidth consumed by repetitive high-touch sessions that never get systematized, and (c) institutional knowledge about how to onboard that lives in call recordings and individual employees rather than in software that can act on it.

## 2. Why This Problem Deserves a Company Now

Two things changed in 2022-2024 that made this category viable. First, voice AI became capable enough to sustain coherent, adaptive multi-turn conversations without the brittleness of prior-generation IVR or scripted chatbot systems. Second, vision capabilities reached the point where an AI agent could observe a user's screen in real time and provide contextually accurate guidance rather than generic help text.

Prior to this inflection, building a voice agent that could handle complex flows meant encoding every edge case as a rule, which collapsed under the combinatorial explosion of real user behavior. The current generation of multimodal models can handle that ambiguity, and Roxels is explicitly positioning at the intersection of voice and vision in a way that earlier bot builders could not.

There is also a market-pull component: as software companies push further into SMB and international markets where the buyer profile is less technical and documentation-fluent, the cost of failed onboarding grows. Churn in the first 30 days is disproportionately a product knowledge problem, and companies are acutely aware of it.

## 3. What Customers Did Before

Before Roxels, the default solutions were:
- **Live video/phone calls with customer success reps:** Effective but expensive, limited by headcount, and inconsistent in quality across reps. The knowledge lived in the rep, not in the system.
- **Loom or recorded walkthroughs:** Asynchronous and unable to adapt to a specific user's actual screen state or questions.
- **In-app tooltips and product tours:** Useful for simple flows; collapse under complexity, multi-step dependencies, or when the user has unusual data states.
- **Help centers and documentation:** High-effort to maintain, low completion rate for users who need them most.
- **Outsourced BPO call centers:** Cheaper per head than internal CS, but introduces language, knowledge, and quality variance issues that can harm brand.

None of these alternatives close the loop on two requirements simultaneously: real-time adaptability to what the user is actually doing, and voice-based conversational guidance.

## 4. Product Mechanics

Roxels is a vision-enabled voice agent that joins a customer session and conducts a guided conversation. The core mechanics are:

- **Voice interface:** The agent speaks to the user, reducing cognitive load compared to reading instructions while simultaneously trying to operate a product.
- **Screen visibility:** The agent can observe what is on the user's screen, enabling it to reference specific fields, identify errors, and understand the user's current state without requiring the user to describe it.
- **Follow-up and adaptation:** The agent asks clarifying questions, handles branching logic, and can either guide the user step-by-step or handle portions of the flow on their behalf.
- **Structured data output:** Every session concludes with the data the company's back-end needs to advance the user's record, eliminating incomplete submissions.
- **Workspace model:** The platform gives the operating company control over agents, templates, and rooms, suggesting a configurable multi-flow deployment architecture.

The Collison installation framing is precise: the product does not attempt to replace all customer support but to replicate specifically the experience of an expert sitting beside a user during high-stakes moments.

## 5. Key Wedge and Differentiation

Roxels' differentiation is the combination of voice and vision in a single agent that operates within complex multi-step flows, rather than simple FAQ retrieval or ticketing deflection. Most AI customer support tooling operates on text and handles questions that have known answers. Roxels targets the harder category: flows where the answer depends on what the user has already done, what their screen shows, and what they are trying to accomplish.

The wedge is companies with high-value, high-friction onboarding flows: fintech, compliance software, ERP implementation, B2B SaaS with multiple configuration steps. In these contexts, every failed onboarding represents meaningful lost revenue and churn signal.

Their prior company, Trebu (a data-sharing network for LATAM fraud prevention), gives the team domain credibility in complex B2B workflows and the LATAM market. Logos visible from crawled assets include Latitud and Nazca, suggesting early traction in the Latin American startup and fintech ecosystem.

## 6. Customer Profile

**Primary buyer:** VP of Customer Success or VP of Operations at a SaaS company with 50-500 employees, managing a customer base where onboarding completion rates directly affect revenue retention.

**Ideal customer characteristics:**
- Product has multi-step setup requiring user-specific decisions (fintech onboarding, compliance forms, ERP configuration)
- Customer base is technically diverse or non-technical
- Current CS team spending more than 20% of time on repetitive guided walkthroughs
- International or LATAM market presence where language and documentation gaps amplify friction

**Secondary buyer:** Founders or heads of growth at companies scaling into SMB or emerging markets where the customer success model cannot scale headcount proportionally.

## 7. Business Model and Pricing

Pricing details are not disclosed in public materials. Based on the product architecture and customer profile, the most likely model is:

- **Per-session or per-seat SaaS**, billed to the operating company. Sessions would be the natural unit since that maps to the call that otherwise would have happened.
- **Platform fee plus usage** is plausible given the workspace/template/rooms architecture visible in the product.
- **Enterprise contracts** for larger deployments with custom flows and dedicated support.

The economics for buyers are favorable: replacing a CS rep hour at a fully loaded cost of $40-80 per hour with an AI session costing a fraction of that, while improving consistency and data capture quality.

## 8. Competitive Landscape

- **Intercom, Zendesk AI, Freshdesk AI:** Large incumbent helpdesk platforms adding AI capabilities. Primarily text-based, optimized for support ticket deflection rather than complex guided onboarding. Weaker on vision and screen awareness.
- **Decagon, Bland AI, Vapi, Retell AI:** Voice AI companies targeting inbound customer support. Generally not screen-aware; strong on telephony replacement but not on visual workflow guidance.
- **Synthflow, Air.ai:** Conversational AI for sales and support calls. Focused on outbound and appointment setting rather than guided onboarding.
- **Guru, Stonly, Appcues:** In-app guidance and knowledge base tools. Asynchronous or click-based; cannot adapt to real-time screen state.
- **Cobrowse.io, Fullview:** Co-browsing tools that enable live agents to see user screens. Human-in-the-loop; Roxels automates this capability.

Roxels' defensible position is the intersection of voice, vision, and complex flow execution, a combination that existing category leaders do not currently address.

## 9. Expansion Path

**Near-term:** Deepen penetration in LATAM-facing B2B SaaS and fintech, where the founding team has network and the onboarding complexity is high. Add more flow templates and vertical-specific configurations.

**Medium-term:** Move up-market into mid-enterprise with longer-form implementation workflows such as ERP, HRIS, and compliance onboarding. Introduce agent-managed execution as trust in the product increases.

**Long-term:** The data asset is significant. Every session generates structured records of where users struggle, what questions arise at each step, and what resolution paths work. This creates a feedback loop to improve both the AI and the client's underlying product design, potentially enabling a product intelligence layer on top of the core agent product.

## 10. What Is Missing from Public Data

- **Revenue and growth metrics:** No ARR, MRR, or customer count disclosed. The team of 7 suggests early but not trivial traction; unclear if they are pre-revenue or have meaningful contract volume.
- **Pricing structure:** No public pricing page. Difficult to model unit economics without knowing average contract value.
- **Customer names beyond inferred logos:** Latitud and Nazca appear in website imagery but are not confirmed as paying customers.
- **Competitive win rate and sales cycle:** Critical to understand whether buyers are convinced by demos or require extended pilots.
- **Session completion rate data:** The core value proposition rests on completing complex flows. What percentage of Roxels-assisted sessions result in full data capture versus abandonment?
- **Prior company trajectory:** Trebu appears to be a distinct venture that was either wound down or folded into Roxels. The nature of that transition matters for understanding founder persistence and pivoting patterns.
- **Voice/vision technology stack:** Whether Roxels is building proprietary multimodal capabilities or assembling on top of foundation models has implications for margin and defensibility.

## 11. Founder Interview Questions

1. The Collison installation metaphor implies that value comes from genuine expertise, not just presence. How does Roxels ensure the agent actually has the domain knowledge of a skilled onboarder, and how do you update that knowledge when a client's product changes?

2. Screen visibility is a meaningful privacy and security concern for enterprise buyers. What is your data handling architecture, and have you encountered procurement friction around screen recording or real-time observation in regulated industries?

3. Your prior company Trebu was a B2B data network for LATAM fraud prevention, a very different market. What did you learn from that venture, and what specifically made you pivot to conversational AI for onboarding?

4. Latitud and Nazca appear to be early customers or partners. What does a typical engagement look like, how long from first contact to a live Roxels agent in production, and what does the implementation process require from the client?

5. Where do voice agents currently fail in complex onboarding flows, and what is your honest assessment of the ceiling for what the current product can handle without human escalation?

6. How do you handle flows that require actions across multiple systems where an agent needs to not just guide a user but also trigger an API call to a third-party service? Is Roxels capable of autonomous execution or purely guided completion?

7. The competitive pressure from large incumbents like Intercom and Zendesk adding AI is real. What is your theory for why a point solution wins against a platform that already owns the customer relationship?

8. What does your sales motion look like today, inbound, outbound, or partner-led? And who in the client organization typically champions the purchase: product, customer success, or operations?

9. You describe sessions as ending with structured data your system needs to move forward. What does the integration architecture look like, and how much custom engineering does each new client require to connect Roxels to their back-end?

10. If you had capital to deploy aggressively right now, what would you prioritize: deepening the product for existing use cases, expanding into new verticals, or building out the go-to-market to accelerate growth, and why?
