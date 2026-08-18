# Theta — Investment Memo

**Batch:** P25 (Spring 2025) | **Stage:** Early | **Team:** 7 | **Location:** San Francisco, CA
**Founders:** Rayan Garg, Tanmay Sharma, Gurvir Singh
**YC Partner:** Garry Tan
**Website:** https://thetasoftware.com

---

## 1. Industry Reality and Underlying Pain

The enterprise AI deployment market is suffering from a painful gap between AI model capability and actual business value delivered. General-purpose LLMs — GPT-4, Claude, Gemini — are broadly capable but poorly calibrated to any specific company's workflows, institutional knowledge, and success criteria. Enterprises that try to bolt these models onto their operations face compounding frustrations: agents that hallucinate business-specific terminology, fail multi-step tasks requiring contextual memory, and cannot be reliably evaluated against real business outcomes.

The core problem is that training data for foundation models is internet-generic, while business value is company-specific. A financial modeling agent trained on generic coding tasks will perform worse at building a DCF model in a specific bank's proprietary spreadsheet environment than a junior analyst who has spent two weeks at that firm. The last mile of AI deployment — adapting a general model to a specific operational context — remains almost entirely manual, expensive, and fragile. Most enterprises today either build internal AI teams to prompt-engineer and fine-tune endlessly, or abandon AI pilots after they fail to generalize. Neither outcome creates compounding value.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make 2025 the right moment. First, foundation models have crossed a capability threshold where long-horizon agent tasks are genuinely feasible — models can now reason across many steps, use tools, and maintain coherent context. Second, the reinforcement learning from human feedback tooling ecosystem has matured enough that building custom training pipelines is no longer a research project — it is an engineering project. Third, enterprise appetite for AI ROI has become an urgent board-level imperative, creating willingness to pay for outcomes rather than tools.

The window is competitive: hyperscalers (OpenAI, Anthropic, Google) are racing to own the model layer, but they cannot own the workflow layer of every vertical. Theta's bet is that the specialized environment layer — the training substrate that knows what "good" looks like in your specific business — is a durable wedge that general model providers cannot commoditize without becoming full-service implementation consultants.

---

## 3. What Customers Did Before

Before Theta, enterprises pursuing specialized AI agents had three options, all expensive and slow. First, they hired large internal AI/ML teams to build bespoke training pipelines and evaluation harnesses — a 6 to 18 month endeavor costing millions that still required ongoing maintenance as workflows evolved. Second, they engaged boutique AI consulting firms (Accenture AI, BCG X, etc.) to deploy generic agent frameworks wrapped in professional services — expensive per-engagement with no compounding learning. Third, they accepted off-the-shelf SaaS AI tools (Salesforce Einstein, ServiceNow AI) that were pre-configured for their category but inflexible to company-specific variations. None of these paths produced a reusable training environment that improved automatically as new business data flowed through it.

---

## 4. Product Mechanics

Theta's product is a three-phase engagement model that converts a customer's operational knowledge into a synthetic training environment for AI agents.

**Specify:** Theta maps the customer's workflows through structured discovery — interviewing subject matter experts, auditing existing tools and data, and defining measurable success criteria. The output is a formal specification of what "done" looks like for each task category the agent will handle.

**Build:** Using that specification, Theta constructs custom environments — digital simulations of the customer's real operational context — by synthesizing first-party business data with Theta's human expert-generated demonstration data. These environments become the substrate for agent training using reinforcement learning techniques, enabling agents to develop mastery through trial and feedback loops rather than a single pass of fine-tuning.

**Deploy:** Theta embeds the trained agent workforce into the customer's operations alongside a human team, with observability tools that let operators review agent decisions, flag errors, and generate new training signal. This closes a continuous feedback loop: the deployed agent generates real operational data, which feeds back into environment updates, which improve the next training cycle.

The key architectural insight is that the environment — not the model weights — is the durable intellectual property. As the customer's business evolves, the environment is updated, and the agent re-trains against updated criteria. This makes Theta's product a living system rather than a one-time deployment.

---

## 5. Key Wedge and Differentiation

Theta's differentiation is built around two interlocking moats.

**Domain environment as IP:** Theta creates proprietary training environments that encode institutional knowledge — the tacit rules, edge cases, and success metrics of a specific business unit. These environments are non-trivially replicable by a competitor entering the same customer; they represent accumulated co-investment between Theta and the customer. This creates switching costs that increase with every training cycle.

**Forward-deployed model:** By deploying engineers side-by-side with customers for weeks, Theta collects operator feedback signals that no API-based competitor sees. This feedback is used both to improve the specific customer's agent and to build Theta's meta-knowledge of how to build specialization environments across categories. Over time, Theta can develop environment templates for common business categories (financial modeling, codebase refactoring, back-office operations) that dramatically reduce the Specify/Build timeline for new customers.

This is structurally different from horizontal agent platforms (LangChain, LlamaIndex) that provide tooling but no training signal, and from model providers that provide capability but no workflow context.

---

## 6. Customer Profile

Theta's ideal early customer is a mid-market to enterprise company (500 to 10,000 employees) with a clearly defined, high-volume, repetitive knowledge-work process that is currently performed by specialized human teams. Target verticals include financial services (financial modeling, research, compliance reporting), software engineering (codebase refactoring, code review, test generation), and back-office operations (accounts payable, contract review, data extraction).

The economic buyer is typically a VP of Operations, COO, or head of an AI transformation initiative — someone with budget authority who is accountable for headcount efficiency or throughput targets. The technical champion is an internal AI lead or engineering manager who can evaluate the quality of Theta's environments and integration. The ROI case is straightforward: if Theta's agent can perform a task that currently requires a $120K analyst at 80% fidelity and 24/7 availability, the payback period is measured in months.

