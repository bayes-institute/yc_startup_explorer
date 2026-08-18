# Armature — VC Analyst Investment Memo

**YC Batch:** P26 | **Location:** San Francisco | **Category:** Developer Tools, AI Infrastructure, MCP Analytics
**Team:** 3 employees | **Founded:** 2026 | **Website:** https://armature.tech
**Data Confidence:** Low-Medium — very early stage company; website has clear product description and launch post; category is nascent (MCP ecosystem analytics); no revenue or customer data available; product is live with a free tier

---

## Industry Reality and Underlying Pain

The Model Context Protocol (MCP) has emerged as the dominant standard for connecting AI agents to external tools, data sources, and software products. As Claude, ChatGPT, and other AI clients have adopted MCP, software companies have rushed to build MCP servers and Claude Connectors to make their products accessible to AI agents. The result is a category of software delivery that is fundamentally different from anything that existed before: instead of a human opening a web browser and clicking through a UI, an AI agent is navigating a product programmatically, invoking tools, reading data, and completing workflows on behalf of a user inside the AI client's interface.

This creates a visibility problem that is both new and acute. When a user interacts with your SaaS product through their Claude or ChatGPT session, that interaction happens entirely inside the AI client — it does not appear in your web analytics, your product analytics tool, or your CRM. You cannot see what your users are asking your MCP to do, whether they are completing workflows successfully, where they are getting stuck, or which features they are using most. Product managers and engineers building MCP servers are essentially flying blind: they ship a tool, they know it is getting used (because they can see API call volumes), but they have no understanding of the user experience, the intent behind the calls, or the patterns of failure. This is the product analytics gap that Armature is built to fill.

## Why This Problem Deserves a Company Now

The timing is determined by the MCP ecosystem's growth trajectory. MCP was introduced by Anthropic in late 2024 and has been adopted by a rapidly growing number of AI clients and software providers in 2025 and 2026. The P26 batch timing places Armature at the very beginning of this ecosystem's commercialization phase — the moment when companies that have built MCP servers start asking how to improve them, and when the tooling infrastructure layer for the AI agent economy is being established. The companies that build the foundational infrastructure for this new distribution channel (observability, analytics, evals, testing) will occupy durable positions analogous to what Segment, Amplitude, or Datadog occupy in the web and mobile analytics ecosystem.

The second timing driver is the emergence of automated evaluation infrastructure as a professional discipline. As AI agents handle more complex, multi-step workflows in production, the cost of regressions increases — a broken tool in a widely-used MCP server degrades the experience for every user interacting with that product through Claude or ChatGPT. The ability to run automated evals that catch workflow regressions before deployment is a genuine pain point for any engineering team shipping MCP updates, and no mature tooling exists for this yet.

## What Customers Did Before

Before Armature, companies building MCP servers had no good options for understanding agent-driven usage of their products. Some looked at raw API logs, which told them what tool calls were made but not what the user was trying to accomplish, what the agent was reasoning through, or whether the workflow succeeded end-to-end from the user perspective. Others attempted to instrument their own logging within MCP tool implementations, which required custom engineering effort and produced idiosyncratic data formats that were difficult to analyze systematically. For evaluation, teams relied on manual testing: an engineer would manually run through a set of workflows in Claude or ChatGPT, observe the results, and document failures — a process that was slow, non-repeatable, and impossible to scale across multiple model versions and agent harnesses simultaneously.

## Product Mechanics

Armature operates across three layers of the MCP product lifecycle. The first is product analytics: Armature captures user sessions from Claude Connectors, ChatGPT Apps, and other MCP-connected surfaces, and surfaces this data in a dashboard that shows what users are asking, what the agent is reasoning through, and how users are experiencing the product. This is analogous to session recording and product analytics tools (FullStory, Amplitude) but adapted for the agent interaction paradigm where the session is a conversation rather than a clickstream.

The second layer is automated evaluation infrastructure: Armature allows MCP and CLI developers to define complex multi-step workflows and run them as automated evaluations across all major agent harnesses (Claude, ChatGPT, Claude Code, and others) and model versions. This catches workflow regressions before users encounter them in production — a meaningful improvement over the manual testing status quo. The third layer, described as the next step, is enabling internal coding agents to access Armature's run data through an MCP interface, so those agents can autonomously identify and fix product issues based on eval results. This closes a loop from observation to automated remediation.

The free tier — described as up to 1,000 credits per month — suggests a freemium model designed to drive developer adoption and product-led growth within the MCP builder community.

## Key Wedge and Differentiation

Armature's wedge is being first in a nascent but rapidly growing category at the right time. As MCP adoption accelerates, every company that ships an MCP server or Claude Connector faces the same analytics and quality problem — and the first tool to provide a complete, well-designed solution for this workflow will benefit from early adoption and the switching costs that come from deeply integrated observability and eval infrastructure. The ex-Palantir background of Theodore Otzenberger and the prior AI automation/MCP experience of Louis Scremin at Joko (building AI agents and MCP servers as an early employee) give the team direct credibility with the developer audience they are selling to — engineers who have built MCP servers themselves and understand the problem viscerally.

