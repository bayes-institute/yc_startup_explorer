# Baserun — VC Analyst Investment Memo

**YC Batch:** S23 | **Location:** San Francisco, CA | **Category:** LLM Observability / AI Developer Tools / AIOps
**Team:** 2 | **Founded:** 2023 | **Website:** https://baserun.ai
**Data Confidence:** Low — the live website returned minimal content (a navigation shell only); content was retrieved from a Wayback Machine snapshot dated September 2024, suggesting the site may have been taken down, significantly changed, or the company may be in stealth or transition. The company is listed as Active on YC, but the single founder listed (Effy Zhang) and sparse public footprint raise questions about current operational status.

---

## Industry Reality and Underlying Pain

The productionization of LLM-powered features has created a new and acute pain that did not exist before 2022: how do you know if your AI is working? Traditional software testing assumes deterministic outputs — given the same input, the code produces the same output every time. LLMs violate this assumption fundamentally. A prompt that produces a correct, well-structured response ninety-five times will produce a hallucinated, malformatted, or off-topic response on the ninety-sixth call, and there is no unit test that catches this. Engineering teams that shipped their first LLM features discovered quickly that they had no instrumentation to tell them when a model started degrading, when a prompt change broke downstream behavior, or which subset of user inputs was systematically producing poor outputs.

The monitoring gap is compounded by cost and latency dimensions. Unlike a deterministic API call where cost is fixed and latency is predictable, LLM calls vary in cost with prompt length and output tokens, and latency can spike dramatically with model load or context window size. An application that behaves well in testing can blow through its LLM budget in production when users send longer inputs than anticipated, and the engineering team will not notice until the cloud bill arrives or users complain about timeouts. Observability tools designed for traditional services — Datadog, New Relic, Sentry — instrument infrastructure and exceptions but cannot see inside a model call to assess whether the response was correct.

The evaluation problem is a third dimension of the pain. How does an engineering team know if a prompt change is better or worse than the previous version? For traditional code, you run a test suite. For LLM prompts, you need a dataset of representative inputs and a way to grade outputs — which requires either human review (slow and expensive) or an automated evaluator (which is itself an LLM, introducing a second layer of uncertainty). Most teams in 2023 were doing this evaluation manually in spreadsheets, which scaled to perhaps dozens of test cases before becoming impractical.

Baserun's original proposition was to be the testing and observability layer that addresses these three problems simultaneously — monitoring production LLM calls for cost, latency, and quality signals; providing a structured evaluation framework for prompt changes; and enabling collaboration between engineers and non-technical product experts who could define what good outputs look like without writing code.

## Why This Problem Deserves a Company Now

The LLM observability problem emerged rapidly because of the acceleration of LLM feature development starting in late 2022. By mid-2023, when Baserun was founded and entered YC, engineering teams at hundreds of companies were shipping GPT-4-powered features into production for the first time and discovering that their existing monitoring and testing practices were inadequate. The demand signal was real and urgent. The question was whether a small team could build fast enough and differentiate clearly enough to establish a position before well-capitalized competitors converged on the same space.

The market timing argument has a shadow side: the LLM tooling space attracted an enormous amount of venture capital and founder attention between 2023 and 2025, creating intense competitive pressure. Every major AI infrastructure company — Weights & Biases, Datadog, Sentry — identified LLM observability as a strategic extension of their existing products. Specialized competitors including LangSmith, Langfuse, Helicone, Arize, and Honeyhive launched in the same window. The timing that created the opportunity also created the crowding.

## What Customers Did Before

Engineering teams building LLM features in 2023 had no adequate tooling. The dominant practice was logging raw LLM inputs and outputs to a database or log store — usually Datadog or an S3 bucket — and then manually sampling those logs when a user complaint came in. This approach caught severe failures (the model returning an error or producing gibberish) but missed subtle degradation: responses that were plausible-sounding but factually wrong, responses that were technically correct but missed the user's intent, or responses that were inconsistent across similar queries.

Prompt engineering iteration was equally primitive. A developer would modify a system prompt, deploy it, and wait to see if user satisfaction metrics improved over the following week. There was no way to run the new prompt against a representative set of historical inputs before deploying, and there was no record of which prompt version produced which outcomes. Version control for prompts was typically a comment in the code, and the institutional memory of why a particular prompt worked lived in the heads of whoever had iterated on it most recently.

## Product Mechanics

Based on the YC launch description and available public materials, Baserun provided three core capabilities. First, a tracing and logging layer that captured full LLM call details — inputs, outputs, token counts, latency, model version, cost — and made them searchable and filterable in a collaborative interface. Engineers and product managers can see exactly what the model was asked and what it responded across all production calls, filtered by user segment, feature, or time range.

Second, an evaluation framework that allowed teams to define test cases — input examples with expected outputs or grading rubrics — and run those evaluations systematically when prompt changes were made. The evaluation runs could be automated in CI/CD pipelines, creating a gate before deployment similar to a traditional test suite. Third, a collaboration layer allowed non-engineers (product managers, QA specialists, domain experts) to contribute to evaluation by reviewing flagged outputs and providing ground-truth labels that improved the automated evaluator.