---

## 7. Business Model and Pricing

Theta's business model is not yet publicly disclosed, but the forward-deployed, hands-on engagement model strongly suggests a hybrid structure. Initial revenue is likely a project or setup fee for the Specify and Build phases, capturing the environment construction cost. Ongoing revenue is likely a recurring SaaS or consumption-based charge for the deployed agent workforce — priced per agent seat, per task completed, or as a percentage of cost savings delivered.

The forward-deployed model creates natural upsell opportunities: as the first agent proves ROI, customers expand to additional workflows, each requiring a new environment build. Over time, the recurring component should dominate as Theta's installed base of environments grows. Gross margins on the software and infrastructure layer should be high; the forward-deployed professional services component carries lower margins but is the primary source of training signal and customer lock-in.

---

## 8. Competitive Landscape

**General model providers (OpenAI, Anthropic, Google):** Provide the base models Theta trains on. Not direct competitors today, but could become so if they build vertical-specific fine-tuning pipelines. The key mitigant is that model providers cannot own the institutional knowledge embedded in each customer's environment without becoming full consulting firms — a model incompatible with their unit economics.

**Horizontal agent frameworks (LangChain, LlamaIndex, AutoGen):** Provide orchestration and tooling for building agents but do not provide training environments, human expert data, or forward-deployed expertise. These are potential technology inputs for Theta, not competitors.

**Vertical AI companies (Harvey for law, Abridge for healthcare, etc.):** Compete in specific verticals with pre-built domain knowledge. Theta's horizontal approach — building environments for any workflow — is both a strength (larger TAM) and a risk (less depth per vertical than specialists).

**Enterprise AI consulting arms (Accenture, Deloitte AI):** Compete for the same engagements but are slower, more expensive, and produce one-time deployments without compounding learning infrastructure.

**Custom fine-tuning platforms (Scale AI, Snorkel AI):** Provide data labeling and fine-tuning infrastructure but focus on dataset creation rather than end-to-end agent training environments. Theta competes with Scale AI on the human-expert-data component but differentiates on the full-stack environment.

---

## 9. Expansion Path

Near term (0 to 18 months): Land 5 to 10 design-partner accounts in 2 to 3 target verticals, proving the environment methodology and building case studies with measurable ROI. Use forward-deployed revenue to fund R&D on environment construction automation.

Medium term (18 to 36 months): Systematize environment templates by category, reducing the Specify/Build cycle from weeks to days. This unlocks a self-serve or lighter-touch GTM motion for smaller customers and enables Theta to scale without proportionally scaling the forward-deployed team.

Long term (36+ months): Become the standard environment substrate for enterprise AI deployment — the layer that sits between foundation models and business operations. The strategic end-state is a marketplace or platform where Theta-certified environments are reused and adapted across customers in the same industry, creating network effects at the environment level.

International expansion is a secondary consideration; the early focus should be depth in US enterprise before geographic scaling.

---

## 10. What Is Missing from Public Data

- **Revenue and customer traction:** No public ARR, customer count, or case study data is available. The company is very early (P25 batch, 2025) with 7 people.
- **Proprietary training methodology:** The degree to which Theta uses genuinely novel RL techniques versus standard RLHF pipelines is unclear. The defensibility of the technical approach needs deeper diligence.
- **Founder backgrounds:** Rayan Garg, Tanmay Sharma, and Gurvir Singh have minimal public bio information. Prior ML systems experience, enterprise sales history, or domain expertise must be verified in diligence.
- **Environment construction cost and scalability:** The forward-deployed model is resource-intensive. It is unclear how many environments are under construction, what unit economics look like per engagement, and at what point professional services cost becomes prohibitive to margin expansion.
- **Model agnosticism:** Whether Theta's environments are tied to specific model providers or portable across models matters enormously for long-term defensibility as model quality commoditizes.
- **Customer retention data:** Given the early stage, there is no churn data available. The stickiness hypothesis is theoretically strong but empirically unproven.

---

## 11. Founder Interview Questions

1. What were your respective backgrounds before Theta, and what specific experience gives you an edge in building training environments for enterprise AI agents — have any of you built RL systems or large-scale data pipelines at a prior company?

2. Walk me through your first two or three paying customers: how did you find them, what workflows are you training agents on, and what quantitative outcome have those agents achieved versus the human baseline?

3. How do you construct the human expert data component of your environments — do you employ in-house domain experts, use contractors, or rely on the customer's own employees to generate demonstrations, and how does that cost scale?

4. At what point in the engagement does a customer see an agent outperform or match human performance, and what does your success metric framework look like in a customer contract?

5. What is stopping Anthropic or OpenAI from offering a custom environment product that achieves the same specialization using their model fine-tuning pipelines and professional services teams?

6. How model-agnostic is your environment infrastructure — if a customer's preferred model provider changes, does the environment need to be rebuilt or does it port?

7. Describe your forward-deployed team economics: how many Theta engineers does a single engagement require, for how long, and what does that imply for your revenue per engagement versus fully-loaded cost?

8. What is your strategy for moving from a professional services GTM to a scalable product-led motion — what would the product look like when environment construction is largely automated?

9. How do you think about vertical focus versus horizontal expansion — is there a vertical where you have already built enough environment templates to dramatically reduce time-to-value for the second customer in that vertical?

10. If you raise a Seed round, what are the three or four specific milestones — in terms of customer count, ARR, and technical capability — that you are targeting before a Series A, and what is the biggest execution risk between here and there?
