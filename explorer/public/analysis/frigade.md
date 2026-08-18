# Investment Memo: Frigade

**Batch:** W23 (Winter 2023)  
**Stage:** Seed / Early Growth  
**Sector:** SaaS / AI / Digital Adoption / Customer Success  
**Location:** San Francisco, CA  
**Team Size:** 4  
**Funding:** $2.7M (seed, July 2023)  
**YC Partner:** N/A (listed as null)

---

## 1. Industry Reality and Underlying Pain

SaaS products are becoming more capable and more complex simultaneously. The average enterprise uses 130+ SaaS tools, each with its own onboarding flow, feature set, and workflow. Product-led growth has made activation the critical metric: if a user does not reach their first value moment within a session or two, they churn before a sales rep ever reaches them. Yet the tooling for guiding users through products has remained fundamentally static: static product tours, help documentation written once and instantly outdated, Zendesk tickets that arrive too late, and chatbots that read docs they never actually used.

The result is a three-way failure: users get stuck and churn, support teams are overwhelmed with repetitive procedural questions, and product teams spend cycles maintaining onboarding flows that break every time the UI changes. The digital adoption platform (DAP) market has tried to address this with tools like WalkMe, Pendo, and Appcues, but these require manual flow design, ongoing maintenance, and still cannot take action on behalf of users. They explain; they do not do.

---

## 2. Why This Problem Deserves a Company Now

Two capabilities that did not exist at production quality until 2023-2024 change the calculus entirely. First, vision-capable AI agents can now observe a live UI, understand what they are looking at in context, and determine how to navigate it without being manually programmed with element selectors or flow graphs. This means the agent can learn a product by using it the way a user would, rather than by reading documentation or requiring engineers to map every UI element. Second, computer-use APIs and browser automation have matured to where an agent can actually take actions (click buttons, fill forms, navigate pages) within a live session under the user's own permissions, not in a scripted demo environment.

Frigade's specific insight is to combine these capabilities into an in-app assistant that (a) learns a product by using it autonomously, (b) can answer questions about it, (c) can walk users through workflows step-by-step on the live screen, and (d) can do tasks directly on behalf of the user. This is categorically different from any prior onboarding or digital adoption tool.

---

## 3. What Customers Did Before

Before Frigade's current iteration, product and customer success teams had four main levers. Static product tours (Appcues, Pendo, Intercom tours): required manual design for every flow, broke silently when the UI changed, provided no adaptive guidance. Help documentation (Zendesk, Confluence, Notion): useful but never read at the moment of need; required users to leave the product to find the answer. Chatbots (Intercom, Drift, Zendesk Answer Bot): read help docs but could not see the live product, take action, or guide users through multi-step workflows in real time. Human support: expensive, available only during business hours, and slower than the user's need. The combination of these tools left a persistent gap: users who were stuck inside the product, at a specific moment, with a specific question about a specific workflow, had no intelligent, contextual guidance available that could simply do the task for them.

---

## 4. Product Mechanics

Frigade Assistant operates as an in-app AI agent embedded in the customer's SaaS product. The core innovation is the learning mechanism: Frigade learns the product by actually using it (navigating the UI, understanding the workflow, identifying common user tasks) rather than by reading documentation. This means the assistant knows the current product, not a documentation snapshot that may be months out of date.

The assistant has three response modes for any user query: answer it (explain what to do), walk it (step the user through the workflow in real time on the live screen, with highlights, guided navigation, and form-filling), or do it (run a Skill to complete the task directly on behalf of the user). Skills are actions that Frigade discovered it can take by using the product, reviewed and enabled by the product team, and executed in the user's own session under their own permissions. The agent confirms before creating, changing, or deleting anything.

Suggestions are proactive nudges from the product team: instructions to the assistant delivered either as in-app nudge bubbles (triggered by URL or user properties) or as magic links (shareable URLs that auto-launch the assistant with a specific prompt). These enable CS, PMM, and PM teams to push guidance to users at the exact moment they are most likely to need it.

The product has full observability: every conversation is logged and visible in a dashboard, in Slack, or over API. Team members can rate answers and write corrective behavior without code. The assistant self-updates when the product changes.

Frigade integrates with the analytics and CRM stack (Mixpanel, PostHog, HubSpot, Segment) to ensure adoption signals are not siloed inside Frigade but feed into the broader product and growth data infrastructure.
---

