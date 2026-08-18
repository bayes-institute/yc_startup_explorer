# Investment Memo: Endstack

**Date:** August 2026
**Batch:** YC F24
**Stage:** Pre-Seed / Seed
**Sector:** AI Productivity / Cloud Infrastructure / Developer Tools
**Location:** Los Angeles, CA
**Total Raised:** Not disclosed
**Team Size:** 2
**YC Partner:** David Lieb

---

## 1. Company Overview

Endstack is a cloud desktop workspace built for humans and AI agents operating together. The core product, endOS, is a full Linux-based desktop environment running in the cloud, accessible from web, desktop, and mobile, where an AI agent lives at the operating system level sharing the same filesystem, browser, terminal, and applications as the human user. The company was founded in 2024 and participated in YC Fall 2024. Founders Sam Park and Josh Park target the emerging need for persistent, context-rich AI work environments that replace fragmented collections of AI tools, document sharing systems, and cloud development environments.

Endstack's central insight is that most current AI agent platforms are architecturally fragmented. By making the operating system itself the interface, Endstack eliminates integration overhead and creates persistent, shared context between human and AI.

---

## 2. Problem and Market Opportunity

Knowledge workers and technical teams in 2026 are drowning in AI tool sprawl. The average team runs separate subscriptions for AI chat, AI coding, cloud storage, project management, and browser-based research tools. Each tool has its own context window, its own file system, and its own understanding of the team's work. The specific problems Endstack targets:

- **Context fragmentation:** AI agents in chat interfaces have no access to the user's actual filesystem, running processes, or browser state. Their ability to act is severely constrained.
- **Persistence gap:** Most AI tools are stateless sessions. When the conversation ends, context disappears.
- **Integration tax:** Connecting separate AI tools, sandboxes, schedulers, and storage systems requires technical overhead that non-engineering teams cannot manage.
- **Collaboration limitation:** Current AI agents are single-user by design. Teams cannot share agent context, task history, or file state across members in a native way.

Global cloud workspace and productivity software spending exceeds $60B annually; AI-native alternatives are only beginning to enter this market. If Endstack can consolidate even a fraction of the $100+ per user per month spent across AI subscriptions, the revenue opportunity per seat is significant.

---

## 3. Solution and Product

Endstack delivers a unified cloud workspace structured around three integrated layers:

**endOS (the Desktop):** A fully customizable Linux-based desktop environment running persistently in the cloud. It includes a filesystem (50 GB per user, 50 GB shared team drive), a persistent Chrome browser, a code editor (EndCode), a terminal, file management, a notes application, and native mail. The desktop is accessible from any device and runs 24/7.

**The Agent:** Each desktop comes with a built-in AI agent integrated at the operating system level. Unlike chat-based agents, the Endstack agent can see and interact with the entire desktop: reading and writing files, running terminal commands, browsing the web via the persistent Chrome instance, and using every application installed. The agent has its own email address and phone number and can be reached via Slack, SMS, or email.

**Channels and Collaboration:** A Slack-like channel structure for team and agent collaboration. Channels support direct messages, team conversations, scheduled recurring tasks, and dedicated channels for external communications. Team plans provide a shared desktop with shared files and agent context alongside per-user isolation.

**Pricing:** Starts free with one workspace; paid plans from approximately $75/month, adding streaming desktop access and agent credits.

---

## 4. Business Model

Endstack is a SaaS subscription business with a consumption overlay:

- **Free tier:** Single workspace, limited agent access, serving as the primary acquisition vehicle
- **Individual paid tier:** ~$75/month per user for streaming desktop and agent credits
- **Team tier:** Higher per-seat pricing with shared desktop, shared agent context, team administration, and channel management
- **Agent credits:** Consumption-based billing for agent actions layered on top of base subscription

Revenue expands naturally as teams grow and as agent usage deepens. The 24/7 persistent desktop creates switching costs: once a team's filesystem, browser history, and agent memory live in endOS, migrating is disruptive.

