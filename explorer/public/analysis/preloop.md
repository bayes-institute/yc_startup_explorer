# Preloop -- Investment Memo

**Batch:** W24 | **Stage:** Seed | **Team:** 2 | **Location:** Seattle, WA
**Tagline:** Translate your experimental scripts into production ML services

---

## 1. Industry Reality and Underlying Pain

Machine learning teams at mid-size and large companies face a persistent productivity gap at the production boundary. Data scientists and ML engineers build experimental models -- in Jupyter notebooks, Python scripts, local virtual environments -- and then hit a wall when it comes to deployment. The skills required to productionize an ML model (containerization, REST API design, orchestration, monitoring, data pipeline integration, CI/CD, scaling) are entirely different from the skills required to build the model in the first place.

The consequence is severe. Only 2 out of 10 ML models make it from experiment to production. The other 8 die in limbo -- consuming the time of expensive ML engineers but generating no business value. For companies that have invested in building data science teams, this is a profound ROI problem: the majority of ML work product never ships.

The bottleneck is not model quality. Most models that stall at the production boundary are technically sound. The bottleneck is the engineering overhead of translating a working experiment into a reliable service: dependency management, environment reproducibility, API wrapper construction, monitoring setup, retraining pipelines, and infrastructure provisioning. These tasks take weeks of senior engineering time and represent work that adds no scientific value -- pure translation overhead.

---

## 2. Why This Problem Deserves a Company Now

Three structural forces drive the timing:

- **ML adoption scaled faster than ML ops talent.** Companies hired data scientists aggressively from 2018-2022. The supply of MLOps engineers -- who bridge data science and production engineering -- never kept pace. Teams built experimental backlogs they cannot deploy.
- **Infrastructure complexity increased.** The proliferation of cloud ML platforms (SageMaker, Vertex AI, Azure ML), serving frameworks (TorchServe, TensorFlow Serving, Triton), and orchestration tools (Kubeflow, MLflow, Metaflow) created more options and more decision surface, paradoxically increasing the knowledge overhead required to ship.
- **Business pressure to demonstrate ROI intensified.** As enterprise AI budgets came under scrutiny in 2023-2024, the question of how many models are actually in production became a board-level concern. This created direct pressure on ML teams to close the experiment-to-production gap.

The problem is also founder-validated. Tejas Hosangadi at Amazon built and scaled a data science team from scratch, delivered four production projects in the first year, and then went to EvolutionIQ as a senior MLE -- directly experiencing the friction between model development and production delivery at multiple organizations. This is not a problem identified by observation; it is one experienced repeatedly from the inside.

---

## 3. What Customers Did Before

ML teams dealing with the production deployment gap prior to Preloop had these options:

1. **Assign an MLOps or platform engineer to each model:** Requires scarce cross-functional talent; creates bottlenecks as each model waits for engineering bandwidth; does not scale as the model portfolio grows.
2. **Use AWS SageMaker, Google Vertex AI, or Azure ML:** These platforms reduce some friction but require significant configuration, still assume engineering knowledge for endpoint deployment and monitoring setup, and impose platform lock-in.
3. **Use MLflow or similar experiment tracking tools:** Help with experiment management and model versioning but do not automate the deployment step -- a model registered in MLflow still needs engineering work to serve in production.
4. **Write deployment scripts manually:** Most ML teams have an internal template that converts a model to a FastAPI service; but templates still require per-model customization and ongoing maintenance.
5. **Contract MLOps consultants:** Expensive, slow, and knowledge departs with the contractor.

None of these approaches automate the translation from experiment to production service in a way that a data scientist can execute without MLOps engineering support.

---

## 4. Product Mechanics

Preloop's core product automatically translates ML experimental scripts (Jupyter notebooks, Python files, scikit-learn/PyTorch/TensorFlow models) into production-ready services.

Based on the YC launch description ("Deploy your ML models in hours instead of weeks") and the company description, the likely mechanics include:

