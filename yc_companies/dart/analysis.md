# Investment Memo: Dart

**Batch:** YC W22 | **Stage:** Seed / Early Growth | **Location:** San Francisco, CA | **Team:** 10  
**Website:** https://www.dartai.com | **Memo Date:** August 2026

---

## 1. Executive Summary

Dart is an AI-native project management platform positioning itself as the workplace for the agent era. Founded in 2022 (YC W22), the company has evolved from an AI-assisted task manager into a platform for orchestrating teams of human collaborators and AI agents together. Thousands of teams are reported to use Dart, with claimed time savings of approximately seven hours per week per user. The platform integrates with external coding agents (Cursor, Claude Code, GitHub Copilot, Codex) and supports custom internal agents powered by multiple AI model providers. With a 10-person team, a strong UX-positive user review set, and a clear strategic pivot toward agent workplace infrastructure, Dart is betting that the project management category will be fundamentally reimagined by the proliferation of autonomous AI agents -- and that it can be the coordination layer for that shift.

---

## 2. Problem

Project management software (Jira, Asana, Linear, Notion, Monday.com) was designed for human teams and human workflows. These tools require humans to manually create tasks, update statuses, write summaries, track dependencies, and generate reports. The workflows were designed around human cognitive limitations -- they assume humans will forget context, miss updates, and need structured reminders.

As AI agents proliferate -- coding agents (Cursor, Codex), sales agents, support agents, research agents -- the coordination layer between agents and human teams becomes the critical bottleneck. Existing project management tools have no native concept of an agent as a team member. They do not support agent-to-agent handoffs, agent-initiated task creation, or hybrid human-agent workflows.

Simultaneously, even for pure human teams, AI can eliminate the significant overhead of PM administration: status updates, sprint summaries, report generation, task prioritization, and meeting prep currently consume hours of engineering and product time every week.

---

## 3. Solution and Product

Dart delivers two converging value propositions:

**AI-assisted human PM (existing customers)**
- Natural language task creation, editing, and querying
- AI chat interface for real-time PM decisions
- Auto-fill properties via NLP (assignees, deadlines, tags)
- Subtask generation from high-level goals
- AI-generated roadmaps, sprint summaries, and reports
- Keyboard-shortcut-driven UX praised for speed

**Agent workplace platform (emerging strategic direction)**
- Assign AI agents as named team members with defined roles (Sara: customer support, Rob: code review, Scout: sales)
- Connect external agents: Cursor, Claude Code, GitHub Copilot, Codex, Manus, OpenClaw
- Create custom internal agents with plain-text behavioral guidelines, choice of underlying model (Claude, ChatGPT, Gemini, Dart AI)
- Chat mode for exploration vs. Build mode for execution, within the same task context
- Full traceability: every agent handoff, result, and status update connected to the originating task
- Integration ecosystem: Slack, GitHub, and other workplace tools

The pivot language is telling: Dart frames itself not as project management with AI features but as the workplace for the agent era -- implying the platform is the coordination substrate for human-agent mixed teams.

---

## 4. Market Opportunity

The project management software market is large and well-understood (approximately -7B annually, growing toward 0B+). The correct frame for current Dart positioning is broader: the AI workplace or agent orchestration for knowledge work market, which does not yet have a defined size but could be substantially larger.

Reference points: Jira (Atlassian) has 10M+ daily active users across engineering teams globally; Asana, Monday.com, and Linear collectively serve millions more; every company with a software team, marketing team, or operations function is a potential Dart customer; and the AI agent market (coding agents, sales agents, customer support agents) is projected to grow to tens of billions in annual spend by 2027-2028.

Dart's addressable market is effectively every team that uses a project management tool today AND every team that will deploy AI agents in the next 3-5 years. The intersection of those two sets is the entire knowledge-work economy.

---

## 5. Business Model

Dart operates a SaaS model (freemium through team subscription, with enterprise tier). Pricing details are not disclosed in available materials, but precedent in the PM space suggests: individual/small team free or low-cost tier to drive adoption; team plan per-seat pricing (approximately 0-20/month per seat) for core collaboration features; and enterprise volume pricing with SSO, audit logs, custom agent configurations, and dedicated support.

