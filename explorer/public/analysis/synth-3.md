# Investment Memo: Synth

**Company:** Synth
**Batch:** YC F24
**Category:** AI / Developer Tools / Reinforcement Learning
**Team Size:** 2
**Location:** San Francisco, CA
**Website:** usesynth.ai

---

## 1. Industry Reality and Underlying Pain

AI coding agents -- Codex, Claude Code, Cursor, Devin -- are moving from demos to production use. The bottleneck has shifted from can these agents write code at all to how do we reliably get them to perform well on specific, complex, long-horizon tasks? Every engineering team deploying coding agents faces the same set of frustrating, non-obvious problems: the agent performance is highly sensitive to prompt phrasing, context window composition, and model selection, but none of these variables have principled optimization methods. Teams iterate manually, informally, and expensively.

The underlying pain is an evaluation and optimization gap. Training a model to do a new task requires labeled data and GPU compute that most teams do not have. Prompting a model to do a task requires expertise in prompt engineering that is tacit, tribal, and non-transferable. And even when a team achieves good performance on a benchmark, deploying to production -- where the input distribution drifts from the benchmark -- reveals new failure modes. The research-to-production gap in AI agent development is real, costly, and growing.

---

## 2. Why This Problem Deserves a Company Now

**Agent adoption is accelerating rapidly.** Anthropic Claude Code, OpenAI Codex, and GitHub Copilot Workspace are all gaining enterprise traction in 2024-2025. Each new enterprise deployment creates a team that needs to configure, evaluate, and optimize agent behavior for their specific codebase and task distribution. This is a new and growing problem with no established solution.

**Prompt and context sensitivity is underappreciated.** Research published in 2023-2024 demonstrated that frontier model performance on coding benchmarks varies by 10-40% based solely on prompt engineering choices, with no corresponding change in model weights. Finding better prompts and context compositions is cheaper than fine-tuning and faster than waiting for the next model generation.

**Evaluation infrastructure is immature.** Most teams evaluate coding agents using ad hoc scripts, manual inspection, or industry benchmarks (SWE-bench) that do not reflect their actual task distribution. The gap between benchmark performance and production performance is a recognized pain point without a principled solution.

**The research-to-production handoff is broken.** Research engineers who develop improvements to agent behavior have no reproducible, inspectable way to document and transfer those improvements to production teams. The work lives in notebooks, chat logs, and individual memory.

---

## 3. What Customers Did Before

Before Synth, teams optimizing AI agent performance had no purpose-built tooling. Common approaches:

- **Manual prompt experimentation:** Engineers iterate on prompts ad hoc, tracking results in spreadsheets or informally. Non-reproducible, slow, dependent on individual intuition.
- **LLM observability tools (Langsmith, Braintrust, Weave):** Logging and tracing tools that show what happened but do not optimize anything. Useful for debugging but not for systematic improvement.
- **Academic benchmarks (SWE-bench, HumanEval):** Standardized task suites for model evaluation. Not customizable to specific codebases or task distributions.
- **DSPy / OPRO / automated prompt optimization frameworks:** Research-stage tools requiring significant ML expertise; not integrated with modern agent harnesses.
- **Ad hoc evaluation scripts:** Hand-written test suites for specific tasks. Brittle, not generalizable, no infrastructure for systematic comparison.

---

## 4. Product Mechanics

Synth product suite has three interconnected components:

**Stack (local operator cockpit):**
A local TUI (Terminal User Interface) application for macOS and Linux serving as the primary interface for research engineers working with AI agents. Stack provides:
- Real-time monitoring of agent run state, messages, and artifacts while work is in motion.
- Handoff management -- preserving continuity across fresh agent threads through handoff artifacts rather than replaying full conversation transcripts.
- MCP (Model Context Protocol) bridge for connecting agent clients (Codex, Claude Code, Cursor) to Synth hosted infrastructure.
- Local-first architecture with opt-in cloud sync.

**Managed Research (hosted AI workers):**
A cloud infrastructure product that allows teams to hand a repository and research goal to hosted AI workers, then inspect durable evidence of what was done:
- Worker orchestration and hosted workspace execution.
- Durable state: messages, task logs, checkpoints, artifacts, usage tracking, PRs, and final reports.
- Accessible via Python SDK (SynthClient().research), MCP integration, or web dashboard.

**Research Factory (multi-run programs):**
An extension of Managed Research that supports systematic multi-run evaluation programs -- running the same task across many configurations to hill-climb on performance. This is the optimization engine for prompt and context tuning.

OSS components include synth-optimizers (prompt and context optimization algorithms), StackEval (evaluation harness), and GEPA (general evaluation/prompt optimization framework).

The product philosophy is local first -- core workflows run on the user machine without a Synth account; hosted features (remote workers, cloud optimization, Research Factory) are opt-in.

---

## 5. Key Wedge and Differentiation

**Agent harness agnosticism.** Synth works with Codex, Claude Code, Cursor, and other coding agent environments. Rather than being tied to one provider ecosystem, Synth positions itself as the infrastructure layer above the agents -- the place where you configure, evaluate, and optimize regardless of which agent you are using.

**Reproducibility and durable evidence.** The core insight is that research trapped in a one-off chat is a fundamental problem for teams trying to systematically improve agent performance. Synth Managed Research produces inspectable, reproducible runs with full evidence trails -- a meaningful improvement over ad hoc notebook experimentation.

