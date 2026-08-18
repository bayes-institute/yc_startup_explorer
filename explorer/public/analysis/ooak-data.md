# Investment Memo: Ooak Data

**Batch:** S26 | **Status:** Active | **Founded:** 2024 | **Team:** 5 | **Location:** Paris, France

---

## 1. Industry Reality and Underlying Pain

The AI industry has a data problem that is hidden by benchmark scores. Foundation model labs and enterprise AI teams can demonstrate impressive performance on standardized evaluations -- HumanEval, MMLU, GAIA, WebArena -- but those benchmarks systematically fail to predict real-world production performance. The gap between passed the benchmark and reliably completes actual work tasks is the central crisis of applied AI in 2024-2026.

The root cause is training and evaluation data quality. Current AI agents are trained and evaluated primarily on synthetic tasks, curated academic datasets, and simplified web environments. These bear little resemblance to the actual complexity of enterprise work: multi-tool workflows that span Slack, Gmail, Notion, Jira, and Salesforce; tasks that require understanding organizational context and implicit company-specific conventions; workflows where a single misstep early in a multi-step process cascades into failure. Synthetic benchmarks test whether a model can complete a simplified version of a task; real enterprise work tests whether it can navigate the full complexity of an actual organization.

The data problem has two dimensions. First, training data: agents trained on synthetic trajectories generalize poorly to real workflows because the distribution shift is large. Second, evaluation data: teams deploying AI agents have no rigorous way to measure whether their agents actually work in their environment before deploying them. Both problems require the same underlying asset -- real, complex, multi-step business workflow data -- and that asset barely exists.

---

## 2. Why This Problem Deserves a Company Now

The timing is determined by the state of the AI industry. The agentic AI wave -- AI systems that take sequences of actions to complete multi-step tasks -- is moving from research demos to enterprise deployment attempts. The failure rate in production is high (Ooak Data cites 80% of AI projects failing in production), and enterprises are beginning to recognize that the benchmark-to-production gap is a data and evaluation problem, not just a model problem.

Meanwhile, model labs are in an arms race to train more capable agents. The bottleneck is no longer compute or architecture; it is training data quality, particularly demonstration data that shows expert-level task completion in realistic environments. A company that has assembled the world's largest library of real business workflow data is positioned directly at the most constrained point in the AI development stack.

The S26 timing also reflects that the market for AI training data has matured to a point where enterprises are willing to engage in data licensing deals, and privacy and compliance frameworks (GDPR, CCPA) have sufficiently stabilized that anonymized data pipelines can be designed with confidence.

---

## 3. What Customers Did Before

The two customer types for Ooak Data have handled the data problem differently:

**AI labs and model developers** (buyers of training data): Previously relied on web scraping, synthetic data generation, and human annotation tasks. Web scraping produces breadth but lacks the structured, multi-step workflow format needed for agent training. Synthetic data is controllable but does not capture real-world complexity. Human annotation is expensive and slow and produces data that reflects annotator behavior rather than actual expert work patterns.

**Enterprises deploying AI agents** (buyers of evaluation environments): Previously had no rigorous evaluation infrastructure. They deployed agents into production and observed failures, or ran internal pilot programs that were too small and too curated to predict production performance. There was no off-the-shelf benchmark calibrated to their specific tool stack and workflow complexity.

Ooak Data is building the infrastructure to serve both needs simultaneously: real data that trains better agents, and environments that evaluate agents against realistic conditions.

---

## 4. Product Mechanics

Ooak Data operates a three-stage pipeline it calls Alexandria:

**Stage 1 -- Real Company Data Acquisition**: Ooak acquires raw operational data from actual companies -- Slack histories, Gmail threads, Notion documents, Jira tickets, GitHub repositories, Salesforce records, SharePoint files, and more. Companies are compensated for their data (the partner page cites up to $300K per company), which creates a supply-side market that incentivizes participation.

**Stage 2 -- Digital Twin Creation**: The raw data goes through an automated anonymization pipeline that removes names, dates, financial figures, addresses, and all personally identifiable information while preserving the structural relationships and organizational complexity. The output is a digital twin -- a synthetic organization whose workflows mirror a real company without exposing proprietary information.

**Stage 3 -- RL Environment Generation**: The digital twins are used to generate reinforcement learning environments with expert-level tasks calibrated against frontier models. Tasks are designed to be multi-step and multi-tool, and are specifically designed to expose model weaknesses rather than confirm strengths. The environments evolve as frontier models improve.

---

## 5. Key Wedge and Differentiation

The core wedge is the supply-side data acquisition model. By paying companies for their operational data rather than scraping or generating it, Ooak creates a proprietary dataset that cannot be replicated by competitors without going through the same acquisition process. The supply of real, complex, multi-year business workflow data from actual companies is inherently limited and cannot be manufactured.

The anonymization pipeline is the key technical capability that enables the supply-side model. Without robust, GDPR-compliant anonymization that preserves structural fidelity, companies would not participate. The anonymization approach (automated, deterministic, auditable, with regional data residency) is designed to address enterprise and regulatory concerns.

The calibration against frontier models is a differentiation against static benchmark datasets. Ooak environments are explicitly designed to remain at the edge of model capability as models improve, which prevents the dataset from becoming obsolete as it would with a fixed benchmark.

---

## 6. Customer Profile

**Primary buyers (data consumers)**: Frontier model labs (Anthropic, OpenAI, Google DeepMind, xAI, Mistral, Cohere) and large enterprise AI teams building proprietary agent capabilities. These buyers have the budgets and the specific need for high-quality agent training data.

