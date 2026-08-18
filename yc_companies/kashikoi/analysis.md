# Kashikoi -- Investment Memo

**Batch:** Spring 2025 (P25)
**Stage:** Pre-seed / Inception
**Team:** 2
**Founder:** Aaksha Meghawat -- led Simulation and Evaluation stack at Moveworks (ServiceNow), shipping 250+ customized enterprise-ready agents to Fortune 500 and federal agencies; NSF-sponsored transformer research at CMU; shipped edge speech recognition on 1 billion+ iPhones at Apple (nominated Best Paper, Interspeech 2021)
**Product:** Simulation engine for benchmarking AI agents -- CPU-friendly world models that autonomously interview agents and generate deep behavioral assessments
**YC Partner:** Nicolas Dessaigne

---

## 1. Industry Reality and Underlying Pain

AI agents are being deployed into production enterprise environments at a pace that has outrun the tooling to evaluate them. The standard approach -- running a fixed test set of sample conversations, checking outputs against expected responses -- was adequate for classification models and simple chatbots. It is deeply inadequate for agents.

The fundamental difference: agents act. They call tools, modify records, issue instructions, and chain decisions across long interaction sequences. A static eval that checks the final answer misses whether the agent took the right path, whether it respected policy constraints mid-conversation, whether it handled adversarial or confused users appropriately, and whether it would pass in a completely fresh interaction on the same task type. A 95% pass rate on a static test set can mask systematic failures on specific workflow patterns that only appear at production volume.

The evaluation problem compounds at the enterprise level. Every enterprise AI deployment is customized: the agent operates within a specific business context, against proprietary data, with company-specific policies, integration constraints, and compliance requirements. Generic benchmarks (MMLU, HumanEval, tau-bench) tell an enterprise almost nothing about whether their specific deployment is ready for production.

Building custom evaluation infrastructure is expensive and slow. This is why most enterprise AI deployments are either dangerously under-tested or delayed by months while teams build ad hoc eval harnesses. Moveworks -- where Kashikoi's founder built exactly this infrastructure -- served as a natural laboratory for understanding the scale and cost of this problem.

---

## 2. Why This Problem Deserves a Company Now

The evaluation gap has been building for years but became acutely commercial in 2024-2025 for three reasons:

**Enterprise agents at scale**: The first wave of enterprise agents (2023 pilots) are now scaling toward production. Stakeholders who approved pilots are asking "how do we know this is reliable at 100x the volume?" That question requires evaluation infrastructure that does not yet exist as a commercial product.

**Regulatory pressure**: The EU AI Act, US Executive Order on AI, and sector-specific guidance from the OCC (banking), CMS (healthcare), and FTC (consumer protection) are all moving toward requirements for AI system testing documentation before production deployment. This converts evaluation from a nice-to-have to a compliance requirement.

**Agent complexity ceiling**: As agents get longer context windows, more tool access, and more complex instruction sets, the failure modes multiply nonlinearly. A 10-step agentic workflow has far more potential failure points than 10 independent single-step requests. Simulation-based testing -- where a synthetic user can generate thousands of variations of a scenario -- is the only scalable approach to finding rare failure modes before they reach customers.

**Founder credibility**: Aaksha Meghawat built the specific technology at Moveworks -- simulation and evaluation for enterprise agents -- that Kashikoi is commercializing. The direct operational experience with 250+ enterprise agent deployments at a tier-1 AI company is a rare founder-market fit signal.

---

## 3. What Customers Did Before

Before specialized agent evaluation platforms, enterprises testing AI agent deployments used:

- **Human red-teaming**: Hiring QA teams or domain experts to manually test agent behavior. Scales poorly; expensive; cannot cover the combinatorial space of possible user inputs and edge cases.
- **Static regression test suites**: Fixed input/output pairs checked after each model or prompt update. Catches regressions but cannot explore new failure modes and requires constant manual maintenance as the agent evolves.
- **Production shadowing**: Running the agent in "shadow mode" alongside human agents, comparing outputs without exposing failures to users. Slow to generate data; cannot test low-frequency edge cases at useful volume before going live.
- **Sampling and review**: Randomly sampling 1-5% of production interactions for manual review. Misses systematic failures that affect 3-4% of interactions -- below the sampling threshold but devastating at scale.
- **Generic benchmarks**: Running standard LLM benchmarks (MMLU, TruthfulQA) as a proxy for deployment readiness. Completely orthogonal to enterprise-specific performance requirements.

Moveworks's internal simulation stack -- which Kashikoi is commercializing -- was built precisely because none of these approaches were sufficient at the scale and customization level required for enterprise deployment.

---

## 4. Product Mechanics

Kashikoi's core technology is described as CPU-friendly world models that autonomously interview agents and generate deep behavioral assessments.

