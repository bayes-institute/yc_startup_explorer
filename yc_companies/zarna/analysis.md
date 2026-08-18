# Zarna -- VC Analyst Investment Memo

**YC Batch:** F25 (Fall 2025)
**Headquarters:** San Francisco, CA
**Category:** AI Agents for Private Capital Markets / Vertical AI / Fintech
**Team:** 4 | **Website:** https://www.zarnaai.com
**YC Group Partner:** Pete Koomen
**Data Confidence:** High -- detailed product pages, published case study, enterprise security documentation, named integration stack

---

## The Industry Reality and Underlying Pain

Private equity is a $10+ trillion asset class managed by tens of thousands of investment professionals whose daily work looks almost identical to how it looked in 2005. A VP of Business Development at a middle-market PE firm spends roughly 40% of their time on tasks that require no judgment whatsoever: entering call notes into DealCloud, logging emails into Salesforce, reformatting banker teasers into internal one-pagers, copying and pasting contact information, updating deal stage fields, and maintaining a parallel spreadsheet because the CRM is already three days behind. Another 30% goes to tasks that require modest judgment -- screening teasers against a thesis, preparing pre-call briefs, drafting follow-up emails -- but that an AI system with access to the right data could handle reliably.

The remaining 30% is where the actual alpha lives: judgment calls on thesis fit, relationship capital, deal sourcing through proprietary networks, negotiating the nuances of deal structure, and making the IC case for a deal the committee is skeptical about. This is the work that experienced PE investors are actually paid to do. Almost none of them spend 30% of their time on it.

The same fragmentation problem applies on the investment banking sell-side. A banker running 15 calls a day cannot realistically log every call with sufficient detail to be useful. The buyer logs they maintain -- which acquirers expressed interest, at what valuation, in what structure -- are partially in the CRM, partially in a personal spreadsheet, partially in email drafts, and partially in memory. When a deal team is assembled six months later for a second process, institutional knowledge is lost.

---

## Why This Problem Deserves a Company, and Why Now

The timing argument for Zarna has three components.

First, frontier LLMs are now reliable enough to be trusted with the core PE workflow. CIM analysis, LBO modeling inputs, NDA redlining, and CRM data entry are all tasks that require reading, reasoning, and structured output -- capabilities that GPT-4-class models handle with sufficient reliability for production use in 2025. The accuracy threshold matters enormously in finance: a CRM record with a wrong deal stage or a one-pager with an error in the EBITDA margin calculation causes real operational problems. The models are now accurate enough, and the harness for catching errors (human review at key decision points) is well-understood enough, that institutional deployment is feasible.

Second, the competitive pressure on PE firms to process more deals faster is intensifying. Dry powder in private equity exceeded $3.9 trillion in 2024. Competition for quality middle-market assets means that speed to relationship -- who calls the banker first, who prepares the best pre-call brief, who gets the first look at a process -- creates real economic advantage.

Third, the AI investment wave has created both demand and budget. PE firms are actively asking "how do we use AI?" and allocating technology budget specifically for AI tools. The case study result -- 10 hours per week saved per power user, 1.8x lift in monthly deal logging, 75% of deal team work augmentable -- is a strong signal that the product is creating real operational value.

---

## What Customers Did Before

PE firms managing their deal workflow before Zarna relied on a combination of:

1. **Manual CRM entry.** The most common and most painful workflow. An associate is designated as the "CRM police" for each deal, responsible for logging every call and email. The log is never current, the associate resents the task, and the data quality is inconsistent.

2. **Dedicated operations staff.** Larger firms hire operations associates or chiefs of staff specifically to manage CRM hygiene, prepare pre-call briefs from public sources, and maintain pipeline spreadsheets. This is an expensive solution -- a junior operations associate in New York costs $80-120k all-in -- that does not scale with deal velocity.

3. **Partial AI tools (generic).** Some firms have experimented with generic AI tools -- ChatGPT for summarizing CIMs, Notion AI for drafting one-pagers -- but these tools do not integrate with DealCloud, do not have access to the firm's historical deal data, and require the analyst to manually compile the source materials. The value is marginal because the context window is empty.

Zarna's differentiation is not that it automates one of these tasks in isolation. It is that it automates all of them together -- within the systems of record the firm already uses, drawing on the firm's own accumulated knowledge.

---

## Product Mechanics

Zarna operates as an agentic layer deployed inside the PE firm's existing software environment. The architecture has several interlocking components:

**Data integration layer:** Zarna connects to the full deal team stack -- DealCloud, Outlook, SharePoint, PitchBook, Capital IQ, Bloomberg, Refinitiv, and 30+ other data sources listed on the integrations page. The value of an AI agent that can answer "what did Matt from Harris Williams say on our last four calls about DSO opportunities in Arizona" depends entirely on whether the agent has access to the relevant Outlook emails, the DealCloud call logs, and the SharePoint notes from each of those calls simultaneously.

