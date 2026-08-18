# Vendo — Investment Memo

**Batch:** YC S26 | **Stage:** Early | **Team:** 2 | **Location:** San Francisco | **Founded:** 2026

---

## 1. Industry Reality and Underlying Pain

Every B2B SaaS product that achieves meaningful adoption faces the same structural trap: the feature backlog grows faster than engineering can drain it. This is not a prioritization failure — it is a mathematical inevitability. An enterprise product with 500 accounts each having slightly different workflows will generate thousands of feature requests, most of which are perfectly reasonable but address the needs of one or two customers. The product team must choose between saying no (risking churn), building a generalized abstraction (takes months and satisfies no one precisely), maintaining per-customer forks (engineering nightmare), or selling professional services (destroys margins).

The underlying pain is that business software is inherently general but work is inherently specific. Two companies can use the same CRM, project management tool, or ERP for nominally the same job and still need fundamentally different views, automation rules, approval flows, and integrations. Today's SaaS products address this through settings pages, custom fields, APIs, and low-code builders — all of which help at the margins but fail the long tail of needs that require actual application logic, not just configuration.

---

## 2. Why This Problem Deserves a Company Now

The enabling condition is the maturation of large language models as general-purpose code generators and API agents. For the first time, it is technically feasible to embed an agent inside a product that can understand a user's intent expressed in plain language, decompose it into a sequence of API calls against the host product, generate a custom UI surface to display the result, and persist the resulting automation — all without human engineering involvement. This was not viable two years ago. The models were not reliable enough, the tooling for structured tool-call agents was too immature, and the sandboxing infrastructure needed to run generated code safely in a production environment did not exist in a productizable form.

The second enabling condition is the emergence of open-source agent frameworks (AI SDK, Mastra) that give SaaS engineering teams a composable primitives layer they can extend. Vendo's architecture takes advantage of this: rather than asking teams to rip out their existing AI stack, it layers on top of it, which reduces the adoption barrier dramatically.

The category is forming right now. The companies that establish early adoption among SaaS builders will capture the integration surface area — the data, the API relationships, the theme systems — that makes switching expensive.

---

## 3. What Customers Did Before

SaaS companies addressed the feature-backlog problem through a combination of approaches. Settings pages and configuration options work for anticipated variations but are useless for unanticipated ones — every new toggle adds complexity for customers who never needed it. Per-customer forks and feature flags are manageable at 10 customers and a maintenance nightmare at 1,000. Professional services converts software margins to services margins and requires hiring headcount proportional to revenue. APIs and webhooks shift the work to the customer's engineering team — useful for accounts with technical resources but excluding the majority who do not. Low-code and no-code builders like Zapier and Retool require the customer to understand technical concepts, run outside the host product's UI and security perimeter, and cannot take actions on behalf of the user inside the product itself. Most commonly, the answer is simply waiting: the request goes on the roadmap and usually stays there.

None of these approaches solve the core problem: allowing a non-technical customer to get exactly what they need from a product without waiting for the product team to build it.

---

## 4. Product Mechanics

Vendo is an open-source, self-hostable agent layer that SaaS companies embed in their product. The installation flow is deliberately minimal: npm install @vendoai/vendo, then npx vendo login, then npx vendo init. The init command scans the host application, extracts its OpenAPI operations, tRPC procedures, server actions, and host routes into risk-labeled tools, and proposes the integration wiring as diffs for the team to approve.

Once embedded, end users of the SaaS product gain access to an in-product agent that can: generate views on demand (the agent composes reports from the host's own components and API, rendered in the product's own brand and theme, saved and reusable); modify the UI in place (users hover a component, describe a change, and apply it directly — persistent, not a one-time answer in a chat window); build standing automations (described in plain language, translated into a standing job that fires on a cron, a product event, or a webhook, with all tool calls gated by an approval surface); and operate as the signed-in user (every action executes against the host product's API as the current user, meaning the host's existing authorization model is the authorization model).

The safety architecture is notable: an append-only audit log, approval cards that show real arguments before execution, grants that expire if the underlying tool's shape changes, and a sandboxed UI surface that cannot make outbound calls on its own. Vendo Cloud adds hosted infrastructure — multi-party sharing, publishing, org-level overlays, metered inference — for teams that prefer not to run their own Postgres, sandbox account, and model key.

---

## 5. Key Wedge and Differentiation

The primary wedge is the inside-the-product architecture. Unlike external low-code tools or chatbots bolted on the side, Vendo renders generated UI using the host product's own component library, themes, and token system. From the end user's perspective, customizations look and behave like part of the product — they did not arrive from a third-party widget. This is a meaningful UX differentiator that matters for both user adoption and the security posture enterprise buyers require.

The open-source distribution model is a deliberate wedge against closed competitors. Developers can inspect, trust, and modify the code. Apache-2.0 licensing means there is no vendor lock-in on the self-hosted path, which removes the procurement objection that often blocks adoption of new infrastructure in conservative engineering teams. The flip side is Vendo Cloud, which is the monetization vehicle — the bring-your-own path costs zero, but the hosted managed services have metered pricing.

The existing API as the authorization boundary design is architecturally elegant and eliminates the security objection that would otherwise block enterprise adoption: the agent cannot escalate privileges, exfiltrate data to an external system, or perform actions the human user is not entitled to perform.

---

## 6. Customer Profile

Primary buyers are engineering and product leadership at B2B SaaS companies with meaningful customer bases — typically Series A through Series C companies that have accumulated a large backlog of per-customer feature requests and are feeling the organizational pain of trying to address them. Ideal customers have an existing REST or tRPC API (required for Vendo to extract tools), a component library or design system (required for brand-consistent generated UI), at least 50 to 100 enterprise accounts generating diverse feature requests, and an internal AI or agent investment already underway or planned.

