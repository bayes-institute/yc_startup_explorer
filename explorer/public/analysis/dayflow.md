# Investment Memo: Dayflow

**YC Batch:** S24 | **Stage:** Early/Seed | **Status:** Active
**Date of Analysis:** August 2026
**Analyst:** VC Research Team

---

## 1. Executive Summary

Dayflow is building an open-source, privacy-first automatic work journal and AI time tracker for Mac. The product runs locally, captures everything a user works on without timers or tags, and generates readable daily and weekly summaries plus one-click standup updates. The open-source strategy under MIT license -- with local storage and local AI support -- is a pointed differentiation in a category dominated by cloud-first, subscription-heavy tools that make users anxious about surveillance. The sole named founder is a credible operator from Google and Flexport. The challenge is clear: Dayflow competes in a crowded productivity space, has disclosed no revenue metrics two years post-founding, and faces an existential question about whether a free, open-source model can generate the revenue required to sustain a VC-backed company.

---

## 2. Company & Product Overview

| Attribute | Detail |
|---|---|
| Product Name | Dayflow |
| Founded | 2024 |
| Headquarters | San Francisco, CA |
| Team Size | 2 |
| YC Batch | Summer 2024 |
| Website | dayflow.so |
| YC Partner | Jared Friedman |

Dayflow is a Mac desktop application that automatically captures what a user is working on (via screenshots and app activity), processes the data locally with an AI model, and produces: (1) a granular timeline of the day, (2) daily and weekly summaries, (3) a chat interface to query work history, and (4) auto-generated standup updates. All screenshots are stored locally. Users can configure a local AI model (e.g., Ollama) so nothing leaves the device. The codebase is MIT-licensed and published on GitHub. A Windows version is on a waitlist, suggesting meaningful inbound demand beyond the initial Mac audience.

---

## 3. Problem

Knowledge workers -- founders, engineers, PMs, consultants -- consistently underestimate how fragmented their time is and struggle to accurately recall what they accomplished in a given day, week, or quarter. The consequences are concrete:

- Stand-up updates require manual memory recall, leading to vague or incomplete updates
- Billing and time tracking for consultants is imprecise when done retrospectively
- Performance reviews are difficult to populate without a log of actual accomplishments
- Personal accountability suffers when there is no objective record of how time was spent

Existing tools require active participation (running timers, applying tags, logging tasks) that creates friction most people abandon within weeks. Passive tracking tools like Rewind and Limitless store data in the cloud, creating privacy anxiety -- especially in enterprise environments where sensitive documents and code are visible on screen.

The core insight is: the problem is not that people do not want to track their time; it is that the friction and privacy cost of existing tools is too high.

---

## 4. Solution & Technology

Dayflow's solution is built around three design principles.

**Zero-friction capture.** The app runs in the background, taking periodic screenshots and monitoring app and window activity. No user action is required. The AI layer interprets the screenshots and activity logs to reconstruct a narrative of the workday.

**Privacy by default.** Screenshots never leave the device. The AI model can be run locally (via Ollama or similar), making Dayflow usable in environments where cloud AI is prohibited. For enterprise use cases, this is a meaningful security posture.

**Open source as trust mechanism.** Publishing under MIT license means any user or security team can audit the code to verify that data stays local. This is not merely a marketing claim -- it is a verifiable guarantee. It also creates a community contribution flywheel.

The product offers multiple fidelity levels: granular timeline (minute-by-minute), daily summary, weekly summary, and a chat interface to ask questions about work history. This progressively valuable interface from raw data to high-level insight is well designed for different user archetypes.

---

## 5. Market Opportunity

The time tracking and productivity software market is sizable but contested:

- Global time tracking software market: ~$5B in 2026, growing at ~18% CAGR
- Knowledge worker productivity tools (broader category): $30-50B

The more interesting frame is the nascent "ambient AI companion" or "personal AI recall" category. This category has attracted significant capital -- Rewind AI raised $30M, Limitless raised $10M+, and Microsoft built "Recall" into Copilot+ PCs then paused it over privacy concerns. Microsoft's stumble validates Dayflow's local-first thesis.

The addressable market for Dayflow is every Mac user who is a knowledge worker and cares about privacy. In the US alone, there are an estimated 70-80 million Mac users, with a meaningful subset fitting this profile. Even at 0.1% conversion to a paid tier, that is 70,000-80,000 subscribers.

The enterprise opportunity is larger. IT departments that have blocked Rewind and Copilot Recall due to privacy concerns represent an underserved segment that Dayflow's local-first architecture directly addresses.

