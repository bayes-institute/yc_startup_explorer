# Opensteer — VC Investment Memo

**Batch:** S23 | **Status:** Active | **Team Size:** 1 | **Location:** Los Angeles, CA
**Founder:** Tim Jang (previously Block)
**Tagline:** Specialized agents for real work

---

## 1. Industry Reality and Underlying Pain

Business processes remain stubbornly dependent on web interfaces, SaaS portals, and dashboards that were never designed for programmatic access. Operations teams spend hours on repetitive tasks — monitoring dashboards, extracting data from vendor portals, filing forms, scheduling actions across disconnected tools — that require a human sitting at a browser. Traditional Robotic Process Automation tools (UiPath, Blue Prism, Automation Anywhere) promised relief but delivered brittle, hand-coded scripts that broke whenever a vendor updated their UI. Every UI change triggered an engineering ticket. The result was an automation tax: companies paid continuously to maintain the automation they built, consuming the savings it generated. Web scraping solutions had the same brittleness problem. The fundamental pain is that knowledge work automation at the browser level has historically required more engineering than it saves.

## 2. Why This Problem Deserves a Company Now

The combination of vision-capable LLMs (GPT-4V, Claude Vision, Gemini), mature browser automation primitives (Playwright, Puppeteer), and the emergence of affordable cloud sandboxing infrastructure has made web-native AI agents economically and technically viable at production scale for the first time. The agent-in-a-cloud-computer architectural pattern — giving each agent its own isolated, persistent environment — has emerged as the correct design for reliable, auditable automation. This is something general-purpose LLM APIs cannot replicate; they lack the execution environment, state management, and guardrail enforcement that production deployments require. Enterprises are actively allocating budget for AI agents but lack turnkey infrastructure to deploy them reliably. The S23 vintage means Opensteer has been building through the full maturation of the underlying agent infrastructure layer.

## 3. What Customers Did Before

Companies hired offshore data entry and operations teams for browser-based tasks. They built internal Python scripts maintained by engineers that broke on every UI change. They used Zapier or Make.com for simple API-based workflows limited to products with official APIs. For complex multi-step browser workflows, companies deployed traditional RPA tools at significant implementation cost and ongoing licensing expense. Many simply accepted manual workflows as a fixed cost of doing business, treating the labor as unavoidable overhead rather than an automation opportunity.

## 4. Product Mechanics

Each Opensteer agent runs inside an isolated cloud workspace provisioned specifically for that task. The environment provides browser access for web-based workflows, CLI access for terminal operations, and integration hooks for external tools and APIs. Agents are configured with natural-language instructions specifying their objective, guardrails defining what they cannot do, and scheduling rules for when they run. The hosted model means agents operate 24/7 without requiring customer IT infrastructure or ongoing maintenance. The company launched under two names: "Oversteer — The Most Reliable Browser Agent for Any Web Task" and later "Opensteer — Specialized agents that learn and run your business." This progression from browser-only to multi-modal specialized agents suggests deliberate scope expansion based on early customer learnings.

## 5. Key Wedge and Differentiation

The core differentiation is specialization with enforced guardrails. Generic LLM APIs can be prompted to behave like agents, but they lack the controlled, production-grade execution environment enterprise deployments require — an agent that will not accidentally submit a form twice, delete the wrong records, or go off-script when encountering an unexpected UI state. Opensteer's per-agent cloud workspace provides isolation, reproducibility, and auditability that general-purpose frameworks cannot offer. The customizable guardrails layer is critical for enterprise trust. This is the same architectural bet that sandbox infrastructure companies like E2B and Browserbase are making at the infrastructure layer — Opensteer makes it at the application layer, abstracting the infrastructure away from the end user.

## 6. Customer Profile

Early adopters are operations-heavy SMBs and mid-market companies (50-500 employees) with repetitive web workflows but without dedicated engineering resources to build and maintain custom automation. Target buyers are COOs, operations managers, and heads of IT who understand the problem viscerally because they or their teams are doing the repetitive work manually. Use cases cluster around data extraction and monitoring from vendor portals, form-filling and portal navigation, scheduled cross-SaaS reporting, and multi-step workflow automation spanning several browser-based tools.

## 7. Business Model and Pricing

B2B SaaS with an API layer. No public pricing information is available. Revenue is likely structured as per-agent subscription, usage-based (compute minutes or task runs), or a hybrid. The B2B and API industry tags suggest the company may also sell agent infrastructure to developers building automation products on top of their platform, creating a potential developer-facing distribution channel alongside direct enterprise sales.

## 8. Competitive Landscape

Direct competitors include Relay.app, Lindy AI, and Zapier for lower-complexity workflow automation. General-purpose agent orchestration frameworks — LangChain, CrewAI, AutoGen — compete for developer mindshare. At the infrastructure layer, E2B, Browserbase, and Airtop offer sandboxed execution environments that Opensteer bundles into its product. Traditional RPA players (UiPath, Automation Anywhere) are actively incorporating LLM agents into their platforms with large installed-base advantages. The primary incumbent risk is commoditization: if major cloud providers or LLM vendors offer native, managed agent orchestration with built-in sandboxing, the standalone infrastructure value diminishes significantly.

## 9. Expansion Path

The natural product progression is from single-task agents to multi-agent orchestration — workflows where multiple specialized agents collaborate on complex business processes. Horizontal expansion into enterprise (where ROI per agent is highest and willingness to pay scales with complexity) and vertical expansion into industry-specific agent templates (legal document processing, healthcare portal navigation, finance reconciliation) would deepen the moat. A marketplace of pre-built, industry-vetted agent templates could create network effects and accelerate adoption without requiring custom deployments for every new customer.

## 10. What Is Missing from Public Data

No pricing model, customer count, or revenue metrics are publicly available. No information on agent task completion rates or reliability — the single most important metric for production automation tools. No technical differentiation detail versus Airtop, Browserbase, or Relay.app. The solo founder situation (team size: 1) raises significant questions about capacity to simultaneously handle enterprise sales, product development, and operations. The product pivot from "Oversteer" to "Opensteer" suggests strategic evolution, but the rationale and specific learnings are not documented publicly.

## 11. Founder Interview Questions

1. What is the actual task completion rate for agents on real customer workflows, and how does Opensteer handle mid-task failures — does it retry, escalate to a human, or halt?
2. What caused the shift from "Oversteer" (browser-only) to "Opensteer" (specialized multi-modal agents), and what specific customer feedback drove that repositioning?
3. How do you technically differentiate from Airtop, Browserbase, or Relay.app — what does Opensteer provide that those products do not?
4. Who are your first paying customers, what specific workflows are they automating, and what was the average sales cycle length?
5. How do guardrails work technically — are they enforced at the prompt level, the execution environment level, or through a separate policy layer?
6. What is your pricing model, and what does the unit economics look like for a typical customer deployment?
7. As a solo founder handling sales, product, and operations simultaneously, what is your near-term hiring plan?
8. What is your current MRR or ARR, and what has the growth trajectory looked like over the past six months?
9. How do you plan to defend against LLM providers or cloud hyperscalers that may offer native agent orchestration with managed sandboxing as a bundled feature?
10. What is the most surprising use case a customer has deployed, and what does it reveal about where agent automation is heading?
