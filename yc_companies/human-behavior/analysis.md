# Human Behavior -- VC Investment Memo

**Batch:** P25 | **Status:** Active | **Founded:** 2025 | **Team:** 3 | **Location:** San Francisco, CA
**Tagline:** Understand your users beyond the numbers
**Website:** https://www.humanbehavior.co
**Funding:** $5M from YC and General Catalyst

---

## 1. Industry Reality and Underlying Pain

Product analytics -- understanding how users actually use a software product -- is a foundational function of every technology company. The category is dominated by a mature generation of tools: Mixpanel, Amplitude, Heap, and PostHog on the event tracking side; FullStory, Hotjar, and LogRocket on the session replay side. These tools were built around a fundamental paradigm: developers instrument code to emit discrete events, and analytics tools aggregate these events into funnels, cohorts, and retention curves.

This paradigm has a structural limitation that has never been solved. Event tracking requires anticipating what you want to measure before you know what to measure. If a product manager decides in retrospect that she wants to understand why users churned after reaching Step 3 of onboarding -- but nobody instrumented that specific behavior -- she has no data. Every analysis requires retroactive instrumentation, re-deployment, and a waiting period for data to accumulate. The average product team has hundreds of uninstrumented behaviors at any given time.

Session replay tools exist precisely because event data is insufficient -- watching recordings of user sessions reveals what users actually did, not just the events developers thought to track. But session replay in its current form is a human-review bottleneck. FullStory and Hotjar generate thousands of session recordings per day. Someone must watch them. Product managers and UX researchers manually sample recordings, spending hours to surface insights that may or may not be statistically meaningful. The tool generates data; humans are the analysis engine. This does not scale.

The underlying pain: product teams make consequential decisions about what to build, fix, and optimize with incomplete and biased data, because the cost of comprehensive behavioral analysis exceeds the team's bandwidth.

---

## 2. Why This Problem Deserves a Company Now

The session replay problem has existed since FullStory was founded in 2012. Why is Human Behavior a viable company now?

**Vision models reached functional threshold.** Analyzing session replays at scale requires a model that can understand what a user is doing from raw screen content -- not from instrumented events, but from visual observation. GPT-4V, Claude Vision, and purpose-built vision models reached the capability level required to interpret UI states, identify friction patterns, and detect bug signatures from session video in 2023-2024.

**Inference costs collapsed.** Running vision model analysis on thousands of session recordings per day requires compute that was prohibitively expensive until 2023-2024. The cost curve in AI inference has dropped far enough that per-session analysis becomes economically viable at startup pricing levels.

**Agentic AI makes session analysis actionable.** The prior generation of session replay tools surfaces observations. Agentic AI can convert observation into action -- automatically creating a bug ticket, triggering a workflow, or adjusting an A/B test hypothesis. The loop between observation and action is now closable without human intermediation.

**The founding team has direct market knowledge.** Amogh Chaturvedi has a background in Stanford CS, Founders Fund, and UbiCloud (YC W24). The technical credibility and VC network connections are in place to execute in this specific moment.

---

## 3. What Customers Did Before

Before Human Behavior, product teams addressing the session analysis problem used:

**Event-based analytics (Mixpanel, Amplitude):** Precise quantitative data on instrumented behaviors, but requiring developer time to instrument, no retroactive coverage, and no qualitative context for why the numbers are what they are.

**Traditional session replay (FullStory, Hotjar, LogRocket):** Visual coverage of all user behavior, but analyzed manually. Product managers and researchers sample 1-5% of recordings, introducing selection bias and limiting throughput to what one person can watch in a day.

**User interviews and usability testing:** Qualitative, high-signal -- but expensive ($50-$200 per session), slow (recruiting takes weeks), and limited to a self-selected participant pool that does not represent production user behavior.

**Support ticket analysis:** Reactive -- users only report the most severe problems, missing the long tail of friction that drives silent churn.

**Heatmaps (Hotjar, Crazy Egg):** Aggregate click and scroll data -- useful for page layout optimization, but unable to capture temporal sequence or detect subtle friction in multi-step flows.

The pre-Human Behavior state: either rich data with no qualitative context (event analytics) or rich context with no scale (manual replay review).

---

## 4. Product Mechanics

Human Behavior uses vision models to watch all user web sessions -- not a sample, not instrumented events, but continuous visual observation of the complete user experience across all sessions.

**AI Session Replay:** The platform applies vision AI to session recordings to automatically classify and categorize user behavior patterns across the entire session corpus. Rather than a product manager watching 10 recordings, the AI watches all of them and surfaces the patterns that matter.

**Cruise Control (AI product analytics):** Beyond recording replay, the system runs ongoing analysis -- a swarm of AI agents monitoring user behavior in real time, surfacing anomalies, friction points, and conversion-impacting behaviors without requiring manual querying.

**SOTA Bug Detection:** The system applies state-of-the-art detection to identify bugs and error states from session behavior -- finding issues that never get reported via support tickets because users silently abandon rather than complain. This is qualitatively different from error monitoring tools like Sentry, which detect code-level errors; Human Behavior detects behavioral evidence of bugs.

