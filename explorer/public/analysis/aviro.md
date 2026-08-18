# Aviro — VC Analyst Investment Memo

**YC Batch:** P25 (Spring 2025) | **Location:** San Francisco, CA | **Category:** AI Infrastructure / Reinforcement Learning Training Environments
**Team:** 2 | **Founded:** 2024 | **Website:** aviro.ai
**Data Confidence:** Medium — website crawled with benchmarks page and SLA; YC description provides primary commercial context; limited product detail publicly available

---

## Industry Reality and Underlying Pain

The AI training pipeline for frontier models has a well-understood data bottleneck at a specific and increasingly important layer: post-training datasets for long-horizon tool use. Pre-training datasets — the massive corpora of text, code, and web content on which base models are trained — are abundant, well-understood, and served by dozens of data vendors. Supervised fine-tuning datasets for specific task types are also relatively abundant. The bottleneck is in the reinforcement learning (RL) post-training phase, specifically for tasks that require an agent to use tools — writing and executing code, navigating computer interfaces, querying databases, processing documents — across hundreds or thousands of steps to complete a complex, long-horizon task.

The challenge with creating training data for long-horizon tool use is fundamentally different from creating training data for short-horizon tasks. For a short task (answer this question), a human labeler can evaluate the output in seconds. For a long-horizon task (complete this 50-step coding project, using these tools, subject to these real-world constraints), a human evaluator must either trace through the entire execution — which is time-consuming and requires significant domain expertise — or evaluate only the final output (which provides poor training signal because it does not reward or penalize the intermediate steps). Creating realistic, diverse, and accurately labeled training data for these tasks at scale is genuinely hard.

The problem is urgent because the performance difference between models trained with and without high-quality long-horizon tool-use data is large and growing. Frontier labs (Anthropic, OpenAI, Google DeepMind, Meta AI) are competing on agent capability — the ability of their models to autonomously complete complex, multi-step tasks. The labs that have better post-training data for long-horizon tool use will have better agent models. Better agent models will drive commercial advantage across all enterprise AI applications. The incentive to invest in this data problem is therefore enormous.

## Why This Problem Deserves a Company Now

The RL post-training wave for frontier AI was triggered by DeepSeek's publication of its training methodology in early 2025, which demonstrated that RL post-training using reasoning traces dramatically improved model performance on complex tasks. This publication created an immediate strategic priority at every frontier lab to invest in RL post-training infrastructure and data. The demand for high-quality training environments and datasets for RL post-training increased rapidly and substantially in the first half of 2025 — precisely when Aviro was founded and entered YC Spring 2025.

The specific focus on "long horizon tool use" — tasks involving thousands of tool steps — is the right focus for the frontier labs' current competitive frontier. Models that can reliably execute 10-step coding tasks are commercially deployable. Models that can execute 1,000-step coding tasks represent a qualitative capability leap that opens entirely new categories of enterprise automation. The training data problem for 1,000-step tasks is proportionally harder than for 10-step tasks.

The partnership structure Aviro describes — research partnerships with four frontier AI labs, F500 companies, and top RL data vendors — is, if accurate, an extraordinarily strong validation of the product-market fit. The frontier labs do not form research partnerships with random startups. Forming four such partnerships with a two-person company that is less than a year old (if the P25 batch is Spring 2025 and the company was founded in 2024) suggests the product has genuine technical differentiation that the labs cannot easily replicate internally or source elsewhere.

## What Customers Did Before

Before specialized training environment providers like Aviro, frontier AI labs built their own training environments internally. This is an expensive, time-consuming process that requires significant engineering resources to maintain. Building a realistic environment for coding tasks requires maintaining code execution sandboxes, realistic dependency environments, test harness infrastructure, and grading logic that can evaluate whether a multi-step agent action sequence achieved the intended result. Building the equivalent for computer use tasks requires browser automation infrastructure, realistic web environment simulation, and evaluation logic for visual and behavioral outcomes.

The RL data vendor ecosystem that existed before Aviro was focused primarily on shorter-horizon tasks and simpler evaluation paradigms. Companies like Scale AI, Appen, and Surge AI provide human annotation services but are not specialized in creating evaluation environments for long-horizon agentic tasks. The specialized benchmarking companies that exist (SWE-bench for software engineering, GAIA for general AI assistants) provide evaluation benchmarks but not the training environments and curated datasets needed for the post-training process.

## Product Mechanics

Aviro builds training environments for long-horizon tool use tasks, focusing on coding, computer use, and knowledge work. The environments are described as involving "thousands of tool steps" — the specific framing of "thousands" rather than "dozens" or "hundreds" is meaningful, as it positions Aviro squarely at the hardest and most valuable end of the agent training problem.

The benchmarks page is the most technically informative crawled content. Aviro benchmarks measure how well frontier models handle "document-heavy workflows, grounded reasoning, and multi-step tool use inside enterprise environments." The framing of "enterprise environments" is important — the training environments are designed to simulate realistic enterprise workflows (processing a complex document pipeline, navigating an enterprise software interface, executing a multi-step data analysis) rather than idealized academic tasks. This is directly relevant to the F500 company partnerships mentioned, which likely involve creating training environments for specific enterprise use cases.

The combination of selling to frontier AI labs (who need training data and environments) and F500 companies (who may be building their own enterprise AI agents and need evaluation environments for those agents) creates two distinct customer segments with different needs and buying processes.

The SLA page confirms enterprise-grade operational commitments: 99% uptime guarantee, maintenance notifications, and customer responsibility provisions — the standard contract language for a B2B infrastructure provider serving enterprise customers.

## Key Wedge and Differentiation

