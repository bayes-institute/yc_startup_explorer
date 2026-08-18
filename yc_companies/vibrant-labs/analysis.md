# Vibrant Labs -- Investment Memo

**Batch:** W24 | **Stage:** Seed | **Team:** 6 | **Location:** San Francisco
**Founders:** Jithin James (jjmachan), Shahul ES (ikka)
**Website:** https://vibrantlabs.com | **GitHub:** https://github.com/vibrantlabsai

---

## 1. Industry Reality and Underlying Pain

The frontier of AI capability is shifting from language understanding to autonomous agent execution. But training agents to reliably perform long-horizon tasks requires a fundamentally different data infrastructure than what powered LLMs. Language models were trained on internet-scale text; agent training requires interaction data from environments that simulate real tasks, complete with observations, actions, rewards, and failure modes.

The current approach is a bottleneck: human engineers hand-build evaluation environments and reward functions for each new task category. This is slow, expensive, and linear -- every new capability requires a new human-crafted environment. As agents become longer-horizon and tackle more complex workflows (ITSM, e-commerce operations, web automation), the environment engineering cost accelerates faster than the compute cost.

Vibrant Labs' ITSMBench research quantifies the depth of the problem precisely. Frontier models (Claude Opus, GPT-5.6, Qwen3, GLM) achieve pass@4 scores above 0.88 on enterprise tasks, meaning they can solve tasks at least once across four attempts. But pass^4 scores -- all four independent attempts correct -- drop below 0.40 for the best models and below 0.21 for others. The reliability gap is not a model capability problem; it is a training data and evaluation infrastructure problem. Agents are not being trained on the right kind of repeated-success signal.

---

## 2. Why This Problem Deserves a Company Now

The timing is driven by the convergence of three trends. First, the major AI labs (OpenAI, Anthropic, Google, Meta, Mistral) are actively moving from pre-training to post-training as the primary competitive battleground. Post-training -- RLHF, RLAIF, reinforcement learning from environment feedback -- requires environments. Demand for environment-scale data is exploding.

Second, the research community is reaching consensus that open-endedness and unsupervised environment design are necessary for training generalist agents. No team can hand-engineer all the environments needed; automated environment generation is not just convenient, it is required. Vibrant Labs is building exactly this infrastructure.

Third, Vibrant Labs is positioned uniquely as the team that built Ragas -- the most widely adopted open-source framework for LLM evaluation -- and is now applying those evaluation insights at the environment-generation layer. This is a natural product evolution with a pre-existing community of developer relationships.

---

## 3. What Customers Did Before

AI labs and research teams building post-training pipelines currently have three alternatives:

1. **Hand-build environments in-house:** Teams like DeepMind, Google Research, and academic labs manually engineer environments for each new capability. This is expensive, slow, and produces narrow evaluations that do not generalize.
2. **Use existing public benchmarks:** Benchmarks like WebArena, SWE-Bench, and GAIA provide static tasks, but static benchmarks are quickly saturated -- agents overfit to known distributions and benchmark performance diverges from real-world capability.
3. **Use simulation engines (Unity, MuJoCo, custom ITSM simulators):** These require significant domain expertise to configure and do not auto-generate new task distributions or adapt to agent capability levels.

None of these approaches provide the self-evolving, autonomously scaled environment infrastructure that post-training at frontier scale requires.

---

## 4. Product Mechanics

Vibrant Labs operates as an applied research lab selling data and environment infrastructure to frontier AI labs and enterprise AI teams. The product suite spans:

1. **Autoscaled RL environments:** Mechanisms for autonomous environment design -- generating new tasks, expanding difficulty distributions, and targeting specific capability gaps without human engineering for each new task.
2. **Open-endedness research:** Systems that generate an unbounded curriculum of tasks so agents are never able to saturate the training distribution. Key projects include Tau2-Infinity (autonomously mining hard tasks for tool-use agents) and Ecom Bench (verifiable shopping tasks on the live web).
3. **Self-evolving benchmarks:** Benchmarks that update their task distributions as models improve, preventing saturation. ITSMBench is the first release in the Enterprise Worlds family of executable enterprise gyms.
4. **Enterprise World deployments:** Full simulated enterprise environments (ITSM tenants, MSP configurations, 900+ interconnected records, 93 typed tools) used both for evaluation and as training data sources.

The research artifacts (ITSMBench, Ragas) serve as distribution and credibility engines -- published results attract frontier lab attention before any sales conversation.

---

## 5. Key Wedge and Differentiation

The primary wedge is the Ragas community. Ragas is one of the most widely used open-source LLM evaluation frameworks, and Vibrant Labs carries that community trust, GitHub presence, and frontier lab relationships into the agent environment space. This is not a cold-start: the team already has relationships with decision-makers at labs who need what they are building next.

The technical differentiation is the focus on verifiable, deterministic reward environments. ITSMBench rewards are computed directly from database state hashes -- not from LLM-as-judge or human review. This makes training signal reliable and reproducible, which is critical for post-training pipelines that need to compare model versions across runs.

The third differentiator is open-endedness as a research direction. Most commercial players in the AI training data space sell static datasets. Vibrant Labs is betting that the value is in the mechanism that generates novel environments, not in any particular dataset -- which creates an architectural moat that static dataset providers cannot replicate.

---

## 6. Customer Profile

**Primary buyers:** Frontier AI labs (OpenAI, Anthropic, Google DeepMind, Meta AI, Mistral, Cohere) building post-training pipelines for agentic models. The buying decision lives with post-training team leads or heads of alignment research.

