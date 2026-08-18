# Raindrop -- VC Investment Memo

**Batch:** W24 | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 9 | **Founded:** 2023
**Website:** https://raindrop.ai | **YC Partner:** Diana Hu
**Founders:** Zubin Koticha (CEO), Alexis Gauba, Ben Hylak

---

## 1. Industry Reality and Underlying Pain

The deployment of AI agents -- autonomous software systems that use large language models to plan,
reason, and execute multi-step tasks -- has accelerated dramatically since 2023. Agentic
applications are being built across every industry: AI agents that write and execute code, research
and summarize information, process documents, conduct customer support conversations, manage
workflows, and operate within complex multi-agent pipelines. The number of engineers building
production AI agents has grown from a small specialized community to tens of thousands of
developers at companies of every size.

The central operational problem is that AI agents fail silently, unexpectedly, and in ways that
are qualitatively different from conventional software failures. A traditional software bug either
crashes the application or produces a deterministic wrong output. An AI agent failure is typically
probabilistic and subtle: the agent completes its task but produces a subtly incorrect result,
misinterprets an ambiguous instruction, takes an off-policy action that is not obviously wrong,
or regresses on a capability after a model update or prompt change. These silent failures are
often invisible until a user complains, a downstream system breaks, or -- in production settings
where agents handle consequential tasks -- the error causes real harm.

The problem is compounded by the non-deterministic nature of LLM-based systems. Unlike
deterministic software where a test suite can exhaustively verify behavior, LLM agents produce
different outputs across runs. The space of possible failure modes is not enumerable in advance.
And the failure rate can change suddenly when the underlying model is updated by the provider,
when the agent's prompt is modified, or when the distribution of user inputs shifts.

---

## 2. Why This Problem Deserves a Company Now

The market timing for Raindrop is exceptionally well aligned. The inflection in AI agent adoption
-- particularly the rapid growth of agentic frameworks (LangChain, CrewAI, Autogen, Claude's
tool-use API) and the emergence of coding agents (Claude Code, Cursor, Devin) -- happened in
2023-2025. This is the same window in which Raindrop was founded and went through YC (W24). The
company was positioned in the monitoring and observability layer precisely as AI agents became a
mainstream engineering practice.

The analogy to Sentry is load-bearing. Sentry became a category-defining company precisely
because as web applications grew complex and deployed at scale, the need for structured error
tracking became obvious and urgent. The same dynamic is unfolding in AI agents: as agentic
systems proliferate in production, the cost of silent failures at scale makes purpose-built
monitoring not merely useful but operationally necessary.

The second timing factor is the emergence of AI coding agents (Claude Code, Cursor, Devin) as
primary tools for software development. These tools create a new surface area: the development
workflow itself is now an agent that can be instrumented and debugged. Raindrop's Workshop
product -- which integrates with coding agents to provide live trace streaming and AI-written
evals -- is capturing exactly this use case at the moment when it becomes broadly relevant.

---

## 3. What Customers Did Before

Before purpose-built AI agent monitoring tools like Raindrop, engineering teams relied on:

- **LLM provider logs:** OpenAI, Anthropic, and other providers offer basic logging of API calls
  and responses. These logs capture inputs and outputs but do not provide structured trace
  analysis, anomaly detection, or alert routing.
- **Generic APM tools (Datadog, New Relic, Grafana):** Application performance monitoring tools
  can track latency, error rates, and throughput for AI agent systems but were not designed for
  the semantics of agentic behavior -- they cannot detect that an agent gave a correct-format
  but factually wrong answer, or that it skipped a required step in a multi-step workflow.
