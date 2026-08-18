# Investment Memo: Char

**Batch:** YC S25
**Stage:** Early (Seed / Pre-seed)
**Sector:** AI Productivity / Knowledge Work Tools / SaaS
**Location:** Seoul, South Korea
**Team Size:** 4
**Date of Analysis:** August 2026

---

## 1. Executive Summary

Char is an AI-powered daily notepad that acts as an executive assistant for knowledge workers - capturing meetings, surfacing action items, maintaining context across days and weeks, and dispatching AI agents to execute tasks from checkboxes. The company pivoted from Hyprnote (an open-source AI meeting notetaker for enterprises, also YC S25) after concluding that meeting transcription is a commoditized category. Char's repositioning around the daily note as a persistent context layer for agentic work is intellectually compelling and taps into a real gap in how knowledge workers manage continuity.

**Verdict: Conditional interest. Strong product thesis; requires validation of retention and willingness to pay in the beta cohort before committing capital.**

---

## 2. Problem

Knowledge workers lose context between tools, between meetings, and between days.

- The average knowledge worker uses 10+ tools (Slack, email, Linear, Notion, Google Docs, CRM, calendar) that do not share context.
- Meeting outcomes scatter: action items end up in one app, decisions in another, follow-ups nowhere.
- AI tools (Cursor, Claude, ChatGPT) are powerful but stateless - they do not remember what you decided last Tuesday.
- Every knowledge worker informally uses Slack DM-to-self or a personal notes file as their operating system because no real tool serves this purpose.
- As AI agents proliferate, humans are becoming managers of agents - dispatching, reviewing, and rerouting AI work - but there is no purpose-built surface for this coordination role.

The team's observation is sharp: everyone is becoming a manager whether they call themselves one or not, running a fleet of agents to get work done. The traditional org-chart model is breaking. There is no more pure individual contributor.

---

## 3. Solution and Product

Char is a daily notepad with a persistent context layer and agentic capabilities.

- **Daily note as home screen** - every day starts with a fresh note that automatically populates with meeting action items, carry-forward tasks, and relevant context from prior days.
- **Persistent context graph** - Tuesday's note has context from Monday's; the system traverses a growing graph of decisions, conversations, and tasks rather than searching a flat folder of files.
- **Meeting capture as cold-start** - on day one, a user's first meeting fills the daily note automatically, solving the blank-page problem immediately.
- **Agent handoffs from checkboxes** - typing a checkbox can trigger an AI agent to research, draft, or schedule on the user's behalf; the user approves what leaves.
- **Local-first architecture** - privacy-first, on-device processing, bring-your-own-key (BYOK), with optional cloud sync.
- **CLI bundled** - same data accessible through GUI and command line, designed for both human and agent interfaces.

The product roadmap has three tiers: Executive Assistant (today), Chief of Staff (near-term), and Chief Operating Officer (longer-term shared context layer across teams).

---

## 4. Market Opportunity

- Productivity software: USD 100B+ global market and expanding rapidly with AI integration.
- Meeting intelligence category alone has produced billion-dollar outcomes (Granola raised at USD 1.5B; Otter, Fathom, Fireflies all scaled significantly).
- The personal AI assistant / AI work management category is nascent and not yet dominated by a single player.
- Initial wedge: founders, operators, and small teams (tight feedback loops, high pain, self-serve purchasing).
- Expansion: anyone who would benefit from an EA they cannot afford - estimated at tens of millions of knowledge workers globally.

The risk is that the category is contested by large incumbents: Notion AI, Microsoft Copilot, Google Gemini in Workspace, and Apple Intelligence are all building toward personal context layers.

---

## 5. Business Model and Unit Economics

- SaaS subscription model implied; pricing not yet disclosed (company is in private beta).
- The target customer (founders, operators) has high willingness to pay for tools that save meaningful time.
- Comparable tools: Granola (USD 18/month), Notion AI (USD 10/month), Superhuman (USD 30/month) - suggests USD 20 to USD 50/month is achievable.
- Enterprise tier (Chief of Staff / COO features for teams) represents a significantly higher ACV opportunity.

---

## 6. Traction

- **Private beta** - founder is onboarding every user personally, indicating very early stage.
- **200 early adopters churned** during the Hyprnote-to-Char transition, which the founders openly acknowledge and use as a learning tool.
- **21 versions shipped** of the meeting notetaker product before the pivot - demonstrates high iteration velocity.
- Blog posts (May 2026) articulate the product vision with unusual clarity and intellectual honesty.
- No public ARR, customer count, or retention data disclosed.
- Open-source roots (Hyprnote) suggest a developer-community adoption pathway.

---

## 7. Team

| Name | Role | Background |
|---|---|---|
| John Jeong | Co-founder, Co-CEO | Strong product writer; authored both major Char blog posts; former Hyprnote co-founder |
| Deokhaeng Lee | Co-founder | CS at Duke; formerly Hyprnote (YC S25); engineering at Carousel Technologies (W24) |
| Yujong Lee | Co-founder | Open-source enthusiast; active GitHub contributor |

