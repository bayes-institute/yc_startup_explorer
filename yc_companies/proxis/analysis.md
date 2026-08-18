# Proxis -- Investment Memo

**Batch:** S24 | **Stage:** Pre-seed/Seed | **Team:** 3 | **Location:** San Francisco, CA
**Tagline:** The platform for enterprise AI agent automations, starting with email.
**Website:** proxis.ai

---

## 1. Industry Reality and Underlying Pain

Enterprise productivity software has reached an inflection point. Knowledge workers spend an estimated 28% of their workweek on routine, process-oriented communication -- email follow-ups, client outreach, internal coordination, sales touchpoints -- that is highly repetitive, context-dependent, and currently handled almost entirely by humans. The problem is not that enterprises lack AI tools; it is that deploying those tools requires engineering effort most teams cannot afford and governance structures most AI providers do not offer.

Large language models have made it technically possible to automate many of these workflows, but the gap between what LLM APIs can do in isolation and what enterprises can actually deploy is enormous. Most enterprise AI adoption in 2024 amounted to giving employees ChatGPT access and hoping for the best. The real unlock -- agents that have company context, respect permission hierarchies, connect to systems of record, and can be trusted to take autonomous action -- remains largely unbuilt for the median enterprise buyer.

There is a second, less obvious pain: non-technical teams (sales, marketing, customer success, HR) generate the highest-ROI AI automation opportunities but are the least equipped to build or configure agents themselves. The gap between "AI is powerful" and "AI is working inside my specific workflow" is exactly where productivity gains evaporate.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged in 2023-2024 to make this buildable and commercial at scale. First, frontier models (GPT-4, Claude 3+) crossed a capability threshold where they can reliably handle multi-step reasoning over enterprise documents without constant human correction. Second, major software providers -- Salesforce, Google Workspace, Microsoft -- opened APIs and webhooks that allow agents to read from and write to production systems without bespoke integration work. Third, enterprises began budgeting for AI in earnest: Gartner estimated enterprise AI software spend would exceed $200 billion by 2025, and the majority of that budget was unallocated to specific vendors at the time Proxis was founded.

The email channel is compelling as a wedge: high volume, high repetition, measurable outcomes (reply rates, close rates, response times), and no incumbent that has solved autonomous agents inside the inbox. Email is also where trust is lowest -- if you can get a CRO to trust an agent to send emails on behalf of their team, you have demonstrated a governance and quality bar that unlocks every other workflow.

---

## 3. What Customers Did Before

Before Proxis, enterprises handled high-volume repeatable communication through: (1) outbound sales tools like Outreach, SalesLoft, or Apollo that enabled sequenced templates but required human composition; (2) marketing automation platforms like HubSpot or Marketo for nurture sequences, limited to pre-written content; (3) offshore BPO teams handling routine email processing and customer service triage; (4) interns or junior SDRs doing manual outreach at high cost and high attrition; and (5) naive use of ChatGPT to draft emails one at a time, with no system integration, memory, or workflow continuity.

None of these solutions combined contextual intelligence (knowing the customer, the deal stage, the prior conversation) with autonomous action. The enterprise was left choosing between low-quality automation and high-cost human labor.

---

## 4. Product Mechanics

Proxis has iterated significantly since its YC launch. The original product was a platform for LLM distillation and serving -- a fine-tuning and inference layer for enterprises wanting model customization without building ML infrastructure. This quickly revealed that companies needed more than smarter models; they needed the full workflow automation layer.

The current product is an enterprise AI automation platform with a primary wedge in email agents. Key mechanics:

- **Contextual AI agents:** Trained on company-specific data (CRM records, email history, deal notes, product documentation) to craft contextually appropriate outreach rather than generic templates.
- **Autonomous sales closer agents:** The flagship use case -- an agent that identifies leads in a pipeline, composes outreach, handles replies, and escalates warm leads to human reps, functioning as an always-on SDR.
- **Customer service agents:** Triage, respond to, and resolve routine inbound support requests without human intervention.
- **Permission and privacy layer:** Agents inherit the permission scope of the employee they represent, ensuring they can only access data that employee could access -- critical for enterprise security and compliance.
- **Internal AI tools factory:** Helps enterprises build private, bespoke AI agents connected to internal systems of record.
- **Craftmint:** A marketplace for pre-built agent skills compatible with Claude, Codex, and other AI platforms.

The product appears at an early, flexible stage with the team acting partly as an AI implementation consultancy and partly as a product company -- a common pattern for early-stage enterprise AI companies finding PMF.

---

## 5. Key Wedge and Differentiation

Proxis core wedge is the combination of contextual fine-tuning and full-stack agent deployment -- not just an API wrapper, but a complete system that ingests company context, enforces permissions, connects to existing tools, and executes autonomously. This is harder to replicate because: (a) enterprise context is messy and siloed across CRMs, email, Slack, docs, and legacy systems; (b) permission hierarchies in enterprise software are complex and non-standard; and (c) trust requires a track record of accuracy that takes time to accumulate.

Liam Collins brings a rare combination: investment banking (enterprise sales cycles and ROI framing), software engineering (zero-to-one systems), and an interrupted Wharton MBA (credibility with enterprise buyers). Leaving Wharton mid-program signals conviction. The pivot from LLM distillation to full-stack agents is strategically sound -- the distillation work likely gave the team deep model-level insight that informs agent design for accuracy and reliability.

