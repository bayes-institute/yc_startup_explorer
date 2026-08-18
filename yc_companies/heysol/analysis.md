# Investment Memo: CORE (heysol)
**YC Batch:** S23 | **Stage:** Early | **Location:** Bengaluru, India | **Team:** 3 | **Founded:** 2025

---

## 1. Industry Reality and Underlying Pain

The personal productivity software market is crowded with tools that require the user to do all the work. Despite a decade of smart assistants, people still spend significant cognitive overhead managing fragmented tasks across Slack, email, Notion, calendar, and a dozen other SaaS tools. The promise of a proactive assistant that acts on behalf of users before they ask has existed since Siri and Google Now, but neither delivered it. Most consumer AI experiences today are reactive: you prompt, it responds. CORE bets the next meaningful unlock is a shift to proactive -- an AI that monitors context, learns preferences, and initiates actions autonomously.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make 2025-2026 the right moment. First, LLMs now have sufficient contextual reasoning to interpret ambiguous personal signals and map them to actions. Second, the proliferation of public APIs means connecting to dozens of personal apps is no longer a multi-year engineering project. Third, a growing user class -- developers, indie hackers, and tech-forward knowledge workers -- is willing to self-host if it means genuine privacy and control. The open-source, self-hostable angle is timely: a meaningful segment of early adopters is uncomfortable with personal data feeding a commercial AI training pipeline. CORE addresses this directly.

---

## 3. What Customers Did Before

Before CORE, users cobbled together approximations of proactive AI assistance:
- **Zapier / Make / n8n**: Automation workflows requiring manual setup for each trigger-action pair, with no memory or learning.
- **Notion AI / ChatGPT plugins**: Reactive tools requiring explicit prompts; no autonomous action.
- **IFTTT**: Rigid if-this-then-that rules with no intelligence or personalization.
- **Human virtual assistants**: Effective but expensive, not scalable, requiring ongoing coordination overhead.
- **Screenpipe / Rewind.ai type tools**: Capture data passively but do not act on it.

None of these alternatives combined learning, app context connectivity, and autonomous pre-emptive action into a single coherent experience.

---

## 4. Product Mechanics

CORE is an AI personal assistant with three distinguishing design pillars:

1. **Persistent Personal Memory**: The system builds a model of the user -- preferences, recurring tasks, relationships, communication style, and contextual patterns -- accumulating over time to inform what CORE does proactively.

2. **App Connectivity**: CORE connects to the existing software stack (email, calendar, task managers, communication tools) and monitors signals across those systems to identify opportunities to act.

3. **Proactive Action Engine**: Rather than waiting for a prompt, CORE initiates actions -- drafting emails, creating calendar entries, setting reminders, synthesizing information -- based on learned patterns and inferred intent.

The open-source and self-hostable architecture means personal data stays on the user's own infrastructure. The GitHub repository (RedPlanetHQ/core) provides an active development community that also serves as a distribution channel for developer-first adoption.

---

## 5. Key Wedge and Differentiation

CORE's sharpest wedge is the combination of **proactive behavior + open-source privacy architecture**. Commercial alternatives (Apple Intelligence, Google Assistant, Microsoft Copilot) are proactive to a degree but are closed, cloud-dependent, and feed user data into corporate ecosystems. Open-source AI assistants offer privacy but are purely reactive chatbots. CORE occupies the quadrant of proactive + private, a positioning that no well-resourced incumbent has prioritized. The self-hostable model creates a natural developer community flywheel: GitHub stars, forks, and contributions act as free distribution and validation.

---

## 6. Customer Profile

**Primary ICP**: Developer-adjacent knowledge workers and indie hackers who are comfortable with self-hosting, care strongly about data privacy, and are frustrated by the cognitive load of managing fragmented productivity tools. These users are disproportionately active on Hacker News, X, and GitHub.

**Secondary ICP**: Technically literate professionals (product managers, designers, consultants) who want a premium AI assistant experience without surrendering personal data to a cloud provider.

**Geography**: Initial traction likely in India and US developer communities given founder backgrounds and Bengaluru base.

---

## 7. Business Model and Pricing

No pricing data is publicly available (website was inaccessible during crawl). Likely early-stage with free/open-source core and potential monetization via:
- **Hosted cloud tier**: Managed version with easier setup, monthly subscription in the $10-30/mo range consistent with consumer AI tools.
- **Enterprise/team tier**: Multi-user managed deployment with organizational memory and shared context, potentially $50-200/seat/month.
- **Premium integrations or model access**: API costs for frontier models passed through with a margin.

