# Investment Memo: MadeThis

**Batch:** F25 | **Status:** Active | **Team:** 4 | **Location:** San Francisco
**Website:** https://madethis.com | **Tagline:** The autonomous business platform

---

## 1. Industry Reality and Underlying Pain

Starting and operating a small business involves a set of recurring, high-friction tasks that are largely process-driven: building a website, setting up payment processing, writing marketing copy, managing customer communications, handling operations, and iterating on positioning. These tasks collectively consume hundreds of hours that founders and operators would rather spend on product, sales, or customers. For the average person with a business idea but without technical or operational expertise, the gap between "I have an idea" and "I have a functioning business that makes money" is enormous — not because the idea is bad, but because the implementation stack is fragmented, complex, and time-consuming.

The enterprise version of this problem is different but parallel: large organizations have institutional knowledge locked in their best performers. When a top salesperson or ops manager leaves, or when processes need to scale beyond what headcount allows, that knowledge is lost or diluted. Building AI-powered systems to encode and replicate the work patterns of high performers is a problem that has been approached with varying success by process automation and RPA tools, but none have delivered on the full promise of truly autonomous execution.

MadeThis is betting that the next step in business automation is not tooling that assists humans but autonomous agents that replace the human in the loop for defined categories of business operations.

---

## 2. Why This Problem Deserves a Company Now

The enabling conditions for autonomous business agents arrived between 2023 and 2025. Large language models with tool-calling capability, computer-use interfaces, and persistent memory became commercially available and sufficiently capable to execute multi-step workflows with moderate reliability. The cost of inference dropped dramatically, making AI execution economically viable for the revenue levels of small businesses and individual entrepreneurs.

Additionally, the explosion of consumer and SMB SaaS tools (Stripe for payments, Shopify for storefronts, Notion for content, Zapier for automation) created a rich ecosystem of composable services that agents can orchestrate. An AI system that can spin up and configure these tools programmatically — and then continue to operate them — removes the final barrier to autonomous business creation.

The market timing is also shaped by the founder experience. Jacob Wright built a consumer AI app to 1M users at RunPod and understands growth-stage infrastructure. Cambree Bernkopf built Castari (a browser-based agent runtime through two previous YC launches), giving MadeThis direct experience with the agent deployment layer. Santiago Gomez Paz background at Zaymo (YC W24) and MIT synthetic data research provides AI and product depth. This is a team that has iterated toward this problem through prior products rather than stumbling into it.

---

## 3. What Customers Did Before

For the SMB/consumer market: Would-be entrepreneurs either hired freelancers or agencies (expensive, slow, misaligned incentives), used no-code tools like Webflow or Wix (still required significant time investment and ongoing management), or simply never launched their idea because the friction was too high. The graveyard of unstarted businesses is far larger than the graveyard of failed ones.

For enterprises: Process automation was addressed by RPA tools (UiPath, Automation Anywhere), which require extensive technical setup and maintenance and break whenever underlying software interfaces change. BPO outsourcing moved work to lower-cost human labor. Consulting engagements captured institutional knowledge in documents that were largely never operationalized. None of these approaches delivered AI employees that autonomously execute on the knowledge patterns of top performers.

---

## 4. Product Mechanics

MadeThis operates across two distinct product surfaces:

**Consumer/SMB — Autonomous Business Launch:** Users describe a business concept and the platform builds it, launches it, and runs it. The current public description suggests this includes a polished website, secure checkout (payments), customer communication infrastructure, and marketing support. The framing ("less than 30 seconds to conceive an autonomous business") implies a high-abstraction intake interface — likely a conversational prompt — that triggers downstream automation to configure the necessary services. The AI co-founder model suggests ongoing operation: the platform continues to handle the operational layer rather than handing off to the user after launch.

**Enterprise — AI Employee Deployment:** A more structured engagement starting with a "free AI audit" of the client processes. MadeThis then builds a "digital twin of the company" — presumably a knowledge graph and workflow map based on how top performers operate. Over roughly four weeks and approximately six hours of client time, MadeThis trains AI employees on those work patterns. The enterprise product features scoped permissions (read-only by default, explicit grant model, one-click revocation), suggesting serious attention to enterprise security requirements. Pricing is flat at $5,000 per month.

The underlying architecture almost certainly relies on agent frameworks with computer-use interfaces, LLM orchestration, and integration with business SaaS APIs. The Castari runtime (previous product from the team) was described as "Vercel for AI agents" and "a runtime for agents that need a computer" — suggesting MadeThis is built on top of proprietary agent infrastructure developed through prior iterations.

---

## 5. Key Wedge and Differentiation

The consumer wedge is the speed and completeness of business launch. If MadeThis can genuinely take someone from concept to revenue-generating business in minutes without technical expertise, it captures a market that no-code tools have approximated but never delivered on. The viral loop is powerful: businesses created by MadeThis are themselves marketing for MadeThis.

The enterprise wedge is the knowledge encoding claim — the ability to create an AI employee that behaves like a top performer, not just a generic process bot. This is differentiated from RPA (which automates clicks, not judgment) and from standard LLM integrations (which respond to prompts but do not proactively execute workflows). If the product delivers on this, switching costs are extremely high: the AI employee embeds itself in operational workflows and becomes a load-bearing part of the business.

The team prior work on Castari (browser-based agent runtime) is a genuine technical differentiator. They understand agent reliability, sandboxing, and execution environments at the infrastructure level — which is the primary execution risk for autonomous business products.

---

## 6. Customer Profile