The agent workplace framing creates natural expansion revenue: teams that begin with human PM use cases layer in agent seats, increasing seat count and potentially creating a new agent seat pricing dimension. If Dart charges for both human and agent seats -- and agent deployments multiply as AI tools proliferate -- the revenue potential per customer grows significantly without proportional increase in CAC.

---

## 6. Competitive Landscape

The project management space is intensely competitive with well-capitalized incumbents:

- **Linear**: Developer-beloved, clean UX, recently added AI features. Strong in engineering teams. Fastest-growing PM tool among technical teams.
- **Asana, Monday.com**: Broad enterprise PM; increasingly adding AI automation. Large sales orgs, established reimbursement paths.
- **Jira (Atlassian)**: Dominant in engineering PM. Significant AI investment through Atlassian Intelligence. Near-impossible to displace in enterprise.
- **Notion**: Documents plus databases plus projects; strong in startups and creative teams. Notion AI has significant investment.
- **GitHub Projects**: Native to the GitHub ecosystem; tight coding agent integration through Copilot.

The agent workplace angle is a genuine Dart differentiation: no incumbent offers a purpose-built coordination layer for mixed human-agent teams. Linear, Asana, and Jira are adding AI features to existing workflows rather than reimagining the workflow around agents.

The risk is that incumbents (particularly GitHub/Microsoft, Atlassian, or Notion) move faster in this direction than Dart can establish a moat. Dart has 4+ years of head start and thousands of users, but the balance sheet is orders of magnitude smaller than these competitors.

---

## 7. Team

**Milad Malek** (Co-founder) -- Physics, Stanford; Plug and Play Ventures (led Smart Cities/energy vertical); corporate innovation strategy and international office launches. Brings investor perspective, business development instincts, and cross-functional thinking to the company.

**Zack Swafford** (Co-founder) -- Stanford engineering; first engineer at Plenty (vertical farming), built full-stack applications, data pipelines, ML and CV models, and eventually managed a team of dozens. Strong technical depth with actual engineering management experience at scale -- directly relevant to building and selling to engineering teams.

The combination of investor-mindset and operational engineering depth is well-suited for a product that must simultaneously deliver technical excellence and enterprise-grade go-to-market. The 10-person team suggests disciplined hiring since 2022.

Tom Blomfield (YC partner -- founder of Monzo, UK fintech unicorn) is a high-signal group partner assignment, suggesting YC sees commercial and scaling potential in Dart.

---

## 8. Traction and Milestones

- Thousands of teams reported as current users -- the largest traction signal disclosed publicly
- Claimed time savings of approximately 7 hours per week per user -- if validated, an extraordinary ROI metric for enterprise sales
- Testimonials from engineering managers, heads of engineering, CTOs, CEOs, HR managers, analytics consultants, and others -- suggesting broad horizontal adoption across roles and company types
- Active job postings (2 open roles) -- suggests active hiring and growth
- Two YC launches: initial AI PM launch and later Cursor for Project Management relaunch -- indicating meaningful product iteration

Revenue figures, ARR, and customer counts are not publicly disclosed. The thousands of teams figure is the key commercial proof point and warrants direct diligence.

---

## 9. Risks and Key Concerns

**Incumbent response speed**: Microsoft (GitHub Copilot plus GitHub Projects plus Teams), Atlassian (Jira plus Atlassian Intelligence), and Notion are all well-capitalized and moving toward AI-native workflows. Dart's 4-year head start may compress rapidly as incumbents ship agent coordination features.

**Feature parity risk**: The core AI PM features (task creation from natural language, subtask generation, AI reports) are increasingly available in Linear, Notion, and Asana. Dart's differentiation must increasingly come from the agent orchestration layer -- which is newer and less battle-tested.