- **Script ingestion:** A data scientist connects their experiment script or notebook to Preloop via CLI, GitHub integration, or direct upload.
- **Dependency resolution:** Preloop automatically identifies and packages the required dependencies (Python packages, model weights, data preprocessing steps) into a reproducible environment.
- **Service wrapper generation:** Preloop generates a production-grade API wrapper around the model's inference function, handling input validation, output formatting, error handling, and logging.
- **Deployment automation:** The resulting service is deployed to a target infrastructure with appropriate scaling configuration.
- **Monitoring integration:** Production services come with out-of-the-box monitoring for prediction drift, latency, and errors.
- **Retraining pipeline support:** For models that require periodic retraining on new data, Preloop supports automated retraining triggers.

The launch tagline -- "hours instead of weeks" -- frames the value in terms of time compression for a specific, well-defined task rather than a broad platform play.

---

## 5. Key Wedge and Differentiation

The wedge is **automation of the experiment-to-production translation specifically for ML models**, in contrast to general MLOps platforms that require engineering configuration, CI/CD tools that require someone to write the deployment pipeline first, and ML monitoring tools that assume a deployed service already exists.

Preloop's specific focus -- the moment of first deployment, not ongoing operations -- addresses the exact bottleneck where the most models die. It is not trying to replace the full MLOps stack; it is trying to automate the single highest-friction step.

Differentiation vectors:
- **Data scientist-executable:** The product is designed to be operated by a data scientist without MLOps engineering support. The interface is the experiment script; the output is a running service.
- **Script-first input model:** Rather than requiring a pre-packaged model artifact, Preloop works from experimental scripts -- the native output format of ML development work.
- **Speed:** "Hours instead of weeks" is a specific, falsifiable claim that resonates with the lived experience of any data science team that has watched a model sit undeployed for months.
- **Founder credibility:** Tejas has built and deployed production ML at Amazon scale and at a smaller company -- he understands both the enterprise context and the startup context for this problem.

---

## 6. Customer Profile

**Primary ICP:** Mid-size technology companies and enterprises with functioning data science or ML teams (5-50 data scientists) that have a growing backlog of undeployed models and limited MLOps engineering headcount.

- **Vertical:** Any industry where ML models are being built but deployment is slow -- financial services (fraud and credit models), healthcare (clinical prediction models), e-commerce (recommendation and ranking models), logistics (demand forecasting).
- **Team profile:** Data science teams that report to a VP of Data Science or Chief Data Officer, where deployment velocity is a KPI but engineering resources are allocated to product rather than data infrastructure.
- **Company size:** 100-2,000 employees; large enough to have built ML models but not large enough to have a dedicated MLOps platform team.

**Secondary ICP:** Large enterprises (2,000+ employees) with mature ML teams where individual product lines need to deploy models faster than the central MLOps platform team can support -- particularly in regulated industries where approved deployment pathways are congested.

**Tertiary ICP:** ML-heavy startups where the founding team is predominantly data scientists and there is no engineering bandwidth for deployment infrastructure.

---

## 7. Business Model and Pricing

No public pricing is available. The likely model:

- **SaaS subscription per ML engineer or per deployed model:** Annual contracts charged per seat or per active production model being served through the platform.
- **Usage-based compute layer:** If Preloop hosts the serving infrastructure, a compute cost component adds to the base subscription.
- **Enterprise tier:** For large organizations with security requirements (VPC deployment, on-premises, SSO, audit logging), an enterprise contract at significantly higher ACV.

The development tools category historically supports annual SaaS contracts ranging from $10K-100K ACV for mid-market customers, with enterprise contracts reaching $500K+. Given the team size of 2, early contracts are likely in the $10K-30K range while the product matures.

---

## 8. Competitive Landscape

| Competitor | Gap vs. Preloop |
|---|---|
| AWS SageMaker | Heavy, requires MLOps expertise to configure; assumes engineering knowledge; expensive |
| Google Vertex AI | Similarly complex; favors Google ecosystem; not script-native |
| Azure ML | Microsoft ecosystem-specific; requires significant setup |
| MLflow | Experiment tracking and model registry; does NOT automate deployment |
| BentoML | Open-source serving framework; requires explicit SDK integration in the training script |
| Seldon Core | Kubernetes-native; high infrastructure expertise required |
| Modal or Replicate | Compute-focused; serve models but require significant packaging work |
| Weights and Biases | Excellent at experiment tracking; deployment not core focus |

The competitive risk is that a well-funded MLOps platform targets the same translation problem. More acutely, AWS SageMaker has been simplifying its deployment interface over time -- though large cloud providers historically cannot match a focused startup's UX for the specific deployment-friction use case.

