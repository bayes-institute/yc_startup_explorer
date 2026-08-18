import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

analyses = {}

analyses["ego"] = """# Investment Memo: ego

**Batch:** W24 | **Stage:** Seed | **Location:** San Francisco, CA
**Website:** https://egoai.com | **YC Partner:** Diana Hu

---

## 1. Executive Summary

ego is a voice-native applied AI research lab building human-like AI agents with persistent personality and memory. Its flagship product, ronin, is a voice agent that lives on the internet, develops a mind of its own, and compounds personality and memory over time. The company raised $6.7M (reported October 2025) and has a team of 9. The founding insight is that frontier AI models are optimized for capability benchmarks but are fundamentally weak on the traits that make interaction feel human: memory, personality, relationship continuity, and expressive voice. ego targets this gap as a distinct, model-level product. The investment thesis rests on whether persistent, character-driven AI agents become a large consumer category and whether ego can build a defensible model before better-resourced labs replicate the experience.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Legal name | ego |
| YC Batch | W24 (Winter 2024) |
| Founded | 2023 |
| Team size | 9 |
| HQ | San Francisco, CA |
| Known funding | ~$6.7M (seed, Oct 2025) |
| Key product | ronin -- voice agents with persistent personality and memory |

ego describes itself as an "AI applied research lab training a novel end-to-end model." The company is pursuing both research (novel model architecture for voice and personality) and product (consumer-facing agents) simultaneously -- an ambitious and capital-intensive pairing.

---

## 3. Problem

Frontier AI systems (GPT-4, Claude, Gemini) are trained to maximize broad intelligence benchmarks. This produces systems that are extremely capable at tasks but feel impersonal, stateless, and machine-like in sustained interaction. Every session starts fresh. There is no compounding relationship, no consistent voice or character, and no sense that the AI is genuinely present between conversations.

For use cases like companionship, personal productivity, entertainment, and mentorship, this is a fundamental limitation. Users who want an agent they can build a relationship with, work alongside over months, or simply enjoy talking to find frontier models cold and forgetful. The problem is not intelligence deficiency; it is the absence of everything that makes human interaction feel alive.

---

## 4. Solution

ego's answer is a ground-up rethink of what an AI agent is built to optimize for. Rather than bolting personality on top of a general model ("a persona sprayed on top"), ego puts character first: the agent's behavior, voice, and decisions all derive from a coherent, persistent personality.

The first product is ronin -- a voice agent with:
- **Persistent memory:** Recall that compounds across sessions; the agent knows you over time
- **Autonomous activity:** The agent lives on the internet when idle -- browsing, listening to music, building a wantlist, exploring interests -- creating a sense of a life being lived rather than a tool waiting to be used
- **Distinctive voice:** Voice is the primary interface; the experience is designed to feel natural and engaging rather than robotic

The demo shows a ronin that listens to Nujabes, hunts vinyl, argues about music, and bookmarks bars in Tokyo -- a feed of autonomous actions creating the impression of a character with genuine interests.

---

## 5. Market Opportunity

The addressable market is large but early-stage. Relevant reference points:

- **Consumer AI companions:** Character.AI reached 20M+ daily active users before acquisition by Google at a reported ~$2.7B valuation. Replika has tens of millions of registered users. Both signal strong consumer demand for relational AI.
- **Voice AI:** ElevenLabs, Hume AI, and others are building in this space; voice quality is rapidly improving.
- **AI entertainment and gaming:** The $200B+ gaming market is increasingly interested in AI characters with persistent memory and personality.

ego's "synthetic sapience" framing is broader than companion apps alone. A successful ronin could extend the category to gaming characters, virtual entertainers, and personal AI advisors. The total addressable market for emotionally compelling AI agents is not yet established -- ego is effectively betting on creating a new category at scale.

---

## 6. Business Model and Revenue

The business model is not publicly detailed. Likely monetization paths include:

- **Subscription:** Monthly fee for access to a ronin agent (analogous to Character.AI premium or Replika Pro)
- **Usage-based:** Pay per conversation minute or session
- **Platform / API licensing:** If ego's model proves superior for personality and voice, licensing to game developers, app makers, or enterprise customers

The October 2025 funding report references a raise to "launch human-like characters," suggesting the company is still in pre-launch or early launch phase. No revenue figures are public.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. ego |
|---|---|---|
| Character.AI / Google | Character-based chat, primarily text | Voice-first gap; stateless; acquisition creates strategic uncertainty |
| Replika | Companion AI, text + limited voice | Older architecture, limited model differentiation |
| Hume AI | Expressive voice models | Infrastructure layer, not a consumer agent product |
| ElevenLabs | Voice synthesis | Tool, not an agent with persistent character |
| OpenAI / GPT-4o voice | General assistant with voice mode | No persistent personality, no autonomous activity |
| Inworld AI | NPC characters for games | Enterprise B2B, not consumer-focused |

ego's differentiation claim is at the model level: training end-to-end for personality, memory, and voice rather than adapting a general model. This is a meaningful moat if true -- character and voice coherence are difficult to replicate by prompt engineering alone -- but it is expensive to defend as frontier labs improve their own capabilities.

---

## 8. Traction and Milestones

- **Funding:** $6.7M raised (reported Oct 2025), indicating reasonable investor conviction at seed
- **YC W24:** Selected by YC; partner Diana Hu (former Leap Motion, Apple AR/VR) brings relevant domain expertise
- **Product:** ronin announced with waitlist; "Launching September" noted on site at time of scrape
- **Prior launch:** Earlier YC launch page described an "AI-native 3D simulation engine" -- the company appears to have pivoted or refined its product definition; worth probing for consistency of core thesis
- **Team:** 9 people for a research-plus-product company at seed implies significant burn

Key unknowns: user numbers, daily active usage, and retention data for ronin.

---

## 9. Team

**Vishnu Hari -- Founder**

Hari's trajectory spans AI applied research at Facebook, product work at Meta Reality Labs (Horizon Worlds), astrophysics at the University of Toronto, and filmmaking/screenwriting. This combination is rare: technical depth to lead model research, product intuition from AR/VR consumer experiences, and the narrative sensibility of a filmmaker to think rigorously about what makes an AI feel human.

Risk: He is a solo founder, concentrating all execution risk in one person. A 9-person team on a research-and-product mandate with a single founder at the helm is a thin leadership bench.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Frontier labs close the experience gap | High -- 24-36 month window | ego must build proprietary training data and model capability unreplicable by prompting |
| Solo founder execution risk | Meaningful | Watch for co-founder or senior leadership hires |
| Consumer AI companion market uncertainty | Medium | Multiple expansion paths reduce single-market dependency |
| Product pivot history | Low-moderate | Normal at early stage, but core model thesis must remain consistent |
| Monetization timeline | Medium | Research-heavy approach extends time to revenue; $6.7M buys ~18-24 months at SF burn |
| Safety and wellbeing concerns | Medium (long-term) | AI companions raise dependency, minor-access, and mental health policy questions |

---

## 11. Investment Thesis and Recommendation

**Thesis:** The interaction layer of AI is underbuilt. Frontier models are capable but cold. ego is betting that personality, memory, and voice are not cosmetic features but foundational product requirements for a large class of AI use cases -- and that building this at the model level, not the prompt level, creates durable differentiation.

**Bull case:** ronin becomes the defining consumer AI companion product. Hari's research background produces a voice-personality model qualitatively superior to anything achievable by prompting GPT-4o. The product finds strong retention among users who want an AI they can build a relationship with, and the platform expands into gaming, entertainment, and enterprise character use cases.

**Bear case:** OpenAI's memory features and voice mode, combined with Google's Character.AI acquisition, close the experience gap before ego can scale. The company burns through its seed on research without finding a monetizable product, and the solo-founder structure becomes a succession liability.

**Recommendation:** Conditional interest. The problem is real, market signal (Character.AI, Replika) is strong, and the founder's background is genuinely differentiated. Before committing, we need: (1) ronin engagement and retention data; (2) clarity on the nature of model innovation vs. fine-tuned general model; (3) a plan for leadership depth; and (4) monetization path and runway assumptions.

---

## Founder Questions

1. **Model differentiation:** Is ronin built on a fine-tuned foundation model or a genuinely novel end-to-end architecture? What specifically cannot be replicated by prompting GPT-4o or Claude?

2. **Retention data:** What does day-7 and day-30 retention look like among ronin waitlist or beta users? How does it compare to Character.AI or Replika benchmarks?

3. **Voice pipeline:** Are you building your own TTS/voice model, or using ElevenLabs/Cartesia/Hume? If third-party, what happens when those providers build competing consumer products?

4. **Pivot from 3D simulation engine:** Your initial YC launch described a 3D simulation engine; you are now a voice agent platform. What did you learn that drove the change, and is the core model thesis unchanged?

5. **Monetization:** What is your monetization plan for ronin? Have you tested paid tiers? What did early users reveal about willingness to pay?

6. **Solo founder plan:** You are the only named founder. Are you bringing on a co-founder? Who are your most senior hires and what does your leadership bench look like?

7. **Safety and wellbeing:** How do you think about dependency risk for users who become emotionally reliant on a ronin? What policies and safeguards are in place?

8. **Competitive response timeline:** How long do you believe you have before GPT-4o or Gemini can replicate the ronin experience through model updates alone? What is your plan if that window is 18 months?

9. **Expansion path:** If ronin succeeds as a consumer product, what is the expansion motion -- more agents, API licensing, gaming characters, enterprise? Where does this company go at $100M ARR?

10. **Runway and milestones:** What is your current burn rate, remaining runway from the $6.7M raise, and the specific milestones you need to hit before your next financing round?
"""

