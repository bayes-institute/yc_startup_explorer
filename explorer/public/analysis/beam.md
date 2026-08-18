# Beam — VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** New York City, NY | **Category:** AI Infrastructure / Developer Tools / Cloud Computing
**Team:** 5 (Eli Mernit, Luke Lombardi, co-founders) | **Founded:** 2021 | **Website:** https://beam.cloud
**Data Confidence:** Medium — website and YC profile provide product positioning; open-source repository (GitHub: beam-cloud/beta9) provides architecture signal; no revenue, customer count, or competitive benchmarks publicly disclosed.

---

## Industry Reality and Underlying Pain

Running AI workloads in the cloud has a fundamentally different shape than running traditional web application workloads. A typical web service runs continuously, serving requests at varying loads throughout the day, and is well-served by persistent container-based infrastructure like Kubernetes or ECS. An AI workload — model inference, fine-tuning job, agent execution, sandbox evaluation — is typically burst-intensive, running a large computation for seconds or minutes and then sitting idle. The mismatch between persistent infrastructure billing and bursty AI workload patterns creates a situation where AI developers pay for compute they do not use.

The dominant infrastructure platforms were built for the web application era. AWS, GCP, and Azure offer GPU instances but treat them as persistent virtual machines with per-hour billing. Cold start times for spinning up a GPU instance with the right CUDA version, model weights loaded, and dependencies installed are measured in minutes — unacceptable for production AI inference where users expect sub-second response times. The result is a forced choice: over-provision always-on GPU infrastructure (expensive) or accept unacceptably slow cold starts (poor user experience).

Modal, Replicate, and Runway ML have each tried to address this gap with serverless GPU infrastructure. Modal specifically — which Beam positions as an open-source alternative to — offers a Python SDK for running GPU functions on demand. The category is real and growing: as more AI products require reliable, low-latency inference on custom models, the need for purpose-built AI cloud infrastructure becomes acute. General-purpose cloud primitives are not well-suited to the inference-sandbox-agent workload pattern that characterizes modern AI applications.

The developer tooling layer is particularly important. AI engineers building production applications need to orchestrate multiple components: inference endpoints with variable load, sandbox environments for testing and evaluation, and long-running agent loops. Gluing these together from raw cloud primitives requires significant infrastructure engineering that has nothing to do with the AI problem being solved.

## Why This Problem Deserves a Company Now

The timing reflects the maturation of the AI application layer. In 2021–2022, most AI workloads were research-oriented — training experiments, offline batch processing, notebook-based analysis. By 2024–2026, AI applications are production products with real users demanding latency, reliability, and cost efficiency. The transition from research infrastructure to production infrastructure creates demand for a new class of cloud services that prioritize AI-specific patterns over web-application patterns.

The open-source positioning is significant timing signal. By launching as an open-source alternative to Modal (which is proprietary and venture-backed at significant valuation), Beam is betting that the developer community will adopt open-source AI infrastructure tooling just as it adopted open-source DevOps tooling (Docker, Kubernetes, Terraform). The open-source model creates a distribution channel — GitHub stars, developer community, self-hosted deployments — that compounds over time without proportional marketing spend.

## What Customers Did Before

Before Beam and its competitors, developers running AI inference in production used one of three approaches. First, raw cloud GPU instances: spin up a GPU VM, manage dependencies manually, handle autoscaling from scratch, and build in-house tooling to manage warm pools. This approach gives maximum flexibility but requires substantial infrastructure engineering effort. Second, managed machine learning platforms like SageMaker, Vertex AI, or Azure ML: these offer managed endpoints but are complex, expensive, and designed around the training-deployment lifecycle rather than the low-latency inference-agent use case. Third, specialized inference providers like Together AI, Fireworks AI, or Anyscale for specific model types — effective but limited to open-source models the provider has already optimized, with no support for custom fine-tuned models or proprietary architectures.

The developer experience across all prior approaches was poor: extensive YAML configuration, complex dependency management, slow feedback loops during development, and infrastructure debugging that distracted from model development. A platform that eliminates this friction by letting developers write Python functions that "just work" on GPUs — the Modal model — is a meaningful developer experience improvement.

## Product Mechanics

Beam provides three core product surfaces, as described on their website: AI inference endpoints, sandboxes, and agent infrastructure. Inference endpoints allow developers to deploy models as scalable API endpoints with automatic autoscaling, warm pool management to minimize cold starts, and pay-per-use economics. Sandboxes provide isolated compute environments for running code generated by AI models, evaluating agent outputs, or testing AI applications — the "controlled execution environment" pattern that has become essential in agentic AI applications. The agent infrastructure layer connects these primitives for orchestrating long-running AI workflows.

The open-source core (GitHub: beam-cloud/beta9) differentiates Beam from Modal's proprietary approach. The beta9 repository indicates the infrastructure layer is available for self-hosted deployment, meaning developers can run Beam on their own cloud accounts with full control over data residency and networking. The managed cloud offering provides the same experience without infrastructure management. This hybrid model — open-source for self-hosted, managed cloud for simplicity — is a proven playbook in developer infrastructure (cf. GitLab, Temporal, Metabase).

The developer experience centers on a Python SDK where functions are decorated with compute requirements and run on-demand. This "Python-native" abstraction is the core usability insight: instead of writing Kubernetes manifests or cloud console configurations, developers express their compute needs in code alongside their application logic.