---

## 6. Customer Profile

Primary buyers are mid-market and enterprise companies ($10M-$500M revenue) with:
- Sales teams of 5+ reps where pipeline volume outpaces capacity
- Customer service teams handling high-volume, repetitive inbound
- Non-technical operations leaders (RevOps, CX, GTM) who want AI impact without engineering resources
- Companies already using Claude, Codex, or similar AI tools at the department level

Secondary customer profile: early-stage tech startups (sub-20 employees) where a founder wants to automate sales and customer communication without hiring -- the "single founder running a billion-dollar company" vision articulated in the Proxis mission.

The ICP appears to be evolving; the company is simultaneously serving enterprise consulting engagements and building self-serve product infrastructure, which is a tension worth monitoring.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed, but the structure likely follows an enterprise SaaS model:
- Per-seat or per-agent licensing for the automation platform
- Usage-based components tied to email volume, API calls, or tokens consumed
- Implementation and onboarding fees for enterprise deployments
- Potential revenue share from Craftmint marketplace transactions

The consulting/implementation work likely generates near-term revenue but competes for team attention with scalable product development. The Craftmint marketplace is premature for a 3-person team but signals long-term platform ambition.

---

## 8. Competitive Landscape

- **Outreach / SalesLoft / Apollo:** Incumbent sales engagement platforms adding AI features but not architected for true autonomous agents. Proxis agents are contextual and adaptive; incumbents AI is template-enhancement.
- **Intercom / Zendesk AI:** Customer service AI add-ons. Strong distribution but bolt-on AI architecture rather than agent-first design.
- **11x.ai / AiSDR / Artisan:** Direct competitors in the AI SDR space. Well-funded, moving fast. Key differentiator: depth of contextual intelligence vs. volume of outreach.
- **Clay:** Data enrichment and outreach automation; complementary but increasingly overlapping.
- **Salesforce Einstein / Microsoft Copilot:** Enterprise incumbents with deep CRM integration but slow innovation cycles and generic AI.
- **Harvey / Ironclad AI:** Vertical agent plays in adjacent categories (legal) that validate the Proxis pattern.

Proxis differentiation must rest on depth of context integration and quality of autonomous action -- not volume. The risk is that larger players or well-funded startups like 11x ship good-enough AI agents before Proxis establishes a beachhead.

---

## 9. Expansion Path

Natural expansion sequence: email agents to all communication channels (Slack, phone, LinkedIn, SMS) to full workflow automation (meeting scheduling, proposal drafting, contract review) to enterprise-wide AI operations platform covering every function.

The Craftmint marketplace represents a platform bet: if Proxis establishes a standard for how enterprise agents are built and composed, they create a network-effects moat -- more skills attract more users, which attract more skill developers.

The LLM distillation roots give Proxis a potential path to an enterprise model optimization layer, as companies shift from frontier API rates to efficient fine-tuned models at scale. Geographically, the company is US-focused but enterprise AI adoption is global.

---

## 10. What Is Missing from Public Data

- No disclosed revenue, customer count, or ARR
- No specific enterprise customers or case studies
- Pricing structure is entirely opaque
- Unclear whether Proxis is primarily a product company or a consulting/implementation shop
- Competitive differentiation against AI SDR competitors is not quantified
- Team composition beyond the single named founder is unknown -- who are the other two team members?
- Craftmint marketplace traction (skills listed, transactions) unknown
- Pivot history (distillation to email agents to internal tools) raises questions about where PMF actually is

---

## 11. Founder Interview Questions

1. You have pivoted from LLM distillation to AI email agents to enterprise internal AI tools -- where is your strongest signal of product-market fit today, and what does your retention data look like for your earliest customers?

2. How do you think about the tension between consulting/implementation revenue (which is likely your near-term cash) and building a scalable product -- and what is your 12-month plan to resolve that tension?

3. What specifically does your permission and privacy layer do that a company could not replicate by building on top of Claude or GPT-4 directly, and how long does that technical moat last as frontier models improve their enterprise tooling?

4. You are competing against 11x.ai, AiSDR, and Artisan -- all better funded and moving fast. What is your head-to-head win rate, and on what dimension are you winning deals?

5. The Craftmint marketplace is an ambitious platform bet for a 3-person team -- what evidence do you have that an agent skill marketplace will be how enterprises want to buy AI capabilities, versus building in-house or from a single integrated vendor?

6. Liam, you left your Wharton MBA to build this -- can you walk me through the specific customer insight or technical breakthrough that made you confident enough to make that call at that moment?

7. Enterprise sales cycles are long and your team is only 3 people -- how are you generating pipeline today, and what does your sales motion look like from first contact to signed contract?

8. What does your ideal deployment look like at a 500-person company -- how many agents are running, what systems are they connected to, what human oversight is required, and what does the customer measure to prove ROI?

9. As frontier models continue to improve context windows and tool use natively, what remains uniquely valuable about Proxis that cannot be replicated by a company just using the API directly?

10. What would you do with a $3M seed round -- specifically which bets on product, go-to-market, and team, and what milestone would that get you to that would de-risk the next raise?
