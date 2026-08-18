# Investment Memo: Glen (glen)
**YC Batch:** S26 | **Stage:** Pre-seed | **Location:** San Francisco, CA | **Founded:** 2026

---

## 1. Industry Reality and Underlying Pain

The enterprise AI adoption wave of 2024-2026 has produced a consistent failure mode: agents that are technically capable in isolation but contextually amnesiac in practice. A coding agent reviewing a pull request does not know the architectural decisions made three sprints ago in a Slack thread. A bug bot flags a deliberate workaround as a defect because it has no access to the GitHub issue where the trade-off was discussed. A sales agent reviewing a stalled deal does not know that the champion left the company or that a pricing commitment was made verbally last quarter. Each agent starts every session with a blank slate, forcing it to rediscover context that the team already possesses -- at token cost, at time cost, and with reduced output quality.

This is not a model capability problem. State-of-the-art models can reason from rich context. The problem is that enterprise context is fragmented across Slack, GitHub, Jira, Confluence, Notion, Google Docs, meeting transcripts, and email -- and no agent has a reliable way to retrieve the relevant slice of that context for a given task. MCP (Model Context Protocol) tools partially address this by giving agents access to single sources, but they hand an agent one thread at a time, leaving the synthesis to the model. The synthesis step -- reconciling a Slack thread with a GitHub PR with a Notion spec -- is precisely where agents fail to reproduce the institutional judgment a human team member accumulates over months.

---

## 2. Why This Problem Deserves a Company Now

Three dynamics converge in 2026 to make the moment right.

**Agent proliferation:** Enterprise teams are deploying multiple agents simultaneously -- coding agents, PR review bots, sales coaching agents, documentation agents. As agent count scales, the context coordination problem scales nonlinearly. Each new agent introduces another system that starts from zero.

**MCP standardization:** The emergence of MCP as the de facto protocol for agent-tool communication creates a standard interface into which Glen can plug. Rather than building custom integrations for each agent platform, Glen can position as an MCP server that any compliant agent can query. This dramatically compresses the integration surface.

**Empirical evidence of value:** Glen's own benchmark -- replaying 100 PRs with and without their memory layer -- demonstrates the ROI quantitatively: 29% fewer tokens, 21% faster, quality at parity or better. This is published, reproducible evidence that context-aware agents outperform context-naive agents in measurable ways. In a market where most AI tool claims are vague, this is a meaningful differentiator.

---

## 3. What Customers Did Before

Teams running AI agents without a unified context layer have resorted to various partial solutions: (a) manual CLAUDE.md or system prompt files -- developers hard-code project context into agent configuration files that quickly go stale and require manual maintenance; (b) RAG over documentation -- retrieval-augmented generation over Confluence or Notion gives agents access to written documentation but misses conversational context (Slack decisions, code review discussions) and cannot synthesize across source types; (c) per-agent memory files -- some agent frameworks maintain agent-level memories, but these are siloed per agent and not shared across the team; (d) context injection at session start -- developers paste relevant Slack threads, PR descriptions, and issue links into the agent's initial prompt, which is effective but requires human curation for every session. None of these approaches scale to the multi-agent, multi-source environment.

---

## 4. Product Mechanics

Glen reads from where work already lives: Slack, GitHub (code, PRs, issues), documentation systems, and meeting transcripts. From these sources, Glen:

- **Reconciles and distills:** Rather than returning raw chunks from individual sources, Glen synthesizes cross-source context -- the Slack thread where a decision was made, the PR where it was implemented, the Jira issue where the rationale was documented -- into a coherent, agent-consumable memory packet.
- **Provides temporal context:** Agents receive the context relevant to the moment in time they need it -- not today's memory polluting a historical replay, but the knowledge the team held on the day a task was performed. This is the mechanism behind the PR replay benchmark's validity.
- **Offers MCP integration:** Glen plugs into coding agents, PR assistants, bug bots, and sales agents as an MCP server, delivering recalled context at session start without requiring the agent developer to build retrieval infrastructure.
- **Distills completed work into skills:** As work completes, Glen extracts reusable patterns -- how the team handles a particular type of bug, what a successful sales call sounds like, how a specific module is typically extended -- and makes these available to the next agent or human who encounters the same task.