**World models**: Kashikoi generates synthetic environment models -- representations of the operational context in which an agent runs. For an enterprise support agent, this includes synthetic user profiles, simulated knowledge bases, mock tool APIs, and policy constraints. The "world" is a controlled simulation in which the agent can be run and observed.

**Autonomous interviewing**: Rather than running the agent against a fixed script, Kashikoi's simulation engine generates dynamic synthetic user interactions -- simulating the range of ways real users might phrase requests, deviate from expected conversation flows, introduce edge cases, or push against policy limits. This is similar to the user simulator in tau-bench (which uses a separate LLM to play the customer role) but applied to arbitrary enterprise workflows.

**CPU-friendly**: The claim that the world models are CPU-optimized is significant. Running LLM-based evaluation is expensive -- at scale, evaluation costs can approach or exceed production costs. A CPU-optimized simulation architecture makes continuous eval economically viable, allowing teams to run evals on every commit rather than only before release.

**Behavioral assessments**: Kashikoi generates not just pass/fail scores but behavioral assessments -- characterizations of how the agent fails, what patterns are consistent, and which edge cases are most dangerous. This is qualitatively different from a pass rate percentage and is the output that enterprise compliance and risk teams actually need.

**Origin story**: This is not a greenfield technical bet. Kashikoi is commercializing infrastructure that was built, operated, and proven at Moveworks at scale -- 250+ enterprise agents shipped to Fortune 500 and federal agencies using this evaluation framework. This de-risks the technical bet substantially.

---

## 5. Key Wedge and Differentiation

**Proven at scale**: The technology directly descends from production simulation infrastructure at Moveworks. This is not a research prototype or a novel approach to an unsolved problem -- it is an operationally validated system being brought to market.

**CPU efficiency**: If the CPU-friendly claim is accurate, it changes the economics of continuous evaluation. Competitors who rely on LLM-as-judge architectures for every evaluation run face costs that make comprehensive coverage prohibitive. A CPU-optimized world model that achieves comparable coverage at 10x lower cost is a durable cost advantage.

**Behavioral depth**: Enterprise buyers need more than a pass rate. They need to explain to compliance teams, risk committees, and regulators why the agent is safe. A system that generates behavioral assessments -- documented characterizations of failure modes and edge case coverage -- is a different product from a score generator.

**Founder as domain expert**: Aaksha Meghawat is arguably one of a handful of people globally who has built and operated enterprise agent evaluation infrastructure at true production scale. This is a rare form of domain authority that is difficult for competitors to replicate quickly.

---

## 6. Customer Profile

**Primary buyer**: AI product teams, ML platform teams, and compliance/risk functions at enterprises deploying AI agents -- particularly in regulated industries (financial services, healthcare, insurance, government) where evaluation documentation is a pre-deployment requirement.

