# Investment Memo: hiloop
**YC Batch:** S26 | **Stage:** Pre-seed / Early | **Location:** San Francisco, CA | **Team:** 2 | **Founded:** 2026

---

## 1. Industry Reality and Underlying Pain

The ability to train and improve AI models has become a core competitive advantage for companies across every industry. Yet the infrastructure for running the iterative experimentation loops required for model improvement -- what the founders call "autoresearch" -- remains primitive and artisanal. A typical ML team today tracks experiment state in markdown files, manages compute manually, struggles to reproduce results across runs, and spends enormous engineering time on scaffolding rather than on actual research. When Andrej Karpathy released his autoresearch framework in early 2026, demonstrating that an agent with a verifiable metric could autonomously stack improvements across hundreds of overnight experiments, it crystallized a category: AI systems that improve themselves. The problem is that this capability is bottlenecked by infrastructure. Running autoresearch at meaningful scale requires compute orchestration, experiment lineage tracking, reproducibility guarantees, and statistical verification that no existing tool provides in an integrated way.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make 2026 the inflection point for this problem. First, LLM capability has reached the point where agents can genuinely propose, run, and evaluate experiments with minimal human guidance -- autoresearch is now technically feasible, not just theoretically interesting. Second, the cost of compute has dropped to levels where running thousands of parallel experiments is economically viable for companies beyond the frontier labs, opening the problem to a much broader set of teams. Third, competitive pressure in AI products is intensifying: teams that can iterate on model performance faster than competitors will win, making autoresearch infrastructure a strategic priority rather than a research curiosity. Labs like Recursive and Mirendil are already building recursive self-improvement systems; the teams building applications on top of models urgently need the same loop. The category is real, the timing is right, and no infrastructure company has emerged to own it.

---

## 3. What Customers Did Before

Without hiloop, teams running autoresearch or model optimization cobble together:

- **Manual tracking in markdown/Notion**: Experiment state in flat files with no lineage, no reproducibility guarantee, and no way to query across thousands of runs.
- **MLflow / Weights & Biases**: Experiment tracking tools built for human-run workflows; not designed for agent-driven experimentation at scale, and lacking compute orchestration or snapshot/fork capabilities.
- **Bespoke cloud scripts**: Custom Kubernetes or AWS Batch setups requiring significant infra engineering overhead with no built-in observability designed for the autoresearch loop.
- **Single-machine sequential runs**: Karpathy's original autoresearch runs one experiment at a time; scaling to parallel experimentation requires infrastructure that does not exist off the shelf.
- **Ray / Kubeflow**: General-purpose distributed compute frameworks not purpose-built for the snapshot/fork/restore model that autoresearch requires.

The result is enormous engineering overhead, poor reproducibility, wasted compute on repeated dead ends, and an effective scaling ceiling determined by what one researcher can manage manually.

---

## 4. Product Mechanics

hiloop provides infrastructure purpose-built for the autoresearch loop with three core primitives:

**1. Snapshottable, Forkable Compute**: Compute that can be checkpointed at any state, forked to explore a branch, and restored to any prior snapshot. This mirrors the mental model of version control (like Git) but applied to running experiments. An agent can try an idea, abandon it, and restore the parent state without re-running from scratch -- dramatically reducing compute waste on dead ends. Secrets are brokered so that agent sandboxes never see raw credentials.

**2. Unified Observability (Every Run, One Trace)**: Every experiment generates a single queryable trace regardless of what harness is used. The key design insight is "capture low, reconstruct high" -- record raw, low-level events and reconstruct higher-level views through the query engine, rather than betting on a fixed schema that becomes obsolete as agent architectures evolve.

**3. Flexible Annotation System**: A schema-registered annotation primitive lets teams attach structured, queryable facts to any point, range, or run. These annotations land in the same columnar store as raw telemetry and are queryable via SQL, enabling teams to define their own evaluation criteria without waiting for hiloop to ship a feature for each specific use case. Performance benchmarks show the typed columnar approach delivers 8-16x query speedups over generic JSON blob storage (100ms vs. 800ms filtering on 20M rows; 50ms vs. 1.1s for aggregations).

**Deployment**: Both hosted and customer-cloud (on-prem) deployments supported.

---

## 5. Key Wedge and Differentiation

hiloop's primary wedge is **first-mover positioning in a category that is just emerging**. The autoresearch infrastructure category effectively did not exist before Karpathy's 2026 demonstration; hiloop is building the definitive infrastructure for it while the category is still being defined. The technical differentiation is built around three design choices that competitors will struggle to replicate quickly:

1. **Decoupled architecture**: Infrastructure (compute, observability, storage) is fully decoupled from the harness, meaning any existing autoresearch loop can use hiloop without rewriting. This dramatically lowers adoption friction.
2. **Snapshot/fork primitive**: This is a non-obvious but critical capability for autoresearch -- it maps compute lifecycle management onto the branch model that researchers already think in, and it is not available in any existing ML infrastructure tool.
3. **Schema-first annotations**: The flexible, versioned annotation system avoids the "opinionated eval framework" problem that plagues competitors like MLflow, which assume the user wants a specific type of evaluation output.

The 2-person founding team's background (both ex-Reducto, where they built ML infrastructure for production AI systems) gives them specific credibility with the ML engineering community they are selling to.

---

## 6. Customer Profile

**Primary ICP**: ML engineering teams at companies where model performance is a core product differentiator -- AI infrastructure companies, latency-sensitive AI applications, companies fine-tuning domain-specific models. Teams already running some form of automated experimentation loop and hitting the scaling ceiling of bespoke infrastructure.

**Secondary ICP**: AI research labs (non-frontier) and enterprise AI teams that are post-training foundation models for specific tasks where general models are insufficient.