## 5. Key Wedge and Differentiation

The core wedge is the claim that Frigade learns the product by using it, not by reading about it. This is the critical distinction from every competitor. WalkMe and Pendo require manual flow design and element selection. Intercom's AI reads help docs. Frigade's agent uses the product the way a user would, which means it understands the current product, can navigate after a UI redesign without any re-configuration, and can take real actions rather than just providing guidance.

The go-to-market entry point (see it running on your product, free, with just a test login and a URL) is an exceptionally strong adoption mechanic: the prospect sees the value within hours, not weeks, because Frigade spins up a working assistant on their actual product without requiring engineering resources or a lengthy implementation project.

Frigade's evolutionary product arc is notable. They started as a developer-friendly onboarding component library (2023), pivoted to a broader growth platform, then to an AI-powered digital adoption platform, and most recently to an AI agent that learns and acts. Each pivot was a move upmarket from tooling to platform to agent. This is the right direction: the TAM for an agent that drives user activation, feature adoption, and support deflection is much larger than the TAM for an onboarding component library. The W23 batch date means they have been operating and iterating for over two years, which provides meaningful data on what works in enterprise sales for this category.

The founders bring directly relevant backgrounds: Eric Brownrout (CEO) has product management experience at LinkedIn (intelligent communications platform) and Digit (AI-powered banking), plus co-founded a coaching/AI startup (Perform). Christian Mathiesen (CTO) built LinkedIn's Skills-based hiring products. Both have shipped AI-powered consumer and enterprise products at scale.

---

## 6. Customer Profile

Primary customers are B2B SaaS companies in the 50-1000 employee range that have achieved product-market fit and are now focused on activation, feature adoption, and support deflection. Specifically: companies with multi-step onboarding flows, complex feature sets that most users do not discover, high repetitive support volume on procedural questions, and CS or PMM teams who are manually writing and updating onboarding documentation. Based on the logos visible on the website (Legora, Perfect Venue, Arc), early traction spans legal tech, event management, and consumer-facing productivity tools. The ideal ICP has product depth (many features worth adopting beyond day-one basics) and sufficient support volume to make deflection economics compelling.

---

## 7. Business Model and Pricing

Frigade does not publicly list pricing in the available data. For a W23-vintage company that raised $2.7M seed, pricing has likely evolved through multiple iterations across its product pivots. The natural model for the current AI agent product is: a base subscription for the in-app assistant (priced by MAU or by seats/workspace), with add-on tiers for higher Skill limits, advanced analytics, SSO, and self-hosted/private LLM deployment. The key expansion driver is that once Frigade is embedded in a product, the value increases with usage volume (more conversations trained, better model performance, more Skill coverage), creating expansion revenue from usage-based components. Enterprise pricing for security-sensitive customers (SOC 2 Type II, GDPR, SSO) opens a higher-ACV segment. The free entry point (send a test login, see the assistant running) creates a PLG-friendly top of funnel for mid-market customers.

---

## 8. Competitive Landscape

- **WalkMe:** Enterprise DAP leader; powerful but requires significant implementation (months of professional services); rule-based flows that break with UI changes; moving to add AI but starting from a manual-first architecture; primarily large enterprise (Fortune 500).
- **Pendo:** Combines analytics with in-app guides; strong on product analytics; guidance is still manually designed; recently added AI features for guide creation; broader ICP including mid-market.
- **Appcues:** Developer-friendly onboarding flows; similar positioning to early Frigade; primarily in-app tours and surveys; no AI agent or autonomous action capability.
- **Intercom (Fin AI Agent):** Strongest in customer support and chat; AI reads help docs and can escalate to human; does not learn the live product or take actions in the user's session; positioned as support, not onboarding/adoption.
- **Chameleon:** In-app product adoption tours and surveys; no AI agent; developer-friendly.
- **Userflow, UserGuiding:** Simpler, cheaper alternatives to Appcues for onboarding flows; no AI.
- **Emerging AI agent competitors** (Stonly, Inline Manual with AI, or new entrants): The market for AI agents that learn products and act for users is nascent; Frigade has a head start but this will attract well-funded entrants as the capability becomes clear.