The open-source model creates a structural tension: monetizing a self-hostable product requires the hosted offering to deliver meaningfully more convenience than DIY setup -- achievable but requiring ongoing product investment.

---

## 8. Competitive Landscape

| Competitor | Proactive? | Self-Hostable? | App Integration |
|---|---|---|---|
| Apple Intelligence | Partial | No | Apple ecosystem only |
| Google Assistant / Gemini | Partial | No | Google ecosystem |
| Microsoft Copilot | Partial | No | M365 ecosystem |
| Rewind.ai | No (captures only) | No | Broad |
| Notion AI | No | No | Notion only |
| n8n / Zapier | Rule-based | Zapier: No; n8n: Yes | Broad |
| CORE | Yes | Yes | Broad (API-driven) |

The most dangerous future competitor is a frontier lab (Anthropic, OpenAI) that ships a proactive, memory-enabled agent with native app integrations. OpenAI Tasks and ChatGPT memory features are early signals of this direction. CORE's open-source moat would need to be substantial before that window closes.

---

## 9. Expansion Path

**Phase 1 (Current)**: Land developer-first users via open-source community; validate the core memory and proactive action loop.

**Phase 2**: Launch hosted managed tier; build integrations for top 20 apps (Gmail, Google Calendar, Notion, Slack, Linear, GitHub). Accumulate data on which proactive actions users value most.

**Phase 3**: Expand to team/enterprise use case -- shared organizational memory, multi-user context, workflow automation at company scale.

**Phase 4**: Become the interface layer for personal AI across devices (mobile, wearable), competing with OS-level assistants as AI hardware proliferates.

The most natural expansion vector is from individual productivity into small-team coordination, where shared context becomes a compounding moat -- an AI that knows both the user and the team's working patterns is far stickier than one that only knows the individual.

---

## 10. What Is Missing from Public Data

- No revenue or active user count data; website was inaccessible during crawl
- No clarity on which app integrations are live vs. planned
- Batch listed as S23 but founded year listed as 2025 -- discrepancy suggests a pivot or rebrand worth clarifying
- No information on the proactive action engine's reliability or false-positive rate -- proactive AI acting without being asked creates trust risk if it acts wrongly
- No GTM strategy disclosed; unclear whether growth is organic GitHub community or requires paid acquisition
- Competitive positioning against computer-use AI agents (Adept, etc.) is not addressed

---

## 11. Founder Interview Questions

1. The YC batch shows S23 but the founded year is 2025 -- what was the original company, and what led to this pivot or rebrand to CORE? What did you learn that you are carrying forward?

2. Proactively acting before the user asks is a high bar -- what is the specific trigger mechanism that decides when to act, and how do you handle cases where the AI acts incorrectly or at the wrong time? What is your false-positive rate in internal testing?

3. Open-source is a powerful distribution lever but a challenging monetization story. What percentage of current users self-host versus use a managed offering, and what is the conversion rate from open-source to paid?

4. The website was inaccessible during our research -- is this a temporary infrastructure issue, or is the product still in private beta? What is the current state of the product relative to the public pitch?

5. You are competing on a trajectory that intersects with Apple, Google, and OpenAI agent roadmaps. What specific capability or experience gap gives you 18-24 months of defensible runway before a well-resourced competitor ships something comparable?

6. What are the top three integrations users are requesting, and how long does it take to ship a new integration? Are you using a connector framework like Airbyte (where one founder has experience) or building direct API integrations?

7. The personal memory layer is the core moat claim -- how is user context stored, and what prevents a user from migrating that memory to a competitor? Is the memory format open and exportable, which aligns with the open-source ethos but reduces switching cost?

8. What is your current weekly active user count and D30 retention rate? For a proactive assistant, high retention is the key signal -- if users are not returning to check what the AI did for them, the value proposition is not landing.

9. The entire team comes from Velocity, a developer analytics startup. How does that domain experience translate to building a consumer-facing AI personal assistant, which requires different product intuitions around onboarding, trust, and habit formation?

10. What does success look like at 18 months? What ARR, user count, or product milestone would tell you that CORE has product-market fit and is ready to raise a meaningful Series A?