---

## 5. Traction and Milestones

Endstack is very early stage as a Fall 2024 batch company. Key signals:

- **YC partner:** David Lieb (creator of Google Photos) is a strong signal of product quality and consumer-grade UX sensibility.
- **Product iteration:** The prior YC launch Lune AI (Better LLMs for code and technical tasks) suggests the founding team explored LLM optimization before converging on the workspace thesis. This shows willingness to follow market signals.
- **Pricing live:** Published pricing ($75/month) indicates the product is shipping and monetizing.
- **0 job postings:** The team is intentionally lean at this stage, building product before scaling GTM.

Quantitative traction metrics (ARR, user count, engagement) are not publicly available, which is standard for a company at this stage.

---

## 6. Competitive Landscape

| Competitor | Category | Endstack Advantage |
|---|---|---|
| Replit | Cloud IDE + AI coding | Endstack targets general knowledge workers, not just developers; full OS not just IDE |
| GitHub Codespaces | Cloud dev environment | Developer-only; no integrated AI agent; no team workspace |
| E2B / Daytona | Cloud sandboxes for agents | Infrastructure-layer only; no human-facing workspace |
| Manus AI | Autonomous AI agent | No persistent desktop; limited human collaboration layer |
| Devin (Cognition) | AI software engineer | Single-purpose (coding); no general workspace |
| Notion / Coda | Team collaboration | No code execution, no persistent agent, no OS-level environment |

Endstack's competitive position is unique: neither a pure developer tool nor a pure productivity suite. The OS as interface approach is genuinely differentiated from all current alternatives. The primary competitive risk is that well-funded companies (Microsoft, Google, or Anthropic and OpenAI) build toward this same vision with vastly more resources.

---

## 7. Team Assessment

**Sam Park (Co-Founder):** Background in building cloud desktops and operating systems. The depth of the product (a full Linux cloud OS with persistent state, file management, browser, terminal, and agent integration) indicates serious systems engineering capability.

**Josh Park (Co-Founder):** Also a builder focused on cloud computing and AI agents. The two founders appear to be related, which typically indicates high trust and complementary working styles in early-stage teams.

YC partner David Lieb's involvement is a meaningful vote of confidence. Lieb built Google Photos, a consumer product that achieved massive scale through thoughtful UX and infrastructure engineering, directly relevant to Endstack's challenge of making a complex cloud OS feel simple and delightful.

The key team risk is bandwidth: building and maintaining a cloud OS, an AI agent platform, a mobile app, and an enterprise team workspace is an enormous surface area for 2 people.

---

## 8. Technology and Moat

**OS-level agent integration:** Embedding the AI agent at the operating system level with access to the filesystem, terminal, browser, and all applications is architecturally different from chat-based or API-based agents. This creates a richer action space and more natural collaboration model.

**Persistent state:** The 24/7 persistent desktop accumulates filesystem state, browser history, agent memory, and task history over time. This accumulated context becomes the team's institutional memory and creates deep switching costs.

**Data locality:** All files, conversations, and agent memory live on the container filesystem, not in external databases. This privacy-first architecture appeals to security-conscious teams.

**MCP integration:** Support for MCP (Model Context Protocol) servers allows the agent to connect to external tools and data sources, positioning Endstack to ride the agentic ecosystem buildout.

---

## 9. Risks and Mitigations

**Risk 1: Large tech companies build native AI agent integration into existing desktop OSes.** If Microsoft Copilot or Google Gemini achieves OS-level integration that matches Endstack's vision, the value proposition diminishes. Mitigation: Cloud desktops have structural advantages for remote teams (persistence, multi-device access, team collaboration). Endstack moves faster than platform vendors.

**Risk 2: 2-person team cannot build and maintain the required product surface area.** A full cloud OS plus AI agent plus mobile app plus team workspace is a very large product surface area for two founders. Mitigation: Ruthless prioritization and early hiring as capital allows.

