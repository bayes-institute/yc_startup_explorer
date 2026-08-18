# OpenReplay (Asayer) — VC Analyst Investment Memo

**YC Batch:** S19 | **Location:** New York City, NY | **Category:** Developer Tools, SaaS, Open Source
**Team:** 11 | **Founded:** 2018 | **Website:** https://www.openreplay.com
**Data Confidence:** Medium — established company with clear product positioning, public $4.7M funding from TechCrunch coverage (2022), open-source presence on GitHub, enterprise customers named on website (Mercedes, Asus, LG, Zscaler, Tekion); limited recent news

---

## Industry Reality and Underlying Pain

Every engineering and product team building a web or mobile application faces a fundamental visibility problem: when something goes wrong — a user cannot complete a checkout, a form fails silently, a performance issue causes abandonment — the team has no direct window into what the user actually experienced. Error logs tell you that a JavaScript exception occurred; they do not tell you that the user had clicked a particular sequence of buttons in an unusual order, or that the network request failed on a slow connection at a specific moment in a multi-step flow. Reproducing bugs from text-based logs is one of the most time-consuming and frustrating activities in software development — engineers spend hours setting up conditions that may or may not replicate the original failure.

Session replay tools solve this by recording every user interaction — mouse movements, clicks, scroll behavior, form entries, network requests, JavaScript errors, and performance metrics — and playing them back as a synchronized video-like experience. This gives engineers the ability to watch, from the user's point of view, exactly what happened before an error, during a slow load, or at the moment of drop-off. Product managers use the same data to understand behavioral patterns, funnel drop-offs, and feature engagement through heatmaps and journey analytics. Customer support teams use live session replay to co-browse with users struggling in real time. The market for these capabilities — led commercially by FullStory and LogRocket — has proven substantial, with FullStory reaching a $1.8B valuation and LogRocket raising $71M.

The pain point OpenReplay targets is a specific sub-problem within this market: data privacy and cost control. Commercial session replay tools send all recorded user interaction data to the vendor's cloud infrastructure. For companies in regulated industries (healthcare, financial services, government) or companies operating under GDPR and similar data protection regimes, sending user session data to a third-party cloud is either prohibited, legally risky, or requires complex contractual arrangements that slow procurement. Additionally, at scale, commercial session replay tools become expensive — pricing is typically based on sessions per month, and high-traffic applications can face significant per-session costs.

## Why This Problem Deserves a Company Now

OpenReplay's positioning as an open-source, self-hosted alternative addresses a structural market gap that has persisted since the category emerged. Privacy regulations have intensified — GDPR enforcement has grown more aggressive, US states have enacted their own data protection laws, and enterprise security teams have become increasingly restrictive about where user data is permitted to travel. Simultaneously, cloud infrastructure costs have declined to the point where self-hosting a sophisticated observability tool is operationally viable for engineering teams that previously would have defaulted to managed SaaS. The open-source model also aligns with the cultural preference of developer-led buying organizations, where a tool that can be evaluated freely and whose code can be inspected builds trust faster than a proprietary black box.

The category itself continues to expand. As AI-driven product development accelerates iteration cycles, the demand for behavioral analytics and debugging tools grows proportionally. More complex web applications with more user flows mean more bugs, more edge cases, and more need for session replay as a debugging primitive.

## What Customers Did Before

Before OpenReplay, teams with strict data sovereignty requirements faced an unpleasant trilemma. They could accept the privacy risk of commercial tools and manage it contractually, which many regulated businesses could not do. They could build their own session recording infrastructure from scratch — an enormous engineering investment that few companies could justify. Or they could simply go without session replay, relying instead on error monitoring tools like Sentry, which capture stack traces but cannot reconstruct the user experience that led to the error. The absence of session replay is not costless: engineering teams routinely spend hours or days attempting to reproduce bugs that would be immediately obvious with a session recording, and support teams without co-browse capability face longer resolution times and higher escalation rates.

LogRocket and FullStory had no self-hosted offering, creating a clean gap in the market. Teams that wanted the capabilities these tools provided but could not send data to an external cloud had no viable commercial option. OpenReplay filled that gap with an open-source codebase that engineering teams could deploy in their own infrastructure.

## Product Mechanics

OpenReplay captures user sessions via a JavaScript tracker installed in the web application, recording DOM mutations, user events, network requests, console logs, and performance metrics into a compressed, privacy-aware format. The recorded sessions are stored in the company's own infrastructure — typically on AWS, GCP, or Azure in the customer's own account — and replayed through OpenReplay's interface as a synchronized multi-layer view: the visual replay of what the user saw alongside a timeline of network requests, JavaScript errors, and performance metrics.

Beyond raw session replay, OpenReplay has built a full product analytics suite: funnel analysis to track drop-offs across multi-step flows, user journey mapping, trends analysis, heatmaps for click and scroll behavior, and web analytics. The platform also includes a live co-browse feature, allowing support agents to join an active user session in real time for assisted support without requiring the user to install anything. The developer debugging experience is specifically highlighted as a strength — the ability to replay a bug from a user session and see exactly what happened at the code level, treating session replay as a debugger rather than just a behavioral analytics tool. This developer-first positioning differentiates OpenReplay from FullStory, which is more product-and-design focused. Customers visible on the website include Mercedes, Asus, LG, Zscaler, and Tekion — notable enterprise names that suggest the self-hosting pitch resonates with large, security-conscious organizations.

