# Understudy Labs -- VC Investment Memo

**Batch:** S26 | **Stage:** Early / Private Preview | **Team:** 2 | **Location:** San Francisco, CA
**Tagline:** Effortlessly move to open weight models

---

## 1. Industry Reality and Underlying Pain

The LLM cost problem is not theoretical -- it is a spreadsheet reality for every company that has deployed language models in production. Teams building on frontier models like Claude Sonnet or GPT-4o face per-token economics that compound brutally at scale. Understudy's own benchmark makes this concrete: the same sentiment labeling task on 39,962 YouTube comments cost $2.82 with their tuned open model, $12 with Sonnet, and $140 with Opus. The 50x cost spread between the cheapest viable route and the default frontier model is not edge-case arithmetic. It is the structural pressure that every AI-native product team feels the moment they attempt to scale.

The latency dimension is equally material. Understudy benchmarks a Qwen3-8B tuned model at 369ms versus Sonnet's 1.935s on equivalent tasks -- a 5.2x improvement that directly affects user experience in real-time product features. For consumer-facing applications, the difference between sub-400ms and two-second responses is the difference between a feature users engage with and one they abandon.

The underlying pain is that most production LLM workflows are repetitive. A CRM enrichment agent, a document classifier, a sentiment labeler -- these are not reasoning tasks requiring a frontier model. They are pattern-matching tasks dressed in general-purpose model clothing because fine-tuning specialist alternatives is operationally expensive. Organizations lack the toolchain to systematically capture production traces, run evaluations against a frozen quality bar, fine-tune replacement models, and gate deployment on a held-out benchmark. Understudy is building exactly that toolchain.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged in 2024-2025 that make this timing structurally sound.

First, the open-weight model ecosystem has matured to the point where fine-tuned open models can match frontier model quality on narrow, well-defined tasks. Qwen3, LLaMA 3, and Mistral-class models at 8B-30B parameters are genuinely competitive on task-specific benchmarks when given sufficient training signal. The raw capability gap that made frontier-only deployment the default safe choice has narrowed substantially for repetitive workflows.

Second, LLM spend has become a line item large enough to attract CFO attention. As AI features moved from prototypes to production, the "optimize later" posture has expired at most scaling startups. Teams are actively seeking cost reduction pathways that do not require abandoning quality.

Third, the MLOps toolchain for fine-tuning and serving open models has improved dramatically. Infrastructure like vLLM, Modal, and cloud GPU spot instances has lowered the deployment cost of running custom models to a level where the economic case for switching closes faster than it did two years ago.

Understudy's timing is a wave-riding play, not a wave-creating play -- which is the right posture at the seed stage.

---

## 3. What Customers Did Before

Before Understudy, teams facing LLM cost pressure had four options, all unsatisfying:

**Keep paying frontier rates.** Most teams absorb the cost or limit the volume of their workflows to stay within budget. This suppresses product scope -- fewer rows labeled, fewer users served, fewer features shipped -- and creates competitive exposure to any rival who solves the cost problem.

**Switch to a cheaper tier manually.** Teams experiment with smaller model providers (Haiku, Gemini Flash, Groq) on a trial-and-error basis without systematic quality measurement. They frequently either regress on quality without detecting it, or waste weeks evaluating model swaps that fail their benchmark.

**Build it internally.** A handful of mature AI teams at larger organizations (Instacart, Meta, DoorDash) have built internal fine-tuning pipelines. These are expensive in ML engineering time, require dedicated infrastructure teams, and are unavailable to the median AI startup.

**Do nothing meaningful.** Ignore the cost signal until it becomes a growth constraint or a fundraising conversation killer.

Understudy is the first company packaging the internal ML infrastructure of a large-scale AI company as a self-serve product for the long tail of AI builders who cannot build it themselves.

---

## 4. Product Mechanics

Understudy operates as a four-stage cycle: Capture, Evaluate, Train, Deploy.

**Capture:** A lightweight proxy installs into existing LLM workflows with a single command. It captures input/output traces without requiring the team to refactor their application or move into a hosted environment. This low-friction entry is strategic -- the proxy design means adoption does not require convincing a customer to change their architecture.

**Evaluate:** Captured traces are used to establish a quality benchmark. The team defines what good looks like, often in collaboration with domain experts who know the task. A held-out eval set is frozen. Every subsequent model candidate must meet or exceed this benchmark in A/B testing before it is considered production-eligible.