The open-source risk is meaningful: BentoML and similar tools are free and community-maintained. Preloop's advantage must be in ease of use, managed infrastructure, and support -- not in features that can be commoditized by open source.

---

## 9. Expansion Path

**Phase 1 (Current):** Nail the core deployment automation use case for scikit-learn, PyTorch, and TensorFlow models. Prove "hours instead of weeks" with 10-20 early customers. Establish reference cases in 2-3 verticals.

**Phase 2:** Add monitoring, retraining, and A/B testing capabilities to the deployed services -- moving from a deployment tool to an ML lifecycle management platform. This increases ACV and reduces churn by making Preloop the persistent home for production models.

**Phase 3:** Build integrations with the experiment-side stack -- MLflow, Weights and Biases, JupyterHub -- so that Preloop is the natural deploy button within a data scientist's existing workflow rather than a separate tool to learn.

**Phase 4:** Enterprise features including on-premises deployment, VPC isolation, compliance reporting, and centralized governance for ML model inventories. Large financial services and healthcare organizations have strict infrastructure requirements that create willingness to pay significantly more.

**Phase 5:** Serve the emerging LLM fine-tuning and deployment workflow -- as companies move from traditional ML models to fine-tuned language models, the same experiment-to-production friction applies. Preloop could be the deployment layer for fine-tuned models the same way it serves traditional ML.

---

## 10. What Is Missing from Public Data

- **Current customer count and ARR:** No disclosed revenue metrics. W24 companies have been operating 18+ months; whether Preloop has paying customers or is still pre-revenue is the most critical unknown.
- **Supported ML frameworks:** Whether Preloop supports the full stack (scikit-learn, PyTorch, TensorFlow, XGBoost, HuggingFace) or is limited to specific frameworks affects the addressable market.
- **Hosting model:** Whether Preloop hosts the serving infrastructure (managed cloud) or deploys to the customer's own cloud (bring-your-own-infrastructure) has significant implications for margins and enterprise acceptability.
- **Co-founder identity:** The company.yaml lists only Tejas Hosangadi; the "co-founder" reference in his bio suggests a second founder exists but is not listed publicly. This gap in team information is notable.
- **Technical architecture:** Whether Preloop is a wrapper around existing serving infrastructure or a purpose-built serving system affects the defensibility of the technical approach.
- **Win rates:** In competitive deals against SageMaker, BentoML, or custom internal solutions, what is the win rate and what is the primary objection pattern -- price, security, or capability?
- **GitHub activity:** The listed GitHub account may reveal open-source tooling or community engagement that signals technical approach and developer traction.

---

## 11. Founder Interview Questions

1. How many paying customers does Preloop have today and what is the current ARR -- and for those customers, what was the primary driver that caused them to try Preloop rather than building their own deployment pipeline?
2. Walk me through a specific example of a customer's journey: what was the experiment script they started with, what did Preloop generate, how long did it take, and what would that have taken without Preloop?
3. The 2-out-of-10-models-reach-production statistic is the framing of the problem -- have your customers told you that Preloop has materially changed that ratio for their teams, and do you have any data to quantify the improvement?
4. Does Preloop host the serving infrastructure, deploy to the customer's cloud account, or offer both -- and what are the implications for gross margin and enterprise security requirements?
5. What ML frameworks do you currently support, and have you encountered any model types or architectures that expose the limits of the automated translation approach?
6. BentoML is open-source and free -- when you compete against a customer who is considering building their own BentoML-based pipeline, what is your argument for why Preloop is worth paying for?
7. The co-founder mentioned in Tejas's bio is not listed in the company profile -- who is the technical co-founder, what is their background, and what is the founding team's division of responsibility?
8. What is your current approach to enterprise security requirements -- VPC deployment, data residency, SOC 2 compliance -- and have those been blockers in any enterprise sales conversations?
9. As LLM fine-tuning becomes a common ML workload, does your platform support fine-tuned model deployment, or is it scoped to traditional tabular and vision ML models?
10. With only 2 people and the breadth of the MLOps problem space, how are you deciding what to build versus what to leave for later -- and what does your roadmap look like for the next 12 months relative to the core deployment automation use case?
