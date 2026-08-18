# Kairos -- Investment Memo

**Batch:** Spring 2025 (P25)
**Stage:** Pre-seed / Early
**Team:** 3
**Founder:** Shivum Pandove -- ML/CS at Carnegie Mellon; scaled 3+ startups as SWE/PM from 0 to 1; deep learning research across computational biology labs
**Product:** Telos -- experience-based learning layer for AI agents; applied AI deployment for critical industries
**YC Partner:** Andrew Miklas

---

## 1. Industry Reality and Underlying Pain

Enterprise AI adoption in regulated industries -- banking, insurance, healthcare, legal -- is blocked not by the capability of frontier models but by their reliability in production. The gap is structural. Public benchmarks routinely demonstrate that general-purpose models score 98-99% on commodity tasks (telecom customer service) but collapse to 33-37% on complex, policy-dense workflows like banking (tau-Banking benchmark). The failure modes are specific: models lose track of task state across long interactions, fail to follow policy when it is scattered across 698 documents, call the wrong tools or omit required actions, and terminate early without completing required database end-state changes.

This last-mile reliability gap is what separates a compelling pilot from production deployment. Regulated industries require deterministic, auditable, policy-compliant outputs. A 37% success rate on a banking workflow means 63% of customer interactions either fail outright or require human intervention -- precisely the cost the operator wanted to eliminate.

Fine-tuning and reinforcement learning are the traditional answers, but both are expensive to rebuild every time a better base model ships, require proprietary first-party data pipelines, and are not portable across the rapid model upgrade cycle that enterprises now face. The field moves fast enough that a fine-tuned GPT-5 is obsolete the day GPT-5.5 ships.

---

## 2. Why This Problem Deserves a Company Now

The timing is acute for two reasons:

First, the capability-reliability gap is widening. Frontier models are improving fast on general intelligence, but production deployment in regulated verticals demands workflow-specific reliability that general training does not provide. The gap between "impressive demo" and "passes compliance review" is as large as ever.

Second, the model cycle is now faster than fine-tuning cycles. A 6-month fine-tuning project produces an asset that is obsolete before the customer renews. Enterprises in regulated industries need an approach to reliability improvement that is model-agnostic and portable -- so they can ride the cost curve down as open-weight models improve without rebuilding their reliability investments from scratch.

Kairos's "Telos" learning layer is built specifically for this constraint: learned procedures are stored outside model weights as transferable operational knowledge, allowing the same accumulated experience to be pointed at a new base model without retraining.

---

## 3. What Customers Did Before

Before specialized deployment layers like Telos, enterprises in critical industries handled the reliability gap through:

- **Extensive manual prompt engineering**: teams of ML engineers iterating on prompts for weeks or months. Results are brittle, non-transferable, and degrade when model providers update their underlying models.
- **Human-in-the-loop escalation**: routing uncertain or high-stakes interactions to human agents, preserving a cost center rather than eliminating it.
- **Traditional fine-tuning**: requiring substantial labeled data collection, training infrastructure, and a rebuild cycle every time the base model changes.
- **Avoiding agentic AI entirely**: sticking to retrieval-augmented generation for narrow question answering, declining to deploy agents on workflows that require multi-step action sequences.
- **Slow, conservative pilots**: spending 12-18 months in evaluation before any production commitment, with pilot scope so narrow that the economic case never materializes.

---

## 4. Product Mechanics

Kairos's core technical IP is Telos, an experience-based learning layer. The mechanism:

**Learning from traces**: Telos runs agents on tasks (using training-split workflow traces), observes successes and failures, and converts that experience into procedural memory -- structured representations of what worked and what failed, stored outside the model weights.

**Guiding inference**: At runtime, the agent retrieves relevant procedural memory before acting on new tasks. This guides tool selection, policy application, and multi-step sequencing without modifying the underlying model.

**Model portability**: Because learned procedures are not baked into weights, they survive model upgrades. When GPT-5.5 is replaced by the next version, Telos points the same accumulated operational knowledge at the new base model without a rebuild.