**Key architectural difference from incumbents:** Human Behavior does not require instrumentation. Vision models interpret the product UI state from visual input alone, meaning coverage is complete and retroactive. Any behavior that happens on screen is observable, regardless of whether a developer added tracking code for it.

**Agentic swarm model:** The "Meet your swarm" framing describes autonomous AI agents that monitor behavior continuously and act on findings -- the vision is closer to automated analysis than to an analytics dashboard that awaits human queries.

---

## 5. Key Wedge and Differentiation

**No instrumentation required.** This is the single most defensible differentiator. Every existing analytics tool requires developer time to implement tracking code. Human Behavior's vision-model approach observes from the output (the rendered UI) rather than requiring code-level hooks. For companies with complex products and legacy codebases, this removes the most significant adoption barrier in analytics tool evaluation.

**Complete coverage vs. sampled coverage.** FullStory and Hotjar analyze a fraction of sessions due to human review bandwidth. Human Behavior's stated architecture watches all sessions with AI -- qualitatively different insight quality, especially for low-frequency high-impact behaviors.

**Bug detection via behavioral observation.** Detecting bugs from user behavior patterns rather than error codes is a genuinely novel capability. It catches the class of issues that matter most for retention: the user flow that silently fails for 2% of users in a specific browser/viewport combination, detectable in session replay but never appearing in Sentry.

**Founded at the right moment.** The P25 batch (Spring 2025) was the first batch where vision model capability, inference costs, and the product analytics pain point were simultaneously aligned. First-mover advantage in vision-native product analytics is available if they can establish the category before incumbents build the same architecture.

**$5M at seed from General Catalyst alongside YC** is a meaningful signal. General Catalyst is not a passive seed investor -- their conviction at this stage suggests an expectation of category leadership.

---

## 6. Customer Profile

**Immediate ICP:** Early-stage and growth-stage SaaS companies (Series A-C, 10-200 employees) with product teams that feel the analytics instrumentation tax acutely. Specifically:

- Companies where developers are expensive and analytics instrumentation competes with feature development for engineering time
- Products with complex, multi-step flows where event tracking misses key behavioral context (B2B SaaS onboarding, marketplace flows, multi-page checkout)
- Teams that have too much data and not enough insight from existing Mixpanel/Amplitude implementations

**Secondary ICP:** E-commerce companies where conversion optimization is high-stakes and the cost of missed behavioral insight is directly measurable in revenue.

**The "Wall of Love" framing** on the website indicates existing paying customers among early-stage founders. The claim that customers "save three hours a day" is a time savings of ~750 hours/year -- well above likely annual contract value, suggesting strong ROI for this segment.

**Enterprise:** The SOC 2 Type II in-progress signal indicates enterprise readiness is an explicit roadmap item. Enterprise product analytics teams represent the high-ACV expansion path.

---

## 7. Business Model and Pricing

**Pricing model:** A tiered subscription model with a Startups plan (monthly billing, self-serve) and custom plans for teams with specific needs. Specific pricing figures are not publicly disclosed.

**Revenue characteristics:**
- Self-serve onboarding reduces sales friction for SMB/startup tier
- Usage-based pricing is likely (session volume is the natural consumption metric, similar to how Hotjar and FullStory charge by sessions or MAUs)
- Enterprise tier follows a sales-assisted motion
- $5M raised at seed from General Catalyst and YC -- likely pre-revenue or very early revenue at time of raise (P25 = Spring 2025)

**Unit economics considerations:**
- AI inference cost per session is the primary variable COGS driver. At scale, vision model inference across millions of sessions/day could compress margins significantly unless managed aggressively.
- Historical comparison: FullStory charges approximately $300-$600/month for SMB tiers; Hotjar charges $32-$99/month. Human Behavior's AI-native differentiation likely justifies a meaningful premium over Hotjar.

---

## 8. Competitive Landscape

**Direct session replay competitors:**
- **FullStory:** The premium session replay incumbent. Enterprise-focused, SOC 2 compliant, strong UX research adoption. Has added AI features but core architecture is still event plus visual recording with manual review workflows.
- **LogRocket:** Developer-focused session replay with strong error monitoring and performance tracking integration. Raised $55M, strong in the developer tooling buyer persona.
- **Hotjar:** Volume leader in the SMB segment, extremely cheap entry point, heatmap-centric. Acquired by Contentsquare in 2021.
- **Microsoft Clarity:** Free tier offered by Microsoft -- primarily a competitive threat to Hotjar's free tier, not to Human Behavior's AI analysis layer.

**AI-native analytics competitors:**
- **Heap (now part of Contentsquare):** Auto-capture of all user interactions -- closest instrumentation-free precedent, but based on DOM event capture rather than vision models.
- **PostHog:** Open-source product analytics with session replay. Popular with developers. No vision model layer.

**Key competitive question:** Can FullStory or LogRocket build a vision model layer on top of their existing session recording infrastructure and neutralize Human Behavior's differentiation before Human Behavior reaches distribution scale? FullStory has 3,000+ customers and capital to invest. The architecture change is not trivial but is not impossible.

