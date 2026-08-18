# Investment Memo: Linzumi

**Batch:** P26 | **Stage:** Pre-Seed | **Team:** 3 | **Location:** San Francisco, CA
**Website:** https://linzumi.com | **YC Profile:** https://www.ycombinator.com/companies/linzumi

---

## 1. Industry Reality and Underlying Pain

The rise of AI coding agents — tools like Claude Code, Cursor, Devin, and GitHub Copilot's agentic mode — has introduced a new operational challenge for engineering teams: how do multiple humans coordinate the direction and oversight of multiple AI agents working concurrently on a shared codebase? The tools themselves have advanced dramatically, but the coordination layer has not kept pace.

Today, the dominant interaction model is individual and synchronous: one developer, one agent session, one terminal or IDE window. This creates two distinct failure modes at the team level. First, visibility: when a developer starts an agent run and walks away, teammates have no insight into what the agent is doing, what decisions it is making, or when it needs human input. Second, oversight: longer agent runs stall on simple yes/no decision points — questions that any teammate could answer — but because the session lives in one person's terminal, no one else can intervene without SSH-ing into the machine or waiting for the original operator to return.

---

## 2. Why This Problem Deserves a Company Now

Agentic coding is crossing the threshold from toy to production tool at a specific moment in 2025-2026. Teams are no longer running one agent occasionally; they are running fleets of agents in parallel across multiple tasks, and the question of how to manage that fleet as a team — not as an individual — is newly urgent.

The tooling that exists was designed for the individual-agent paradigm. Terminal-based agents (Claude Code, aider) are powerful but isolated. Cloud-hosted agents (Devin, GitHub Copilot Workspace) solve the remote-access problem but introduce the environment gap: code that works for the agent in a sandboxed cloud VM may not work on the developer's actual machine, and the merge-time surprise is a tax that teams pay repeatedly.

The moment to build the team coordination layer is now, while the category is young and before any incumbent (Slack, Microsoft Teams, GitHub) has shipped a compelling first-party integration that manages agent fleets natively.

---

## 3. What Customers Did Before

Before Linzumi, engineering teams managing agent workloads used improvised solutions:

**Ad hoc async communication:** Developers screenshotted terminal output and pasted it into Slack channels. Teammates commented without context. There was no live connection between the chat and the running agent.

**Individual responsibility per agent:** Each developer owned their agent session. Others could not see or intervene without being given explicit access to the machine or session.

**Hosted agent platforms (Devin/Copilot Workspace):** Solve the visibility problem for the specific tasks run on their platform, but introduce the sandboxed environment gap problem.

**Synchronous pair-programming:** Teams solved the coordination problem by having one person at the keyboard while others watched, effectively serializing what could be parallelized.

---

## 4. Product Mechanics

Linzumi is a macOS application (Apple Silicon) that embeds a fleet of coding agents inside familiar team chat channels. The core mechanics:

**Agent fleet on local machine:** Agents run on the developer's own hardware, not in a remote sandbox. This preserves the guarantee that what works for the agent works for the laptop — no environment gap at merge time.

**Shared channel visibility:** Every agent's work — diffs, decisions, stalls — is visible in the shared team channel. Teammates can see what each agent is doing in real time without SSH or screen sharing.

**Mobile and remote intervention:** Because the work lives in the channel (not the terminal), any teammate can unblock a stalled agent from their phone, bus, or a different machine. The async-first design means agent runs are not bottlenecked by the original operator's availability.

**Judgment-amplification model:** One operator can steer many agents in parallel. Multiple humans steer multiple AI agents simultaneously in one thread. Throughput is bottlenecked by judgment and taste, not headcount.

**Audit and governance:** Full audit log of every agent action, permissioned runtime, and directory-level ACLs enable engineering leads to allow aggressive AI use while maintaining visibility and control.

**Decision accumulation ("deliberative alignment"):** Every team decision made in the thread is compiled into a structured source of truth — what to build, why it changed, how agents should act. This accumulated context generates new work and verifies completed work, directly applying deliberative alignment techniques from LLM alignment to the problem of aligning companies.

---

## 5. Key Wedge and Differentiation

The primary wedge is the combination of **local execution + team channel visibility**. This solves both the environment gap (code runs where it ships) and the coordination bottleneck (team sees everything, can intervene anywhere) simultaneously. No existing tool does both.

The deeper strategic wedge is the **deliberative alignment application**. Sean Grove spent years at OpenAI working on post-training, alignment reasoning, and model-spec infrastructure. Linzumi's framing — that the accumulated decisions of a team are a form of alignment signal that can be used to configure how agents act — is a novel intellectual framework. If this plays out, Linzumi becomes the system of record for how a company's engineering culture is encoded and executed, which is an extraordinarily sticky position.

The secondary wedge is **founder pedigree in agent/alignment work**. Sean's OpenAI background in deliberative alignment, combined with his track record building and exiting OneGraph (a GraphQL federation layer acquired by Netlify), gives Linzumi a legitimacy signal that few startup founders can match.

---

## 6. Customer Profile

The ideal initial customer is a software engineering team of 5-50 developers that has already adopted one or more AI coding agents (Claude Code, Cursor, etc.) and is running into coordination problems as they scale agent usage beyond individual workflows.

Specific signals that make a team a strong fit:
- Developers already running agent sessions for 20+ minutes on non-trivial tasks
- Engineering lead concerned about visibility into what agents are doing
- Team distributed (remote or hybrid) where async intervention is critical
- Senior engineers spending time on high-judgment coordination rather than execution
- Fast-moving startup or scale-up where shipping velocity is a primary KPI