**Founder background.** Josh Purtell was employee number 3 and research scientist at Basis (AI agents for accounting), where he had hands-on experience with the exact problem Synth is solving. He also founded Politeia (AI policy analysis tool, acqui-hired by Halborn) and has a Math undergraduate background from Yale plus time-series ML research experience.

**Research engineer positioning.** Synth is explicitly positioned for research engineers -- a specific, high-leverage persona that sits between ML researchers and production software engineers. This persona is underserved by existing developer tools and has strong willingness to adopt infrastructure that makes them more productive.

---

## 6. Customer Profile

Primary user: Research engineers at companies deploying AI coding agents in production or at scale. This includes AI-first startups with dedicated agent research teams, large enterprise engineering organizations experimenting with Codex/Claude Code deployment, and ML platform teams responsible for improving agent performance.

Secondary users: Individual developers (power users of Claude Code, Cursor) who want to systematically evaluate and optimize their agent configurations without enterprise infrastructure.

---

## 7. Business Model and Pricing

No published pricing. The product architecture suggests multiple revenue levers:

Hosted compute via Managed Research and Research Factory provides usage-based billing for cloud compute consumed by hosted AI workers. API and SDK access will likely be a paid tier. Team and enterprise plans provide per-seat licensing for multi-user dashboard access. The local first, hosted features optional architecture is a smart bottom-up go-to-market -- individual research engineers adopt Stack locally without a procurement conversation, then upgrade to hosted features when they need scale or collaboration.

---

## 8. Competitive Landscape

| Competitor | Approach | Gap |
|---|---|---|
| Langsmith (LangChain) | Observability and tracing for LLM apps | Logging-focused; limited optimization; LangChain-centric |
| Braintrust | Eval and observability platform | Evaluation-focused; less agent harness integration |
| Weave (Weights and Biases) | ML experiment tracking extended to LLMs | Research-community focused; not agent-specific |
| DSPy (Stanford) | Automated prompt optimization framework | Research tool; not production-integrated |
| Inspect (UK AISI) | Agent evaluation framework | Open-source; no managed infrastructure |

Synth is building at the intersection of evaluation infrastructure and agent optimization -- a combination that none of the above competitors fully addresses.

---

## 9. Expansion Path

Horizontal expansion across agent types: Coding agents are the initial focus, but the evaluation and optimization problem is identical for web browsing agents, data analysis agents, and customer service agents.

Model provider relationships: As Anthropic, OpenAI, and Google deepen their enterprise agent products, Synth is positioned as a neutral optimization layer. Model providers may find it valuable to partner with or acquire a best-in-class evaluation/optimization company.

Training data generation: Systematic evaluation runs that produce high-quality demonstrations of agent performance are natural inputs to fine-tuning pipelines. Synth Research Factory could become a training data generation platform.

Enterprise security and compliance: As enterprises deploy coding agents in sensitive codebases, the auditability and durable evidence features of Managed Research become compliance requirements.

---

## 10. What Is Missing from Public Data

- Revenue and customer count: Whether any paying customers exist and what the ARR looks like at this stage.
- Benchmark results: Concrete evidence that Synth prompt/context optimization actually improves agent performance on specific tasks -- quantified, head-to-head comparisons.
- Usage metrics: Number of active Stack installs, Managed Research runs completed, and API calls -- any signal of product traction.
- Second team member: Josh Purtell is the named founder; the company description indicates a 2-person team, but who the second team member is and what they contribute is unclear.
- Model provider compatibility: Which specific models and agent harnesses are fully supported today versus planned.
- OSS adoption: Whether synth-optimizers and GEPA have meaningful GitHub stars or community adoption that validates the technical approach.

---

## 11. Founder Interview Questions

1. Synth is positioned as prompt and context optimization for coding agents -- can you walk me through a concrete before/after example of a customer running Synth optimization on a specific task and the measurable performance improvement they achieved?

2. Your YC launch title describes Synth as Automated Training for Vertical AI Agents -- which implies fine-tuning, not just prompt optimization. Is the current product focused on prompt/context optimization, fine-tuning, or both, and where is the strategic emphasis?

3. Stack is a local TUI -- a relatively unusual product investment for a 2-person company. Why did you build a native cockpit rather than a web interface, and what does the TUI unlock that a browser cannot?

4. The durable evidence thesis -- that research trapped in a chat is a problem -- resonates, but the core customer pain requires teams to already be running AI agents seriously. How large is the addressable market of teams at that level of AI agent maturity today, versus 12 months from now?

5. DSPy from Stanford is the most well-known automated prompt optimization framework. How does Synth optimization approach differ from DSPy, and in what scenarios does your approach outperform DSPy gradient-based prompt optimization?

6. Your background at Basis -- building AI agents for accounting -- is directly relevant. What specific failure modes in production agent deployment at Basis are you solving with Synth that Basis did not have tools for?

7. Anthropic, OpenAI, and GitHub are all building more comprehensive agent development tools. What is the risk that one of these providers builds evaluation and optimization infrastructure natively into their agent platforms, effectively making Synth redundant?

8. The Research Factory runs multi-run programs to hill-climb on agent performance. What is the compute cost to a customer of running a meaningful optimization campaign, and how does that factor into pricing?

9. Is the primary value proposition collaborative (teams working together), individual productivity (single researchers moving faster), or enterprise compliance (auditability)? Who is the economic buyer?

10. The product has significant technical depth -- a Rust/TypeScript TUI, a Python SDK, MCP integration, hosted cloud workers. With two people, how are you making prioritization decisions about what to build versus what to leave to customers or open-source?