**Company Brain / Firm Memory:** The firm's accumulated activity -- every deal evaluated, every banker relationship, every thesis iteration -- is indexed into a proprietary knowledge layer Zarna calls the Company Brain. This is the compounding moat: the longer a firm uses Zarna, the more institutional knowledge the system encodes, and the more accurately the agents screen new deals against the firm's revealed preferences rather than its stated thesis.

**Deal lifecycle agents:** On the buy-side, agents handle the end-to-end early deal workflow: teaser screening against thesis, NDA redlining and processing, deal filing into CRM and file storage, pre-call brief generation, one-pager and IC memo drafting with financial snapshot, and CRM/calendar/email data entry. Each of these is a task that currently requires 20-60 minutes of analyst time per deal.

**Analyst (Q&A interface):** A conversational interface embedded in Teams, Outlook, or the Zarna workspace that allows deal team members to query the firm's institutional knowledge in natural language. "What are the three deals we've seen in specialty chemicals in the last two years, and why did we pass on each?" -- answered in seconds, with sources cited.

**Chief of Staff for bankers (sell-side):** On the investment banking side, Zarna provides equivalent workflow automation for bankers: automatic buyer log mapping, pre-call brief generation in Outlook, CRM data entry for every call and email, and outbound draft generation from CRM data.

**Security architecture:** Single-tenant isolated environments, VPC or on-prem deployment, zero-retention agreements with model providers, SOC 2 Type II certification, ISO 27001 alignment, GDPR and CCPA compliance, AES-256 encryption at rest, TLS 1.3 in transit.

---

## Key Wedge: Firm Context and Institutional Memory

The generic AI tool problem in PE is not a model quality problem -- it is a context problem. A GPT-4 instance with no access to a firm's data can summarize a CIM, but it cannot tell you whether the deal conflicts with a portfolio company, whether the sector thesis has evolved since the last time the firm looked at this sub-sector, or whether the banker calling has ever successfully delivered a deal to the firm before. All of that information exists in the firm's systems. It has never been synthesized and made queryable in real time.

Zarna's Company Brain is the structural wedge that pure horizontal AI tools (Copilot, ChatGPT enterprise) cannot replicate without equivalent integrations and equivalent PE-domain workflow specificity. The Company Brain compounds: the more deals the firm processes through Zarna, the richer the contextual model, and the more accurately the agents screen new deals against the firm's revealed preferences. This creates switching costs that grow over time.

---

## Customer Profile

**Primary buyer:** A Managing Director or Partner at a middle-market PE firm with $500M-$5B in AUM. This person feels the deal team bandwidth constraint directly. The decision cycle for a 4-person firm is weeks; for a 50-person firm, it is months with a security review.

**Secondary buyer:** Head of Business Development or VP of BD at a PE fund -- the person who manages the banker relationship network and is responsible for deal sourcing volume. This buyer feels the pre-call brief and CRM hygiene pain most acutely.

**Investment banking buyer:** Coverage at middle-market investment banks where bankers run 10-15 active conversations simultaneously and the buyer log management is the biggest operational pain.

---

## Business Model and Pricing

Zarna's pricing is not publicly disclosed. The most likely structure for a vertical AI agent product serving PE is:

**Annual SaaS per seat** for core access, likely $15,000-40,000 per seat annually for senior deal team members. This is consistent with the pricing of adjacent professional tools (Bloomberg Terminal at ~$25k/year, PitchBook at ~$15-30k/year) that PE firms routinely pay.

**Implementation/integration fee** to connect the full data stack and build the initial Company Brain -- a one-time fee that also creates switching costs and funds the customer success effort required for early customers.

**Enterprise contract** for larger firms, likely structured as a firm-level annual contract with value-based components tied to documented time savings or deal logging volume.

The case study metric of 10 hours/week saved per power user is the anchor for the ROI argument. At $200/hour for a senior investor's time, 10 hours/week is $2,000/week or ~$100,000/year in recovered time per user. A $40,000/year seat license is a 2.5x ROI argument -- modest enough to be credible, large enough to make the budget conversation easy.

---

## Competitive Landscape