## Key Wedge and Differentiation

The open-source, self-hosted model is both the wedge and the moat. It creates a fundamentally different trust relationship with customers: the code is auditable, the data never leaves their infrastructure, and there is no vendor lock-in risk around sensitive behavioral data. This is a structural advantage over FullStory and LogRocket that cannot be easily replicated — adding a self-hosted option to a commercial SaaS product designed around multi-tenant cloud infrastructure is a significant re-architecture, not a feature release. The community that builds around an open-source project also creates organic distribution: developers who discover and deploy OpenReplay in one company carry the familiarity to future roles, creating a compounding referral network.

The developer-focused positioning — using session replay as a debugging tool, not just a product analytics tool — also differentiates from FullStory's more product-and-marketing-team oriented market positioning. OpenReplay enters through engineering teams rather than product or marketing, which can be advantageous in organizations where engineering controls the tool selection.

## Customer Profile

The primary buyer is the VP of Engineering or Head of Product at a company with non-trivial web traffic and a genuine data sovereignty constraint — either a regulated industry (finance, healthcare, government) or a privacy-conscious engineering culture operating under GDPR. The user is a mix of engineers (debugging), product managers (analytics and funnels), and customer support agents (co-browse). The evaluation process is developer-led: deploy the self-hosted instance, run the tracker on a staging environment, inspect the recorded sessions. The open-source nature means the evaluation cycle can start without a sales conversation, which compresses the discovery phase dramatically compared to commercial alternatives.

## Business Model and Pricing

OpenReplay's business model is open-core: the core session replay and analytics capabilities are open-source and self-hostable for free, with a commercial cloud-hosted offering and likely enterprise features (access controls, SSO, SLA-backed support, professional services for deployment) available on paid tiers (inferred from standard open-core patterns). The $4.7M raised in 2022 suggests a managed cloud offering exists alongside the self-hosted version, providing a SaaS revenue stream from companies that want the privacy benefits of self-hosting managed by someone else. Pricing for the cloud product is not publicly disclosed. With 11 people and a 2022 funding round, the company appears to be in a sustainable but slow-growth phase rather than a hypergrowth trajectory, suggesting ARR in the low millions (inferred).

## Competitive Landscape

The direct commercial competitors are FullStory (valued at $1.8B at peak) and LogRocket (raised $71M). Both are cloud-only and have not launched self-hosted options. Hotjar occupies the lower end of the market with heatmaps and basic session recording but lacks the engineering-grade debugging features. Microsoft Clarity is a free, cloud-based session replay tool that has gained traction at the low end, though it also raises data sharing concerns. PostHog is a directly comparable open-source product analytics platform that includes session replay and self-hosting; it has raised significantly more funding and has broader product analytics capabilities, making it the most direct threat to OpenReplay's positioning. Datadog and New Relic have APM and observability capabilities but do not offer session replay at the user experience layer.

## Expansion Path

The natural expansion is into AI-powered analysis of session data — using LLMs to summarize sessions, automatically identify unusual user behavior patterns, or generate natural language bug reports from session recordings. OpenReplay's website references a "Summary AI" capability in its feature set, suggesting this work is underway. Expanding enterprise features — more granular access control, compliance reporting, enterprise SSO, audit logs — would enable larger deals at regulated institutions. Expanding from web to mobile session replay would extend the addressable market significantly, as mobile debugging has the same fundamental problem that session replay solves.

## What Is Missing from Public Data

Revenue and growth metrics are not public. The number of cloud-hosted (paying) customers versus self-hosted (free) deployments is unknown, making it difficult to assess the monetization efficiency of the open-source distribution. No funding has been disclosed since the 2022 $4.7M round, leaving the current financial situation unclear. The competitive response from PostHog — which has similar open-source positioning and significantly more capital — is not addressed in public materials. The founder's background beyond "CEO of OpenReplay" is sparse in public profiles.

## Founder Interview Questions

1. PostHog has emerged as a well-funded open-source competitor with session replay included — how do you differentiate from them specifically, and have you seen them in competitive sales situations?
2. What is the current revenue split between cloud-hosted customers and self-hosted enterprise support contracts, and which is growing faster?
3. You raised $4.7M in 2022 — what is your current runway, burn, and ARR, and have you raised or are you planning to raise additional capital?
4. The enterprise names on your website (Mercedes, Zscaler, LG) suggest large-company traction — what does a typical enterprise deal look like in terms of ACV, sales cycle length, and champion profile?
5. Microsoft Clarity is free and cloud-hosted — how do you address the objection from companies that are not yet concerned enough about privacy to pay for a self-hosted solution?
6. Your developer-first positioning is a key differentiator from FullStory, but PLG motion depends on developers being willing to self-host and maintain infrastructure. What is your median time-to-value for a new self-hosted deployment?
7. What percentage of open-source deployments convert to paid plans, and what triggers that conversion?
8. Session replay data is extremely sensitive — it can capture form inputs, PII, and payment information. How do you handle data scrubbing and what happens when a customer's tracker accidentally records sensitive fields?
9. You have 11 people — what roles are represented, and where are the gaps that additional capital would fill?
10. What would it take for you to be acquired, and have you had any inbound interest from observability or product analytics platforms?
