# Random Labs -- VC Investment Memo

**Batch:** S24 (Summer 2024)
**Stage:** Pre-seed / Seed
**Category:** Developer Tools / Open Source / AI / AI Assistant
**Location:** San Francisco, CA
**Team Size:** Not disclosed
**Funding Raised:** Not publicly disclosed
**YC Group Partner:** Garry Tan

---

## 1. Industry Reality and Underlying Pain

Software engineering is fundamentally a long-horizon, context-rich activity. A developer working on a hard problem may spend hours or days tracing dependencies, testing hypotheses, refactoring code, and iterating -- all while holding a large and growing mental model of the codebase. Current AI coding tools (GitHub Copilot, Cursor, Codeium) excel at autocomplete and short-burst generation but collapse on multi-hour, multi-file, multi-step tasks. They lose context, make decisions inconsistent with earlier choices, and cannot autonomously carry a task through from specification to tested implementation without constant human steering.

The result is that AI tools have increased developer velocity for atomic tasks (write this function, explain this code, generate a unit test) but have not yet meaningfully automated the harder work: debugging a production incident across a distributed system, implementing a complex feature end-to-end, or refactoring a legacy codebase. These multi-hour tasks are where the majority of senior developer time is spent and where the economic value of automation is highest.

---

## 2. Why This Problem Deserves a Company Now

The frontier model capability curve has crossed a threshold where long-context reasoning, multi-step planning, and code execution are becoming reliable enough to sustain an autonomous agent loop for extended periods. Models with 100K-1M token context windows can hold a full codebase in memory. The infrastructure for running code in sandboxed environments, managing tool-use loops, and persisting agent state is increasingly available via APIs.

The missing layer is the orchestration framework that routes tasks to the right model, maintains coherent long-running state, parallelizes workstreams, and presents the results through a developer-native interface. This is the architectural bet that Slate (Random Labs product) is making.

---

## 3. What Customers Did Before

Developers working on hard, multi-hour problems currently:

1. **Work manually** with occasional AI assistance for specific sub-tasks (using Copilot, ChatGPT, or Claude for bursts of help).
2. **Use Claude/GPT chat interfaces** for extended back-and-forth, but lose context and must re-explain state repeatedly.
3. **Pair program** with another human engineer (expensive, requires scheduling).
4. **Use GitHub Issues + PR review** cycles that span days rather than hours.

The pain is specifically the context loss and re-grounding cost of current AI tools when the task is longer than a single session.

---

## 4. Product Mechanics

Slate is a long-running coding agent designed to work alongside a developer for multi-hour sessions. Key architectural features:

1. **Model routing:** Slate automatically selects the right model for each subtask -- planning with Claude, searching with a retrieval model, executing with Codex/similar. The user does not need to manage which model to use when.
2. **Orchestration and parallelism:** Slate can parallelize multiple workstreams simultaneously (e.g., debugging one module while generating tests for another). The orchestration layer manages task dependencies.
3. **Deep research integration:** Slate can perform deep research on a problem in parallel with implementation work.
4. **Codebase-native:** Slate lives in the codebase, not in a chat UI. It understands project structure, dependencies, and history without requiring the user to re-explain context.
5. **Open source:** The project is developed under the entropy-research GitHub organization, suggesting an open-source or open-core model.

A beta user (stealth fintech founder, NYC) described Slate as "the best debugging tool I have." This is a specific, credible use case: production debugging in complex systems is exactly where multi-step reasoning and persistent context matter most.

---

## 5. Key Wedge and Differentiation

- **Long-horizon orientation:** Explicitly designed for multi-hour sessions vs. tools optimized for sub-minute completions. This is an architectural choice that shapes every design decision.
- **Model-agnostic orchestration:** By routing to the best model per sub-task, Slate can outperform any single-model tool on complex tasks. This also insulates the product from any single model provider's roadmap.
- **Open source / open core:** Community adoption drives distribution, provides a feedback loop for improvement, and builds developer trust -- the same path Hugging Face, LangChain, and others used to reach enterprise customers.
- **Codebase residency:** An agent that lives in the repo (understands git history, dependencies, CI state) vs. one that requires pasting code into a chat window is fundamentally more useful for the target use case.

The blog posts (Designing a programmable runtime for agent orchestration; Slate: moving beyond ReAct and RLM; Skills as Dynamic Actions) suggest genuine systems thinking about agent architecture, not just product wrapping of existing models.

---

## 6. Customer Profile