**Train:** Using the captured traces and established quality bar, Understudy fine-tunes or post-trains a smaller open-weight model. Training runs start locally (reducing data-sovereignty concerns for sensitive workloads) and scale into cloud-hosted infrastructure as the model quality warrants the investment.

**Deploy:** A new model is promoted to production only when it beats the held-out eval. This gating mechanism is the trust layer -- it prevents the quality regressions that have historically made cost-optimization projects fail. Production data then feeds back into training, creating a compounding performance loop.

The self-optimizing loop is the product's most defensible characteristic: each deployment generates training data that makes the next model better, enabling further cost reduction or quality improvement. The data flywheel is genuine, not marketing language.

---

## 5. Key Wedge and Differentiation

**The benchmark gate is the moat.** Most LLM optimization tools reduce cost without making quality guarantees. Understudy's core claim -- deploy only when the held-out eval is beaten -- directly addresses the career risk of an AI product manager or engineering lead who needs to tell their CEO the cost optimization did not break the product. This is a trust product disguised as an infrastructure product.

**Data ownership is the second wedge.** Understudy emphasizes that teams own the resulting models and weights. At a moment when AI supply chain risk (changing pricing, model deprecation, vendor terms) is a board-level concern for AI-dependent businesses, this positioning is genuinely differentiated from fine-tuning services offered by frontier model providers, which create different forms of vendor lock-in.

**Proxy-first installation reduces friction to near-zero.** A competitor requiring data export, schema alignment, or application refactoring will lose deals to Understudy at the sales stage.

**Founder ML infrastructure pedigree is real.** Aamir Poonawalla spent nine years at Instacart building ads serving infrastructure, ML infrastructure, and experimentation frameworks at scale. He has built exactly the system Understudy is productizing. Luis Manrique closed approximately $2M in the first year at Gumloop and led Ads ML at Instacart. The combination of ML depth and commercial execution in a two-person founding team is rare.

---

## 6. Customer Profile

The initial wedge customer is a team that:
- Has an AI-powered product feature in production, not a prototype
- Is spending meaningfully on frontier model API costs -- likely $5K-$100K/month
- Has a repetitive, high-volume LLM task (classification, labeling, enrichment, generation) where output can be evaluated against a defined quality rubric
- Has a non-ML domain expert who can judge quality but lacks the ML engineering capacity to build a fine-tuning pipeline

Understudy targets data-rich teams -- specifically citing sales/CRM agents, operations workflows, and large-scale sentiment labeling as use cases. The design partner profile they seek is a team where cost or latency is starting to hurt and the people who know what good looks like are not on an ML team. This is an excellent initial segment: large enough to be a real business, defined enough to enable a focused sales motion.

---

## 7. Business Model and Pricing

Understudy is in private preview and has not published pricing. The likely model based on product mechanics:

**Hosted infrastructure revenue:** Compute costs for training runs (GPU hours) and model serving (inference), sold with a platform margin.

**Platform subscription:** Access to the Capture, Evaluate, Train, Deploy toolchain above a usage threshold.

**Managed service tier:** White-glove design partner onboarding that converts to recurring contract as the model matures.

The economics are attractive in theory: Understudy captures margin on GPU compute for training, plus recurring SaaS fees for platform access. The data flywheel means switching costs increase over time as customer-specific models improve and become embedded in production workflows. The key unit economics question is the cost of customer success during private preview -- each design partner currently requires Understudy engineers to install the proxy, capture traces, and train the first model alongside domain experts. That is a high-touch service model that does not scale without strong productization of onboarding.

---

## 8. Competitive Landscape

**LLM routing tools (OpenRouter, Martian, Not Diamond):** Route requests between existing models based on cost/quality heuristics. These do not train new models, do not own the output, and do not compound over time. They are point-in-time arbitrage plays, not specialization plays.

**Fine-tuning platforms (Together AI, OpenAI fine-tuning, Fireworks):** Infrastructure for fine-tuning but without the Capture, Evaluate, or Deploy layers. Teams using these still have to build their own trace capture, eval frameworks, and deployment gating. Understudy competes by being the full pipeline, not just the training compute.

**MLflow / Weights and Biases / LangSmith:** Observability and experiment tracking tools that inform but do not automate the optimization cycle. Complementary tools that sophisticated teams stitch together manually -- Understudy displaces that stitching.