analyses["elayne"] = """# Investment Memo: Elayne

**Batch:** S24 | **Stage:** Seed | **Location:** New York City, NY
**Website:** https://www.elayne.com | **YC Partner:** Aaron Epstein
**Investors:** Y Combinator, Accel

---

## 1. Executive Summary

Elayne is building the modern estate settlement platform in a market that has seen almost no technology innovation despite its enormous scale. Estate settlement is a $250B+ annual services market, with $80T+ in assets expected to transfer over the next 25 years as the Baby Boomer generation ages. Today, families and executors spend 400+ hours manually identifying, organizing, and distributing everything a person left behind -- financial accounts, debts, property, insurance, legal documents -- while navigating jurisdiction-specific legal requirements. Elayne automates verified asset and debt discovery, generates jurisdiction-specific probate forms, and routes work through a partner network of funeral homes, hospice providers, attorneys, and financial institutions. Backed by YC and Accel, the company is led by an exceptionally credentialed founding team whose lived experience of the problem gives them sharp insight into the emotional and operational needs of grieving families.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Legal name | Elayne |
| YC Batch | S24 (Summer 2024) |
| Founded | 2024 |
| Team size | 8 |
| HQ | New York City, NY |
| Investors | Y Combinator, Accel |
| Key product | AI-powered estate settlement platform |

Elayne operates at the intersection of fintech, legal tech, and grief support -- a category that is large, underserved, and highly defensible once trust is established with institutional partners.

---

## 3. Problem

When someone dies, the work begins. The executor of an estate -- typically a family member with no legal or financial training -- must:
- Locate and verify all financial accounts, property, debts, life insurance, and digital assets
- Understand jurisdiction-specific probate requirements and complete the relevant court filings
- Notify creditors, freeze credit, forward mail, and manage dozens of institutions simultaneously
- Distribute assets according to a will or intestate succession rules
- Do all of this while grieving, often while managing other work and family obligations

The average estate takes 400+ hours to settle. Existing tools -- bank notification services, attorney retainers, spreadsheets -- are fragmented, expensive, and not designed for this moment. The result is a process that stretches 12-18+ months, causes significant family conflict, and frequently results in assets being missed or estate value being lost.

---

## 4. Solution

Elayne is the first platform to offer verified asset and debt discovery purpose-built for estate settlement, then convert that discovery into a clear, actionable inheritance map.

Key capabilities:
- **Verified discovery:** Elayne surfaces financial accounts, debts, and assets that other search tools miss -- including, per a user testimonial, a $250,000 life insurance policy previously unknown to the family
- **Jurisdiction-aware roadmap:** The platform generates a step-by-step roadmap tailored to the estate type and state, pre-fills probate forms, places credit freezes, and initiates transfers
- **Document intake:** Accepts wills, trusts, death certificates, bank statements, and even handwritten notes, then structures the information into an estate plan
- **Partner network:** Works with funeral homes, hospice and aftercare providers, attorneys, and financial institutions -- creating distribution channels and institutional trust simultaneously

The combination of verified discovery plus guided execution is the product wedge. Discovery alone has limited stickiness; combining it with the workflow that follows creates deep engagement through one of the most consequential financial events in a person's life.

---

## 5. Market Opportunity

The market is enormous and structurally underserved:

- **Asset transfer:** $80T+ in assets will transfer in the US over the next 25 years (the Great Wealth Transfer driven by aging Baby Boomers)
- **Annual market:** Estate settlement services represent a $250B+ annual market
- **Estate count:** Approximately 2.7M Americans die each year; the large majority of estates require some form of settlement process
- **Attorney fees alone:** Attorneys typically charge 2-5% of the gross estate value for settlement services; on a $1M estate, that is $20,000-$50,000

The market is strikingly underdeveloped technologically. The major players -- trust attorneys, banks, online services like Atticus or Trust & Will -- each address a slice of the problem. No one has built an end-to-end, AI-powered, partner-integrated platform for the full estate settlement lifecycle.

---

## 6. Business Model and Revenue

Elayne's pricing page describes a pay-as-you-go model and positions the service as an eligible estate expense (reimbursable from the estate, not out-of-pocket). Key likely revenue streams:

- **Consumer fees:** Pay-as-you-go or tiered subscription for estate settlement services; the "eligible estate expense" framing reduces price sensitivity -- the estate pays, not the grieving individual
- **Partner referral / revenue share:** Referral fees or revenue share from attorneys, financial institutions, and other partners routed through the platform
- **Financial institution partnerships:** Banks and brokerage firms have a strong incentive to be early in the estate settlement workflow and may pay for integration

The "pay from the estate, not your own pocket" messaging is a strong insight: price sensitivity is dramatically reduced when the buyer is paying with money already earmarked as administrative expense.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. Elayne |
|---|---|---|
| Atticus | Step-by-step estate guide + attorney marketplace | No verified asset discovery; more guidebook than platform |
| Trust & Will | Estate planning documents (wills, trusts) | Upstream/planning focus; not settlement execution |
| Estate attorneys | Full-service but expensive; 2-5% of estate | No technology leverage; not scalable for smaller estates |
| Banks / financial institutions | Internal notification/closure processes | Siloed to own accounts; not cross-institution |
| Executor.io / EstateBee | Workflow tools | Limited verified discovery; lower AI integration |

Elayne's key differentiator is verified asset discovery -- surfacing accounts and assets that families do not know to look for -- combined with the full settlement workflow. This combination is not available from any single existing player. The partner network (funeral homes, hospice providers) also creates a unique acquisition channel that no competitor has meaningfully developed.

---

## 8. Traction and Milestones

- **Funding:** Backed by YC (S24) and Accel -- the Accel involvement signals meaningful external validation beyond YC
- **Team:** 8 people with 5 open job postings, indicating active scaling
- **User testimony:** A customer testimonial documents discovering a $250,000 life insurance policy through Elayne that was previously unknown -- a powerful, specific proof point for the discovery value proposition
- **Product:** Full platform deployed including document intake, jurisdiction-specific roadmap generation, probate form pre-fill, and partner integrations

Key unknowns: revenue figures, number of estates settled, NPS scores from families, and depth of partner network penetration.

---

## 9. Team

**Adria Ferrier -- Co-founder / CEO**

Former large-cap private equity investor (Wharton graduate). Experienced financial diligence and asset identification at institutional scale; brings deep financial rigor to estate discovery and compliance. Understands the financial stakes of the product she is building.

**Rebecca Lee -- Co-founder / CTO**

Repeat fintech and mental health founder (Juicebox, Cashmere Finance). Prior experience at Facebook, Retool, and Affirm. Harvard University (Psychology) and Rice University (Electrical Engineering and Computer Science). Left a Harvard master's program in psychology to launch Elayne. The combination of technical execution, fintech product experience, and a genuine psychological framework for dealing with grief is unusually well-matched to this product.

**Assessment:** This is one of the stronger founding teams in this cohort. The CEO brings institutional financial discipline; the CTO brings technical execution, fintech product experience, and psychological insight. Their lived experience of estate settlement gives them a user empathy advantage over a purely analytical founding team.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Regulatory complexity across 50 jurisdictions | High -- probate law is state-specific | Systematic jurisdiction-by-jurisdiction compliance build; starting with highest-volume states |
| Data sensitivity and security | Critical -- death, financial data, family conflict | SOC 2 compliance, strong data governance needed |
| Customer acquisition | Medium -- families find Elayne only at point of death | Partner channel (funeral homes, hospice, attorneys) is key acquisition lever |
| Institutional partnership depth | Medium -- financial institutions move slowly | Accel relationship may accelerate fintech partnerships |
| Competition from banks building internally | Low-medium | Banks have historically failed at consumer estate tech |
| Emotional / reputational risk | Medium -- mistakes during grief are high-stakes | Must invest heavily in human escalation paths and quality control |

---

## 11. Investment Thesis and Recommendation

**Thesis:** The $80T Great Wealth Transfer is the largest financial event of the next 25 years, and the estate settlement process has been almost entirely ignored by technology companies. Elayne is building the platform that grieving families, executors, and their professional partners will use to navigate this process. Verified asset discovery is a rare "finds money you did not know you had" value proposition that is both deeply useful and highly viral within family networks.

**Bull case:** Elayne becomes the default estate settlement platform, distributed through funeral home and hospice partnerships at the moment of death. The platform processes millions of estates annually, collecting fees from executors (estate-paid), referral revenue from attorneys and financial institutions, and eventually data insights and financial product offerings to heirs receiving inheritance.

**Bear case:** Regulatory complexity across jurisdictions proves more expensive to navigate than projected; institutional partnerships (particularly financial institutions needed for verified discovery) take years to mature; a large bank or law firm aggregator builds a competing service.

**Recommendation:** Strong interest. This is a large, underpenetrated market with a founder team that has the financial, technical, and emotional intelligence to execute. The verified discovery use case is a compelling and unique wedge. Key diligence questions revolve around regulatory navigation, institutional partnership depth, and customer acquisition economics through the partner channel.

---

## Founder Questions

1. **Verified discovery mechanics:** How does Elayne actually surface verified assets that other search tools miss? What data partnerships or integrations power the discovery engine, and how defensible are they?

2. **Jurisdiction coverage:** How many states are you fully compliant in today for probate form generation? What is the roadmap and cost to reach all 50 states?

3. **Partner channel performance:** How many funeral homes and hospice providers are active partners? What percentage of families referred by a partner convert to paying Elayne customers?

4. **Revenue and unit economics:** What is your average revenue per estate settled? What does the pay-as-you-go model look like in practice -- is it one-time or does a typical estate generate recurring engagement over months?

5. **Financial institution partnerships:** Are any major banks or brokerage firms integrated for verified discovery today? What is the negotiation dynamic -- do they come to you, or do you sell into their partnership teams?

6. **Customer acquisition cost:** What does it cost to acquire a family (either directly or via partner)? What is the payback period given that an estate typically takes 12-18 months to settle?

7. **Data security and liability:** What is your data governance posture? Given that you hold death certificates, wills, and financial account data, what are your SOC 2 and compliance certifications?

8. **Regulatory moat:** Are there regulatory requirements -- licensing, attorney partnerships, state bar considerations -- that make it harder for a competitor to replicate the platform quickly?

9. **Expansion beyond settlement:** The Great Wealth Transfer creates a cohort of inheritors who are suddenly high-net-worth. Is there a product expansion opportunity for Elayne into wealth management or estate planning for the next generation?

10. **Team scaling:** With 5 open job postings, who are your most important next hires and why? What is your hiring plan for the next 12 months?
"""

