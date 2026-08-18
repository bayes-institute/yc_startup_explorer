# Outship -- Investment Memo

**Batch:** W25 | **Status:** Active | **Team:** 3 | **Location:** San Francisco, CA
**Funding:** Undisclosed (YC) | **Website:** outship.ai

---

## 1. Industry Reality and Underlying Pain

Software engineering hiring is in a structural dislocation. For roughly twenty years, technical screening converged on a set of conventions -- whiteboard algorithm problems, LeetCode-style challenges, and toy take-home projects -- that were designed to evaluate engineers who coded alone with nothing but an editor and a language reference. Those conventions have been destabilized in two to three years by AI coding agents.

In a world where a senior engineer at Coinbase can go months without writing a single line of code manually (using AI agents to generate and supervise code), the old interview format tests the wrong skill. Worse, the old format now has a systematic validity problem in the other direction: an unexceptional candidate who knows how to prompt an AI agent can produce code that passes a take-home assessment while lacking the judgment to supervise that agent in production. The outcome -- companies hiring engineers who look good on AI-assisted assessments but cannot function as effective agents of their own -- is a real and growing operational risk for engineering teams.

The pain is acute at both ends. Hiring teams have no credible signal for what separates a skilled AI-era engineer from a vibe coder who pastes specs and re-prompts until tests pass. Candidates who are genuinely excellent at AI-native engineering have no venue in which to demonstrate that excellence. The market for technical hiring has a severe signal quality problem.

---

## 2. Why This Problem Deserves a Company Now

The problem is newly acute precisely because AI coding agents have reached a capability threshold that makes them a genuine part of the professional engineering workflow. Claude Code, Codex, Cursor, and similar tools have moved from experimental toys to daily infrastructure at engineering teams across the industry. This threshold was crossed roughly in 2024-2025. Y Combinator has publicly encouraged founders to attach coding-agent sessions to applications, with Garry Tan calling this just the beginning of being able to find the real builders.

The signal that Outship captures -- the process of how an engineer works with an agent, not just the output -- was not collectible before cloud-based coding environments made it possible to instrument every prompt, edit, and decision in a sandboxed workspace. The technical infrastructure to run this product (cloud VMs with coding agents pre-configured, session recording, AI analysis of agent interaction patterns) is newly available and newly economical.

Companies face real consequences for getting this wrong. The failure modes of a bad AI-era hire -- shipping 40,000 lines of unreviewed agent output, breaking production databases, accumulating technical debt invisibly -- are more damaging than the failure modes of a bad traditional hire, because AI agents amplify output in both directions.

---

## 3. What Customers Did Before

Engineering teams had three coping strategies, all inadequate:

- **Ban AI entirely during interviews:** Treats the interview as a walled garden disconnected from actual job conditions. Candidates who are excellent AI-era engineers are disadvantaged. The signal collected is accurate for a world that no longer exists.
- **Allow AI without instrumentation:** The candidate process is invisible. A vibe coder and a skilled engineer produce final outputs that may be indistinguishable; the quality difference only emerges in production months later.
- **Conduct live pair-programming sessions:** A human interviewer observes the candidate in real time, which surfaces process signals. But this is expensive (senior engineer time), unscalable, anxiety-inducing for candidates, and inconsistent across interviewers.

Most teams defaulted to one of the first two options, accepting either the signal loss of banning AI or the noise of allowing it without visibility.

---

## 4. Product Mechanics

Outship provides a cloud-based workspace -- a full Linux VM with VS Code, dependencies installed, and coding agents (Claude Code, Codex) pre-configured -- where candidates complete a real engineering task. The task can be imported from a company own GitHub repository, so the candidate works on a problem representative of actual work at the company rather than a synthetic puzzle.

Everything the candidate does is captured: every prompt sent to the AI agent, every edit made, every command run, every decision point. This session data is then analyzed against a rubric to produce a structured evaluation. The evaluation surfaces behavioral signals that distinguish experienced engineers from vibe coders: whether the candidate decomposed the problem before prompting, whether they caught agent errors and hallucinations, whether they wrote tests, whether they pushed back on bad agent suggestions, whether they cleaned up agent-generated cruft.

The platform integrates with ATS systems (Ashby, Greenhouse, Workday) and supports automated candidate routing. Candidates can also optionally work in local mode -- their own machine, their own setup -- giving companies visibility into how candidates actually work day to day.

---

## 5. Key Wedge and Differentiation

Outship purpose-built instrumentation for AI-native engineering assessment is the core wedge. Every existing technical assessment platform -- HackerRank, Codility, CoderPad -- was designed for the pre-agent era. Their architecture captures output; Outship captures process. That distinction is the entire product thesis.

The differentiation is reinforced by the quality of the signal: Outship does not simply record what a candidate does but analyzes the interaction with the coding agent against an explicit behavioral rubric. This produces an evaluation that a solo candidate cannot easily game -- vibe coding with excessive prompting and no verification produces a distinctive pattern in the interaction data regardless of whether the final code compiles.