**Empirical results**: Tested on tau-Banking (the hardest domain in tau-bench, 3-4x harder than retail/telecom), Telos improved GPT-5.5 pass rate from 37% to 50% -- a 24% relative improvement in Pass^1 under lean bm25 retrieval. Pass@4 (any trial solves the task) jumped from 37% to 50%. Reward per inference dollar rose 18%, from $0.33 to $0.39 per dollar. The learning layer added approximately 5% cost per trial while returning 24% more task completions.

The same approach was also tested on open-source self-hosted models (Qwen3-27B), demonstrating that Telos can improve models running inside a customer's private cloud -- relevant for industries with data residency requirements.

**Deployment model**: Kairos embeds with the customer team, extracts operator expertise from domain specialists, encodes it into Telos procedures, and deploys specialized agents trained on the customer's first-party data. The framing is consultative deployment rather than a self-serve SaaS product.

---

## 5. Key Wedge and Differentiation

The core insight that differentiates Telos from fine-tuning and RL: **portability of learned procedures across model generations**. This is not a marginal improvement -- it is an architectural property that makes reliability investments durable in a world where base models change every 6-12 months.

Additional differentiators:

- **No weight modification**: Telos does not produce new model weights, eliminating the need for training infrastructure, GPU clusters, and rebuild pipelines. This dramatically lowers the cost and time of the reliability improvement loop.
- **Transparency**: Stored procedures are inspectable and editable by operators. This is compliance-relevant in regulated industries where AI decision logic must be auditable.
- **Self-hosted compatibility**: Open-weight models running in a customer's private cloud can use Telos, supporting data residency and security requirements common in banking, insurance, and healthcare.
- **Cost efficiency**: The combination of self-hosted open models plus Telos can match frontier API performance at lower total cost -- a material advantage when agentic workflows bill per token at scale.

Kairos also differentiates by approach: rather than selling a platform that customers learn to operate, they embed with domain teams to extract tacit operator expertise and encode it. This services-intensive model is well-suited to regulated industries where the deployment work (compliance review, eval suite design, stakeholder trust-building) is as important as the technology.

---

## 6. Customer Profile

**Primary target**: Category leaders in regulated industries with high-volume, complex, policy-dense workflows. Banking (customer service, fraud investigation, onboarding), insurance (claims triage, underwriting support), healthcare (prior authorization, clinical documentation), and legal operations (contract review, compliance monitoring).

**Buyer profile**: Chief Digital Officer, VP of AI/ML, or Head of Operations at a mid-to-large financial institution, insurance carrier, or healthcare system. These buyers have already spent budget on AI pilots that failed to reach production and are looking for a deployment partner that can close the reliability gap.

**User**: The agents themselves, running on production infrastructure. Kairos's Telos layer operates at the agent system level, not at the end-user interface.

**Sales motion**: Enterprise consultative sale. Kairos embeds with the customer team, which implies a longer sales cycle and higher ACV -- appropriate for regulated industry deployment where the compliance review alone can take months.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. The embedded deployment model suggests:

- **Initial engagement**: Professional services or implementation fee for the embedding phase -- Kairos extracts operator expertise, builds the eval suite, and deploys Telos-enhanced agents.
- **Recurring**: Likely a platform subscription for ongoing Telos inference, model management, and continued learning loop operation, possibly combined with success-based pricing tied to task completion rates or deflection metrics.
- **Open-source model arbitrage**: Kairos's ability to deploy open-weight models at lower cost than frontier APIs could be packaged as a cost-reduction value proposition alongside the reliability improvement -- a dual ROI story.

The consultative model creates high switching costs (Kairos has encoded institutional knowledge into procedures that only run on their infrastructure) but limits scalability unless the deployment motion can be productized.

---

## 8. Competitive Landscape

| Competitor | Approach | Gap vs. Kairos |
|---|---|---|
| Sierra AI | Full-stack CX agent platform, proprietary | Not portable across models; no self-hosted option |
| Ema | Horizontal enterprise agent platform | Not specialized for regulated workflows; no learning layer |
| Cognigy / Genesys AI | Contact center AI, deterministic flows | Not LLM-native; limited to scripted dialog |
| Model fine-tuning vendors (Scale AI, Imbue) | Produce new model weights | Not portable; requires rebuild every model generation |
| RL/RLHF platforms | Improve models via reinforcement learning | Modifies weights; rebuild overhead; not model-agnostic |
| Custom internal AI teams | In-house model fine-tuning | High cost; slow; weight portability problem applies |