**Primary:** Senior software engineers and engineering leads at startups and growth-stage companies who work on complex, multi-day problems -- distributed systems, legacy codebase modernization, debugging production incidents.

**Secondary:** Engineering teams that want to run multiple agents in parallel to compress development cycles -- effectively using Slate as a force multiplier to achieve more output with the same headcount.

**Early evidence:** The only public testimonial is from a fintech founder in NYC -- consistent with the YC network as the initial distribution channel.

---

## 7. Business Model and Pricing

Not publicly disclosed. Likely options:

- **Open source with enterprise tier:** Free CLI, paid for teams (shared context, admin controls, audit logs, SSO).
- **Consumption-based:** Charge per compute hour or per LLM token consumed (with markup over API cost).
- **Seat-based SaaS:** Monthly fee per active developer.

The open-source foundation (entropy-research GitHub) suggests an open-core model is the most likely path, with monetization via hosted service, enterprise features, or both.

---

## 8. Competitive Landscape

| Competitor | Approach | Weakness vs. Slate |
|---|---|---|
| GitHub Copilot | Autocomplete + short-burst generation | Not designed for long-running tasks; loses context |
| Cursor | AI-native IDE with codebase context | Still primarily short-task oriented; single-model |
| Devin (Cognition) | Fully autonomous software engineer | Fully autonomous model may be wrong use case; expensive per task |
| SWE-agent / OpenDevin | Open source agents for software engineering | Research-oriented; less focus on developer UX for long sessions |
| Aider | Terminal-based coding agent | Less orchestration depth; single model |
| Claude Code / Claude CLI | Anthropic CLI coding tool | Single model; no automatic model routing or parallel workstreams |

Slate differentiation is the multi-model orchestration + long-session persistence + open source credibility combination. Devin is the most comparable in ambition but takes a fully-autonomous approach (run the agent, come back later), whereas Slate appears to be a co-pilot for multi-hour work (developer stays engaged).

---

## 9. Expansion Path

- **Enterprise teams:** Move from individual developer adoption to team-level deployment with shared memory, task handoff between sessions, and multi-agent parallelism.
- **Vertical depth:** Specialize for specific engineering domains (data engineering, ML infrastructure, mobile) where the tooling ecosystem is fragmented and debugging is hard.
- **CI/CD integration:** Become the agent that automatically investigates failing CI runs, proposes fixes, and opens PRs -- autonomous with human review at the boundary.
- **Non-coding long-horizon tasks:** The orchestration architecture (plan, research, execute, parallelize) is domain-agnostic and could expand to data analysis, research, and other knowledge work.

---

## 10. What Is Missing from Public Data

- Team size and composition: only two founders are listed, one with sparse public profile.
- Revenue or ARR: no financial metrics disclosed.
- User count or growth rate: only one public testimonial.
- What makes Slate different architecturally from SWE-agent or OpenDevin in ways that matter for production use.
- How Slate handles the hardest orchestration problems: tool errors, conflicting agent decisions, context window exhaustion on very long sessions.
- What the monetization model is and whether any paying customers exist.
- How the open-source license is structured and what is in the closed-source tier (if any).
- Garry Tan as group partner is a signal of YC belief in the team -- what specifically attracted YC to this company?

---

## 11. Founder Interview Questions

1. What is the hardest technical problem you have solved in building Slate, and how does your solution differ from what SWE-agent or OpenDevin have built?

2. The model routing architecture is a key claim -- in practice, how do you decide when to hand off between Claude, Codex, and retrieval? What are the latency and cost implications of routing?

3. Your one public testimonial is from a fintech founder who called Slate the best debugging tool they have. What did the debugging session look like, and why could existing tools (Claude, Cursor, Aider) not do the same thing?

4. How does Slate handle context window exhaustion on a multi-hour session in a large codebase? What happens when the accumulated context exceeds what any single model can hold?

5. You are open source under entropy-research. What is open and what is closed? What is the monetization model, and do you have any paying customers today?

6. Cognition (Devin) raised at a $2B valuation on the promise of fully autonomous software engineering. Why is co-pilot-style long-session work a better model than fully autonomous?

7. What is your current user count, weekly active users, and growth rate? How are developers finding Slate today?

8. What does the ideal enterprise version of Slate look like, and what features would an engineering team require before paying for it?

9. Garry Tan is your group partner -- what has been the most valuable piece of advice or introduction he has provided?

10. Two people are listed as founders, with sparse public profiles. What is the full team composition, and who is responsible for distribution vs. product/engineering?