**Internal ML teams at large organizations:** The primary competition for enterprise. Teams at Instacart, DoorDash, or Airbnb have built equivalent infrastructure internally. Understudy's bet is that the long tail of AI-native companies does not have the ML engineering headcount to replicate this.

**Frontier model providers' own fine-tuning:** OpenAI and Anthropic both offer fine-tuning services on their own models. These create different lock-in (the resulting model runs on their infrastructure at their pricing), which Understudy explicitly counters with its data-ownership positioning.

---

## 9. Expansion Path

**Near-term (0-18 months):** Convert design partner cohort into paying customers. Productize onboarding from white-glove to self-serve. Expand use case coverage beyond the current three (sales/CRM agents, operations workflows, sentiment labeling). Build the evaluation framework into a standalone product that creates stickiness before the full training pipeline is warranted.

**Medium-term (18-36 months):** Move from a pilot-per-customer motion to a platform motion where teams with multiple repetitive workflows route different tasks to different specialist models on unified infrastructure. Once a team has one Understudy-trained model in production, the value of training a second and third compounds because the eval framework and serving infrastructure are already in place.

**Long-term:** Become the operating system for specialized inference inside enterprise AI workflows. The data flywheel creates a compounding advantage: models improve, costs fall, and switching costs increase because the customer's best model lives in Understudy's training pipeline. The natural end state is an inference cloud that is continuously self-optimizing across the customer's full workflow surface -- which is exactly how Understudy framed its YC launch: The self-optimizing inference cloud.

---

## 10. What Is Missing from Public Data

- Revenue and contract size: In private preview with no published ARR, ACV, or number of paying design partners.
- Customer names and retention: Without knowing which design partners have successfully deployed a first model, product-market fit cannot be assessed.
- Training cost economics: GPU compute unit economics during training runs -- cost of goods, margin, infrastructure provider relationships -- are not public.
- Eval framework maturity: Whether the benchmark-gating mechanism is generic or requires significant customization per customer is unknown.
- Self-serve onboarding timeline: The company is explicit that it currently works closely with each team. The roadmap to self-serve onboarding is material to go-to-market scalability.
- Open-source vs. commercial product boundary: The GitHub repository (understudy-agent-tools) suggests an open-source component, but the boundary between free OSS and paid product and the conversion mechanic are not described.

---

## 11. Founder Interview Questions

1. You describe the current model as private preview with white-glove design partner onboarding. What is the specific milestone that tells you the product is ready for a self-serve motion, and what does that onboarding workflow look like in 12 months?

2. The benchmark-gating mechanism is the core trust layer of the product. How do you handle the case where a customer's domain experts disagree on whether the held-out eval is measuring the right thing -- and how do you prevent eval gaming, where a fine-tuned model fits the eval set but still fails silently on production edge cases?

3. Aamir has built ML infrastructure at Instacart scale. How much of what Understudy is building is novel versus packaging existing open-source tooling (vLLM, LLaMA-Factory, OpenTelemetry) into a coherent product, and where is the genuine technical IP?

4. The data flywheel claim is compelling, but it requires customers to stay long enough for the second and third training cycles to occur. What does your design partner engagement data tell you about the typical time-to-value and the retention dynamic after the first model deployment?

5. Your use case examples target operations, sales, and labeling workflows -- primarily batch tasks. How does the product work for interactive product features where the fine-tuned model needs to serve in the user request path with strict SLA requirements?

6. You emphasize that customers own the weights and resulting models. How are you thinking about the model ownership claim when customers want to export their models and self-host entirely -- and how does that affect your recurring revenue model?

7. Frontier model providers are actively building fine-tuning services on their own infrastructure. What is your specific answer to a customer who says they can just fine-tune a smaller model directly through OpenAI or Anthropic?

8. The proxy-first installation is a key GTM mechanic. What is the most common failure mode in proxy installation -- where do teams get stuck -- and what does the fallback look like for teams that cannot install the proxy due to security or architectural constraints?

9. Your benchmark shows 99.30% three-way agreement between the open model, Sonnet, and Opus on explicit theater-intent labels. How do you handle tasks where frontier models themselves disagree -- where there is no clean ground truth and the definition of good is contested or context-dependent?

10. The YC launch frames this as the self-optimizing inference cloud. That is a very different ambition from a fine-tuning toolkit. What is the 5-year product vision, and at what point does the company need to build its own inference infrastructure rather than relying on customers to serve models wherever they want?