The P26 batch designation (Spring 2026) indicates a very early-stage company. Distribution starts with macOS, Apple Silicon — which skews toward engineering-forward organizations already using modern tooling.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. Based on the product's positioning and comparable tools in the developer tooling space, the most likely model is:

**Per-seat SaaS:** Monthly charge per active developer using the platform, possibly with a free tier for individuals and paid tiers unlocking team features, more agents, or higher concurrency.

**Usage-based component:** If Linzumi routes agent execution through a centrally managed LLM API layer, there is potential for a usage-based component on top of per-seat pricing.

**Enterprise tier:** With audit logs, directory-level ACLs, and team governance features already described, an enterprise tier targeting larger engineering organizations with compliance requirements is a natural expansion.

The local-execution architecture (agents run on developer machines) means Linzumi does not bear compute costs for agent execution directly, which is a favorable gross margin structure compared to hosted-agent alternatives.

---

## 8. Competitive Landscape

| Competitor | Approach | Gap vs. Linzumi |
|---|---|---|
| Devin / SWE-agent | Cloud-hosted autonomous agents | Environment gap; single operator model |
| GitHub Copilot Workspace | Cloud-hosted, GitHub-native | PR-centric, not real-time team coordination |
| Cursor | Individual IDE AI assistant | No team coordination, no fleet management |
| Claude Code / aider | Terminal agents, individual | Local execution but no shared team channel |
| Slack AI / Teams Copilot | Chat with AI features | Not agent-management-aware; no code execution |

The most direct competitive threat is if Microsoft (via GitHub + Teams + Copilot) or Atlassian builds an agent fleet management layer into their existing engineering team platforms. Both have the distribution; neither has shipped this specifically. The window is open but may not be wide.

---

## 9. Expansion Path

**Near-term:** Grow the macOS early adopter base among engineering-forward startups. Validate that the team channel + local agent model works in real production workflows. Measure intervention rate, agent run length, and whether multi-agent parallelism actually increases team throughput.

**Medium-term:** Add integrations with additional coding agents beyond Claude Code (Cursor, aider, Devin). Expand to Windows and Linux. Build out the deliberative alignment source-of-truth layer so that team decisions genuinely configure and constrain how agents behave on future tasks.

**Long-term:** The accumulated decision/context layer becomes a proprietary organizational knowledge graph — a record of why every technical decision was made, how it evolved, and what constraints it implies for future work. This is an extremely high-value asset for engineering organizations and would create very high switching costs. At scale, Linzumi could become the operating system for AI-era software teams, sitting above IDEs and below project management tools.

---

## 10. What Is Missing from Public Data

- **Early adopter traction:** How many engineering teams are actively using Linzumi? What does daily active use look like?
- **The deliberative alignment layer in practice:** The description of accumulated team decisions generating new work and verifying completed work is compelling conceptually, but the mechanics of how this actually functions are not publicly described. Is this functional or aspirational?
- **Agent integration depth:** Which coding agents does Linzumi currently integrate with? Is it Claude Code only, or broader?
- **Retention and daily use metrics:** Does the team channel become the default coordination surface, or does it compete unsuccessfully with Slack/Discord/email?
- **Compute economics:** If Linzumi ever routes LLM calls centrally, they take on model cost.
- **OpenAI relationship:** Sean's OpenAI background is a double-edged sword — OpenAI may build competing agent management tools.

---

## 11. Founder Interview Questions

1. Walk me through a specific customer who is actively using Linzumi today — what does their daily workflow look like, how many agents are they running in parallel, and what was the specific friction point that made them switch from their previous approach?

2. The "deliberative alignment" concept — that team decisions accumulate into a source of truth that configures and verifies agent behavior — is the most intellectually distinctive claim about Linzumi. What does this actually look like in the product today, and can you show me a concrete example of it working?

3. At OpenAI you worked on model-spec infrastructure and deliberative alignment for models — what specifically from that work are you applying to the problem of aligning human engineering teams, and where does the analogy break down?

4. OneGraph was a GraphQL federation layer acquired by Netlify — what did you learn from that company-building and exit experience that you are applying to Linzumi, and what mistakes are you trying to avoid?

5. The local execution model (agents run on developer machines) is a strong UX commitment, but it means your product only works when the developer's machine is on and accessible. How do you handle handoffs between teammates for agents that need to run overnight or across time zones?

6. Microsoft and GitHub have deep distribution into engineering teams and are actively building Copilot into agentic workflows. If GitHub ships a native agent fleet management layer inside GitHub issues or pull requests, how does Linzumi compete?

7. You have described directory-level ACLs and a full audit log as governance features. Has any engineering organization told you that these features were required for them to adopt Linzumi, and are you seeing enterprise procurement interest at this early stage?

8. The P26 batch suggests you are very early — what is the current state of revenue, and what does the next 6 months look like in terms of milestones you are building toward with YC funding?

9. The team size is 3. What is your hiring plan, and who is the first non-founder hire — an additional engineer to deepen the agent integration layer, a designer, or a GTM person?

10. The coordination problem you are solving is real, but it requires a behavior change: developers must use Linzumi's channel instead of just opening a terminal directly. What evidence do you have that teams will actually centralize their agent workflows here rather than keeping it decentralized per-developer?