The benchmark blog post provides the clearest window into the product's mechanism: it is not retrieving documents but changing the character of agent reasoning -- from rediscovery to confirmation, from broad exploration to targeted editing. The published results from replaying 100 PRs: 29% fewer tokens, 21% faster wall clock, quality at parity or better.

---

## 5. Key Wedge and Differentiation

**The wedge is the coding agent use case.** Software engineering teams are the first enterprise segment to deploy agents at scale and the first to feel the amnesiac-agent problem acutely. A coding agent that knows why a line was written -- not just what it says -- is immediately and measurably better. Glen's benchmark establishes this with numbers that an engineering team can reproduce and validate themselves.

**The empirical evidence is the differentiation.** In a market crowded with AI memory products making vague claims, Glen has a methodology: revert 100 PRs, replay them with and without memory, measure tokens, wall clock, and test pass rate across five runs per PR. 29% fewer tokens and 21% faster are auditable claims attached to a specific experimental design. This positions Glen as the intellectually rigorous player in the memory space.

**MCP positioning as infrastructure, not application.** Glen avoids the trap of building yet another agent UI. It is context infrastructure that any agent can query. This means Glen's success compounds with the growth of the broader agent ecosystem rather than competing with it.

---

## 6. Customer Profile

**Primary buyer:** Engineering teams at high-velocity software companies (50-1,000 engineers) that have already deployed coding agents (Cursor, Claude Code, GitHub Copilot agent mode, Codex) and are experiencing the context limitation in practice. This buyer is technical, empirically oriented, and already convinced of the premise -- they have felt the amnesiac-agent problem themselves.

**Secondary buyer:** Revenue and sales operations teams deploying sales coaching agents or deal intelligence agents, where institutional account history and team tacit knowledge are the context gaps being filled.

The buyer profile maps to a self-serve or developer-led motion: engineering leads discover Glen, install it, observe the benchmark improvement in their own codebase, and sponsor the purchase. Enterprise licensing follows initial team adoption.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The most natural model is:

- **Per-seat SaaS for the engineering team:** Priced per developer or per agent session, similar to how Cursor or GitHub Copilot is priced. A range of $20-$50/developer/month is consistent with the value delivered (a 21% speed improvement for a $200K/year engineer is worth thousands per year).
- **Enterprise licensing per workspace:** For organizations running multiple agent types across sales, engineering, and operations, a workspace-level contract priced at $5,000-$50,000/year depending on team size and agent volume.
- **Usage-based overlay:** A token or query-based pricing model for the recall API, which aligns with how Glen delivers value (at the moment of context retrieval) and is consistent with how infrastructure tools in the AI stack are priced.

Given that Nikos previously ran sales AI tools and understands enterprise sales dynamics, the go-to-market is likely developer-led with an enterprise sales layer added as the team grows.

---

## 8. Competitive Landscape

- **Mem0 / Zep:** AI memory infrastructure products. Mem0 focuses on user-level memory for chatbot-style applications; Zep is memory middleware for conversational agents. Neither is specifically designed for the multi-source organizational context problem (Slack + GitHub + Jira synthesis) or the team-shared memory use case.
- **Graphlit / Recall.ai / Supermemory:** Emerging players in AI memory infrastructure. Earlier stage, less benchmarked, less focused on the engineering team use case.
- **Cursor's own memory / Claude's Project feature:** Point solutions within a single tool's context. Not shared across tools, not multi-agent, not persistent across team members.
- **Notion AI / Confluence AI:** Documentation-layer retrieval. Cannot access Slack, GitHub, or meeting transcripts natively; retrieval is from documented knowledge, not tacit conversational knowledge.
- **Glean (enterprise search):** Established enterprise search product with AI features. Broader content retrieval use case, less specialized for the agent memory architecture, but a potential acquirer or competing vision at scale.