The team is Seoul-based, which is somewhat unusual for a US-focused productivity tool but consistent with the open-source/developer community orientation. The founders are clearly strong product thinkers. The prior Hyprnote experience and honesty about what failed is a positive signal.

**YC Group Partner:** Brad Flora.

---

## 8. Competitive Landscape

| Competitor | Approach | Gap vs. Char |
|---|---|---|
| Granola | AI meeting notetaker; USD 1.5B valuation | Meeting-only; no persistent context or agentic execution |
| Notion AI | AI-augmented workspace | Not built around daily workflow; no meeting-first cold start |
| Microsoft Copilot | Integrated into Microsoft 365 | Enterprise-only; no local-first; platform lock-in |
| Obsidian / Roam Research | Personal knowledge graphs | No AI or agentic capabilities; manual input required |
| Mem.ai | AI notes with context | Similar concept; less focused on agentic task execution |

Char's differentiated position: the combination of (1) daily note as primary surface, (2) persistent context graph across time, (3) agentic task execution from checkboxes, and (4) local-first privacy. No single competitor offers all four.

---

## 9. Go-to-Market Strategy

- **Private beta with personal onboarding** - founders personally onboard each user, generating dense qualitative feedback.
- **Founder and operator community** as initial wedge - high pain, self-serve purchasing, network effects within professional communities.
- **Open-source heritage** - the Hyprnote OSS project continues as anarlog, keeping the developer community engaged and feeding Char discovery.
- **Content marketing** - thoughtful blog posts targeting knowledge workers who are already asking the questions Char is designed to answer.
- **Bottom-up enterprise** - individuals adopt, teams notice, companies buy.

---

## 10. Key Risks and Mitigants

| Risk | Assessment | Mitigant |
|---|---|---|
| Microsoft Copilot / Google Gemini capture the personal context layer at the platform level | High | These platforms are slow and generic; Char can go deeper on specific workflows; local-first privacy is a real differentiator |
| Post-pivot retention is unclear - will users who start with daily notes stay? | Medium-High | Private beta with personal onboarding is the right way to learn this |
| Agentic handoff requires deep integrations; integration breadth is hard to build | Medium | Start with highest-value integrations (calendar, email, Slack); expand deliberately |
| Seoul-based team selling to US market creates GTM friction | Medium | YC network mitigates; founders clearly communicate in English; remote-first product |
| Category crowding: every major tech company is building AI productivity features | High | Char's local-first, privacy-first positioning plus agentic depth is genuinely different if executed well |

---

## 11. Investment Thesis and Verdict

Char is addressing a real and growing pain: the coordination overhead of knowledge work in an AI-augmented world. The pivot from Hyprnote to Char reflects genuine learning (meeting transcription is commoditized; the value is in what happens after) and the blog posts suggest founders who think clearly about markets, products, and users. The product concept - a daily note with persistent context and agentic execution - is the right answer to the right question.

The concern is stage: the company is in private beta, has not yet demonstrated paying customer retention, and is competing in a space where platform incumbents (Microsoft, Google) have every incentive to build similar features. The local-first, privacy-first differentiation is real but may not be sufficient at scale.

**Verdict: Conditional interest.** This is a company worth tracking closely. An investment at this stage requires a conversation with early beta users to validate retention and willingness to pay. If beta cohorts show strong engagement and the founders can articulate a clear wedge against Copilot and Gemini, this becomes a conviction bet.

---

## 10 Founder Questions

1. **How many users are in the private beta today, and what does the week-1 and week-4 retention look like?** What percentage of users are still in the app after 30 days?

2. **You pivoted from Hyprnote to Char after 200 early adopters churned. What specifically caused the churn, and how does the Char product architecture solve that root cause?**

3. **The context graph is the core of the product's long-term value. How is it built today?** Is it a semantic embedding store, a structured knowledge graph, or something else - and how does retrieval quality improve over time?

4. **What does the agentic task execution look like in practice today?** Walk me through a specific checkbox that triggers an agent handoff - what integrations are live, what does the agent do, and how does the user approve the output?

5. **Microsoft Copilot and Google Gemini are both building toward personal AI assistants with memory and context. Why will a knowledge worker choose Char over the tool that is already embedded in their existing workflow?**

6. **The local-first, BYOK positioning is meaningful for a specific user segment. Is that your target customer, or is local-first a technical choice that you do not intend to lead with in marketing?**

7. **You are Seoul-based selling to a US market. How does being remote from your target customer affect your ability to do customer development, and what is the plan to close that gap?**

8. **What is the pricing model you are testing in beta?** Have you experimented with willingness to pay, and what signals are you seeing?

9. **The Chief of Staff tier involves Char drafting emails, routing specs to IDEs, and closing loops with customers. What integrations are required to deliver this, and what is the build timeline?**

10. **The founders previously ran Hyprnote as an open-source AI notetaker for enterprises. What did that experience teach the team about building productivity tools, and how does Char's architecture reflect those lessons?**