---

## 6. Business Model & Monetization

Dayflow has a pricing page with three tiers (Free, Pro, Enterprise), though specific prices are not publicly disclosed.

**Free tier:** Core automatic capture, local storage, bring-your-own AI provider. Designed to drive adoption and remove all barriers to initial use.

**Pro tier:** Likely cloud sync, additional AI features (cloud model access, smarter summaries), and possibly multi-device support. Target segment is individual power users and freelancers willing to pay for more features.

**Enterprise tier:** Centralized admin, SSO, compliance features, on-prem or VPC deployment, custom MSA/DPA support. This is the highest-value segment -- enterprise IT departments and professional services firms where time tracking has billing and audit implications.

**Key concern about the model:**
The combination of open-source plus free-first plus local AI creates an aggressive funnel but a narrow paywall. Users who can self-host everything (engineers, technical users) may never convert. The conversion question -- what feature or capability is worth paying for when the core is free and open-source -- is the most important strategic question Dayflow needs to answer.

A potential alternative model: enterprise site licensing where Dayflow provides deployment support, SLA, and centralized reporting in exchange for a per-seat contract. This is how HashiCorp and Elastic have monetized open-source developer tools.

---

## 7. Traction & Metrics

No public metrics are disclosed. Observable signals:

- GitHub repository exists (MIT license), suggesting some developer community traction
- Windows waitlist active, implying demand beyond the initial Mac user base
- No disclosed revenue, user count, or growth rate
- Zero job postings at time of analysis, suggesting the team is heads-down on product

The absence of metrics is notable for a S24 company (two years into operation). Either Dayflow is deliberately not disclosing (common for early-stage, privacy-first products), or growth has been slower than hoped. YC partner Jared Friedman is a senior YC partner with strong pattern recognition in developer and productivity tools -- his continued involvement is a mild positive signal.

The open-source strategy may actually obscure traction: GitHub stars, forks, and downloads do not show up in typical revenue metrics, and community size may be genuinely strong even without visible ARR.

---

## 8. Competitive Landscape

| Competitor | Model | Key Difference |
|---|---|---|
| Rewind AI | Cloud-first, subscription | Privacy risk, not open source; $30M+ raised |
| Limitless | Cloud plus wearable hardware | Cloud dependency, higher price point |
| Microsoft Recall | Built into Windows Copilot+ PCs | Windows-only, privacy controversy, non-auditable |
| Toggl / Clockify | Manual time tracking | Requires active participation, no passive capture |
| RescueTime | Passive app-level tracking | No AI summarization, less granular, older UX |
| Notion / Linear | Task and project management | User-entered data, not automatic |

Dayflow's clearest head-to-head competitor is Rewind AI on Mac. Dayflow's structural advantages over Rewind: open source (auditable), local-first (no cloud dependency), and MIT license (free to self-host). Rewind's advantages: more mature product, larger team, more funding, established brand.

The wildcard is Microsoft. If Recall launches successfully on Windows and eventually Mac, it would commoditize the category. However, Microsoft's privacy stumbles with Recall validate Dayflow's privacy-first positioning and suggest Microsoft cannot move as fast as it wants here.

---

## 9. Team Assessment

**Jerry Liu -- CEO/Co-founder**
Strong operator background with credibility across payments (Flexport), advertising (Google), and nonprofit tech leadership (The Coding School, where he served as CTO and raised $6M+ from Google, IBM, and the Department of Defense). The DoD fundraising signals he can navigate institutional buyers who care deeply about security and compliance -- relevant for enterprise sales of a privacy-sensitive product. CS from Duke.

Notable absence: no second founder is named in company data. The team-size field says 2, but only one founder is publicly listed. It is possible there is a co-founder or early engineer who is not public-facing.

**Assessment:** Jerry is a credible, well-rounded founder for this type of product. The concern is team depth -- a 2-person team building an open-source product with ambitions to serve enterprise customers is stretched. The product's technical complexity (local AI inference, OS-level screenshot capture, ML summarization) warrants dedicated engineering depth not currently visible from the public team listing.

---

## 10. Risks & Mitigants

**Risk 1: Monetization path from open-source free**
The harder a product is to monetize, the more important it is to have a crisp answer to what enterprises pay for. Dayflow has not publicly demonstrated this.
*Mitigant:* Enterprise features (admin console, SSO, compliance, on-prem) are a well-trodden path for open-source products. The key is segmenting the paid tier clearly enough that the free tier does not cannibalize it.

