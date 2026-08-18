# Interfere — Investment Memo

**Batch:** S25 | **Stage:** Early Growth | **Team:** 8 | **Location:** New York City, NY
**Tagline:** Give engineering, product, and design teams insight into unseen issues
**Website:** https://interfere.com

---

## 1. Industry Reality and Underlying Pain

Software observability is a crowded but still deeply unsolved space. The status quo is a patchwork of purpose-built tools: Sentry for error tracking, Datadog or New Relic for infrastructure metrics and APM, FullStory or LogRocket for session replays, PagerDuty for alerting, and GitHub for release tracking. Each tool is excellent within its domain and blind to everything outside it. The consequence is a structural fragmentation problem: when something breaks in production, an engineer must manually correlate error stack traces from Sentry with deployment events from GitHub, session data from FullStory, and infrastructure metrics from Datadog — context-switching across four or more dashboards to reconstruct what happened, to whom, when, and why.

This is a fundamentally broken workflow for two reasons. First, the mental model reconstruction is cognitively expensive and error-prone; important correlations are missed. Second, non-technical stakeholders — product managers, designers, customer success — are locked out of meaningful understanding of production issues. They depend entirely on engineers to interpret and translate, creating bottlenecks and communication friction at the exact moment that cross-functional urgency is highest.

The result: bugs are discovered by users before engineering teams, post-mortems are reconstructed rather than automatically documented, and product intuition about what is actually broken in production is almost universally worse than it should be.

---

## 2. Why This Problem Deserves a Company Now

**LLMs can now synthesize signals across heterogeneous data sources into coherent hypotheses.** The task of connecting an error event to a deployment, a user cohort, and a code change — and generating a natural language explanation of root cause — is exactly the kind of multi-step reasoning that large language models handle well. Prior attempts at correlated observability required engineers to manually query and pivot; AI-native synthesis changes the paradigm to hypothesis-first.

**The multi-persona unlock is new.** Previous observability tools were built for and by engineers. AI-generated natural language explanations are interpretable by PMs and designers without engineering mediation. This is a genuinely new capability that expands the buyer universe.

**Engineering team sizes are shrinking as AI coding tools accelerate shipping velocity.** Fewer engineers shipping faster means less bandwidth for manual debugging; the leverage of automated root cause analysis increases as a proportion of available engineering capacity.

**Consolidation pressure creates an opening.** Enterprises are pushing back on tool sprawl. A single platform that replaces Sentry plus session replay plus deployment correlation plus alert routing is a compelling procurement narrative, especially as Datadog and New Relic raise prices and expand scope.

---

## 3. What Customers Did Before

Before Interfere, detecting and diagnosing production issues required:

1. **Waiting for user reports or spike alerts** — reactive rather than proactive. By the time a ticket is filed, damage is done.
2. **Manual correlation across tools** — engineers open Sentry for the stack trace, GitHub for recent commits, FullStory for affected sessions, Datadog for the infrastructure signal. Typical time-to-root-cause: 30 minutes to several hours for non-trivial issues.
3. **Tribal knowledge dependency** — understanding which code change likely caused which symptom requires familiarity with the codebase that only senior engineers have. Junior engineers on call are particularly disadvantaged.
4. **Non-technical exclusion** — product managers and designers have no meaningful access to production issue data in real time; they learn about problems in Slack when engineers choose to communicate.
5. **Alert fatigue management** — teams receiving hundreds of daily Datadog or PagerDuty alerts learn to ignore most of them; the cognitive overhead of triage leaves real issues buried in noise.

---

## 4. Product Mechanics

Interfere installs as an SDK (described as "a handful of lines across a handful of files") with no architectural changes required. After installation:

**Detection layer:** Continuously monitors application behavior across all surfaces — frontend, backend, mobile. Detects deviations before they surface as user-reported bugs. The emphasis is on behavioral change detection rather than threshold-based alerting — "outcomes changed" rather than "error rate exceeded 5%."

**Correlation and triage:** One bug hitting a million users is one problem, not a million alerts. Interfere deduplicates across surfaces and user segments, then automatically routes to the right team owner.