- **LangSmith (LangChain's tracing tool):** Observability tied to a specific agent framework.
  Useful within that ecosystem but not portable across frameworks or optimized for production
  anomaly detection.
- **Custom internal tooling:** Engineering teams with sufficient resources build their own
  monitoring dashboards, alerting scripts, and evaluation frameworks. Expensive to build and
  maintain, and typically lacking sophisticated anomaly detection.
- **Manual log review:** Most commonly, engineers simply read raw logs when something seems wrong,
  which scales to approximately zero at any meaningful agent deployment size.

---

## 4. Product Mechanics

Raindrop operates across two complementary product surfaces:

**Production Monitoring (Raindrop core -- "Sentry for AI Agents"):**
The platform integrates with AI agent deployments in production via SDK or API. It collects
traces -- the full sequence of LLM calls, tool invocations, inputs, outputs, and decision points
within an agent's execution -- and analyzes these traces in real time. Raindrop surfaces
anomalies: patterns in agent behavior that deviate from a defined baseline or that match known
failure signatures. When an anomaly is detected (agent taking an unexpected path, producing
outputs that diverge from prior distributions, failing to complete expected steps), Raindrop sends
an alert with a direct link to the specific trace and conversation, allowing the engineer to
inspect the failure within seconds rather than hunting through raw logs.

The platform also supports curating datasets from real user interactions -- identifying high-value
examples of correct and incorrect agent behavior that can be used to build evaluation sets and
fine-tune models, closing the loop from production monitoring to model improvement.

**Workshop (local development and eval tooling):**
Raindrop's Workshop is a free, open-source, locally-runnable development tool that provides live
streaming traces of agent execution during development. Every token generated, every tool call
made, and every decision point is streamed to a local UI at localhost in real time -- giving
engineers a debugger-like view into their agent's thought process.

Workshop integrates with AI coding agents (Claude Code, Cursor, Devin, Codex, OpenCode) so that
the coding agent can read traces, identify failures, write evaluation tests (evals), run the agent
against those evals, and iteratively fix the code until all evals pass -- a self-healing
development loop. The install is a single curl command; the tool is local and free.

---

## 5. Key Wedge and Differentiation

Raindrop's primary wedge is the quality and specificity of its anomaly detection for agentic
systems. Generic monitoring tools can alert on API error rates or latency spikes; Raindrop's
differentiation is in detecting the semantically meaningful failures that generic tools miss --
cases where the agent's API call succeeded and the response latency was normal, but the agent's
behavior was wrong in a way that matters to the user.

The second wedge is the developer-led growth motion enabled by Workshop. By releasing Workshop as
a free, open-source local tool with a one-line install, Raindrop is seeding adoption among
engineers at the stage where habits form -- during development. Engineers who build a habit of
running Workshop during agent development are natural prospects for the production monitoring
product. This is a classic open-core / product-led growth (PLG) motion applied to developer tools.

The third wedge is founder credibility. Zubin Koticha, Alexis Gauba, and Ben Hylak are a
genuinely credible team: Koticha and Gauba built Opyn (DeFi options platform acquired by
Coinbase with $15B+ volume -- a high-complexity, mission-critical financial infrastructure
product); Hylak spent four years on the Apple Human Interface team building visionOS. This is a
founding team with demonstrated experience building infrastructure products that require
reliability, observability, and trust.

---

## 6. Customer Profile

Raindrop's target customer is an engineering team deploying AI agents in production:

- **AI-native startups:** Companies whose core product is an AI agent (AI customer support, AI
  coding tools, AI research tools, etc.) where agent failures directly affect product quality.
- **Enterprise teams with AI agent deployments:** Engineering teams at larger companies that have
  deployed agents within internal workflows (document processing, code review, customer service
  automation) and need visibility into production agent behavior.
- **Developers building on agentic frameworks:** Engineers using LangChain, CrewAI, Autogen, or
  directly on LLM APIs who need a structured debugging and monitoring layer.

The buyer is an AI engineer or engineering manager responsible for agent reliability in production.
At smaller companies, this is often the CTO. Workshop is used by individual engineers in their
personal workflow; the production monitoring product is typically a team-level purchase.

Testimonials in public materials include engineers at Budibase, Julius, LiveKit, Quora, and
founders at companies like Anagram, Dosu, and Firstloop -- suggesting traction with both startups
and engineers at mid-size technical companies.

---

## 7. Business Model and Pricing

Raindrop's pricing is not publicly disclosed.

**Workshop** is free and open-source -- a customer acquisition investment rather than a revenue
line.

**Production monitoring** is likely priced on a usage-based or seat-based SaaS model. Comparable
tools in the developer observability space (Sentry, Datadog) price on a combination of event
volume, data retention, and seat count. For AI agent monitoring specifically, pricing might be
structured around the number of agent traces processed per month, the number of production agents
monitored, or a flat team subscription.

The open-source Workshop product creates a "land" motion that converts to paid production
monitoring -- a well-understood PLG playbook in the developer tools category. The key question is
conversion rate from Workshop users to paying production monitoring customers.

---

## 8. Competitive Landscape

**LangSmith (LangChain):** The most widely deployed LLM tracing tool, deeply integrated with the
LangChain framework. Has broad adoption among teams using LangChain, but is framework-specific
and does not offer the semantic anomaly detection or alert routing that Raindrop emphasizes.

**Weights & Biases (Weave):** W&B extended its ML experiment tracking platform into LLM and agent
tracing via the Weave product. Strong brand in the ML engineering community and an existing
installed base, but primarily positioned for model development teams rather than production
application monitoring.

**Arize AI / Phoenix:** Focused on LLM observability, evaluation, and safety monitoring.
Well-funded (Arize has raised tens of millions). More oriented toward enterprise ML teams than
toward the individual AI engineer building agents.

**Helicone, Braintrust, Honeyhive:** A cluster of earlier-stage companies offering combinations
of LLM call logging, eval frameworks, and trace analysis. Less differentiated than Raindrop's
production anomaly detection positioning.

**OpenTelemetry and generic observability:** The open-source observability community has begun
building AI-specific instrumentation on top of OpenTelemetry. If this becomes the standard
instrumentation layer, the risk is that generic observability tools (Datadog, Grafana, Honeycomb)
add AI agent analysis capabilities on top, commoditizing the trace collection layer.

Raindrop's differentiation: production anomaly detection rather than just trace logging, the
Workshop open-source developer tool as an acquisition funnel, and founder credibility.

---

## 9. Expansion Path

**Depth within existing customers:** As customers' agent deployments grow in complexity -- more
agents, more user interactions, more consequential use cases -- their monitoring needs deepen.
Raindrop can expand ACV by adding data retention, advanced anomaly detection, dataset curation
for fine-tuning, and team collaboration features.

**Eval infrastructure as a platform:** The Workshop product demonstrates a capability that is
distinct from monitoring -- automated eval writing and execution. A full eval platform (building,
running, and managing evaluation suites for AI agents) is a large adjacent product category.

**Enterprise and regulated industries:** Financial services, healthcare, and legal are beginning
to deploy AI agents in contexts where agent failure has compliance and liability implications.
These industries will require audit-grade monitoring and comprehensive tracing -- a use case that
commands premium pricing and creates deep switching costs.

**Data flywheel:** As Raindrop processes traces across a large and growing customer base, it
accumulates a dataset of AI agent failures and anomaly patterns that no other company has at
scale. This dataset can be used to improve anomaly detection models and potentially to publish
safety research that establishes Raindrop as the authoritative voice on AI agent reliability.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No ARR, MRR, or paying customer count is publicly disclosed.
  The WSJ feature in December 2025 suggests material traction, but the scale is unknown.
- **Workshop conversion metrics:** The open-source Workshop has generated visible community
  enthusiasm. The conversion rate from Workshop users to paid production monitoring customers
  is the key metric for the PLG thesis, and it is not public.
- **Product evolution:** The company has launched multiple distinct products (Dawn analytics,
  the core Sentry-for-AI-agents product, Raindrop Deep Search, and Workshop). The current
  product focus and how these products relate to each other is not fully clear from public materials.
- **Retention and churn:** In early-stage developer tools, churn can be high if the product
  doesn't embed deeply into engineering workflows.
- **Competitive win/loss vs. LangSmith:** LangSmith is the most widely deployed tracing tool for
  LLM applications. How Raindrop positions against LangSmith in competitive evaluations is a
  key diligence question.

---

## 11. Founder Interview Questions

1. Walk me through the current product in concrete terms: what does a customer who has been live
   on Raindrop for six months actually use every day -- what alert did they receive yesterday,
   what did they click on, and what action did they take?

2. What is the current ARR and month-over-month growth rate, and how many distinct paying teams
   are on the production monitoring product (separate from Workshop users)?

3. LangSmith is the default tracing tool for teams using LangChain, and it is free for most use
   cases. When a team evaluates Raindrop against LangSmith, what is the decisive reason they
   choose Raindrop and pay for it?

4. The three founders bring impressive but non-traditional backgrounds for a developer monitoring
   tool -- DeFi infrastructure and Apple HCI rather than DevOps or observability. How has the team
   navigated the domain learning curve in observability?

5. Workshop has generated genuine community enthusiasm. What is the current Workshop install base,
   and what percentage of Workshop users have converted to paying production monitoring customers?

6. The Raindrop YC launch history shows three distinct products: Dawn (analytics for AI products),
   the core Sentry-for-AI-agents product, and Raindrop Deep Search. How did the product evolve
   across these iterations, and what specifically did you learn that caused each pivot?

7. Datadog and other enterprise observability platforms are investing in AI agent monitoring
   capabilities. If Datadog ships a competitive AI agent monitoring feature in 18 months, what is
   Raindrop's defensible position with existing and new customers?

8. What is the most common silent failure mode you currently detect in production that customers
   would have otherwise missed entirely -- walk me through a specific example?

9. The self-healing eval loop in Workshop is a compelling demo. What percentage of Workshop users
   actually complete a full eval write-run-fix cycle, and what is the conversion from completing
   that loop to becoming an engaged ongoing user?

10. Where does Raindrop want to be in three years: a focused production monitoring product, a full
    observability platform (traces + evals + dataset curation + fine-tuning feedback loops), or
    something else -- and how does that ambition shape hiring and product investment priorities?