The key wedge is specialization in the hardest end of the training environment problem — long-horizon tasks with thousands of steps — combined with the domain expertise to build environments that are realistic enough to produce training signal that actually transfers to real-world performance. Building a training environment that is both realistic and efficiently evaluable is a hard technical problem: realistic environments have complex, unpredictable state spaces; efficiently evaluable environments need graders that can assess whether an agent's multi-step action sequence achieved the intended result without requiring a human to review every step.

The research partnership with four frontier AI labs is the most important competitive advantage claim. If accurate, these partnerships give Aviro detailed understanding of what training data the labs actually need (not what they say they need in public), early feedback on what makes training environments effective, and a direct sales channel to the highest-value buyers in the market. Partnership relationships with frontier labs are also relationship-dependent — they are not automatically transferable to a competitor that builds a similar product.

## Customer Profile

The primary buyer segment is the post-training team at frontier AI labs (Anthropic, OpenAI, Google DeepMind, Meta AI). These teams are staffed by researchers and engineers with deep ML expertise and are responsible for the RL post-training phase of model development. They evaluate training environment vendors on: realism of the environment (does training on this environment actually improve performance on real tasks?), diversity of tasks (does the environment cover a broad enough range of scenarios to produce generalizable training signal?), and scale (can the environment support the training volume needed for a frontier model run?).

The secondary buyer segment is F500 companies building enterprise AI agents. These buyers have a different need: they want to evaluate how well a model performs on their specific enterprise workflows, which requires custom training environments built around their specific software stack and task patterns.

## Business Model and Pricing

No pricing is publicly confirmed. The most likely model for frontier lab customers is a research partnership or contract research agreement, potentially structured as a project fee for custom environment development plus a licensing fee for access to the environment at training scale. For RL data vendors (the third customer segment mentioned), the model may be more like a data licensing or revenue share arrangement. (Inference only — no public pricing information.)

## Competitive Landscape

The training data and environment space for frontier AI is served by several companies operating at different points in the complexity spectrum. Scale AI and Appen focus on human annotation for shorter-horizon tasks. Hugging Face provides datasets and evaluation tools but not specialized training environments. SWE-bench is an academic project, not a commercial environment. Scale AI's RLHF offerings cover preference labeling but not long-horizon tool-use environments.

The most direct potential competitors are other startups that have identified the long-horizon agentic training environment problem: companies like OSWorld (academic), WebArena (academic), and several stealth startups working in this space. The academic projects are free but are not designed for commercial-scale training use and lack the maintenance, diversity, and evaluation quality that a commercial provider can offer.

The incumbent risk is that the frontier labs build their own internal training environment teams and eliminate the need for an external provider. This is a real risk, but the counter-argument is that specialization and breadth — building environments across many enterprise domains and task types — is a better strategy than any single lab can achieve with an internal team focused on their own model's training needs.

## Expansion Path

The most natural expansion is from training environments to evaluation-as-a-service — providing ongoing benchmarking and capability evaluation as a service to enterprises deploying AI agents. An enterprise that has used Aviro to train its agents needs to evaluate those agents periodically as the underlying model changes, the task environment changes, and new capabilities are required. This creates a recurring revenue stream from a customer relationship that starts with a one-time training data engagement.

A second expansion is from coding and computer use tasks to other long-horizon agentic domains: scientific research workflows (literature review, hypothesis generation, experimental design), legal research workflows (document review, case analysis, contract drafting), and financial analysis workflows. Each new domain requires new environment development but leverages the same infrastructure and technical expertise.

## What Is Missing from Public Data

The frontier AI lab partnership claims are central to Aviro's value proposition but are not publicly confirmed with named partners. The total customer count and revenue are not public. The specific technical architecture of the training environments — how realism is achieved, how evaluation is automated, what the coverage of task types is — is not described publicly. The two-person team is extremely small for a company serving frontier AI labs; how they are maintaining four lab partnerships while building and scaling environments is unclear. The prior launch titles mentioned (Aviro - Continuous Upskilling for Enterprise AI Agents, Tropir: The AI that builds better AIs) suggest the company has pivoted at least once; understanding the evolution of the product thesis would be important for assessing founder-market fit stability.

## Founder Interview Questions

1. You describe research partnerships with four frontier AI labs. Can you name them, and what specifically does each partnership entail — do you have signed agreements, revenue, or are these collaboration letters of intent?

2. The YC profile describes two distinct launch titles, including one for a product called Tropir. What was Tropir, and what caused the pivot to the current focus on training environments for long-horizon tool use?

3. You are a two-person team with described partnerships with frontier AI labs and F500 companies. How are you maintaining these relationships while also building the training environments — are you outsourcing any part of the environment construction, or is everything built by the two of you?

4. Your benchmark page measures how well frontier models handle document-heavy workflows, grounded reasoning, and multi-step tool use in enterprise environments. Are these benchmarks products you sell, or internal quality assurance tools you use to validate your training environments?

5. The frontier labs you partner with have large internal research teams. What specifically prevents them from building the training environments you provide internally, and what does your environment provide that they cannot build in-house?

6. Long-horizon tasks with thousands of tool steps require automated evaluation graders that can assess intermediate actions, not just final outcomes. How do you build these graders — are they human-written rule systems, LLM-based evaluators, or something else?

7. What is your current revenue, and is it primarily from frontier labs, F500 companies, or RL data vendors?

8. The RL post-training investment wave was triggered in part by DeepSeek's R1 publication. Has the priority of this investment area at the labs increased, decreased, or held steady since that wave, and how does that affect your commercial pipeline?

9. Scale AI has been moving aggressively into the frontier model training data space. Have you encountered them competing for any of your lab partnerships, and how do you differentiate?

10. Given that you are two people working with frontier AI labs, what is your hiring plan for the next six months, and what are the critical roles that would unlock growth?