**SMB/Consumer target:** Non-technical entrepreneurs and side-project builders with a specific business concept (e-commerce, digital products, local services, content businesses). The target user has the idea and the domain knowledge but lacks technical and operational bandwidth. Comfortable with SaaS tooling but not with code or complex setup.

**Enterprise target:** Mid-market to enterprise operations leaders (VP Operations, Chief of Staff, Head of Revenue Operations) at companies with 100-1,000 employees where scaling headcount is economically constrained. Industries with high process repetition and significant variation in individual performer output (sales, customer success, financial services operations, HR) are the most natural fit.

The enterprise motion at $5,000/month suggests targeting companies with enough process volume to justify the engagement — roughly $20M-$500M revenue companies.

---

## 7. Business Model and Pricing

**Consumer/SMB:** Not publicly disclosed. Likely subscription or revenue-share on businesses built through the platform, or a freemium model with paid tiers for additional autonomous capabilities.

**Enterprise:** $5,000/month flat pricing, starting after a free AI audit. This is a relatively low entry price for enterprise software and is likely designed to minimize procurement friction and create a land-and-expand motion. As AI employees are deployed across more workflows, the account should expand naturally.

With a 4-person team and enterprise pricing at $5K/month, MadeThis needs roughly 20 paying enterprise customers to reach $1.2M ARR — a plausible seed-stage target. The consumer/SMB business, if it gains traction, could generate high-volume but lower-ACV revenue that funds brand awareness and feeds the enterprise funnel.

---

## 8. Competitive Landscape

**SMB business builders:** Wix, Squarespace, Shopify — all address parts of the stack but require human operation and do not claim autonomous execution. Durable.co (AI website builder) is a closer analog but does not extend to autonomous operations.

**Enterprise process automation:** UiPath, Automation Anywhere, Power Automate — RPA tools that automate deterministic workflows but break on ambiguity and require technical maintenance. They do not encode human judgment.

**AI agent platforms:** Relevance AI, Lindy.ai, and numerous others target business process automation with LLM agents. The differentiation among these is execution reliability, integration depth, and the interface for defining agent behavior. Most operate at the task level rather than the autonomous-business level.

**Enterprise AI assistants:** Microsoft Copilot, Salesforce Einstein, Intercom Fin — these embed AI within specific software ecosystems but do not generalize across arbitrary workflows or claim full autonomy.

The key competitive question is whether the Castari-derived agent runtime provides a durable technical advantage over commodity agent frameworks or whether the moat must be built at the product and go-to-market layer.

---

## 9. Expansion Path

**Consumer to SMB to enterprise:** MadeThis two-product structure already straddles consumer and enterprise. Success in consumer (viral, high-volume) generates brand awareness and proof points that accelerate enterprise sales.

**Vertical specialization:** General-purpose autonomous business is a wide claim. Focusing on specific verticals — e-commerce, creator economy, professional services — would allow deeper integrations, more reliable automation, and clearer ROI messaging.

**Marketplace of AI employees:** If MadeThis successfully creates AI employees trained on top performers, it could build a marketplace where high performers license their AI replicas — creating a platform network effect separate from the enterprise direct sale.

**Data network effect:** Each business run on MadeThis generates operational data that can be used to train better models for specific business types. Early movers in specific verticals accumulate a proprietary training signal that is hard to replicate.

---

## 10. What Is Missing from Public Data

- MadeThis is very early (F25, team of 4, no disclosed revenue) — there is almost no public information about product functionality beyond the landing page descriptions.
- The actual reliability and autonomy of the consumer product (does a launched "autonomous business" actually generate revenue without human intervention?) is unknown.
- Castari went through two YC launch iterations before MadeThis — understanding why Castari pivoted and what was learned is critical context.
- Enterprise customer count and identity are undisclosed.
- Technology stack and architecture beyond high-level framing are not public.
- Whether MadeThis built its own agent runtime or is using third-party frameworks is unclear.

---

## 11. Founder Interview Questions

1. Your consumer product claims to build, launch, and run a business autonomously — can you walk through a real example of a business built on MadeThis, including what it generates in monthly revenue, what the AI does weekly without human input, and where human intervention is still required?

2. Castari went through two distinct YC launch iterations before becoming MadeThis — what specifically did you learn from Castari that made you pivot, and what core technology from Castari carried forward into MadeThis architecture?

3. For your enterprise $5,000/month product, how many paying customers do you currently have, what industries are they in, and what workflows are the AI employees actually executing?

4. The "digital twin of the company" and "AI employees trained on top performers" framing is compelling — what is the actual knowledge capture mechanism? Are you observing screen recordings, conducting structured interviews, analyzing existing documents and communications, or some combination?

5. You position scoped permissions (read-only by default, explicit grants) as a feature for enterprise trust — but autonomous business operation by definition requires write access across multiple systems. How do you navigate the trust and liability gap when an AI employee takes a consequential action?

6. What is the current failure mode you see most often in production? When the autonomous agent fails or gets stuck, what happens — does it escalate to the human, halt, or make a wrong decision? How is this logged and corrected?

7. The consumer/SMB product and the enterprise product appear to be meaningfully different in complexity and sales motion. Are they built on the same underlying infrastructure, and how are you allocating your 4-person team between the two?

8. What is your theory of distribution for the consumer product — are you relying on organic virality from businesses built on MadeThis, paid acquisition, creator partnerships, or something else?

9. The enterprise AI employee concept will encounter resistance from employees who feel their jobs are being automated. How do you advise clients to handle the internal change management dimension, and have you lost deals because of internal pushback?

10. Given that several well-funded companies (Relevance AI, Lindy.ai, and others) are competing in agentic business automation, what is the specific technical or product decision you have made that will prove to be the right one in hindsight, and why?
