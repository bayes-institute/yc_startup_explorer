# Keystroke - Investment Memo

**Batch:** W24 (Winter 2024)  **Stage:** Early-stage  **Team:** 4 - Blake Rouse (CEO), Dallin Bentley (Co-founder)  **Location:** Salt Lake City, UT  **YC Partner:** Jared Friedman  **Website:** keystroke.ai  **Pricing:** Free, $20/mo Pro, Enterprise  **Category:** AI Developer Tools, Internal Agents, Workflow Automation

---

## 1. Industry Reality and Underlying Pain

Every company that wants to use AI internally faces the same structural problems. There is a build-versus-buy tension: existing AI platforms (Zapier with AI steps, n8n, Make, Retool AI, Microsoft Copilot Studio) either lack technical depth for complex agents or are so low-code that software engineers cannot work with them productively. There is an ownership and portability problem: most agent platforms store the agent definition in a proprietary format, making it impossible to version control, code review, or run elsewhere. There is a collaboration and governance problem: as an organization builds more agents, sharing them across teams, managing permissions, controlling spend, and maintaining visibility into what agents are doing becomes increasingly complex.

The net result is fragmented AI usage across companies. Developers build one-off scripts that live in personal notebooks. Non-technical teams wait for engineering resources. Agents built by one team cannot be shared with another. Nobody has full visibility into what AI is running or spending on behalf of the organization.

## 2. Why This Problem Deserves a Company Now

The AI agent category became viable in 2024 when GPT-4-class reasoning, function calling, and MCP (Model Context Protocol) as a standard for tool integration created the conditions for production-grade agentic automation. The developer tooling to build reliable agents, however, has not kept pace. Most developers building agents in 2024-2026 are working with raw LLM APIs or LangChain - frameworks that provide primitives but not a complete platform. The gap between prototyping an agent and running reliable AI systems across a whole company is large, and that gap is Keystroke market. The W24 batch timing gave the company an 18-month head start building infrastructure.

## 3. What Customers Did Before

Companies building internal agents used a patchwork of tools. Technical teams wrote custom code - which worked for individual projects but created maintenance burden and lacked observability. Low-code teams used Zapier or Make for simple automations but hit capability ceilings when agents needed to reason or maintain state. Enterprise teams used Microsoft Copilot Studio or ServiceNow AI agents - expensive, locked to specific platforms, with limited model flexibility. Many companies simply relied on employees using ChatGPT directly with no organizational structure, governance, or shared knowledge.

## 4. Product Mechanics

Keystroke is a full-stack platform for building, deploying, and managing internal AI agents and systems. Agents and workflows are written in TypeScript and live in the customer own git repository. The Keystroke framework provides type-safe abstractions, and the CLI deploys them to the Keystroke cloud runtime. Because everything is code, developers can use their preferred editor (Cursor, VS Code), run standard tests, and review changes in pull requests - giving full visibility and control.

The platform provides infrastructure every agent needs: persistent memory across conversations, a file system, isolated VM sandboxes for code execution, a persistent browser that stays authenticated across runs, and a credential vault for OAuth and API keys. Over 1,000 pre-built integrations cover standard SaaS tools plus any HTTP API and MCP server. Keystroke supports multi-step workflows combining agents with deterministic logic, human-in-the-loop approval gates, event triggers, and durable execution (long-running jobs that sleep and resume without losing state). An organization registry allows sharing agents, skills, workflows, and company context across teams, with role-based access controls, usage limits, and audit trails.

## 5. Key Wedge and Differentiation

The most distinctive feature of Keystroke is the code ownership model: every agent is plain TypeScript in the customer git repository. This differentiates Keystroke from every visual/low-code agent builder. It means no vendor lock-in, full developer trust (engineers can read and review every agent behavior), git-native workflow (agents go through code review and CI/CD just like application code), and no black boxes. This approach sacrifices some accessibility for non-developers but captures the trust of engineering teams who would otherwise reject a platform that hides logic in a proprietary editor. The second differentiator is completeness: Keystroke is the single platform for all AI automation in an organization.

## 6. Customer Profile