Frigade's sustainable differentiation: proprietary knowledge of each customer's product built from actual agent usage, combined with Skills that can take actions within that specific product. This is harder to replicate than a chatbot reading help docs or a tour builder adding an LLM.
---

## 9. Expansion Path

Phase 1: Grow the core AI assistant into a category-defining product for activation and support deflection in B2B SaaS; build a strong reference base of logos with measurable ticket deflection, activation improvement, and feature adoption metrics. Phase 2: Expand the Skills library to cover more product action types and build industry-specific Skill templates (fintech, legal tech, devtools, HR tech); deepen integrations with the analytics and CRM stack. Phase 3: Move upmarket to enterprise (WalkMe territory) with private deployment, SSO, and advanced security options; compete on the AI learning advantage (no months-long implementation project required). Phase 4: Launch an analytics-first tier for PMM and product teams who want to understand which features users need help with and which ones convert, feeding back into product roadmap decisions. Phase 5: Expand beyond the in-app assistant to the full user journey surface (email, Slack, in-product) via the magic link/Suggestions mechanism, becoming the orchestration layer for all user guidance across channels.

---

## 10. What Is Missing from Public Data

- Revenue and ACV: As a W23 company that has been operating for over two years and has raised $2.7M, what is current ARR, average contract value, and net revenue retention? These numbers would determine whether the current product iteration has found repeatable PMF.
- Churn across product pivots: Frigade has had at least four distinct product iterations (developer onboarding library, growth platform, AI support agent, AI agent that learns and acts). Customer retention through these pivots, and whether existing customers upgraded to the new AI-native product, is critical for assessing the strength of the current approach.
- The learning mechanism's technical details: How does Frigade's agent actually learn the product? Is it using computer vision plus browser automation (Playwright/Puppeteer), LLM-based UI understanding (GPT-4V or equivalent), or a proprietary model? How long does it take to learn a new product, and how does it handle complex multi-step workflows?
- Metrics on core value propositions: What is the measured ticket deflection rate for a typical customer? What is the activation improvement? These numbers would determine whether the product delivers on its promise of meaningful ROI.
- Competitive response risk: WalkMe, Pendo, and Intercom all have large engineering teams and existing customer relationships. How quickly can they replicate the AI-learns-by-using-the-product approach, and what gives Frigade a durable 12-18 month advantage?
- Team composition: With a team of 4 and two technical co-founders, who are the other two team members, and what does the sales motion look like for mid-market and enterprise customers?

---

## 11. Founder Interview Questions

1. Frigade has gone through at least four distinct product iterations since W23 (developer onboarding library, growth platform, AI support agent, AI agent that learns and acts). Walk me through each pivot decision, what you learned, and how you decided the current AI agent approach is the right one to commit to.
2. How exactly does Frigade learn a new customer product? Walk me through the technical process: how long does it take, what happens when the UI changes, and how do you handle products with gated features that require specific account states to reach?
3. Can you share specific metrics from 2-3 customers on ticket deflection rate, activation improvement, and feature adoption improvement attributable to Frigade? What does the measured ROI look like?
4. Your free entry point (send a test login, get a working assistant on your product) is a strong acquisition mechanic. What is the typical journey from that free demo to a paid contract, and what is your conversion rate and time-to-close?
5. WalkMe has the enterprise DAP market locked up with long-term contracts. Intercom has the support chat market. Where exactly is Frigade winning today, and which ICP has the fastest conversion and best retention?
6. The Skills system requires Frigade to actually use the customer's product. What happens when Frigade encounters a workflow it cannot complete autonomously, and how do customers handle Skill gaps for proprietary or complex enterprise features?
7. You raised $2.7M in July 2023. What is your current runway, and what metrics do you need to hit to raise a Series A? Are you currently raising?
8. Your co-founders both have LinkedIn backgrounds in product and engineering. How are you thinking about sales and go-to-market leadership? Do you need a VP of Sales or VP of Marketing, and what does that hiring plan look like?
9. The self-hosting option for security-sensitive customers (SOC 2, GDPR, private LLM keys) is an important enterprise unlock. What percentage of your pipeline requires self-hosting, and what does the implementation complexity look like for a customer who wants to keep everything in their own environment?
10. If you had to identify the single biggest risk to Frigade's success over the next 18 months, what would it be, and what are you doing to mitigate it?
