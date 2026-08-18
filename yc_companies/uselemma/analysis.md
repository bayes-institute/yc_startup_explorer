# Investment Memo: Lemma (uselemma)

**Batch:** YC Fall 2025 (F25)
**Stage:** Pre-seed (very early)
**Headquarters:** San Francisco, CA
**Analyst Date:** August 2026

---

## 1. Executive Summary

Lemma is a production monitoring platform for AI agents that detects semantic failures -- situations where an agent appears to complete a task successfully but actually failed in ways that traditional observability tools cannot detect. While tools like Datadog or Sentry catch crashes and errors, Lemma catches the agent that confidently gave the wrong answer, silently skipped a required step, or produced output that looked correct but was not. Lemma integrates with LangGraph, OpenAI Agents SDK, and Vercel AI to record every trace, surface issues before users complain, identify root causes, and enable continuous improvement. The company is very early (founded 2025, 2-person team, F25 YC) but addresses a problem that will become critical as AI agents move from demos to production.

**Verdict:** Early but strategically well-positioned. The semantic failure problem is real and currently unsolved. The market is forming fast as AI agent adoption grows. YC partner Nicolas Dessaigne (Algolia co-founder) provides strong technical infrastructure mentorship. The bet is on the founding team's ability to own the monitoring layer before LangSmith, Datadog, or cloud providers claim it.

---

## 2. Company and Product Overview

Lemma provides a production monitoring and reliability platform for AI agents. Core capabilities include:

- **Trace recording:** Every agent execution is captured as a structured trace, including spans for individual steps, LLM generations, tool calls, retrievals, and errors. Supports LangGraph (Python and TypeScript), OpenAI Agents SDK (Python and TypeScript), and Vercel AI.
- **Semantic failure detection:** Lemma scans traces to surface issues that are not visible in standard metrics -- agents that looked like they worked but did not. This is the key differentiator vs. conventional APM tools.
- **Root cause analysis:** When a failure is detected, Lemma surfaces the specific span, generation, or tool call that caused the issue without requiring manual log diving.
- **Continuous improvement:** Over time, Lemma aggregates failure patterns to help teams understand where their agents systematically underperform and prioritize improvements.

The platform is developer-oriented with simple SDK integration: 2-3 lines of code to add Lemma tracing to an existing LangGraph or OpenAI Agents SDK implementation.

---

## 3. Problem

AI agents are moving into production at companies of all sizes, but the tooling for monitoring their reliability is primitive. Conventional observability tools (Datadog, Sentry, New Relic) catch application crashes, latency and throughput degradation, and infrastructure failures. They do not catch agents that confidently answered incorrectly, successfully called a tool but used the wrong parameters, completed their workflow but skipped a required step, or produced semantically wrong output that passed all downstream validation.

These are semantic failures -- the agent's behavior was technically correct at the infrastructure level but wrong at the application level. As AI agents handle customer support, code review, financial analysis, medical triage, and other high-stakes tasks, undetected semantic failures cause real harm. Without visibility into semantic failures, teams cannot identify root causes or improve their agents systematically.

---

## 4. Solution and Technology

Lemma's approach has three layers:

- **Instrumentation:** SDK-level trace collection that captures every event in an agent execution (LLM call inputs/outputs, tool call inputs/outputs, graph node transitions, errors). Minimal developer friction -- a few lines of code, no architectural changes.
- **Semantic analysis:** Lemma analyzes trace content (not just structure) to detect when outputs diverge from expected patterns, when steps are skipped, when tool calls produce unexpected results, or when the chain of reasoning contains anomalies.
- **Alerting and root cause attribution:** When a semantic failure is detected, Lemma surfaces the specific span that caused it and provides actionable context for fixing it.

The SDK design shows care: both TypeScript and Python are supported natively for each framework integration. Privacy controls are built in (recordInputs: false / recordOutputs: false to capture structure without payload content). The system handles multi-turn conversations via thread ID grouping.