The current live website is sparse enough — essentially a navigation shell — that it is unclear whether the product is still actively developed, has been significantly repositioned, or has been wound down. The Wayback Machine snapshot from September 2024 describes a collaborative platform that enables engineers and product experts to build, monitor, and improve their AI, which is consistent with the YC description but provides no additional product detail.

## Key Wedge and Differentiation

The differentiation thesis in mid-2023 was the combination of tracing plus evaluation in a single platform with a collaboration-first design that included non-engineers. Most competing tools at the time were either pure logging/tracing solutions or standalone evaluation frameworks. Bundling both with a UI accessible to product managers was a meaningful UX differentiation even if not a technical moat.

The open-source and developer community angle — Baserun has a GitHub organization — suggests an attempt to build adoption through the open-source developer channel before converting to a commercial product, a pattern that worked well for Langfuse and was attempted by several competitors. Whether this resulted in meaningful community traction before the commercial product needed to scale is unclear from available data.

## Customer Profile

The target customer in 2023 was an engineering team at a growth-stage technology company that had shipped its first LLM-powered feature into production and was experiencing the monitoring gap firsthand. The ideal customer would have a dedicated AI engineer or small team, a product generating real LLM call volume, and enough organizational sophistication to recognize that ad-hoc log sampling was insufficient. This profile overlaps heavily with the customers that LangSmith, Langfuse, and Helicone were simultaneously targeting, which is the core competitive problem.

## Business Model and Pricing

No pricing is publicly available. The most common model in this category is usage-based with a freemium entry point: free for low volumes of logged traces, paid tiers based on trace volume, retention period, and advanced features like automated evaluation or team collaboration. This model allows developers to self-serve initially and convert to paid as their LLM usage scales.

## Competitive Landscape

The LLM observability and evaluation market has become one of the most competitive niches in AI tooling. Direct competitors include LangSmith (from LangChain, deeply integrated with the dominant LLM orchestration framework), Langfuse (open-source with strong community adoption), Helicone (focused on proxy-based logging), Arize AI (enterprise-focused observability with a strong evaluation product), Honeyhive (evaluation-focused), and Weights and Biases Weave (from a company with an existing ML practitioner user base). Datadog and New Relic have both added LLM monitoring features. In a category this crowded, a two-person team without a clearly documented differentiation faces a very difficult path.

## Expansion Path

The natural expansion for an observability platform is deeper integration with the development workflow: IDE plugins, pre-commit hooks for prompt evaluation, integration with deployment pipelines, and alerting systems that notify teams of quality regressions in real time. Beyond the developer tool layer, moving toward automated remediation — where the platform not only identifies a quality regression but suggests a prompt fix based on historical successful patterns — would be a meaningful product evolution. The data asset built from aggregated evaluation results across many customers would be a proprietary signal that could power such recommendations.

## What Is Missing from Public Data

Almost all commercially relevant information is absent. The sparse website and Wayback Machine sourcing raise serious questions about whether the company is currently operating as described, has pivoted to a different product, has wound down, or has been acqui-hired. Only one founder is listed on the YC profile (Effy Zhang) despite the team size showing two. No revenue figures, customer references, or product screenshots are publicly available. This memo carries the lowest data confidence of the five companies reviewed, and any investment evaluation would require direct founder engagement to establish basic facts about the company's current state.

## Founder Interview Questions

1. The live website returns very little content and the available snapshot is from September 2024 — what is the current state of the product and company, and is Baserun still operating as described in the YC profile?
2. The LLM observability space became intensely competitive within months of your founding. Where did you find customers who chose Baserun specifically, and what was the differentiator that drove those decisions?
3. Your YC launch title mentions shipping LLM features with confidence — what is the single metric that best captures the value customers realized from using Baserun, and can you give a specific example?
4. The team is listed as two people but only one founder (Effy Zhang) appears in the YC profile. Who is the second team member, and what is the founding team composition?
5. Langfuse grew rapidly on the back of open-source adoption. Baserun has a GitHub organization — what was the strategy around open source, and did it generate meaningful developer community traction?
6. LangSmith has a significant distribution advantage through LangChain's dominant position in LLM orchestration. How did you acquire customers who were primarily using LangChain, and did the LangSmith integration disadvantage ever directly cost you a deal?
7. What is the current ARR, and how has the growth trajectory looked from founding to today? Has growth accelerated or decelerated as the market became more crowded?
8. Evaluation is technically hard — how do you handle evaluation for domains where there is no clear ground truth (creative tasks, open-ended responses) as opposed to fact-checking tasks where correctness is binary?
9. Several competitors in this space have raised significant rounds: Arize raised over 38 million, Langfuse closed a round, and Weights and Biases has hundreds of millions. What is Baserun's fundraising history, and what is the plan for competing with better-capitalized players?
10. If you could go back to July 2023 and change one decision about the product or go-to-market strategy, what would it be?