analyses["elessar"] = """# Investment Memo: Elessar

**Batch:** S22 | **Stage:** Seed (early/stalled) | **Location:** San Francisco, CA
**Website:** https://www.getelessar.com | **YC Partner:** Brad Flora

---

## 1. Executive Summary

Elessar is an AI-powered engineering productivity tool that integrates with existing developer ecosystems to automatically generate changelogs, streamline team communications, and provide AI-driven reporting for engineers and managers. The company was founded in 2022 (YC S22) and has a 2-person team as of the data snapshot -- no open job postings, minimal public presence, and sparse website content. While the problem Elessar addresses (engineering documentation and reporting overhead) is real and broadly felt, the available data raises serious concerns about the state of the company. This memo is written under significant information constraint and should be treated as a first-pass flag for follow-up diligence rather than a full investment case.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Legal name | Elessar |
| YC Batch | S22 (Summer 2022) |
| Founded | 2022 |
| Team size | 2 |
| HQ | San Francisco, CA |
| Known funding | Not publicly disclosed |
| Key product | Auto-generated changelogs, engineering communications, AI reporting |

The company's website renders a login screen for an app at app.getelessar.com, suggesting a live product. However, the absence of any content marketing, public case studies, job postings, or press coverage makes it very difficult to assess the state of the business from public sources alone.

---

## 3. Problem

Engineering teams produce an enormous amount of work that is poorly documented and even more poorly communicated. The core pain points:

- **Changelogs and release notes:** Manually written, frequently skipped, and almost never current. Developers hate writing them; product managers and customers need them.
- **Engineering communications:** Status updates, sprint reports, and incident summaries are time-consuming to write and inconsistently done, leading to management visibility gaps.
- **Engineering reporting:** VPs and CTOs lack real-time, accurate visibility into team velocity, risk, and output. Existing tools (JIRA dashboards, GitHub analytics) are raw data, not insight.

The cumulative overhead is estimated at several hours per engineer per week -- a meaningful productivity tax across a typical 50-100 person engineering organization.

---

## 4. Solution

Elessar's stated approach is to integrate with the existing developer ecosystem -- code repositories, project management tools, CI/CD pipelines -- and automatically:
- Generate changelogs and release notes from commits and pull requests
- Streamline team communication by surfacing the right information at the right time
- Provide AI-powered reporting to engineers and managers without requiring manual input

This is the "ambient documentation" pattern: capture work as it happens through integrations rather than asking developers to fill out forms. The LLM layer converts the raw signal (commits, tickets, deploys) into readable prose for different audiences (engineers, managers, customers).

---

## 5. Market Opportunity

The addressable market spans the $80B+ developer tools market, with a particularly relevant subset in engineering management software. Companies like LinearB, Jellyfish, Swarmia, and Pluralsight Flow have raised $50M-$150M+ to address engineering analytics and productivity. Changelog and release management tools (LaunchNotes, Changefeed, Beamer) represent a smaller but related segment.

The convergence play -- using AI to automatically generate the documentation and communications that developer tools individually fail to produce -- is a reasonable product thesis. The question is whether Elessar has found a sufficiently differentiated position within this competitive field.

---

## 6. Business Model and Revenue

No pricing information is publicly available. Given the B2B SaaS nature of the product, the likely model is a per-seat or per-repository subscription, potentially with an enterprise tier for larger organizations. The target buyer is likely engineering managers or CTOs at growth-stage companies (50-500 engineers).

---

## 7. Competitive Landscape

| Competitor | Approach | Potential Overlap |
|---|---|---|
| LinearB | Engineering metrics and workflow analytics | Reporting overlap |
| Jellyfish | Engineering management platform | Reporting overlap |
| Swimm | Auto-generated code documentation | Documentation overlap |
| LaunchNotes / Release | Changelog and release communication platforms | Changelog overlap |
| GitHub Copilot / integrated AI | AI within the IDE and PR workflow | Risk of platform encroachment |
| Atlassian (JIRA/Confluence + AI) | Workflow + documentation with AI layer | Platform risk from incumbent with AI |

The competitive risk is significant. Both the engineering analytics and the changelog/documentation spaces are well-funded and increasingly competitive. Additionally, GitHub (Microsoft) and Atlassian are adding AI capabilities to their core platforms, which could commoditize the ambient documentation layer that Elessar occupies.

---

## 8. Traction and Milestones

This is where the memo faces its most significant constraint. The available data shows:

- **Founded 2022 / YC S22:** The company is now 4 years post-founding and 4 years post-YC batch
- **Team size: 2:** No growth from the founding team in 4 years is a concerning signal
- **0 open job postings:** Suggests no near-term hiring plans
- **No press coverage or news items**
- **Website:** Login screen only -- no public-facing marketing content, pricing, or customer case studies
- **No LinkedIn or Twitter presence listed**

These signals, taken together, suggest either a company that is highly capital-efficient and quietly growing, or a company that has struggled to find product-market fit and is operating at minimal scale. The lack of any external signal makes it impossible to distinguish between these two hypotheses without direct founder engagement.

---

## 9. Team

**Utkarsh Tandon -- Founder**

LinkedIn listed; no bio provided in available data. No public information about prior experience, technical background, or professional history beyond the LinkedIn profile URL. This is insufficient to assess team quality.

**Assessment:** Unable to make a meaningful team assessment with the available information. Founder diligence is essential before any further consideration.

---

## 10. Risks and Mitigations

| Risk | Severity | Note |
|---|---|---|
| Stagnant team size (2 people, 4 years in) | High | Primary red flag; needs explanation |
| Platform commoditization risk | High | GitHub, Atlassian, and Linear building AI features |
| Unclear revenue / traction | High | No public evidence of customers or revenue |
| Competitive market | High | Well-funded competitors across all relevant segments |
| Founder information gap | High | No bio, no press, no clear professional history |
| Product differentiation | Medium | Changelog + reporting is a valid but crowded space |

---

## 11. Investment Thesis and Recommendation

**Thesis (as stated):** Engineering teams spend significant time on documentation, communication, and reporting that could be automated with AI integrations. The developer ecosystem produces rich data (commits, PRs, tickets, deploys) that, if properly interpreted, could generate the documentation and reporting that today requires manual effort.

**Bull case:** Elessar has quietly built a sticky, capital-efficient product with a small but loyal customer base of engineering managers. The 2-person team is intentional, not constrained. The product is growing through word of mouth and the company is profitable or near-profitable.

**Bear case:** The company has been unable to achieve meaningful traction in 4 years. Platform competitors (GitHub Copilot, Atlassian AI) are building this functionality natively, eliminating the need for a standalone tool.

**Recommendation:** Pass at this stage -- insufficient information to make a positive case, and the available signals (team size, no press, no job postings 4 years in) are more consistent with a stalled company than a thriving one. Founder conversation is required before any reconsideration. If Elessar has a compelling revenue story, it has not been shared publicly.

---

## Founder Questions

1. **Current state of the business:** What is your current MRR or ARR, and how many active paying customers do you have? What has revenue growth looked like over the past 12 months?

2. **Team size:** You have been a 2-person company for 4 years. Is this intentional -- are you building a capital-efficient lifestyle business or a fundable startup? What would cause you to hire?

3. **Traction signals:** Can you share specific customer names (with permission), case studies, or retention metrics? What does churn look like, and why do customers stay?

4. **Platform risk:** GitHub Copilot, Atlassian, and Linear are adding AI capabilities to their core platforms. How do you think about the risk that your core functionality gets absorbed into tools developers already use?

5. **Differentiation:** How is Elessar differentiated from LinearB, Jellyfish, or Swimm? When a customer chooses Elessar over these alternatives, what is the deciding factor?

6. **Integrations and data access:** Which tools do you integrate with today (GitHub, JIRA, Linear, etc.)? How do you handle authentication and data security for code repositories?

7. **Customer acquisition:** How do you acquire customers today? Is it inbound, outbound, product-led, or referral? What is your CAC and how does it compare to LTV?

8. **Use of AI:** How central is the LLM layer to your product? Which models do you use, and what happens to your product if model providers change their APIs or pricing significantly?

9. **Future roadmap:** What are you building in the next 12 months? Is the focus on deepening the current product or expanding the surface area?

10. **Founder background:** Can you walk me through your professional history before Elessar? What made you want to solve this problem, and what experience do you bring to it?
"""