---

## 5. Market Opportunity

The market for AI agent monitoring is nascent but growing rapidly. The number of companies deploying AI agents in production has grown dramatically in 2024-2025, driven by the release of capable agentic frameworks (LangGraph, OpenAI Agents SDK, CrewAI). The AI developer tools market is currently estimated at $5-10B and growing rapidly.

The more specific opportunity is in the emerging AI reliability category. As AI agents take on higher-stakes tasks, the cost of undetected failures increases. The analogy is APM (application performance monitoring) for traditional software: a market that grew from zero to $5B+ as software became critical infrastructure. AI agent monitoring is at the same inflection point.

Lemma's current integrations (LangGraph, OpenAI Agents SDK, Vercel AI) cover the majority of the AI agent development ecosystem today, giving the company immediate access to a large base of potential customers.

---

## 6. Business Model and Monetization

The monetization model is not yet explicitly defined in public materials, but the natural model for infrastructure monitoring is usage-based pricing (per trace recorded, per agent run monitored, or per seat), a freemium tier for small teams or limited trace volume, and enterprise custom pricing for large organizations with compliance requirements (data residency, audit logs, SSO).

The comparable is Datadog ($25B market cap) or Sentry ($3B valuation): developer tools that start with a generous free tier, capture developers, and expand into enterprise through team-level and org-level contracts.

Lemma's advantage is that switching costs accrue quickly: once a team's agent traces are in Lemma, the historical data and failure patterns are the source of truth for their reliability engineering. Migrating to a competitor means losing that history.

---

## 7. Traction and Key Metrics

- Team size: 2 (founders only)
- Founded: 2025
- YC: Fall 2025 cohort; group partner Nicolas Dessaigne (co-founder of Algolia)
- Integrations: LangGraph (Python, TypeScript), OpenAI Agents SDK (Python, TypeScript), Vercel AI
- Platform: Live at platform.uselemma.ai
- SDK packages: @uselemma/tracing (npm), uselemma-tracing (PyPI)
- Open job postings: 0

Very early -- this is effectively a Day 1 company from an investor perspective. No public revenue or customer figures. The product is live with working integrations, which is meaningful validation at this stage.

---

## 8. Team

**Jerry Zhang (Co-Founder):** Background from USC. Focus on reliability platform for AI agents. Active on X (@zjearbear).

**Cole Gawin (Co-Founder):** Background from USC. Describes himself as developing the next generation of intelligent systems. Active on X (@colegawin_).

The team is young (both from USC, founded the company fresh out of school or in early career). The relevant question is whether they have the technical depth to build sophisticated semantic failure detection and the enterprise sales skills to close deals. The YC network and Nicolas Dessaigne's mentorship (Algolia experience with developer tool GTM) partially mitigate the experience gap.

The team's biggest asset is timing: they are building the right product at the right moment. Their biggest risk is whether they can build sufficient enterprise credibility before better-funded or more experienced competitors (LangSmith, Datadog) claim the market.

---

## 9. Competitive Landscape

**LangSmith (LangChain):** The most direct competitor. LangSmith provides tracing, debugging, and evaluation for LangChain/LangGraph applications. It has significant adoption by virtue of LangChain's market position. However, LangSmith is deeply integrated with LangChain and less framework-agnostic than Lemma.

**Datadog, Dynatrace, New Relic:** Traditional APM vendors beginning to add LLM observability features. They have enterprise relationships and sales teams but are late to the specific semantic failure detection problem.

**Weights and Biases, Arize, Evidently:** ML observability platforms focused on model evaluation and drift detection, primarily for offline analysis rather than real-time production monitoring.

**Braintrust, Langfuse, Helicone:** Specialized LLM evaluation and tracing platforms. Langfuse is open-source and gaining traction. Direct competitors on trace recording; Lemma's differentiation is semantic failure detection.

**OpenAI, Anthropic (native tooling):** Model providers building observability into their platforms. Lemma's advantage is framework-agnosticism -- it works across providers and models.