Secondary buyers are platform teams at larger enterprises who want to give internal teams the ability to extend internal tooling without requiring central engineering involvement.

The developer is the initial adopter — Vendo's marketing and documentation are clearly written for the engineering audience. But the economic buyer is the product or growth leader who owns the feature request backlog problem.

---

## 7. Business Model and Pricing

Vendo's pricing is usage-based: pay for what you use, with a free tier (five dollars of usage per month) and paid plans that include varying usage volumes at four published rates. Every meter has a bring-your-own path that costs zero, meaning companies can adopt Vendo purely self-hosted with no recurring cost, then graduate to Vendo Cloud features as their needs grow.

The revenue model is a classic open-source SaaS progression: the free or self-hosted tier drives adoption and developer trust; Vendo Cloud captures revenue from teams that value convenience, multi-party collaboration, and managed infrastructure. Potential upsell vectors include per-seat licensing for end users who access customized views and automations, enterprise contracts with SLAs and SSO, and potentially a marketplace for published customizations that teams share within or across organizations.

At two people, current revenue is almost certainly pre-scale. The key financial question is how quickly Vendo can grow the developer base to drive Cloud conversion.

---

## 8. Competitive Landscape

Retool, Appsmith, and Budibase are low-code builders that live outside the host product. They require technical users, do not inherit the host's auth model or component library, and address a slightly different buyer (internal tools teams rather than end users of a SaaS product). Zapier and Make are automation layers that wire products together but cannot take in-product actions or generate UI. Intercom and Zendesk AI features offer chat-based AI that answers questions but does not build lasting artifacts or execute actions inside the product. OpenAI and Anthropic custom GPTs and Plugins are external, not embedded — cannot inherit the host product's theme, auth, or component library. Dust and Relevance AI are B2B agent platforms that sit alongside products rather than inside them — a different architectural model with different tradeoffs.

Vendo's most direct competition is the internal build decision. If it is easier to build a custom agent from scratch than to integrate Vendo, the product fails. The single-command install and the vendo doctor verification loop are direct responses to this risk.

---

## 9. Expansion Path

Near-term: Grow the developer community around the open-source core, drive Vendo Cloud adoption through usage-based growth, and develop 3 to 5 reference customers with published case studies demonstrating clear business outcomes — reduced churn from backlog frustration, reduced professional services spend.

Medium-term: Build a publishing and sharing ecosystem — a marketplace where verified customizations (views, automations, UI modifications) can be shared within an organization or across Vendo's customer base. This creates a network effect: the more organizations use Vendo, the more useful published customizations accumulate, increasing the value of being on the platform.

Long-term: As AI agents become standard infrastructure in enterprise software, Vendo could evolve from a customization layer into a broader agent orchestration platform — managing multi-step, cross-product workflows that span the tools a team uses. The embedded position inside multiple SaaS products gives Vendo a privileged position to coordinate across them.

---

## 10. What Is Missing from Public Data

The company was founded in 2026 and launched with YC S26 — there is essentially no public revenue or traction data available. The team of two raises the question of go-to-market and customer success capacity — who handles sales conversations and integration support for new customers? It is unclear how many production integrations exist today and what the depth of those deployments is. The bring-your-own path that costs zero creates an adoption ramp with no monetization — the conversion rate from self-hosted to Vendo Cloud is the key metric that determines the business's viability, and it is unknown. How Vendo handles LLM costs and whether those costs are passed through or absorbed is not fully detailed. The competitive response from incumbent platforms (Intercom, HubSpot, Salesforce) as they add native AI customization features is a real risk not addressed in public materials. Founder Yousef Helal and Nour Zahzah previously worked together on in-store AI shopping assistants for retailers — what happened to that company and what they learned from it is important context not publicly available.

---

## 11. Founder Interview Questions

1. You and Yousef both previously built in-store AI shopping assistants for retailers — what specifically did you learn from that experience that shaped the architecture and go-to-market of Vendo?

2. The bring-your-own-everything pricing means early adopters can use Vendo at zero cost indefinitely — what is your conversion thesis for moving self-hosted customers to Vendo Cloud, and what does that funnel look like today?

3. The biggest competitive risk is that SaaS engineering teams decide to build their own agent layer using AI SDK or a similar framework — what is your measured time-to-production for a team integrating Vendo versus building from scratch, and where does Vendo win?

4. Security and compliance teams at enterprise SaaS customers will scrutinize an agent that can execute actions on behalf of users — walk me through the toughest security objection you have encountered and how you resolved it?

5. The open-source Apache-2.0 model drives adoption but the monetization depends on Vendo Cloud — how are you thinking about the line between what is free and what is paid, and have you tested where the conversion moment happens?

6. What does a successful Vendo deployment look like six months after installation — what metrics do you look at to know it is working, and what does a customer who churns look like?

7. You mention that generated UI renders inside the host product's own component library and theme — how deep does that actually go in practice, and what happens when a customer's component library is poorly documented or inconsistently structured?

8. With two people, how are you handling the sales motion — is this entirely inbound developer-led, or are you doing outbound to product and engineering leadership at target SaaS companies?

9. What is the unit economics of a turn on Vendo Cloud — what does it cost you in infrastructure and model inference to serve a typical user interaction, and what do you charge for it?

10. Where do you think this goes in three years — is Vendo the infrastructure layer that every SaaS product embeds, the customization platform for a specific vertical, or something else entirely, and what would cause the trajectory to deviate from your current plan?