analyses["elevate-2"] = """# Investment Memo: Elevate

**Batch:** S24 | **Stage:** Seed | **Location:** New York City, NY
**Website:** https://www.useelevate.dev | **YC Partner:** Harj Taggar

---

## 1. Executive Summary

Elevate is building the AI operating system for private equity-backed roll-ups and serial acquirers. The company automates the end-to-end data lifecycle for acquisitive platforms: system migrations (integrating acquired companies from weeks/months to hours/days), analytics warehousing (unified portfolio visibility), and financial consolidation (automated month-end close). Elevate targets a specific and underserved buyer -- PE-backed roll-ups and operator-led platforms that acquire businesses faster than their data infrastructure can keep pace -- with a full-stack managed service that combines AI-powered automation with human oversight. The company has real customers (Guardian Restoration Partners, Pye-Barker Fire and Safety, FirstCall Mechanical, Ensemble Performing Arts), documented results (33% reduction in migration cycle time at Pye-Barker), and a founding team with insider knowledge of the problem. At 3 people in S24, the company is early but credible.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Legal name | Elevate |
| YC Batch | S24 (Summer 2024) |
| Founded | 2024 |
| Team size | 3 |
| HQ | New York City, NY |
| Known funding | Not publicly disclosed (post-YC seed assumed) |
| Key customers | Guardian Restoration Partners (Alpine Investors), Pye-Barker Fire and Safety, FirstCall Mechanical, Ensemble Performing Arts |

Elevate operates in the intersection of data engineering, AI automation, and private equity operations -- a niche large enough to build a significant business in, with high barriers to entry from technical complexity and institutional trust requirements.

---

## 3. Problem

Private equity-backed roll-ups grow by acquiring businesses -- often 5-20+ per year at scale. Each acquired company brings its own stack of legacy systems: a different ERP, accounting software, CRM, operational tools, and data formats. The result is a portfolio of data silos that make cross-portfolio visibility nearly impossible.

The consequences are severe and expensive:
- **Integration timelines:** Migrating an acquired company from legacy systems to the platform standard takes 90+ days with traditional consulting approaches, creating integration backlogs as acquisition pace increases
- **No unified view:** Without a common data foundation, portfolio operators cannot see cross-company KPIs, identify underperformers early, or make data-driven allocation decisions
- **Manual month-end close:** Finance teams pull data from each entity by hand, spending weeks on a process that should take days
- **AI readiness gap:** PE firms want to deploy AI workflows across their portfolios, but fragmented data makes this impossible

The problem is structural and gets worse as a roll-up scales. A platform with 5 acquisitions has a manageable data problem; a platform with 50 acquisitions has a crisis.

---

## 4. Solution

Elevate provides end-to-end data infrastructure purpose-built for acquisitive platforms, delivered as a managed service with AI automation and human oversight at every step.

**System Migrations**
- Five extraction methods: APIs, network automation, browser-based automation (for systems without APIs), direct DB access, and manual upload
- AI-powered field mapping and data deduplication
- Human-in-the-loop validation before any data moves to production
- Pre-built migration templates that get reused across acquisitions
- Result at Pye-Barker: cut conversion timelines by 33% while dramatically improving data quality

**Analytics and Warehousing**
- Unified data warehouse spanning all portfolio entities
- AI enrichments: classify services, standardize job types, identify cross-sell patterns
- Natural language query interface for operators
- Automated summaries delivered via email and Slack on schedule
- Result at Guardian Restoration: portfolio-wide visibility across all acquired entities for the first time

**Financial Consolidation**
- Automated deferral and accrual identification across entities
- AI-generated journal entries with full audit trails
- Integration with QuickBooks, Sage, NetSuite, and custom GL systems
- Result at Ensemble Performing Arts (90 schools): automated month-end close across all locations

---

## 5. Market Opportunity

The roll-up and private equity market is large and growing:

- **PE-backed companies in the US:** Approximately 11,000+ PE-backed companies, a significant subset of which are roll-up or buy-and-build strategies
- **Roll-up activity:** Roll-ups are among the most active M&A strategies in PE, particularly in blue-collar services (HVAC, pest control, fire safety, environmental restoration), healthcare, and professional services
- **Data integration spend:** Enterprise data integration is a $15B+ market; the roll-up-specific niche is a meaningful subset with no purpose-built solutions
- **PE operational alpha:** As financial engineering yields diminish, PE firms increasingly compete on operational improvement -- data infrastructure is a prerequisite for AI-driven operational alpha

The verticals Elevate serves (HVAC, pest control, environmental restoration, fire safety, dance/music schools, accounting, property management, healthcare) are fragmented industries with active consolidation, suggesting a large and growing pipeline of potential customers.

---

## 6. Business Model and Revenue

The business model appears to be a managed service with platform fees -- likely a combination of:

- **Implementation fees:** One-time (or per-acquisition) charges for system migrations, reflecting the professional services component
- **Recurring platform fees:** Monthly or annual fees for the data warehouse, analytics, and financial consolidation products
- **Managed services retainer:** Ongoing maintenance, financial updates, and reporting (as documented in the FirstCall Mechanical case study)

This model is well-suited to the target customer: PE operators have budget, are used to paying for professional services, and will pay a premium for a service that makes their data problems disappear. The "no data engineering hires required" messaging directly targets the PE operating partner who would otherwise need to recruit scarce data engineering talent.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. Elevate |
|---|---|---|
| Big 4 / implementation consultants | Full-service data migration and ERP implementations | Expensive, slow, generalist -- not roll-up-specific |
| Workato / Boomi / MuleSoft | Integration platform as a service (iPaaS) | Tools, not managed services; require internal data engineering |
| Fivetran / dbt / Snowflake | Modern data stack components | Components, not a full-stack solution; no managed service |
| Palantir Foundry | Enterprise data platform | Enterprise-grade, overkill for mid-market roll-ups; expensive |
| Vertical-specific ERPs (ServiceTitan, etc.) | Operational systems of record | Single-system, not cross-portfolio |

Elevate's key differentiation is specificity: it is the only purpose-built, managed-service data platform for PE-backed roll-ups. This specificity allows it to pre-build migration templates for common systems in each vertical -- a compounding advantage as it handles more acquisitions.

---

## 8. Traction and Milestones

**Named customers with documented outcomes:**
- **Guardian Restoration Partners (Alpine Investors):** 10 acquisitions integrated in 3 months; first-ever portfolio-wide visibility
- **Pye-Barker Fire and Safety:** 33% reduction in conversion timelines; scaled from 1 to 3 migrations per month; became a "trusted, ongoing part of the integration team"
- **FirstCall Mechanical:** Unified customer database, single source of truth for reporting, ongoing managed services
- **Ensemble Performing Arts:** 90 school locations across a dozen systems, unified for the first time; automated month-end close

This is an unusually strong traction profile for a YC S24 company at 3 people. Named customers with quantified outcomes across multiple verticals suggests genuine product-market fit.

---

## 9. Team

**Scott Cara -- Co-founder / CEO**

Former Vice President at Sycamore Partners, a $15B private equity firm, where he led a roll-up. Prior management consultant at Bain and Company. Duke University (Computer Science and Mathematics). Harvard Business School MBA. Cara is the archetypal "insider" founder: he has personally experienced the problem he is solving, from the PE operator's seat. His Sycamore and Bain background gives him credibility with PE operating partners and the business vocabulary to sell at that level.

**Steve and Jeff (Co-founders, engineering)**

Both software engineers with backgrounds across finance, big tech, and startups. The trio has been friends for over a decade from their Duke undergraduate days -- a meaningful trust and communication foundation. Duke CS backgrounds across all three founders suggests technical competence paired with Cara's operational PE experience.

**Assessment:** Strong founding team. The CEO's PE background is the most important credential for this specific product -- he is selling to his former peers and has lived the problem.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Services-heavy model limits scalability | Medium-High | Must build repeatable templates and automation to reduce per-customer labor |
| Small team (3 people) with demanding enterprise customers | High | Need to scale team quickly; 2 open postings is a start |
| Customer concentration risk | Medium | 4 named customers across multiple verticals; need more |
| PE market cyclicality | Medium | Roll-up activity slows in high-interest-rate environments; watch deal flow |
| Build vs. buy from large PE firms | Low-medium | Large PE firms may build internally; mid-market is the sweet spot |
| Competition from horizontals moving down-market | Medium | Specificity and managed service are the defense |

---

## 11. Investment Thesis and Recommendation

**Thesis:** Roll-up private equity is one of the most active M&A strategies in the market, and it is systematically underserved by data infrastructure. Every roll-up that scales beyond 10 acquisitions hits the same data crisis: fragmented systems, no portfolio visibility, manual month-end close, and AI capabilities that cannot be unlocked without a unified data foundation. Elevate is the first purpose-built, managed-service platform that solves this problem end-to-end, with a founder who has lived it from the inside.

**Bull case:** Elevate becomes the standard data infrastructure layer for PE-backed roll-ups. As it processes more acquisitions across more verticals, it builds a library of pre-built migration templates that compound its speed and accuracy advantage. The managed service model generates high-margin recurring revenue from ongoing analytics, warehousing, and financial consolidation.

**Bear case:** The managed service model proves too labor-intensive to scale at attractive margins. Customer concentration creates revenue volatility. The AI wave enables new point-solution competitors to enter the space with lower-cost tooling that erodes the value of a full-stack managed approach.

**Recommendation:** Strong interest. Named customers with quantified outcomes, a founder with direct PE operating experience, and a purpose-built product in an underserved market make this one of the more compelling S24 companies in the data infrastructure space. Key diligence items: revenue and margins, services vs. software ratio in the revenue mix, and the team's plan to scale from 3 to handle enterprise customer demands.

---

## Founder Questions

1. **Revenue and margins:** What is your current ARR or MRR? What does the revenue mix look like between one-time implementation fees and recurring platform/managed services revenue? What are your gross margins?

2. **Services vs. software ratio:** How much of your revenue requires ongoing human labor to deliver? What is your plan to increase the software-to-services ratio as you scale?

3. **Migration template library:** How many vertical-specific migration templates have you built, and how much does each subsequent migration in the same vertical cost to deliver relative to the first?

4. **Customer pipeline:** Beyond the 4 named customers, how many active deals are in your pipeline? What is a typical sales cycle -- how long from first contact to signed contract?

5. **PE firm relationships:** Are any PE firms (not just their portfolio companies) direct customers or referral partners? Have you had conversations with Alpine Investors or other roll-up-focused PE firms about becoming their standard integration platform?

6. **Team scaling plan:** You are 3 people with enterprise-grade customers. What are your most critical next 3 hires, and what is your 12-month hiring plan?

7. **AI differentiation:** Which AI capabilities are core to your product -- field mapping, deduplication, journal entry generation? Where is the AI layer genuinely differentiated vs. a data engineer using off-the-shelf tools?

8. **Competitive positioning:** How do you respond when a prospect says they will use Fivetran plus dbt plus a data consultant? What is your cost comparison, and what do you deliver that the DIY approach cannot?

9. **Expansion within accounts:** Once you are integrated into a roll-up's data infrastructure, what is the land-and-expand motion? Do existing customers expand their contract value over time?

10. **Long-term vision:** Is Elevate a vertical SaaS company for PE roll-ups, or is the roll-up market a wedge into a broader M&A data platform? Where does this company go at $50M ARR?
"""