**Secondary buyers:** Enterprise AI teams at companies deploying autonomous agents for business workflows (IT service management, e-commerce operations, customer support) who need evaluation infrastructure before safely deploying agents in production.

**Tertiary:** Academic research labs benchmarking agent capability -- low-revenue but high-distribution, driving publication citations and community adoption.

---

## 7. Business Model and Pricing

The pricing model is not public. Based on the product profile, likely paths include:

- **Data licensing:** Annual or per-dataset licenses to frontier labs for RL training data (environment trajectories, task distributions). Comparable deals in the AI training data space range from $500K to multi-million dollar annual contracts.
- **API access:** Pay-per-task access to live environment infrastructure for ongoing evaluation and fine-tuning runs.
- **Research partnership agreements:** Custom co-development arrangements with frontier labs combining data access, custom environment design, and shared publication rights.

The open-source strategy (Ragas, ITSMBench, Enterprise Worlds) functions as a top-of-funnel that establishes credibility with technical buyers and reduces the cost of enterprise sales.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Scale AI / Surge AI:** Large-scale RLHF data collection businesses. Focused on human feedback, not autonomous environment generation. Different axis of competition but overlapping buyer set.
- **Coactive AI / Imbue:** Companies working on agent training infrastructure and evaluation. Less focused on open-endedness specifically.
- **Frontier lab internal teams:** OpenAI, Anthropic, and Google build their own environments in-house. The risk is disintermediation if labs decide environment generation is core IP.

**Research competitors:**
- **CAMEL, AgentBench, WebArena teams:** Academic environment builders. Less resourced, static benchmarks, no commercial focus.

**Differentiation:** Vibrant Labs is the only commercial entity explicitly focused on autonomously scaling environments for post-training at the intersection of open-endedness research and production-grade evaluation infrastructure. This is a narrow niche that is expanding rapidly as post-training becomes the dominant AI investment axis.

---

## 9. Expansion Path

**Near-term:** Release Enterprise Worlds environments beyond ITSM (e-commerce, customer support, legal operations, financial workflows). Each new domain expands the addressable market for both data licensing and evaluation infrastructure.

**Medium-term:** Build the platform layer -- an API that allows any AI lab to specify capability targets and receive auto-generated environment distributions. This transitions Vibrant Labs from a data vendor to an infrastructure provider with platform-level margins.

**Long-term:** As autonomous agents become production-deployed in enterprises, Vibrant Labs' environments become the testing ground before deployment -- a compliance and safety evaluation layer. This creates a recurring revenue stream tied to agent deployment volumes, not just training runs.

**Ragas integration:** Re-integrating Vibrant Labs' environment infrastructure with the Ragas evaluation framework creates an end-to-end system: build an application, evaluate it with Ragas, train the underlying model on Vibrant Labs environments. This vertical integration story is compelling to frontier labs looking to reduce vendor count.

---

## 10. What Is Missing from Public Data

1. **Revenue and customer composition:** Who is paying, how much, and in what contract structure? Are frontier labs customers or only users of open-source artifacts?
2. **Ragas relationship:** The transition from Ragas (LLM evaluation) to Vibrant Labs (agent environment infrastructure) is not clearly explained. Is Ragas still being maintained? How do they relate commercially?
3. **Compute costs:** Generating and serving enterprise environments at scale is computationally intensive. What are the gross margins on data licensing vs. environment API access?
4. **Competitive moat timeline:** How long before a frontier lab with 10x the engineering resources replicates the core environment generation infrastructure? What is the defensibility of the specific research directions?
5. **Team composition:** With 6 people, the team is small for a company selling infrastructure to frontier labs. What is the hiring plan and which functions (research, engineering, sales) are next?
6. **Open-source vs. commercial tension:** ITSMBench and Enterprise Worlds are open-sourced. How does Vibrant Labs convert open-source users to paying customers, and where is the line between what is open and what is proprietary?

---

## 11. Founder Interview Questions

1. You built Ragas as an open-source LLM evaluation framework and are now building autonomous RL environments for post-training -- how does the Ragas community translate into paying customers for Vibrant Labs, and which frontier labs are currently paying for your data or infrastructure?

2. ITSMBench shows a dramatic gap between pass@k and pass^k for all frontier models. Is the training signal from your environments closing that gap for the labs using your data, and do you have before/after performance data from any customer?

3. Your core research bet is on open-endedness and unsupervised environment design. What would it take for a frontier lab to replicate your environment generation infrastructure in-house, and what is your moat beyond current research lead time?

4. You are a team of 6 selling to organizations with hundreds or thousands of engineers. How are you structuring the sales motion -- is it researcher-led outreach, inbound from open-source, or something else?

5. How do you think about the tension between publishing your research openly (which builds credibility) and protecting the proprietary infrastructure that makes your commercial product valuable?

6. What is the gross margin structure of your business -- are you selling data artifacts at high margin, or running compute-intensive environment infrastructure at lower margin?

7. Shahul's Kaggle GrandMaster background and Jithin's open-source background are both community-facing credentials. What enterprise sales experience does the team have, and how are you building that capability for frontier lab contracts?

8. Enterprise Worlds is described as a family of environments. What is the sequencing -- which domains come after ITSM, and what determines your prioritization of new environment domains?

9. The pass^k vs. pass@k gap you document suggests frontier models are not reliably completing enterprise tasks. Are your environments primarily used for evaluation (identifying this gap) or for training (closing it), and how does revenue correlate to each use case?

10. You pivoted from LLM evaluation (Ragas) to agent environment infrastructure (Vibrant Labs). What did you learn from Ragas users that led you to this direction, and are there any Ragas-specific monetization paths you are leaving behind?