**Risk 3: Agent credit consumption model creates unpredictable unit economics.** If agent inference costs are high relative to revenue per user, margins could be poor at early scale. Mitigation: LLM inference costs have declined dramatically and continue to do so. Model selection optimizes margin.

**Risk 4: Enterprise security and compliance requirements create a long sales cycle.** Team plans will encounter security reviews and SOC 2 requests. Mitigation: The filesystem-centric architecture is a genuine privacy advantage. Early pursuit of SOC 2 certification is recommended.

**Risk 5: User adoption requires a significant behavior change.** Asking people to live in the cloud desktop rather than their existing tools is a high-friction change. Mitigation: The Slack integration reduces the adoption hurdle; teams can start by adding the Endstack agent to existing Slack workflows.

---

## 10. Investment Thesis

The AI agent workspace is one of the most important product categories being defined right now. Current solutions are fragmented, context-poor, and ephemeral. Endstack's bet is that the OS should be the interface, and the agent should live inside the same persistent environment as the human. This is architecturally correct and differentiated from everything currently on the market.

The founding team's technical depth combined with David Lieb's mentorship on consumer product quality creates a compelling early-stage profile. The pivot from Lune AI to Endstack shows market awareness and flexibility. The principal risk is execution: the product surface area is enormous for two founders, and the competitive window will narrow as Microsoft, Google, and well-funded AI labs move toward persistent, OS-integrated agents. The next 12-18 months are the critical window to establish user habits and enterprise relationships.

---

## 11. Recommendation

**Verdict: Seed-stage investment consideration, subject to product demonstration and traction validation.**

Endstack represents a genuinely novel architectural approach to the AI workspace problem. The concept is correct, the team is technically capable, and David Lieb's involvement provides confidence in product quality. The primary due diligence requirement is a live product demonstration to validate that the endOS experience is polished enough to drive organic adoption, and a conversation about user growth trajectory since F24 launch.

Recommended check size: $500K-$1M at the seed round. Reserve capital for Series A follow-on if traction is strong.

---

## 10 Founder Questions

1. **How many active workspaces or paying users do you have today, and what is the monthly growth rate?** We want to understand the adoption velocity since the F24 batch ended and how the current product resonates with users vs. the earlier Lune AI product.

2. **What is the most common first use case that converts free users to paid?** Understanding the aha moment will tell us whether the workspace thesis or the agent thesis is driving adoption, and which to prioritize in product development.

3. **How do you handle LLM cost management as agent usage scales?** With agent credits as a consumption model, what is your current gross margin per paid user, and how does it change as users run more complex or longer agent tasks?

4. **What is your agent's current capability ceiling?** What are the most complex tasks users have successfully delegated to the agent? What does the agent fail at that you are actively working to fix?

5. **How do you compete with or position against Replit, which has a large developer community and significant funding?** How does Endstack differentiate, and are there specific user segments where you do not compete with Replit at all?

6. **What is your data privacy and security architecture?** Enterprise team buyers will ask detailed questions about data residency, encryption at rest and in transit, and access controls. What is your current posture, and what is your roadmap to SOC 2?

7. **What is the product roadmap for the next 6 months?** Given the enormous surface area of the product, what is being prioritized: mobile experience, agent capabilities, team collaboration features, or enterprise security?

8. **How do you handle multi-tenant isolation between user containers?** This is a critical infrastructure question. If one user's container is compromised or has a runaway process, how is blast radius contained?

9. **What does your hiring plan look like, and where are the critical early hires?** Two founders covering a cloud OS, AI agent platform, and mobile app is extremely ambitious. What roles are most urgent, and what is the budget for headcount?

10. **What is your view on the emerging computer-use APIs from Anthropic and OpenAI?** These APIs allow AI agents to control existing desktops via screen vision and keyboard and mouse input. How does Endstack's OS-native approach remain superior as computer-use quality improves?