**Risk 2: Microsoft Recall recovery**
If Microsoft ships a stable, privacy-addressed version of Recall on Mac, Dayflow's core differentiation collapses for a large segment.
*Mitigant:* Microsoft has repeatedly stumbled on privacy-sensitive features. Local AI support and open-source auditability give Dayflow a structural moat Microsoft cannot replicate without abandoning its cloud-first business model.

**Risk 3: Consumer vs. enterprise identity**
Dayflow's messaging oscillates between "personal productivity for founders/engineers" and "enterprise compliance-grade deployment." These require different GTM motions and different trust signals.
*Mitigant:* Choosing one and going deep is better than straddling both at this stage. Enterprise is the higher-value path.

**Risk 4: Competition from well-funded players**
Rewind has $30M+ and a head start. A better-funded competitor could out-execute on features and distribution.
*Mitigant:* Open source creates a community moat and lowers CAC. A privacy-focused community can become a strong distribution channel if Dayflow invests in it.

**Risk 5: Two-year runway on a free product**
Without visible revenue, the funding runway question is acute. A team of two burning SF-level costs needs a Series A catalyst.
*Mitigant:* YC backing provides network and signal value. A strong enterprise pilot converting to ARR would be a seed extension or Series A trigger.

---

## 11. Investment Thesis

Dayflow is solving a real problem -- passive, zero-friction work memory -- with a clever structural differentiation (open source plus local-first) that is hard for cloud-native competitors to copy. The privacy angle is correctly read: enterprises have blocked or delayed Rewind, Recall, and similar tools, leaving a real opportunity for a product that can pass IT security review by design.

The investment case hinges entirely on the monetization path. If Dayflow can demonstrate that enterprise customers will pay for a compliant, auditable, locally-deployed version of this product, the business has real legs. If the product stays in free/developer territory, it becomes an interesting community project without a clear venture return.

**Recommendation:** PASS at current stage without more revenue visibility. The product thesis is sound, the founder is capable, and the privacy angle is timely. However, the lack of any disclosed revenue or conversion metrics two years post-founding raises questions about product-market fit in the paid segment. Re-engage when Dayflow can show (a) a clear paid tier feature set, (b) evidence of enterprise pilots or paid users, and (c) a roadmap to $1M ARR.

**Bull case:** Dayflow becomes the de-facto enterprise-safe work journal across knowledge-worker teams, particularly in regulated industries (finance, healthcare, government) where cloud AI is restricted. An enterprise version at $20-50/seat/month across a 1,000-person firm is a $240K-$600K ACV customer. Ten such customers is a fundable Series A.

**Bear case:** The product stays perpetually free, open-source forks dilute the brand, and Microsoft Recall eventually ships with adequate privacy controls, eliminating the primary differentiation.

---

## 10 Questions for the Founders

1. **Monetization clarity:** What specific features sit behind the Pro and Enterprise paywalls? Have you validated that customers will pay for them, and what is your current paid user count or MRR?

2. **Open-source strategy:** Has your open-source positioning driven meaningful distribution (GitHub stars, community contributors, organic signups)? How does the community convert into paid customers?

3. **Enterprise motion:** Have you had any conversations with enterprise IT buyers? What was their primary objection, and have any agreed to a paid pilot?

4. **Microsoft Recall:** How do you think about Recall's eventual Windows launch affecting your market? Do you see a path to Windows users as a growth vector, or is Mac your permanent beachhead?

5. **Privacy and security certification:** Are you pursuing SOC 2 Type II certification, and how long do you expect that process to take? What compliance certifications have enterprise prospects asked for?

6. **Local AI quality:** How does AI summarization quality on a local model (e.g., Llama 3 via Ollama) compare to cloud model quality? What does the output quality difference mean for user retention?

7. **Second founder or team:** The team listing shows one named founder. Who is the second team member, and what is their role? Do you intend to expand the team this year?

8. **Windows timeline:** How many people are on the Windows waitlist, and what is the engineering timeline to a Windows launch? Is Windows materially different in effort from Mac?

9. **Customer archetype:** Who are your most engaged users today -- founders, engineers, consultants, or enterprise employees? What use case generates the strongest engagement and retention signal?

10. **Long-term vision:** The company vision talks about giving humans more leverage in an AI-automated world. Is the long-term product a personal AI assistant that does proactive work (scheduling, drafting, delegating) rather than just logging it? How does Dayflow evolve from passive journal to active agent?