Glen's differentiated position is specificity: built for agent-to-agent context sharing across the full software development data estate, with empirical benchmarks proving the value.

---

## 9. Expansion Path

**Near-term:** Establish depth in software engineering teams. The coding agent use case is the proof point, and engineering teams are early adopters who generate the case studies that unlock enterprise sales.

**Medium-term:** Expand to adjacent agent types within the same organization. Once Glen has Slack and GitHub connected for engineering, the marginal cost of adding sales call transcripts, customer support tickets, and CRM data is low. The sales agent use case described in the product -- coaching the head of sales from full account history -- becomes a natural expansion.

**Long-term:** Glen's vision (a future where memory is no longer the missing piece of intelligence -- where every agent maintains a lossless and continuous thread of experience) is a platform vision: the universal context layer for the agentic enterprise. If achieved, Glen is not a feature within an agent platform but the shared memory substrate that all agent platforms connect to -- a position analogous to what Stripe is to payments or Twilio is to communications. The distillation mechanism -- extracting reusable skills from completed work and offering them to future agents -- is the seed of a knowledge compounding flywheel.

---

## 10. What Is Missing from Public Data

- **Customer count and revenue:** Glen is S26 (Summer 2026) -- effectively days or weeks old at the time of this memo. There is likely no material revenue or external customer count yet. The benchmark is from the founder's own workspace.
- **Benchmark independence:** The 100-PR replay benchmark is methodologically rigorous and the experimental design is described in enough detail to be reproducible, but it was conducted by the company on its own workspace. Independent third-party replication is the next credibility step.
- **Solo founder risk:** Nikos Dritsakos is listed as the sole founder and employee. The breadth of the technical and go-to-market challenge -- building a context synthesis engine that works across Slack, GitHub, Jira, and meeting transcripts, while also selling enterprise contracts -- is substantial for one person.
- **Integration breadth:** Which specific data sources are live today versus on the roadmap? Slack and GitHub are mentioned; the full integration list matters for the 'any source' promise.
- **Privacy and data handling:** Enterprise customers connecting Slack and GitHub to Glen are sharing highly sensitive organizational data. The data handling architecture, storage, encryption, and access controls need to be enterprise-grade. What is the current security posture?
- **MCP competitive dynamics:** If MCP becomes the standard protocol, will agent platforms (Anthropic, OpenAI, Cursor) build their own shared memory layers natively, eliminating the independent layer Glen occupies?

---

## 11. Founder Interview Questions

1. The 100-PR replay benchmark is the most compelling evidence in your positioning -- walk me through whether any customer outside your own workspace has run a comparable test and what they observed.
2. You are a solo founder at a company that requires both deep technical infrastructure (multi-source synthesis, temporal context management) and enterprise sales. What does your team-building plan look like, and what is the first hire?
3. What is the technical approach to reconciling cross-source context -- are you building a graph structure, a fine-tuned retrieval model, or prompt-based synthesis? What makes it reliable enough for enterprise use?
4. Walk me through your current integration list -- which specific connectors are live in production today, and what is the roadmap for the next six months?
5. Enterprise customers connecting Slack and GitHub to Glen are sharing sensitive organizational data -- what is your current data handling architecture, and what compliance posture (SOC 2, zero-retention options) do you offer?
6. MCP is still early and the protocol governance is unclear -- if agent platforms build their own memory layers natively, how does Glen's independent position remain defensible?
7. Your previous company SalesBop was bootstrapped to a $500K acquisition in 18 months -- what did you learn from that experience that is directly applicable to how you are building Glen?
8. The product description mentions sales agents coaching from full account history -- how far along is that use case versus the coding agent use case, and which do you believe is the bigger commercial opportunity?
9. What is your hypothesis about who becomes the enterprise economic buyer -- is it the CTO, the Head of Engineering, or the Head of AI/automation -- and what does the enterprise sales motion look like?
10. Describe a scenario where Glen fails: an agent retrieves the wrong context, makes a bad decision based on that context, and the team incurs a real cost. How does Glen handle recall errors, and what is your approach to confidence scoring and graceful degradation?