## Key Wedge and Differentiation

The open-source positioning is the primary go-to-market wedge. Being positioned as "the open-source Modal alternative" attaches Beam to a reference point that the developer community already understands, while offering the key differentiators of transparency, self-hosting capability, and no vendor lock-in. For enterprise customers with data residency requirements or security constraints that preclude third-party managed infrastructure, the self-hosted option is a critical unlock that Modal cannot provide.

The agent-and-sandbox focus is a product differentiation that positions Beam ahead of pure inference platforms. The shift from stateless inference (input in, output out) to stateful agent loops (multi-step reasoning, tool use, code execution) creates infrastructure requirements that pure inference platforms are not designed for. Beam's inclusion of sandbox infrastructure in its core product suite positions it to serve the next generation of AI applications rather than only the current generation.

## Customer Profile

Beam's primary customer is an AI engineer or ML engineer at a startup or mid-size company building a product that runs custom AI models in production. The buyer is typically a technical co-founder, VP of Engineering, or Head of AI/ML who controls infrastructure spend and prioritizes developer experience over cost optimization at early scale. Secondary customers include enterprises with self-hosting requirements that want the open-source version deployed in their own cloud accounts.

The YC launch (described as "Open Source Modal Alternative") and the presence of 4 active job postings suggest the company is actively expanding beyond the initial team and has product traction sufficient to justify hiring.

## Business Model and Pricing

Beam's revenue model is (inference) usage-based cloud infrastructure pricing: developers pay for compute consumed — GPU seconds for inference, sandbox execution time for evaluation environments. This model aligns Beam's revenue with customer success: as customers' AI applications scale, Beam's revenue grows proportionally. The open-source self-hosted path does not generate direct revenue but builds community awareness and creates a conversion path to the managed cloud product.

No pricing is publicly disclosed on the website. Based on comparable infrastructure products, GPU inference pricing likely ranges from $0.0003–$0.001 per second of GPU compute for standard GPU types, with premium pricing for higher-end accelerators.

## Competitive Landscape

The serverless AI infrastructure category is contested. Modal is the closest direct competitor and has significant VC funding and developer mindshare. Replicate serves the model marketplace use case (running open-source models as APIs) but is not aimed at custom model deployment. Baseten specializes in inference for ML models with a managed-first approach. AWS Lambda-on-GPU patterns and container services (AWS Fargate, Google Cloud Run) address adjacent use cases but lack AI-specific features. The self-hosted differentiation is Beam's clearest competitive moat against Modal specifically; the agent infrastructure focus differentiates from pure inference platforms.

The open-source strategy creates a different competitive dynamic: the community of contributors and self-hosted users creates a distribution flywheel and a feedback loop on product quality that purely proprietary competitors cannot access.

## Expansion Path

The natural expansion is deeper agentic infrastructure: workflow orchestration, persistent agent state management, multi-agent coordination, and evaluation pipelines. As AI applications become more complex — moving from single-model inference to multi-step agent loops — the infrastructure requirements expand accordingly, and Beam is positioned to expand its product surface alongside its customers' needs.

Geographic expansion is available given the cloud-native delivery model: customers in Europe and Asia-Pacific with data residency requirements that preclude US-region infrastructure can use the self-hosted deployment path, with Beam potentially operating managed cloud regions outside the US as scale justifies.

## What Is Missing from Public Data

Revenue, ARR, and customer count are not disclosed. The TechCrunch article (2022) covers the Slai seed round (the original company name before the rebrand to Beam), but no subsequent funding round is disclosed. Team composition beyond the two co-founders is not detailed. Performance benchmarks comparing Beam to Modal or raw cloud GPU infrastructure are not available. The maturity of the beta9 open-source repository and its active contributor community are not summarized publicly.

## Founder Interview Questions

1. What is the current ARR and monthly active developer count on the managed cloud platform, and how fast is it growing?

2. The open-source positioning against Modal is clear — but Modal has significant VC backing and a head start. Where specifically are developers choosing Beam over Modal today, and what is your win rate in competitive evaluations?

3. The beta9 repository is your open-source core — how many organizations are running self-hosted Beam in production, and how does the community contribute back to the core codebase?

4. Sandboxes and agent infrastructure are differentiated from pure inference platforms — which of your customers are using the sandbox or agent features versus pure inference, and which use case is growing faster?

5. What does your pricing model look like in practice — how does GPU cost pass-through work, and what is your gross margin on managed cloud customers?

6. Beam started as Slai (an ML platform company) before pivoting — what did you learn from the Slai product that informed the Beam direction, and what did you build that you were able to carry forward?

7. The AI infrastructure market has well-funded competitors (Modal raised $110M+, Baseten raised $75M+) — how are you thinking about capital efficiency and the path to a self-sustaining business versus needing to raise at comparable scale?

8. The "on-demand compute connected to Beam" feature (from the website) suggests a hybrid architecture where customer cloud accounts can be used — how does this work technically, and does it change the pricing and margin model?

9. What is the most common reason developers choose Beam over self-managing GPU infrastructure on raw AWS/GCP, and what is the most common reason they don't switch?

10. Given that the agent infrastructure category is still early — most agent deployments are simple today — are you building features ahead of current demand, and how do you validate product direction when customers haven't yet encountered the problems you're solving?