**Root cause analysis:** Goes beyond logs, metrics, and traces to form hypotheses about causation. Links errors to deployments, pull requests, and code changes. Surfaces "findings" — structured summaries of what Interfere believes is causing the problem and why.

**Resolution workflow:** Suggests fixes ranging from code changes to copy or UX tweaks. Links to the codebase. Tracks resolution progress. If a fix introduces a new problem, links the two so the team iterates in one place.

**Multi-persona access:** Engineer view (technical depth, session lists, code linkages), PM view (user impact prioritization, impacted user count over time, release correlation), designer view (session replays, natural language summaries), GTM view (customer-facing impact summaries, proactive communication support). The same underlying problem is presented differently to each role.

**Collaboration:** Inline commenting, Slack/Teams integration, SAML/OIDC SSO, SCIM provisioning, custom roles — enterprise-grade features that suggest the sales motion is mid-market upward.

---

## 5. Key Wedge and Differentiation

**Unified multi-surface correlation** is the primary technical wedge. Connecting a broken password reset link (frontend error) to the specific API commit (backend) to the affected user cohort (session data) in a single view, without manual query work, is not available from any single existing tool.

**Non-engineer democratization** is the strategic wedge. By making production issues legible to PMs and designers in real time, Interfere changes the organizational dynamic around production quality — it is no longer exclusively an engineering problem. This expands the buyer universe and makes the product stickier across multiple stakeholder groups.

**Self-learning product understanding** — "It learns your product as you go, so the next problem is easier than the last" — implies a persistent semantic model of each customer's application. If Interfere builds a product-specific understanding of which components are critical, which users are high-value, and which failure modes have recurred, the switching cost grows with usage.

**Proactive detection before user reports** is the headline promise. If deliverable at scale, this flips the observability paradigm from reactive to proactive — a genuinely new product category rather than an incremental improvement on existing monitoring tools.

---

## 6. Customer Profile

**Primary buyer:** Engineering leaders (VP Engineering, CTO) at seed-to-Series B SaaS companies with 5–50 engineers, shipping frequently (continuous deployment) and spending meaningful time on debugging and incident response. The "built for teams of any size" language suggests flexibility, but enterprise features (SAML, SCIM, domain whitelisting) indicate a bias toward companies large enough to have formal security and provisioning requirements.

**Secondary buyer:** PM and design leadership who want production visibility without engineering dependency — a previously underserved persona in observability.

**Ideal customer profile:** A Series A/B SaaS company with 10–30 engineers, shipping weekly or more, using a Sentry plus Datadog plus FullStory stack, experiencing meaningful alert fatigue, and with a VP Engineering willing to replace or complement their current tooling.

**6 open job postings** suggest the company is in an active growth phase with sufficient conviction or customer demand to invest in team expansion.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. Likely model based on product characteristics:

- **Per-seat SaaS subscription:** Priced per engineer seat or per "surface" (application monitored). Enterprise observability tools typically price at $25–$75/engineer/month at the low end and much higher for enterprise tiers.
- **Usage-based component:** Event volume, session replay storage, or incident volume could drive a usage component above a base subscription.
- **Enterprise tier:** Given SAML, SCIM, and SSO support, there is clearly an enterprise pricing tier with custom contracts.

Comparable tools: Sentry's Team plan is approximately $26/developer/month; LogRocket's equivalent is approximately $99/month per seat; Datadog mid-tier is $15–$23/host/month. Interfere's unified value proposition could command premium pricing over point solutions if it genuinely replaces 2–3 tools.

---

## 8. Competitive Landscape

**Error tracking incumbents:** Sentry — the dominant player for error tracking; deeply integrated into developer workflows but single-surface (errors only) and engineer-only. Datadog — full-stack observability but primarily metrics and APM, not session-level or UX-aware.

**Session replay:** FullStory, LogRocket — excellent session capture but no error correlation or AI-generated root cause. Neither has a meaningful engineering workflow component.

**AI-native observability:** Honeycomb (observability for engineers), Elastic Observability — technically sophisticated but requiring significant configuration and query knowledge; no multi-persona design.

**Newer entrants:** Middleware (AI-powered APM), Highlight.io (open source alternative combining Sentry and FullStory on a single SDK) — more direct architectural competitors. Highlight.io in particular is the most comparable to Interfere's technical surface area.