The three-layer product architecture (analytics, evals, remediation) is well-designed as a land-and-expand motion: a developer discovers Armature through the free analytics tier, becomes dependent on the session data for product decisions, then naturally adopts the eval infrastructure as a quality gate in their deployment process, and eventually integrates the remediation layer into their CI/CD workflow. Each layer deepens the integration and increases switching costs.

## Customer Profile

The primary buyer and user at this stage is the developer or small engineering team building and maintaining an MCP server or Claude Connector. These are technical buyers who discover tools through developer communities (Anthropic's Discord, MCP-focused Slack groups, X/Twitter developer discourse), try products on a free tier, and convert to paid when the value is demonstrated. As the category matures, the buyer will expand to include product managers at larger software companies who need to understand how their product is being experienced through AI agents, and eventually to VP of Engineering or Head of AI Product roles at companies where MCP distribution is a meaningful revenue channel. The free-up-to-1,000-credits model is a correct strategy for this buyer: developers need to experience value before committing budget.

## Business Model and Pricing

Armature's free tier (1,000 credits per month) and implied paid tiers suggest a usage-based pricing model, with credits representing some unit of sessions captured, evaluations run, or data processed. Usage-based pricing is well-suited to this market because the value of the product scales with the volume of MCP traffic — a company running a high-volume MCP server gets proportionally more value from analytics and evals. The business model is (inferred) a developer-led PLG motion with a free tier for adoption, usage-based paid tiers for active MCP servers, and potential enterprise contracts for larger software companies with dedicated MCP products. Specific pricing beyond the free tier is not disclosed publicly.

## Competitive Landscape

The direct competitive landscape for MCP analytics and evals is nascent because the category itself is less than two years old. General-purpose observability tools (Datadog, New Relic, Honeycomb) can capture API-level data from MCP servers but do not understand the semantic layer — what the user was asking the agent to do, what the agent was reasoning about, whether the workflow succeeded from the user's perspective. LLM observability platforms (LangSmith from LangChain, Arize Phoenix, Braintrust) capture chain-of-thought reasoning traces and can evaluate LLM outputs, but are not specifically designed for the MCP interaction paradigm. Specific MCP analytics tools are beginning to emerge, but no dominant player has established itself. The risk is that Anthropic, OpenAI, or the major AI clients build native analytics infrastructure for MCP builders within their developer platforms, which would commoditize the core analytics layer.

## Expansion Path

From MCP analytics and evals, the natural expansion is to become the "agent experience" (AX) infrastructure platform — the full stack of tools needed to build, monitor, improve, and monetize software products that are distributed through AI agents rather than traditional UIs. This includes agent-native analytics, agent-native lifecycle marketing (equivalent to what tools like Intercom or Mixpanel do for web users but adapted for agent interactions), and customer support for agent-native products. The company's own description in the YC profile articulates this vision: "the foundational infrastructure for the Agent Experience, powering agent-native revenue, lifecycle marketing, and customer support for the next generation of software." If the MCP ecosystem reaches the scale that mobile apps reached in 2012-2015, the infrastructure layer opportunity is substantial.

## What Is Missing from Public Data

There is no public information on revenue, customer count, or funding beyond YC participation. The specific analytics data model — exactly what Armature captures about a user session and how it is structured — is not documented publicly. The pricing structure beyond the free tier is not disclosed. Whether the eval infrastructure supports all major agent harnesses in practice or only specific ones is not clear from public information. The technical mechanism by which Armature captures session data from inside a Claude or ChatGPT client — without requiring changes to the AI client itself — is not explained on the website, which raises a question about technical feasibility and implementation complexity for MCP builders.

## Founder Interview Questions

1. How does Armature actually capture session data from inside a Claude or ChatGPT session — do you require MCP server owners to instrument their tool implementations, or is there a different integration mechanism?
2. The MCP ecosystem is moving fast — Anthropic and OpenAI are both actively developing their agent platforms. What is your plan if either company builds native session analytics into their MCP developer tools, effectively commoditizing your analytics layer?
3. You describe three product layers — analytics, evals, and autonomous remediation. Which one is generating the most traction and usage today, and which one do you think has the highest willingness to pay?
4. Your free tier caps at 1,000 credits — what is a credit, exactly, and what does a typical MCP server with meaningful usage consume per month?
5. What does your current customer base look like — are these solo developers building weekend MCP projects, engineering teams at mid-size SaaS companies, or something else?
6. The ex-Palantir and Joko backgrounds are relevant — how are you using those networks for early customer acquisition, and have any of those prior relationships produced paying customers?
7. LangSmith, Arize, and Braintrust already exist as LLM observability platforms — why would an MCP builder choose Armature over adapting one of those tools for their use case?
8. If MCP distribution becomes a major revenue channel for software companies — as significant as mobile apps were for consumer software — what does the infrastructure platform look like in 3 years, and who are the incumbent vendors you would be displacing?
9. You mention enabling internal coding agents to autonomously fix MCP products based on eval data — have any customers actually used this feature to ship a fix without human review, and what did that look like?
10. Given you are three people and three months old (founding date of 2026), what is the 12-month milestone that tells you this is working, and what would cause you to significantly pivot the product thesis?