**Qualification signal**: The ideal customer can clearly articulate a metric they want to optimize and has already written some form of evaluation harness. If they can measure it, hiloop can help them climb it.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed; the product is in early access. Given the infrastructure nature of the product, the natural pricing architecture is:
- **Compute-based usage pricing**: Charge based on compute hours provisioned through the hiloop API, with a margin over underlying cloud costs. This aligns incentives -- as customers run more experiments, they pay more.
- **Platform fee**: A base subscription for observability, annotation, and lineage features regardless of compute volume. Likely in the $2K-$10K/month range for team access.
- **On-prem/enterprise tier**: Fixed-fee enterprise contracts for customer-cloud deployments, likely in the $50K-$200K/year range for larger ML teams.

The business model naturally scales with customer success -- teams that find autoresearch valuable run more experiments and generate more compute revenue.

---

## 8. Competitive Landscape

| Competitor | Category | Gap vs. hiloop |
|---|---|---|
| Weights & Biases | ML experiment tracking | No compute orchestration; no snapshot/fork; human-centric UI, not agent-centric |
| MLflow | Experiment tracking | Open-source, self-managed; no agent-native design; limited scale |
| Ray | Distributed compute | General-purpose; no autoresearch-specific primitives |
| Kubeflow | ML workflow orchestration | Heavy Kubernetes setup; no snapshot/fork; not agent-native |
| Modal | Serverless GPU compute | Compute only; no experiment lineage, observability, or annotation layer |
| Karpathy autoresearch (OSS) | Reference implementation | Single-machine, markdown-based; no scale |

The competitive risk is primarily from W&B or MLflow adding autoresearch-specific features -- both have the distribution and ML infrastructure relationships. hiloop's response must be to move faster, build deeper snapshot/fork capabilities, and lock in reference customers before W&B pivots.

---

## 9. Expansion Path

**Phase 1 (Current)**: Early access with developer-facing ML teams; validate the snapshot/fork primitive and annotation system with 5-10 design partners actively running autoresearch.

**Phase 2**: Launch general availability with self-serve compute-based pricing; build community around the autoresearch use case (blog content, open-source reference implementations, conference presence at NeurIPS, MLSys).

**Phase 3**: Expand from individual ML teams to platform teams supporting multiple internal research groups -- organizational-level experiment lineage, cross-team annotation schemas, compliance and audit features.

**Phase 4**: As AI agents become pervasive, autoresearch infrastructure becomes the equivalent of CI/CD for AI -- every team running AI in production needs a continuous improvement loop. hiloop could become the "GitHub Actions for model improvement."

**Adjacent expansion**: The annotation and lineage primitives built for ML research are also applicable to AI agent evaluation (red-teaming, safety testing, alignment research) -- a potential expansion into the AI safety tooling space.

---

## 10. What Is Missing from Public Data

- No revenue or design partner count disclosed; the company is in early access mode as of Summer 2026
- The founding team is 2 people -- no information on hiring plans or how they intend to build infrastructure sales relationships given no apparent enterprise sales background
- Compute pricing margins are not disclosed; the economics of reselling cloud compute can be challenging at scale
- No information on how hiloop handles the diversity of harnesses (Python scripts, bash, Docker containers, notebooks) in practice -- the "bring your own harness" claim needs validation
- Benchmark claims (8-16x query speedups) are from internal benchmarks and need independent validation
- The Erdos Miller image in the index.md may indicate an early design partner or advisor relationship worth exploring

---

## 11. Founder Interview Questions

1. Karpathy's autoresearch is the founding insight -- how many teams have you spoken with who are actually running something that looks like autoresearch today versus teams that are theoretically interested but not yet doing it? What is the true TAM of "teams who need this right now" versus "teams who will need this in 18 months"?

2. The snapshot/fork primitive is the most differentiated technical capability you describe. How does it work in practice when a customer brings their own harness -- what does the agent need to do to trigger a snapshot, and how do you handle harnesses that have external state (database writes, API calls, etc.) that cannot be snapshotted?

3. Weights & Biases has deep ML engineering relationships and could theoretically ship a snapshot/fork feature. What is your moat once they recognize the autoresearch infrastructure category as a priority?

4. You support both hosted and customer-cloud deployments. What is the rough split in early conversations, and for customer-cloud, how long does the typical deployment take? Infra sales cycles can be long and resource-intensive for a 2-person team.

5. The annotation system is a flexible primitive rather than an opinionated eval framework. This is a smart design choice, but it requires customers to invest in defining their own schemas. Who at the customer does that work -- ML engineers, researchers, or ops -- and how long does it take to get the first schema running?

6. How do you handle compute cost transparency for customers? If hiloop is provisioning and billing compute on their behalf, customers need to trust your billing accuracy and cost attribution, especially at scale. What is the billing architecture?

7. You mention teams where "performance is the product" -- latency, accuracy, cost. What specific verticals have proven most receptive in early conversations -- primarily model fine-tuning companies, AI-native product companies, or large enterprise AI teams?

8. Karan comes from ML infrastructure at Reducto and DynamoAI; Thomas comes from ML engineering at Discord, Reducto, and others. What is the specific design partner conversation that convinced you the autoresearch infrastructure gap was the right company to build, versus other ML infra opportunities you could have pursued?

9. The blog post references "thousands of experiments in parallel" -- what is the practical compute scale hiloop can currently handle, and what is the infrastructure path to 10,000 concurrent experiments for a large enterprise customer?

10. What is the go-to-market motion for the first 20 customers? Are you relying on founder-led outbound to ML engineers you know from your networks at Reducto and Discord, or are you betting on content marketing and the YC launch community to drive inbound?