**The critical competitive question:** What Interfere offers beyond what Sentry plus FullStory plus an AI layer would provide. The answer appears to be (1) tighter native correlation from a single install, (2) proactive detection before threshold alerts, and (3) genuine non-engineer personas — but this needs to be validated against a world where incumbents add AI layers.

---

## 9. Expansion Path

**Phase 1 (current):** Win mid-market SaaS companies replacing their Sentry plus session replay stack. Demonstrate proactive detection and multi-persona value in accounts with 10–50 engineers.

**Phase 2:** Expand upmarket to Series C+ companies and growth-stage enterprises. SAML, SCIM, and domain whitelisting are already built for this motion. Enterprise ACV on a full production observability replacement could be $100K–$500K/year.

**Phase 3:** Platform expansion — integrate with more of the engineering workflow (CI/CD, feature flags, on-call scheduling). Become the connective tissue between code shipping and production behavior, not just a monitoring tool.

**Phase 4:** Proactive resolution — from "suggests fixes" to "autonomously deploys fixes for approved issue types." The "self-healing layer of the internet" language in the founder bio points directly at this vision. An agent that detects, diagnoses, proposes, and executes a fix (with human approval) is a significantly more defensible product than a monitoring platform.

---

## 10. What Is Missing from Public Data

- **Proactive detection specificity:** "Notices when behavior or outcomes change" is a strong claim. What is the false positive rate? Alert fatigue from noisy AI detection would be worse than existing threshold-based alerting.
- **Root cause accuracy:** What percentage of Interfere's hypotheses are correct, and how does performance vary across application architectures?
- **Pricing and ARR:** Not disclosed. Given team size of 8 and S25 batch, the company likely has some paying customers; knowing the ARR and ACV would clarify the sales motion.
- **SDK performance overhead:** "No sampling and nothing to configure" and capturing "everything" raises questions about instrumentation overhead. Interfere's approach to full capture without performance impact needs technical explanation.
- **Founder background:** Luke Shiels's founder bio focuses on the company vision but is sparse on prior experience. Understanding the founder's track record — prior companies, engineering leadership experience, customer success patterns — is important for assessing execution capability.
- **Competition with Datadog/New Relic:** How enterprise IT procurement teams evaluate Interfere when they have existing Datadog or New Relic contracts is a key go-to-market question not addressed publicly.

---

## 11. Founder Interview Questions

1. The "self-healing layer of the internet" is an ambitious vision — how far is the current product from autonomous fix deployment, and what is the roadmap from "suggests fixes" to "executes approved fixes"?

2. "No sampling and nothing to configure" while capturing everything — what is the actual SDK instrumentation overhead in production, and what is the data ingestion architecture that makes full-capture affordable for customers?

3. What is your root cause hypothesis accuracy rate in production accounts, and what types of issues does Interfere handle well vs. where does it struggle (e.g., distributed systems failures, third-party API degradations, mobile-specific issues)?

4. Your false positive rate on proactive detection is critical — how often does Interfere surface a "problem" that turns out not to be one, and how are you calibrating detection sensitivity for different customer environments?

5. You have 6 open job postings with a team of 8. What roles are you prioritizing, and what does your organizational structure look like — are you primarily hiring engineers, or starting to build go-to-market capacity?

6. What is your current ARR and what does the ACV distribution look like? Are most of your customers in the $10K–$30K range (mid-market self-serve) or are you seeing enterprise contracts at $100K+?

7. Sentry is extremely deeply embedded in developer workflows — engineers add it on day one of a project and think of it as utility infrastructure. How are you displacing or complementing Sentry in accounts where it is already deeply integrated?

8. The PM and designer personas are novel for observability. In practice, how are non-engineering stakeholders actually using Interfere today — daily, weekly, or only during incidents? What does that retention look like?

9. Your competitor Highlight.io is open source and combines session replay with error monitoring on a single SDK. How do you differentiate in sales conversations where prospects are evaluating Highlight.io as a free alternative?

10. Luke, your founder bio says you are building "the self-healing layer of the internet" — can you describe what a future where this vision is fully realized looks like, and what specific capabilities you need to build in the next 18 months to credibly claim you are on that path?