**Enterprise sales with 10 people**: Converting thousands of users into enterprise contracts requires a structured sales process, security and compliance certifications, and dedicated customer success. A 10-person team is stretched to do this while also building the agent platform.

**Data and privacy**: PM tools contain sensitive competitive information -- roadmaps, engineering plans, product strategy. Enterprise buyers will require SOC2, GDPR compliance, and robust data handling guarantees. Compliance infrastructure for a 10-person team is a meaningful overhead.

---

## 10. Investment Thesis

Dart has executed a timely and credible pivot from AI-assisted project management to the workplace for the agent era -- positioning itself to capture the coordination layer between humans and AI agents across knowledge work. The agent orchestration thesis is correct: as coding agents, sales agents, and operations agents proliferate, teams need a neutral coordination substrate that is not owned by any single agent provider. Dart's integrations with Cursor, Claude Code, Codex, and others position it as that neutral layer.

The key question is moat: can Dart establish deep enough switching costs -- through data accumulation, workflow integration, and agent configuration complexity -- before a well-funded incumbent builds equivalent agent coordination features? The Cursor for PM rebranding and the agent workplace positioning suggest the team is thinking correctly about where the moat must be built.

For a Series A evaluation, the critical data points are ARR, NRR (net revenue retention), and enterprise conversion rate. If thousands of teams translates to meaningful ARR with strong NRR, Dart is a fundable growth equity story. If the user base is largely free-tier with low conversion, the investment calculus changes significantly.

**Preliminary recommendation: Active diligence -- request ARR, NRR, customer count breakdown, and enterprise pipeline data.**

---

## 11. Scorecard

| Dimension | Rating (1-5) | Notes |
|---|---|---|
| Problem severity | 4 | PM overhead is universal; agent coordination is emerging pain |
| Founder-market fit | 4 | Stanford plus investor perspective plus engineering depth |
| Product differentiation | 4 | Agent workplace framing is genuinely differentiated today |
| Market size | 5 | Entire knowledge-work economy |
| Business model | 4 | SaaS with natural expansion; agent seats could be powerful |
| Traction | 3 | Thousands of users, no disclosed ARR |
| Team completeness | 3 | 10 people; commercial scaling capacity is the question |
| Competitive position | 3 | Strong today; incumbent response is the key risk |
| **Overall** | **3.8** | Fundable growth story pending commercial diligence |

---

## 10 Founder Questions

1. Thousands of teams is your top-line traction claim. What is the breakdown between free-tier and paid users, and what is your current ARR and month-over-month growth rate?

2. What is your net revenue retention (NRR)? Are customers expanding their usage over time, and what is the most common expansion trigger?

3. The agent workplace positioning is compelling, but it is also a significant strategic pivot from AI-assisted PM. What percentage of your current revenue comes from customers using Dart specifically for agent coordination vs. traditional PM?

4. Your integrations include Cursor, Claude Code, Codex, GitHub Copilot, Manus, and OpenClaw. Which of these is generating the most agent-seat usage, and what does a typical agent workflow in Dart look like end-to-end?

5. Tom Blomfield (Monzo founder) is your YC partner. What specific commercial or enterprise go-to-market advice has he provided, and how has it shaped your sales strategy?

6. Linear is the fastest-growing PM tool among engineering teams and is actively adding AI features. What do you offer that Linear does not, and why would an engineering team choose Dart over Linear today?

7. What is your enterprise security and compliance posture? Are you SOC2 certified, and what does your data handling and privacy architecture look like for customers with sensitive IP in their task data?

8. You claim users save seven hours per week. How is that measured -- is it self-reported, or do you have usage data that validates the claim? What does that ROI story look like in an enterprise sales conversation?

9. Your UI/UX receives consistently positive feedback. How do you maintain design quality as a 10-person team building both a consumer-grade UX and an enterprise-grade platform simultaneously?

10. In the agent era, every major tool (GitHub, Slack, Notion, Jira) wants to be the coordination substrate. What is the Dart durable moat in 3 years, and what would prevent Microsoft or Atlassian from shipping an equivalent agent coordination layer that displaces you?
