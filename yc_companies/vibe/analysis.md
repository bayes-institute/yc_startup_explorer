# Vibe — Investment Memo

**Batch:** Summer 2024 (S24) | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 2

---

## 1. Industry Reality and Underlying Pain

Software development has been a bottleneck to human productivity since it became a profession. The constraint is simple: the ability to express an idea in a form that a computer can execute requires a specialized technical skill set — programming — that takes years to acquire and that most people with valuable ideas do not possess.

The consequence is a massive idea-to-execution gap. Product managers with perfect understanding of user needs cannot build without engineers. Domain experts with deep knowledge of specific business problems cannot prototype without engineering resources. Entrepreneurs with capital, distribution, and market insight cannot test their theses without technical co-founders or development budgets. Analysts, operators, and executives who know precisely what tool would help them do their job faster cannot create it.

This gap has created the software industry as it exists: a professional service layer (engineering) that sits between ideas and their realization, with all the associated cost, coordination friction, timeline variability, and organizational complexity that entails. The global software development market exceeds 00B annually — a measure of how large the translation layer has become.

---

## 2. Why This Problem Deserves a Company Now

The thesis that software can be built through natural language conversation is not new. It has been attempted repeatedly over the past three decades with limited success. The reason to believe this moment is different is that the underlying technology has fundamentally changed:

**LLM capability step-change:** Foundation models trained on code at scale (GPT-4, Claude 3.5/3.7, Gemini) can now write syntactically correct, functionally useful code across a wide range of tasks in response to natural language prompts. This is qualitatively different from previous template-based or rule-based code generation attempts.

**Full-stack synthesis:** Modern LLMs can reason across front-end, back-end, database schema, and API integration simultaneously — producing working applications rather than isolated code snippets. The ability to hold a complex architecture in context and make coherent cross-layer decisions is new.

**Deployment abstraction:** Cloud platforms (Vercel, Railway, Render, Netlify) have sufficiently abstracted deployment that a generated application can be live on the internet within minutes without manual infrastructure configuration. The bottleneck is no longer deployment — it is code generation quality, which is what LLMs have improved.

**Demonstrated demand:** The success of Replit, Lovable (formerly GPT Engineer), Bolt.new, and Cursor has validated that there is a large, paying audience for AI-assisted development products. The question for Vibe is product differentiation in a competitive and fast-moving space.

---

## 3. What Customers Did Before

People who needed software built but could not code had three options:

1. **Hire a developer or agency:** Expensive (00-00/hour for competent developers), slow (weeks to months for initial builds), with high communication overhead to translate requirements into technical specifications. Outcome quality is variable and often misaligned with the requester's actual intent.

2. **Use no-code/low-code tools (Bubble, Webflow, Airtable, Notion, Zapier):** These tools have expanded the accessible surface area of software creation for non-developers, but they constrain users to pre-built components and templated logic. Complex custom behavior, novel interactions, and non-standard data models hit hard walls.

3. **Ask a technical colleague or co-founder to build it:** Creates dependency, priority conflicts, and often resentment. The bottleneck moves but does not disappear.

Vibe's target customer — someone with a clear idea and no technical skill — has historically been forced to either compromise their vision (use an inferior no-code tool), pay significantly for it (hire a developer), or abandon it entirely.

---

## 4. Product Mechanics

Based on public information, Vibe enables users to describe an application in natural language conversation and receive a working, deployable application in return. The workflow:

**Conversation-driven specification:** The user describes what they want to build in plain language. The system asks clarifying questions and iterates based on user responses.

**Code generation and synthesis:** Vibe generates the underlying code (likely a web application) from the specification, handling front-end rendering, backend logic, and data persistence as required.

**Iteration and refinement:** The user can describe changes, additions, or corrections in natural language, and the system modifies the application accordingly. This loop is the core product experience.

**Deployment:** The resulting application is hosted and accessible — the user ends up with a working app on the internet, not a code repository they need to deploy manually.