**Human Behavior's window:** The 12-18 months before a major incumbent ships a comparable vision model analysis feature. Speed to customer acquisition and category-defining positioning are critical in this window.

---

## 9. Expansion Path

**Near-term:**
- Ship self-serve onboarding that allows any product team to integrate with zero engineering involvement -- the instrumentation-free value prop must be matched by a zero-friction setup experience.
- Build case studies demonstrating specific measurable outcomes: company found a bug causing 12% of users to fail checkout, fixed it, increased conversion by 8%. This type of ROI story drives viral word-of-mouth in the product management community.
- Establish the bug detection capability as a defensible product surface: integrate with issue trackers (Linear, Jira, GitHub Issues) to automatically create tickets from detected behavioral anomalies.

**Medium-term:**
- Mobile session replay: Mobile apps are a separate and significant market. Vision model analysis of iOS/Android session recordings would more than double the addressable market.
- Enterprise tier with granular privacy controls, SSO, SCIM, and DPA capabilities -- the SOC 2 process being pursued is the precondition for mid-market and enterprise deals.
- Platform integrations: Bidirectional data flow with Amplitude/Mixpanel could position Human Behavior as a complement rather than a replacement -- faster to sell, less competitive resistance.

**Long-term:**
- If vision model analysis can be extended beyond the browser to any screen-based product (desktop apps, internal tools, mobile), Human Behavior becomes the universal behavioral intelligence layer for software companies.
- A/B test automation driven by behavioral insight: the platform observes friction, hypothesizes fixes, and runs tests autonomously -- closing the product optimization loop without human PM intervention.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** The company appears to have been founded in 2025. Whether they have paying customers, ARR, or are still pre-revenue is not publicly determinable.
- **AI inference cost structure:** The viability of the business model depends critically on the per-session cost of running vision model analysis. No public disclosure on model architecture, inference costs, or whether they are using proprietary models or third-party APIs.
- **Technical architecture:** Is the vision analysis running on GPT-4V, a fine-tuned smaller model, or a proprietary model? This has significant implications for cost, latency, and defensibility.
- **Privacy and data handling in practice:** Watching all user sessions requires processing highly sensitive behavioral data. How is PII handled in session recordings (form field masking, payment data exclusion)?
- **Session volume scalability:** Can the system handle enterprise-scale session volumes (hundreds of millions of sessions/month for large SaaS companies) within acceptable latency and cost parameters?
- **Actual bug detection accuracy:** "SOTA bug detection" is claimed, but precision/recall against ground truth bugs is not publicly validated.
- **Founder team composition beyond Amogh:** Three-person team, with Amogh as the named founder. Who are the other two, and what is the technical depth of the team for vision model engineering and infrastructure?

---

## 11. Founder Interview Questions

1. Vision model inference on every user session is computationally expensive -- what is your per-session inference cost today, and at what session volume does the unit economics of your business model break down, and how does your technical architecture evolve to keep margins healthy at scale?

2. FullStory and Heap already have large install bases with partial auto-capture capabilities -- when a well-funded incumbent decides to add a vision model analysis layer to their existing session replay infrastructure, what is your specific technical or data advantage that makes replication difficult in 12-18 months?

3. Your stated claim is that you watch all user web sessions -- in practice, how do you handle privacy compliance (GDPR, CCPA), specifically form field masking for passwords and payment data, and do enterprise customers require on-premise or VPC deployment options that could limit your architecture's scalability?

4. The bug detection capability is described as SOTA -- can you share a specific validated accuracy metric (precision, recall) against a labeled dataset of known bugs, and what is the false positive rate that a product team sees in practice when the system generates bug alerts?

5. You raised $5M from General Catalyst at a very early stage -- what was the specific hypothesis they invested behind, and are they expecting a Series A process within 12 months, or is this a longer runway for proving the vision model approach at scale?

6. The strongest argument against your instrumentation-free approach is that vision models interpret UI state from visual output but cannot access application state -- a user who appears to be struggling might simply be reading carefully. How do you validate that behavioral patterns identified by the vision layer represent genuine friction versus normal, intentional user behavior?

7. You are currently web-focused -- what is the technical lift required to extend vision model analysis to native mobile apps (iOS, Android), and is mobile on your roadmap within 18 months?

8. The product analytics market has a high trial-but-do-not-pay problem (Hotjar has millions of free users but much lower conversion to paid). What is your current trial-to-paid conversion rate, and what specific behavioral trigger or aha moment correlates with conversion?

9. With a team of three people, how are you balancing model development, infrastructure scaling, and customer success simultaneously, and what are the first three hires you plan to make with the $5M?

10. Your product positions as complementary to existing event-based analytics (Mixpanel, Amplitude) rather than as a replacement -- but the buyer personas and budget pools may be different. Are you actually being purchased as an addition to existing analytics spend, or are you competing for the same analytics budget line, and what does that mean for your average deal size and sales cycle length?