The primary buyer is a technical team (engineering or DevOps) at a growth-stage or mid-market company (50-2,000 employees) that wants to build internal AI automation. These companies spend significant engineering time on repetitive tasks that AI agents could automate, but need a platform that meets security and governance standards. Secondary buyers include technical founders automating operations from day one, and DevOps/IT teams at larger companies. The open-source launch creates a bottom-up channel where individual developers adopt Keystroke personally and then advocate for it within organizations.

## 7. Business Model and Pricing

Keystroke uses a freemium model with usage-based upsell. Hobby (Free): full feature set including agent building, deployment, triggers, integrations, and bring-your-own-keys. Pro ($20/month): includes $20 of monthly usage credit, 50GB file storage, higher concurrency, and priority support. Usage beyond included credit is billed at a 1.1x markup on the underlying LLM provider listed price. Organization (Enterprise, custom pricing): advanced security, RBAC, guardrails, unlimited concurrency, and compliance features. The LLM usage markup creates a recurring revenue stream that scales with customer AI usage - a natural land-and-expand mechanism. Customers can also bring their own API keys (BYOK), removing a procurement barrier for enterprise buyers with existing model contracts.

## 8. Competitive Landscape

Low-code workflow automation tools (Zapier, Make, n8n, Activepieces) handle simple automation but lack agent reasoning, memory, and complex orchestration. Enterprise AI platforms (Microsoft Copilot Studio, ServiceNow AI Agents, Salesforce Einstein) are expensive, locked to specific platforms, and have limited model flexibility. Agent frameworks (LangChain, LlamaIndex, CrewAI, AutoGen) are libraries, not platforms - no deployment, team collaboration, governance, or UI. The most direct competitors are full-stack agent platforms: Relevance AI, Beam AI, Lindy, Gumloop - all taking a visual/low-code approach rather than Keystroke code-first model. The code-first differentiation is Keystroke sharpest competitive wedge in the developer segment. The risk is that visual-first competitors capture non-technical buyers faster and then add code export features.

## 9. Expansion Path

The clearest expansion path is vertical depth within organizations. An enterprise that starts with one team building one agent expands by deploying agents to every team. The company brain feature - a shared context layer that every agent draws from - creates network effects within an organization: each new agent and team enriches shared context, making every other agent better. This intra-company network effect drives retention and expansion. A marketplace for pre-built agents and workflow templates would accelerate time-to-value for new customers. Enterprise expansion into regulated verticals (financial services, healthcare, legal) requires adding compliance features (SOC 2, HIPAA, data residency) but unlocks significantly higher contract values.

## 10. What Is Missing from Public Data

Revenue, customer count, and growth metrics are not disclosed. It is unclear whether the primary growth driver has been developer bottom-up adoption, direct sales, or the YC network. The team is 4 people - it is not clear how much of the platform is built versus roadmap. The differentiation claim versus Relevance AI (a well-funded competitor with similar full-stack positioning) is not substantiated with specific product comparison data. Churn and expansion metrics are unknown. The Salt Lake City location is unusual for an AI developer tools company - the talent market for senior AI infrastructure engineers is concentrated in San Francisco and New York, which could be a hiring constraint.

## 11. Founder Interview Questions

1. What is your current ARR and month-over-month growth rate, and what proportion of revenue comes from Pro subscriptions versus Organization enterprise contracts?
2. Who are your reference enterprise customers - can you share names and what workflows they have automated with Keystroke?
3. The code-first TypeScript model is a deliberate and differentiated choice - what have you learned about the tradeoffs? Are there customer segments where this creates friction versus visual builders?
4. Relevance AI raised substantial funding and is competing for the same market - what is the decisive product difference that makes customers choose Keystroke over them?
5. The company brain (shared organizational context) is a compelling flywheel - are you seeing customers use this feature in production, and does it create measurable retention improvement?
6. How do you think about the risk that Microsoft Copilot Studio expands its model flexibility and developer-friendliness and becomes good enough for enterprise buyers you are targeting?
7. What is your strategy for winning non-technical buyers who build through the platform agent interface - does this segment convert to paid customers at the same rate as developers?
8. What is the actual funnel conversion from open-source user or free Hobby plan to paying Pro or Organization customer?
9. How does Keystroke handle security for customers in regulated industries - do you have SOC 2 certification, and what is your posture on data residency and HIPAA compliance?
10. What does the long-term vision look like - is this a platform that becomes the operating system for AI automation within companies, or is the goal to be acquired by a major developer tools or cloud infrastructure company?