Public information about Vibe's specific technical architecture, framework choices, hosting infrastructure, and LLM stack is minimal. The website and tagline communicate the vision without disclosing implementation details.

---

## 5. Key Wedge and Differentiation

Vibe enters a space with multiple well-funded competitors (Lovable, Bolt.new, Cursor, Replit, Vercel's v0). The differentiation case from public data alone is thin — the product vision is shared with several competitors, and the YC S24 stage suggests early product rather than demonstrated differentiation.

The strongest potential differentiators are team-based rather than product-based at this stage:

**Founder pedigree at Stripe:** Ray Morgan and Katia Bazzi both spent substantial time at Stripe in senior engineering leadership roles. Stripe is one of the most technically demanding and product-excellent environments in the industry. This background suggests strong product intuition for developer tools, an understanding of enterprise-grade reliability and scalability requirements, and a network that gives access to early enterprise customers and technical advisors.

**Specific Stripe experience:** Ray led core payments engineering through 0B to 00B+ payment volume — a 10x scale experience. He launched Stripe Issuing (a new product line) and led enterprise readiness for Amazon-level accounts. Katia launched credit cards and banking-as-a-service at Stripe, processing B+ annually. These are not generic tech resumes — they are backgrounds in building infrastructure that non-technical operators depend on to run critical business operations.

**The "vibe coding" framing:** The term "vibe coding" (popularized by Andrej Karpathy in early 2025) has become a cultural reference point for AI-assisted development. If Vibe can own the brand association with this concept, it is a rare distribution advantage.

---

## 6. Customer Profile

**Primary customer — non-technical idea-havers:** Entrepreneurs, product managers, analysts, domain experts, business operators who have a clear application need but no ability to build it themselves. These users want a finished product, not a coding experience.

**Secondary customer — technical users seeking acceleration:** Developers who want to prototype faster or automate the scaffolding and boilerplate of building new applications. These users understand what the code does and want to shortcut the mechanical parts.

**Tertiary — small business owners:** Independent businesses that need custom internal tools (inventory tracking, client management, appointment scheduling) that off-the-shelf software does not handle precisely.

**Buyer behavior:** This segment is accustomed to the consumer SaaS model — self-serve, credit card, instant access. Sales cycles are short, but conversion requires a strong first-session experience. Retention depends entirely on whether the generated application is good enough to actually use.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The dominant model in this category is tiered subscription:

**Free tier:** Limited usage (number of apps created, hosting bandwidth, project count) to drive acquisition and demonstrate value.

**Pro tier:** Expanded capacity, custom domains, private projects — likely 5-0/month. Targets serious individual users and small teams.

**Team/Business tier:** Multi-user access, collaboration features, higher compute limits — likely 0-00/month per seat. Targets small teams and businesses.

**Enterprise:** Custom pricing for larger organizations requiring security controls, SSO, data residency, and SLA commitments.

The economics of this model are challenging: LLM API costs for code generation are non-trivial per session, and free tier usage creates significant COGS without corresponding revenue. The path to strong unit economics requires either sufficient conversion to paid (high enough to cover free tier costs) or LLM cost reduction through fine-tuning and model efficiency improvements.

---

## 8. Competitive Landscape

This is the most competitive segment among the five companies in this batch. The AI-native app building space has attracted aggressive capital and talent:

**Well-funded direct competitors:**
- **Lovable (formerly GPT Engineer):** European AI app builder, raised significant capital, reportedly strong user growth.
- **Bolt.new (StackBlitz):** Strong developer-facing product with a large existing user base through the StackBlitz WebContainers technology.
- **Replit:** Established platform with a large community, AI features deeply integrated, significant distribution advantage.
- **v0 (Vercel):** UI component generation deeply integrated with the Vercel deployment ecosystem — significant distribution advantage through the existing Vercel developer base.
- **Cursor / Windsurf:** IDE-based AI coding assistants that serve developers directly.

**The differentiation problem:** From the outside, it is difficult to identify what Vibe offers that Lovable, Bolt.new, or v0 do not. In a market this competitive with this many well-capitalized players, product differentiation must be demonstrated, not asserted.

**The moat question:** In AI-native products built on top of LLM APIs, moat comes from distribution, data flywheels (fine-tuned models), or specific application-layer differentiation. Without knowing Vibe's specific technical choices, the moat is unclear.

---

## 9. Expansion Path

**Near-term:** Achieve product-market fit with a specific user segment — rather than "everyone with an idea," focus on the segment where the gap between what LLMs can generate and what users actually need is smallest. This might be internal business tools, data visualization dashboards, or simple customer-facing web apps.

**Medium-term:** Build the collaboration and sharing layer that converts individual users into team use cases. Applications built by one person need to be shared, edited, and operated by others — this is where the product scales from personal productivity to organizational infrastructure.

**Long-term:** The end state that justifies the "making everyone a software engineer" vision is a world where the generated application is not just a prototype but a production-grade system that can handle real workloads, integrate with real data sources, and scale with real usage. Getting from "good enough demo" to "production viable for business-critical workflows" is the long arc of product development.

**Adjacent opportunity:** If Vibe can establish a large base of created applications, a marketplace for templates, components, and integrations becomes a natural expansion — similar to how Shopify's app marketplace became a meaningful part of its business.

---

## 10. What Is Missing from Public Data

- **Product differentiation:** The website is minimal ("vibe it") with no screenshots, feature list, or demo. It is difficult to assess from public data what makes Vibe's approach different from Lovable, Bolt.new, or Replit.
- **Traction metrics:** No user counts, app creation volume, revenue, or retention data are disclosed.
- **Target customer segment:** "Making everyone a software engineer" is a vision, not a target customer. Which specific persona is experiencing the clearest, most immediate value from the current product?
- **Technical architecture:** What frameworks does Vibe generate? How is hosting handled? What is the LLM stack? None of this is public.
- **Competitive positioning rationale:** With this many competitors, what is the specific bet — on model quality, on UX, on distribution, on target segment? No public positioning statement clarifies this.
- **No launches in the YC launch database:** This is an S24 company with no YC launch post, suggesting the product may still be in early or invite-only stage.

---

## 11. Founder Interview Questions

1. The AI-native app building space is crowded — Lovable, Bolt.new, Replit, v0, and others are all well-funded. What specifically does Vibe do better than any of these alternatives, and what do your earliest users say is the reason they chose you over them?

2. Your website is minimal and you have no YC launch post. What is the actual state of the product today — is it in private beta, early access, or publicly available? How many users have built something with Vibe?

3. Both you and Katia spent substantial careers at Stripe. What specifically from your Stripe experience are you applying to Vibe — is it product intuition, engineering approach, go-to-market insight, or something else?

4. What is the quality floor of a Vibe-generated application? Walk me through the most complex real-world application a user has successfully built — what did it do, how long did it take, and what was the quality of the output?

5. What is the hardest technical problem in making "anyone can build software" actually true — not just for demos and simple tools, but for applications that real businesses would depend on?

6. The "vibe coding" term has cultural momentum. Are you building on top of that term strategically, and do you own vibe.codes as a brand asset? How are you thinking about brand versus product differentiation?

7. Ray, you scaled Stripe's payments infrastructure from 0B to 00B+ in payment volume. You have a background in building software that non-technical operators depend on at enormous scale. How is that experience shaping the reliability and scalability architecture of Vibe?

8. What is your theory of the business model — specifically, how do you make the economics work given that LLM API costs per session are non-trivial? What does a sustainable unit economics profile look like, and when do you reach it?

9. There is a scenario where every major AI lab (Anthropic, OpenAI, Google) builds their own version of "natural language to app" as a first-party product. How are you building a business that is durable against that competitive pressure?

10. Who are your first 10 paying customers, what are they using Vibe to build, and what is the retention rate — do they come back and build more things after the first session?