**Company profile**: Mid-to-large enterprises (500+ employees) building or deploying custom AI agents for internal or customer-facing workflows. B2B SaaS companies building AI features that are customer-facing. AI platform vendors who need to validate agent quality before delivering to enterprise customers (analogous to Moveworks's own use case).

**Economic buyer**: VP of AI/ML, Head of AI Platform, or Head of Product for AI features. Compliance and risk teams at regulated enterprises may become co-buyers as regulatory requirements for AI testing documentation materialize.

**Expansion buyer**: Developer tools companies that want to offer eval-as-a-feature to their users, embedding Kashikoi's engine in their own platforms.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. Given the nature of the product, likely models include:

- **SaaS subscription**: Tiered by number of agents evaluated, number of eval runs per month, or number of scenarios in the world model library.
- **Usage-based**: Per-evaluation run or per-scenario, appealing to customers who want to run evals on demand without a large upfront commitment.
- **Enterprise contract**: Annual contracts for large-scale deployments with custom world model configurations and dedicated support.

The CPU-friendly architecture is relevant to pricing: if evaluation costs are low, Kashikoi can price at a markup that is still dramatically cheaper than the alternative (human red-teaming or LLM-based eval at scale), creating a clear value proposition.

The Moveworks reference case is also a pricing anchor: if Kashikoi's technology enabled 250+ agent deployments to ship faster and with higher confidence, the time-to-deployment acceleration and incident reduction have quantifiable dollar value for enterprise buyers.

---

## 8. Competitive Landscape

| Competitor | Approach | Gap vs. Kashikoi |
|---|---|---|
| Braintrust | LLM eval platform | Not agent-specific; no world model simulation |
| LangSmith (LangChain) | Trace and eval for LLM apps | Trace-focused; not simulation-based; not enterprise-specific |
| ConfidenceAI | Eval for enterprise AI | Less established; unclear on simulation depth |
| Patronus AI | LLM testing / red-teaming | NLP-focused red-teaming, not multi-step agent simulation |
| NVIDIA NeMo Guardrails | Policy enforcement | Runtime guardrails, not pre-deployment simulation |
| Internal eval teams | Bespoke test infrastructure | High cost; slow; cannot simulate at scale |
| tau-bench (Sierra Research) | Open-source benchmark | Fixed benchmark domain; not configurable for enterprise-specific workflows |

The most interesting competitive comparison is to tau-bench: Sierra Research's tau-bench is a fixed-domain benchmark. Kashikoi's claim to be configurable for arbitrary enterprise workflows is the key differentiator -- if realized, it makes Kashikoi the general-purpose agent simulation platform that tau-bench is not.

Braintrust and LangSmith have significant distribution as LLM developer tools, but they are built around evaluation of single-turn or short-sequence interactions, not the simulation of multi-step agentic workflows with dynamic user behavior.

---

## 9. Expansion Path

**Near-term**: Land 10-20 early enterprise customers, ideally in industries where evaluation documentation is either required (financial services, healthcare) or where agent failures are high-cost (operations, compliance). Use these deployments to build a library of pre-configured world model templates for common enterprise agent types.

**Medium-term**: Build an evaluation standard playbook -- a library of canonical test scenarios for common enterprise agent workflows (IT helpdesk, HR operations, finance approvals, customer support) that reduces the cost of onboarding new customers. Potentially open-source portions of this library to build developer community and attract bottom-up adoption.

**Long-term**: Position Kashikoi as the de facto evaluation standard layer for enterprise AI agents -- analogous to what SOC 2 is for security or what load testing tools are for infrastructure. Potential directions:
- Certification and compliance reporting products (generating audit-ready documentation of agent evaluation for regulatory submissions)
- Continuous monitoring in production (extending from pre-deployment eval into runtime anomaly detection)
- A marketplace of world model templates contributed by the community or by industry partners

---

## 10. What Is Missing from Public Data

- **Revenue and customers**: No disclosed customers, pilots, or revenue. Kashikoi is in very early stages -- P25 means it was in YC's Spring 2025 batch, likely launched/incorporated in early 2025.
- **Team composition**: Only one founder is listed. For a technical product of this complexity, team depth is critical -- who is doing sales, customer success, and product management alongside engineering?
- **Technical architecture details**: "CPU-friendly world models" is a high-level claim. The specific architecture (are these learned world models, rule-based simulations, hybrid systems?) is not described publicly. The accuracy and coverage of synthetic user behavior generation is unvalidated by third parties.
- **Competitive validation**: No comparison data showing Kashikoi's simulation achieves better edge case coverage or prediction accuracy than alternative approaches.
- **Moveworks IP**: Aaksha built the simulation stack at Moveworks, which is now ServiceNow. The IP ownership question -- whether the Kashikoi technology is independently developed or derived from Moveworks/ServiceNow proprietary systems -- is a material due diligence question.
- **Pricing and commercial model**: No pricing disclosed.

---

## 11. Founder Interview Questions

1. You built the Simulation and Evaluation stack at Moveworks, which is now owned by ServiceNow. Can you walk through exactly what IP and architecture Kashikoi owns independently, and what steps you took to ensure there is no overlap with Moveworks/ServiceNow's proprietary systems?

2. "CPU-friendly world models" -- explain the technical architecture. Are these learned models, rule-based simulators, or LLM-generated scenarios with CPU-optimized post-processing? What exactly runs on CPU vs. GPU?

3. At Moveworks, you shipped 250+ customized enterprise agents. Of all the ways those agents failed before your simulation infrastructure caught the problems, what failure mode was most common and most dangerous, and does Kashikoi specifically address that pattern?

4. You are a team of 2 pursuing enterprise buyers who have long procurement cycles, security review requirements, and compliance teams. What is your GTM approach -- are you doing direct enterprise sales, PLG, or partnering with AI platforms to reach their customers?

5. Braintrust, LangSmith, and other LLM eval platforms already have significant developer community distribution. What is your specific differentiator in the sales conversation against them, and have you run head-to-head comparisons?

6. Your simulation generates "deep behavioral assessments" -- can you share a concrete example of an assessment output and how an enterprise customer used it to change their deployment decision?

7. Regulatory requirements for AI testing (EU AI Act, US sector-specific guidance) could make evaluation documentation mandatory. How are you positioning Kashikoi relative to this regulatory tailwind, and are you building toward compliance reporting as a product feature?

8. What is the onboarding process to configure Kashikoi for a new enterprise workflow? How much does a customer need to invest to set up the world model and scenario library for their specific agent, and how long does it take before they get actionable evaluation results?

9. tau-bench is the leading academic benchmark for customer-service agents. How does Kashikoi compare to or relate to tau-bench in terms of scenario coverage, evaluation methodology, and configurability for non-benchmark enterprise workflows?

10. In 18 months, if Kashikoi succeeds, what does the company look like -- how many customers, what is the ARR, and what has become the primary use case that you did not anticipate when you started?