Lemma's differentiation is the focus on semantic failures rather than just infrastructure metrics. If they can build a compelling semantic analysis engine that actually detects meaningful failures (not just any deviation), they create a category that existing tools cannot easily replicate.

---

## 10. Key Risks and Mitigations

**Market timing (High):** The market for AI agent monitoring exists but is not yet mature. Enterprise buyers are just beginning to ask for it. Mitigation: The growth rate of AI agent deployment in 2025-2026 suggests the market will mature quickly.

**LangSmith and LangChain competition (High):** LangSmith has a massive head start and deep integration with the dominant agent framework. Mitigation: Lemma's framework-agnosticism (LangGraph + OpenAI Agents + Vercel AI) makes it the multi-framework option.

**Team experience gap (High):** Two recent graduates against well-funded, experienced teams. Mitigation: YC credential and timing advantage; Nicolas Dessaigne's mentorship on developer tool GTM.

**Semantic failure definition (Medium):** Semantic failures is an evocative term but requires precise definition and implementation to be trustworthy. Mitigation: This is the core product problem and the team needs to demonstrate convincing answers with real customer use cases.

**Datadog entering the market (Medium):** If Datadog acquires a competitor or builds LLM-specific semantic monitoring, they can leverage enterprise relationships to displace Lemma. Mitigation: First-mover advantage, developer-first adoption strategy, and switching costs from historical trace data.

---

## 11. Investment Verdict

Lemma is a very early bet on an important problem. The semantic failure detection problem is real, unsolved, and will become more critical as AI agents handle higher-stakes tasks. The integration portfolio (LangGraph, OpenAI Agents SDK, Vercel AI) covers the most important agent frameworks in the market today. The YC pedigree and Nicolas Dessaigne's mentorship add credibility.

The primary risks are team experience, the competitive threat from LangSmith, and the challenge of precisely defining and detecting semantic failures in a way that enterprise customers trust. The company needs to move fast: the window of opportunity before LangSmith expands, Datadog acquires, or a better-funded competitor enters is likely 12-18 months.

**Conditions for investment:** 3-5 paying enterprise customers with documented semantic failure catches (proof the product works in production); a precise, testable definition of semantic failure with quantified precision and recall; evidence of week-over-week user growth in the developer community.

---

## 10 Founder Questions

1. **Semantic failure definition:** Give me a concrete example of a semantic failure that Lemma detected that Datadog or LangSmith would have missed. Walk me through exactly how you detected it.

2. **False positive rate:** How often does Lemma flag something as a semantic failure when the agent actually performed correctly? What is your precision/recall on your current customer base?

3. **LangSmith differentiation:** Many of your target customers already have LangSmith. Why would they add Lemma? Is this a replacement or a complement?

4. **Enterprise customers:** Do you have any paying customers today? If so, what do they pay, what is their use case, and how did you acquire them?

5. **Technical depth:** The semantic analysis layer is the hardest part to build. What is the actual technical approach? Is it rule-based, another LLM-as-judge, statistical anomaly detection, or something else?

6. **Framework expansion:** Beyond LangGraph, OpenAI Agents SDK, and Vercel AI, which frameworks are next? What is the roadmap for CrewAI, AutoGPT, and other agent frameworks?

7. **Data privacy and storage:** Where do trace data and semantic analysis results live? How do you handle enterprise customers who cannot send agent payloads to a third-party SaaS?

8. **Pricing model:** What does the pricing look like today, and what is your hypothesis for long-term unit economics? What would a 100-engineer team paying for Lemma look like in terms of ACV?

9. **Competition awareness:** Have any of your early customers told you they evaluated LangSmith, Datadog, or Langfuse before choosing Lemma? What were the deciding factors?

10. **Team expansion:** With two founders and no open job postings, how are you thinking about the first hire? What is the highest-leverage addition to the team right now -- sales, engineering, or something else?