| Competitor | Model | Gap vs. Zarna |
|---|---|---|
| DealCloud (Intapp) | CRM / deal management | Data store, not an agent; requires human entry; no autonomous workflow |
| Affinity | Relationship intelligence CRM | Excellent relationship tracking; not an AI workflow agent; no deal execution layer |
| Microsoft Copilot for M365 | Horizontal AI assistant | Reads Outlook and Teams; not PE-specific; no DealCloud integration; no deal workflow |
| Harvey (legal AI) | AI for legal workflows | Strong in legal drafting; not integrated into PE deal CRM workflow |
| Intralinks / Datasite | Virtual data rooms | Deal execution infrastructure; not pre-process workflow automation |
| Generic LLM tools | ChatGPT, Claude | No firm memory, no CRM integration, no PE workflow specificity |

The most relevant competitive risk is Microsoft, which is integrating Copilot into M365 and has been extending it into DealCloud through the Intapp partnership. If Microsoft and Intapp build a deeply integrated Copilot experience inside DealCloud that captures firm memory and automates deal logging, they have the distribution to commoditize the horizontal workflow layer.

Zarna's defense is depth: firm-specific customization, PE-domain specificity, and the accumulated Company Brain that a generic Copilot integration cannot replicate from day one.

---

## What Is Missing from Public Data

- Revenue and customer count are not disclosed; the case study appears to describe a single named customer engagement
- The founder bios are minimal -- the professional backgrounds that make this founding team credible to a PE audience are not publicly visible
- LBO modeling is mentioned in the company description but not detailed in the product materials -- whether this is live or roadmap is unclear
- IC memo drafting is described but not detailed: is this a template populated with deal data, or a fully AI-drafted memo that goes to IC?
- Pricing and contract structure
- The security claims are detailed and credible, but the independent SOC 2 Type II auditor is not specified

---

## Expansion Path

**Asset class expansion:** Middle-market buyout is the initial vertical. The same workflow automation applies to growth equity, venture capital, and credit investing. Each asset class has slightly different workflow specifics but the same underlying problem.

**Sell-side expansion:** The investment banking use case is described on the product page and represents a comparable market to the buy-side -- potentially 50,000+ bankers worldwide with equivalent CRM and workflow pain.

**Fund administration and LP reporting:** Once Zarna has the firm's deal history and portfolio data in its Company Brain, LP reporting, portfolio monitoring, and fund administration automation are natural extensions.

**Platform play:** The Company Brain architecture -- a proprietary knowledge layer built on top of existing financial data systems -- could evolve into a broader intelligence platform for alternative investment firms. The data accumulation moat, if Zarna can onboard 50+ firms with full data integration, creates a network intelligence layer that no single-firm tool can offer.

---

## Ten Founder Interview Questions

1. The Company Brain is your core moat claim. How many months of data does it take for the Company Brain to become meaningfully better than a generic AI tool -- and at what point in a customer engagement does the switching cost become real enough to drive renewal?

2. The case study shows 10 hours/week saved per power user and 75% of deal team work augmentable. What is the 25% of work that Zarna explicitly does not touch -- and is that by design (judgment calls that must stay human) or current limitation?

3. LBO modeling is in your company description but not in your product page details. Is the LBO model automation live in production today? What does it actually produce -- a completed 3-statement model, a set of structured assumptions, or a first-pass entry point analysis?

4. IC memo drafting is a high-stakes output -- a poorly drafted IC memo that misrepresents a deal could cause a firm to pass on a good deal or advance a bad one. What is the quality control loop for IC memos produced by Zarna, and who is responsible for catching errors before the document reaches the investment committee?

5. Your security page lists SOC 2 Type II certification. Who is the auditor, and when was the most recent audit? For a 4-person team that has been operating for approximately a year, getting through SOC 2 Type II is a significant operational achievement -- what drove the prioritization of that credential so early?

6. Rishabh, Vivan, Hrishi, and Rakesh -- the four of you are building a product for a deeply relationship-driven, pedigree-conscious industry. What in your backgrounds gives a PE managing director the confidence to trust you with their most sensitive deal data?

7. DealCloud, owned by Intapp, is in your integration stack. Intapp is a large software company with its own AI roadmap and a Microsoft Copilot partnership. What happens to your business if Intapp ships native AI workflow automation inside DealCloud in 2026?

8. The blog post "How to Build Agents That Work in Private Equity Environments" describes a detailed workflow mapping methodology. Is this the actual Zarna onboarding process, or editorial thought leadership? How long does the workflow mapping phase take with a new customer before the first agents are live?

9. You serve both buy-side PE firms and sell-side investment banks. These are very different customer cultures, with different champion profiles, different procurement processes, and in some cases adversarial relationships with each other. Are you running separate GTM motions for each, and which side of the table generates more revenue today?

10. Private equity firms manage highly confidential information about potential acquisitions -- live deal targets, undisclosed valuation discussions, negotiating positions. What is your data isolation architecture between customers, and how do you contractually and technically prevent any form of cross-customer data leakage, even aggregated or anonymized?