**Secondary buyers**: Enterprise software companies building AI agent features into their products (Salesforce, Atlassian, Notion, ServiceNow) who need evaluation environments to test their agents before deployment.

**Data suppliers (partner companies)**: Companies with 2+ years of operational history across multiple tools. Particularly valuable are companies in the 11-200 employee range. Companies winding down are a notable supply pool -- they have no ongoing data privacy concerns and have high incentive to monetize their historical data.

---

## 7. Business Model and Pricing

Ooak Data has a two-sided business model:

**Supply side**: Pay companies for their data. The partner page indicates compensation up to $300K per company, with pricing based on years of history, company size, and tool coverage. This is a cost that scales with data acquisition but creates proprietary asset value.

**Demand side**: License the resulting training data and evaluation environments to model labs and enterprise AI teams. Revenue from selling to frontier labs can be very high-ACV (multi-million dollar deals) but concentrated in a small number of buyers.

The financial structure has a venture capital quality: high upfront data acquisition costs, high potential revenue from training data licenses, but a concentrated customer base (a handful of frontier labs) that creates customer concentration risk.

---

## 8. Competitive Landscape

**Scale AI**: The largest and most established AI data company. Scale has extensive human annotation capabilities and has moved into synthetic data generation. Primarily focused on RLHF and annotation rather than real-world workflow data, but represents the most resourced player in adjacent space.

**Surge AI / Sapien**: Human annotation and data labeling platforms. Different approach (human-generated rather than real company data) but competing for the same training data budget.

**Synthetic data vendors (Mostly AI, Gretel AI)**: Generate synthetic business data programmatically. The key difference from Ooak is that synthetic data does not capture real-world organizational complexity.

**WebArena / WorkArena / OSWorld**: Academic benchmark environments for agent evaluation. Static, not updated as models improve, and not derived from real company data.

**Foundation model labs building internal data teams**: The biggest strategic risk. Labs like Anthropic and OpenAI have resources to build their own data acquisition pipelines.

---

## 9. Expansion Path

**Near-term**: Build the Alexandria dataset to sufficient breadth and depth to be viable for frontier model training. The initial proof of value is a single significant license deal with a frontier lab.

**Medium-term**: Expand the data supply network internationally, leveraging the GDPR-compliant European pipeline to access European company data (which is underrepresented in existing AI training sets and therefore particularly valuable for European model development).

**Evaluation-as-a-Service**: Enterprise teams deploying AI agents need ongoing evaluation infrastructure, not just a one-time benchmark. A recurring revenue product that evaluates agent performance against continuously updated real-world environments represents a significant expansion of the business model.

**Vertical depth**: Build specialized datasets for high-value verticals (legal, healthcare, financial services) where workflow complexity and data richness are highest and where model performance gaps are most costly.

---

## 10. What Is Missing from Public Data

- Revenue and first customers: No disclosed data licensing deals. Has Ooak sold data to any frontier lab yet, or is the business pre-revenue?
- Data supply count: How many companies have participated in the Alexandria program, and what is the total dataset volume in terms of organizational coverage and workflow complexity?
- Anonymization validation: The anonymization pipeline is described but not independently verified. How robust is it in practice?
- Team composition: Thomas Aubry (CTO) is the only publicly identified founder. Who is the CEO, and what is the commercial and go-to-market background of the team?
- Competitive positioning against Scale AI: Scale is a well-resourced adjacent competitor.

---

## 11. Founder Interview Questions

1. The business depends on convincing companies to share their operational data in exchange for payment. What has the actual conversion rate been in your supply-side pipeline -- how many companies have you approached and how many have completed a data deal?

2. Frontier model labs are your primary buyers, but they also have the resources to build their own data acquisition pipelines. What is your theory for why Anthropic or OpenAI would pay Ooak for data rather than building their own version of Alexandria internally?

3. The anonymization pipeline is the technical core of your supply-side value proposition. How do you validate that it works correctly -- that identifying information is truly removed while structural fidelity is truly preserved -- and what is the failure mode if a customer company later discovers that identifiable information leaked through?

4. Your evaluation environments are calibrated against frontier models and are designed to evolve as models improve. What does that continuous calibration process look like operationally, and how much of it is automated versus requiring ongoing human judgment?

5. You are a Paris-based company in a market where the primary customers (frontier labs) are predominantly US-based. How does that affect your go-to-market, and do you see European model labs (Mistral, etc.) as a primary initial customer segment?

6. The data supply side has both operating companies and companies winding down as participants. The winding-down pool is a finite supply that depletes over time. What is your strategy for building a sustainable ongoing supply of new company data beyond the initial wind-down cohort?

7. Your research blog argues that synthetic benchmarks are fundamentally inadequate for testing real-world agent performance. Have you done a controlled study comparing agent performance on Ooak environments versus standard benchmarks, and do the results actually show the correlation gap you are claiming?

8. Scale AI is the most resourced competitor in the AI data space. Have you already competed with Scale for any deals, and what does the competitive dynamic look like from the buyer perspective?

9. The business model has high upfront costs (paying companies for data) and concentrated potential revenue (a handful of frontier labs). What does the financial model look like -- how much capital do you need to acquire enough data to close a first significant lab deal, and what does unit economics look like at scale?

10. In a world where frontier models continue improving rapidly, is there a risk that the evaluation environments you build today become too easy for next-generation models before you have time to monetize them? How are you thinking about the obsolescence risk in your benchmark design?