The workspace flexibility is also a meaningful differentiator: companies can use their own codebase rather than generic toy problems, which increases the face validity of the assessment for candidates and improves signal relevance for hiring teams.

---

## 6. Customer Profile

Ideal customer is a venture-backed technology company or mid-to-large enterprise engineering team that is actively hiring software engineers, is already internally committed to AI coding tools as part of the engineering workflow, and is experiencing friction distinguishing signal from noise in the hiring process.

Early adopters are likely AI-forward startups and scaleups where the ability to hire engineers who can effectively leverage AI agents has direct product velocity implications. Later adopters will include traditional enterprise technology teams as AI coding tools become universal.

The buying persona is the engineering hiring manager or VP of Engineering, often with input from a talent acquisition partner. The pain point is concrete and recent.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The natural model is SaaS with per-assessment fees or a subscription based on hiring volume. Given the B2B recruiting software context, annual contracts tied to number of assessments sent are the standard format.

Outship likely competes on total cost of a bad hire (which runs to hundreds of thousands of dollars in salary, onboarding, and opportunity cost) rather than on price relative to existing assessment tools. The ROI framing is risk reduction, not cost reduction -- a single avoided mis-hire justifies significant annual spend.

Longer term, data network effects could justify premium pricing: a company that has run thousands of Outship assessments builds a benchmark dataset for strong AI-era engineering in their specific stack and codebase, creating switching costs and upsell potential for custom analytics.

---

## 8. Competitive Landscape

- **HackerRank / Codility / CoderPad:** Output-only platforms built for the pre-AI era. They evaluate what the AI produces, not how the engineer uses the AI.
- **Interview.io / Karat / Turing:** Managed interview services that conduct human-led technical screens. High signal but expensive, unscalable, and increasingly misaligned with AI-native workflows.
- **GitHub Copilot built into existing interview flows:** AI allowed, process invisible -- producing the worst outcome.
- **Emerging AI hiring tools:** Most focus on resume screening and recruiter workflow automation, not technical assessment signal quality.

Outship occupies an uncrowded position: the only platform specifically designed to assess AI-era engineering competence through process instrumentation in an agentic environment.

---

## 9. Expansion Path

Near term: grow the customer base among AI-native startups, establish a benchmark database of what strong AI-era engineering process looks like across different stacks and roles, and build integrations with the major ATS platforms.

Medium term: expand the rubric to a fuller picture of engineering judgment -- architectural decision-making, code review quality, debugging methodology -- using the session data as substrate. Offer analytics dashboards that help companies benchmark against industry patterns.

Longer term: the session data becomes a proprietary dataset for what excellent AI-era engineering looks like. This could power a talent pool where strong performers opt in to be discovered -- a reverse recruiting model built on verified process signals rather than resume claims.

---

## 10. What Is Missing from Public Data

- **Customer traction:** As a W25 company with a team of 3, understanding how many companies have run live assessments versus signed contracts is key.
- **Candidate experience data:** Acceptance rates and candidate NPS are critical metrics -- if candidates opt out at high rates, the platform creates adverse selection.
- **Rubric validity:** What evidence exists that the behavioral signals Outship captures actually predict on-the-job performance for AI-era engineers? This is the core epistemological question.
- **False positive/negative rates:** How often does the rubric classify a strong engineer as a vibe coder, and vice versa? Early calibration errors could damage customer trust.
- **Competitive moat timeline:** The data advantage compounds only if Outship wins enough customers fast enough.

---

## 11. Founder Interview Questions

1. How many companies are currently using Outship for live candidate assessments, and what is the typical number of assessments per month for an active customer?

2. What evidence do you have that the behavioral signals your rubric captures -- problem decomposition, agent error correction, verification behavior -- actually predict on-the-job performance in AI-native engineering roles?

3. What is the candidate acceptance and completion rate for Outship assessments compared to traditional take-homes, and have you seen patterns in which populations are most willing to be assessed this way?

4. How do you handle the legal and HR compliance dimensions of recording and analyzing candidate behavior -- particularly in jurisdictions with strong privacy regulations around employment screening?

5. What is the false positive and false negative rate of the current rubric, and how are you calibrating it as you accumulate more assessment data?

6. You currently support Claude Code and Codex as the in-assessment agents. How do you plan to stay current as the coding agent landscape evolves rapidly, and is there a risk that the specific behavioral patterns you evaluate become less predictive as agents improve?

7. What does the sales cycle look like? Are engineering leaders finding you through frustration with existing assessment tools, through the AI-era engineering discourse, or through some other channel?

8. How do you think about the tension between standardizing the assessment environment (cloud VM) to ensure comparability and allowing candidates to work in their own environment to see how they actually work day to day?

9. What is your theory for why no large ATS or technical assessment platform has built this capability -- is it a technical barrier, a business model barrier, or a strategic blindspot on their part?

10. If you could only track three behavioral signals in a candidate session to predict whether they will be a strong AI-era engineer, which three would you choose, and why?