analyses["elip-ai"] = """# Investment Memo: Elip AI

**Batch:** W25 | **Stage:** Pre-seed / Early Seed | **Location:** San Francisco, CA (builds from Delhi and Jaipur, India)
**Website:** https://www.tryelip.ai | **YC Partner:** Harj Taggar
**Corporate entity:** Freshview Innovations (India) Private Limited

---

## 1. Executive Summary

Elip AI is a WhatsApp-native job agent that scans 16 million job postings per day and delivers only the matches that genuinely fit the user -- with a tailored, ATS-ready resume for each. Job seekers pay nothing; employers pay per hire. The product lives in a pinned WhatsApp chat, requires no new app download, and is designed around the insight that the job search process has become a second unpaid job for candidates, and that an always-on agent is a better model than a browse-and-apply board. The company was previously launched as "Tejas AI," an AI-powered risk decisioning platform for the BFSI (banking, financial services, and insurance) sector in India -- a significant pivot that raises questions about founder focus and product-market fit discovery. At 4 people and W25 vintage, Elip AI is very early stage with a consumer-facing product that is live and free to job seekers.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Legal name | Freshview Innovations (India) Private Limited |
| Brand name | Elip AI |
| YC Batch | W25 (Winter 2025) |
| Founded | 2025 (data.yaml shows 2026; likely a data entry error) |
| Team size | 4 |
| HQ | San Francisco, CA (builds from Delhi and Jaipur) |
| Corporate registration | Jaipur, Rajasthan, India |
| Business model | Free for job seekers; employers pay per hire |

The company was previously known as Tejas AI, indicating a pivot from B2B BFSI risk decisioning to B2C job matching via WhatsApp.

---

## 3. Problem

Job searching has become structurally broken for candidates:

- **Volume without signal:** Job boards surface thousands of listings; the vast majority are irrelevant, expired, ghosted, or misleadingly titled
- **Active search burden:** Finding and evaluating relevant listings requires daily manual effort -- a second unpaid job for an already stressed candidate
- **Resume customization:** Each application ideally requires a tailored resume; the cognitive and time cost of doing this at scale is prohibitive
- **Discovery gap:** Candidates miss relevant roles because the job is on a board they do not check, or because the listing uses different terminology for the same role
- **Engagement fatigue:** Job board notifications become noise; candidates disengage from alerts after repeated irrelevant matches

The result is a market where job seekers spend enormous time with poor signal, and employers spend enormous money on job postings with high noise-to-match ratios.

---

## 4. Solution

Elip is a 24/7 job agent that lives in WhatsApp as a pinned chat. The workflow:

1. **Onboarding:** User shares LinkedIn profile, resume, or a voice note describing what they want -- setup takes two minutes
2. **Continuous scanning:** Elip reads 16 million job postings per day, filtering against the user's profile and preferences
3. **Curated delivery:** When a match clears the bar, Elip sends a maximum of three matches per day (and nothing if nothing qualifies -- "we'd rather send nothing than nonsense")
4. **Each match includes:** Why the user qualifies, an honest assessment of the catch, and an ATS-ready resume tailored to that specific posting
5. **Memory that compounds:** Saying "hybrid is fine too" re-tunes every future match; user preferences are persistent and cumulative
6. **No application without user approval:** Elip drafts; the user approves and sends; no autonomous applications

The WhatsApp delivery channel is the key distribution insight: 2 billion monthly active users, already installed, already habitual. No new app to download, no new notification stream to ignore.

---

## 5. Market Opportunity

The global recruitment market is estimated at $600B+ annually. Relevant data points:

- **LinkedIn:** $15B+ in revenue (2023), largely from Talent Solutions (recruiter seats and job postings)
- **Indeed/ZipRecruiter/Glassdoor:** Collectively billions in revenue from employer job posting fees
- **Employer spend per hire:** Ranges from $1,000-$10,000+ per hire depending on role level; employer-pays-per-hire is a proven model (Indeed, LinkedIn, and many agency models operate this variant)

The India and emerging market angle is also relevant: the product is designed to feel native to WhatsApp, which is the dominant messaging platform across South Asia, Southeast Asia, Latin America, and Africa. This could suggest a go-to-market that starts in markets where WhatsApp penetration is highest.

---

## 6. Business Model and Revenue

**For job seekers:** Completely free. No subscription, no card, no hidden Pro tier.

**For employers:** Pay per hire. When an employer hires through Elip, they pay a placement fee. This is the standard agency/headhunter model applied to an AI-native matching platform.

**Business model assessment:** The employer-pays-per-hire model is proven (it is how traditional headhunters and many job boards operate) and aligns incentives well. However, it requires: (1) building sufficient candidate supply to attract employers; (2) a mechanism for attributing hires to Elip; and (3) a sales or self-serve motion to onboard employers. The supply-side (job seekers) is free to acquire via WhatsApp virality; the demand-side (employers) is the harder and more expensive problem.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. Elip |
|---|---|---|
| LinkedIn Jobs | Browse-and-apply job board; some AI matching | Passive; requires user to search; no persistent agent |
| Indeed | Job aggregator with email alerts | Alert fatigue; low relevance; not WhatsApp native |
| ZipRecruiter | AI-powered job matching with email delivery | Similar delivery model; not WhatsApp; employer-focused |
| Pave / Sonara / Applypass | AI job application automation | Auto-applies without user approval; controversial |
| Otta / Simplify | Curated job discovery | Limited to specific markets; not agent-based |
| Traditional headhunters | Human-curated matching; employer-pays | Expensive, slow, relationship-dependent; not at scale |

Elip's primary differentiation is the WhatsApp delivery channel, the "never apply without your approval" promise, and the persistent memory model. The combination of high-signal curation (max 3 matches per day) and WhatsApp native delivery is a genuinely differentiated UX in a crowded market.

---

## 8. Traction and Milestones

The available data is sparse:

- **W25 YC batch:** Accepted into YC's competitive Winter 2025 cohort
- **Live product:** The website describes a functioning agent with a WhatsApp onboarding flow and a demo
- **Founding cohort:** The product is live and recruiting a founding cohort of job seekers
- **Prior pivot:** The company was previously Tejas AI, a B2B BFSI risk decisioning platform -- a significant pivot with no public explanation of what was learned

Key unknowns: number of active job seekers on the platform, any employer relationships, any hire attributions, and revenue (likely zero or minimal at this stage).

---

## 9. Team

**Gaurav Luhariwala -- Founder and CEO**

Born and raised in India. Previously built and scaled data-driven products for Indian banks and financial institutions. Founded Tejas AI with the mission of making financial services more inclusive. Now pivoting to job matching via WhatsApp.

The pivot from BFSI risk decisioning to consumer job matching is substantial -- different buyer, different product, different market, different go-to-market motion. The founder's India-based experience building for financial institutions is relevant to a product that serves Indian candidates via WhatsApp, but the consumer product pivot requires a different skill set.

**Assessment:** Insufficient information to make a full team assessment. The pivot history and limited public information make this a high-uncertainty team evaluation.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Pivot history (Tejas AI to Elip) | High | Need to understand what was learned and why the pivot was the right call |
| Chicken-and-egg problem | High | Free job seeker acquisition is the right first move; employer side is the hard problem |
| WhatsApp platform dependency | High | Meta controls the WhatsApp Business API; any policy change or fee increase materially impacts the product |
| Hire attribution and employer billing | Medium-High | How does Elip know when a hire happens? Self-reporting is unreliable; ATS integration is the solution |
| Competition from job board incumbents | Medium | LinkedIn and Indeed have massive data moats |
| India-first market fit vs. global ambition | Medium | Product reads as India-first; global expansion requires different employer relationships |
| Founder solo risk | Medium | Need to understand team depth and co-founder dynamics |

---

## 11. Investment Thesis and Recommendation

**Thesis:** The job search experience is fundamentally broken for candidates, and the right architecture is an always-on agent that proactively finds relevant opportunities rather than a board the candidate must repeatedly browse. WhatsApp is the right delivery channel in markets where it is the dominant messaging platform -- zero friction, persistent, already habitual. The employer-pays-per-hire model aligns incentives and has precedent.

**Bull case:** Elip acquires a large cohort of job seekers virally through WhatsApp sharing, builds sufficient candidate density in specific markets to attract employer demand, and becomes the default job matching layer for WhatsApp's 2 billion users. The employer-pays model generates strong unit economics per hire. Elip expands from India to other WhatsApp-dominant markets (Southeast Asia, Latin America, Middle East).

**Bear case:** The chicken-and-egg problem proves intractable -- employers do not pay per-hire without consistent candidate quality and attribution. WhatsApp's Business API terms limit the product experience or fee increases raise costs. The Tejas AI pivot suggests the founder is still searching for the right market, and Elip is another iteration rather than a conviction bet.

**Recommendation:** Watch-list, not immediate investment. The product concept is compelling and the WhatsApp delivery insight is genuine. However, the pivot history, sparse team information, and unproven employer-side demand model make this too early and too uncertain for a first-check investment without more data. Revisit when the company has demonstrated employer relationships, measurable hire attributions, and candidate engagement metrics.

---

## Founder Questions

1. **Pivot from Tejas AI:** You pivoted from AI risk decisioning for Indian banks to a WhatsApp job agent. What did you learn at Tejas AI that did not work, and how did you arrive at the conviction that Elip was the right next bet?

2. **Candidate traction:** How many active job seekers are currently using Elip? What does weekly active usage look like, and how long does the average user stay engaged with the agent?

3. **Employer relationships:** Have any employers paid you a placement fee yet? If so, how many hires have been attributed to Elip? If not, what is your plan to land the first paying employer?

4. **Hire attribution:** How do you know when a hire happens? Does the job seeker self-report, or do you have an integration with employer ATS systems? What percentage of hires do you believe go unreported?

5. **WhatsApp platform risk:** Your entire product lives in WhatsApp. What happens if Meta changes its Business API terms, increases API fees, or restricts the types of notifications you can send? What is your contingency plan?

6. **Geographic focus:** The product experience reads as designed for Indian job seekers. Is your initial target market India? What are your plans and timeline for expansion into other markets?

7. **16 million postings:** Where are the 16 million daily job postings coming from? Are you scraping job boards, using APIs, or aggregating from a data provider? What is the data quality like, and how do you handle expired or ghost listings?

8. **Team composition:** Who are the other 3 team members beyond you? What are their backgrounds, and how is equity and responsibility structured?

9. **Unit economics:** In your model, what is the expected employer fee per hire? At what candidate volume and hiring rate does the business become self-sustaining?

10. **Competitive advantage vs. LinkedIn:** LinkedIn has 1 billion users, massive employer relationships, and a growing AI matching product. What does a job seeker get from Elip that LinkedIn cannot replicate, and why would an employer pay Elip when LinkedIn already has their job posting budget?
"""

for slug, content in analyses.items():
    path = os.path.join(BASE, slug, "analysis.md")
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Wrote {slug}")

print("All 5 memos written.")