The most dangerous competitor is Sierra AI, backed by prominent investors and deeply embedded in regulated CX workflows. Sierra has significant distribution and brand in the enterprise. Kairos's differentiator is the Telos portability claim and the open-source model support -- but if Sierra builds a similar experience layer, the product gap narrows.

---

## 9. Expansion Path

**Near-term**: Close 2-3 anchor enterprise customers in banking or insurance to validate the commercial model and produce reference deployments with measurable ROI (task completion rate improvement, deflection rate, cost per resolution).

**Medium-term**: Productize the Telos harness -- moving from bespoke deployments to a repeatable platform that new customers can onboard faster. Build a library of pre-trained procedure templates for common regulated workflows (fraud investigation, account servicing, claims triage).

**Long-term**: If the portability thesis holds, Telos could become the reliability layer that sits between any enterprise and any frontier or open-source model -- a durable infrastructure play as the model vendor landscape consolidates. Potential to expand into:
- Cross-model benchmarking and selection as a service (which base model plus Telos configuration is optimal for your workflow?)
- Compliance documentation automation (generating the audit artifacts regulated industries need before deployment)
- A marketplace of Telos procedure packages for common regulated industry workflows

---

## 10. What Is Missing from Public Data

- **Revenue and customer count**: No disclosed paying customers, ARR, or pilot commitments.
- **Team depth**: Only one founder is listed publicly. A 3-person team executing an embedded enterprise deployment model in regulated industries is very thin -- unclear who is doing sales, compliance navigation, and delivery simultaneously.
- **Pricing structure**: No indication of whether initial engagements are services-priced or SaaS-priced, or how unit economics work at scale.
- **Benchmark context**: The tau-Banking result is impressive but comes from a held-out test split the team constructed, not a submission to the public leaderboard. The retrieval setup (lean bm25 vs. alltools) differs from the public benchmark, making direct comparison to other published results imprecise.
- **Production deployments**: No case studies or production deployments are cited. All evidence is benchmark-based.
- **Telos mechanism details**: The description of Telos as "experience-based learning" is conceptually clear but technically underspecified -- what exactly is stored (trajectories, rules, retrieved examples, a fine-tuned retriever?), and how is retrieval managed at inference time?

---

## 11. Founder Interview Questions

1. Telos achieved a 24% relative improvement on tau-Banking -- what is the mechanism precisely? Is stored procedural memory a structured retrieval system, a trajectory library, a fine-tuned retriever, or something else?

2. You have a 3-person team pursuing embedded deployments in heavily regulated industries. How are you managing sales, compliance navigation, and technical delivery simultaneously, and when do you expect to make your first non-engineering hire?

3. The portability claim -- that Telos works across model generations without rebuilding -- is the core value proposition. What is the empirical evidence for this beyond the GPT-5.5 and Qwen3 results, and what happens when a new model architecture has fundamentally different tool-calling behavior?

4. Your go-to-market is consultative and embedded. What does the unit economics look like for a typical first engagement -- revenue, time-to-value, team hours invested -- and at what scale does the model become self-sustaining?

5. Sierra AI is well-funded and embedded in regulated CX workflows. What is the specific conversation you have when a prospect says they are already evaluating Sierra, and what evidence do you offer that Telos outperforms Sierra's approach?

6. You mention that Telos can run on self-hosted open-weight models inside a customer's private cloud. How many of your current prospects or pilots are requiring this, and what does the on-premises deployment architecture look like?

7. The tau-Banking benchmark setup uses your own train/test split rather than the public leaderboard submission. Have you submitted to the public leaderboard, and if not, why not?

8. Regulated industries have long procurement cycles. How are you funding operations during a 6-18 month enterprise sales cycle, and what is your runway at current burn?

9. You describe drawing out operator expertise already sitting inside the company -- what does that extraction process look like in practice, and how long does it take before Telos has enough procedures to measurably improve reliability?

10. What is the hardest workflow you have attempted to deploy Telos on, and what was the failure mode that was most difficult to eliminate?
