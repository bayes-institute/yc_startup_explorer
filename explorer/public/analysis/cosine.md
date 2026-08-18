# Cosine â VC Investment Memo

**Batch:** W23 | **Status:** Active | **Location:** London, United Kingdom | **Team:** 12 | **Founded:** 2022
**YC Partner:** Tom Blomfield | **Website:** cosine.sh

---

## 1. Industry Reality and Underlying Pain

Software engineering at a production-stage company is a queuing problem. Engineering backlogs at growth-stage companies routinely stretch 6-18 months. Every week, dozens to hundreds of tickets accumulate â bugs reported by support, feature requests from sales, technical debt identified in retrospectives, security patches flagged by compliance, infrastructure improvements requested by operations. Engineers work tickets sequentially, moving one task through planning, implementation, review, testing, and merge before picking up the next. The organizational norm of one engineer, one ticket is a structural assumption baked into sprint planning, stand-ups, and engineering management, and it is a primary bottleneck on product velocity.

The problem is not effort â engineers work intensively. The problem is sequential throughput in a world of parallel demand. A 20-engineer team working 2-week sprints can only complete the tasks that fit in each sprint cycle. Tickets that miss a sprint are re-estimated, re-prioritized, re-assigned. High-priority items from sales or customer success interrupt planned work. Bug patches delay feature work. Technical debt is perpetually deferred. The result is a product roadmap that moves far slower than the business requires, with high engineer cognitive load and chronic under-delivery against customer commitments.

This is a problem with meaningful economic consequences: delayed features cost revenue (deals lost to competitors who shipped faster), bugs cost customer trust and support cost, and the opportunity cost of engineers spending time on context-switching and sprint overhead is significant. The pain is universal in software companies above roughly 5-10 engineers, which makes the addressable market extremely large.

---

## 2. Why This Problem Deserves a Company Now

The fully agentic SWE model became technically viable only in 2023-2024, when LLMs achieved sufficient code comprehension and generation quality to handle non-trivial engineering tasks end-to-end â not just autocomplete or documentation, but reading a ticket, understanding the relevant codebase context, writing a correct implementation, running tests, handling failures, and opening a pull request for human review.

The key technical threshold that makes Cosine's model possible is not just code generation quality (which GitHub Copilot addressed) but codebase understanding at scale â the ability to read a large, real production codebase with thousands of files and maintain enough context to make a change that is consistent with existing patterns, respects existing abstractions, and does not break unrelated functionality. This requires models that can reason about code structure, not just predict next tokens.

The VentureBeat headline 'Move over, Devin: Cosine's Genie takes the AI coding crown' (August 2024) suggests Cosine achieved a meaningful benchmark lead over Devin (Cognition AI's heavily funded AI software engineer) at a critical moment in the market's formation. Being benchmark-best in a space where buyers are actively evaluating is a significant commercial advantage.

The market urgency also stems from the enterprise software supply chain: companies are under increasing pressure from boards and investors to ship faster with flatter engineering headcount. AI coding tools that genuinely increase throughput are not a nice-to-have â they are a response to an operating efficiency mandate.

---

## 3. What Customers Did Before

Engineering teams have addressed the ticket backlog problem through three approaches, none of which fundamentally changes the sequential throughput constraint. The first is headcount scaling: simply hiring more engineers. This is expensive (senior engineers in the US cost $200K-$400K fully loaded), slow (3-6 month hiring cycles), and has coordination overhead. The second is process optimization: Agile, Scrum, Kanban, Shape Up, and sprint planning methodologies that attempt to maximize throughput but do not change the fundamental sequential constraint. The third is GitHub Copilot and similar AI autocomplete tools (Cursor, Cody, Tabnine): these reduce the time each engineer spends per ticket by assisting with code generation at the function level, but are additive to individual productivity rather than enabling parallel multi-ticket execution.

Cosine's value proposition is categorically different: multiple tickets worked in parallel, asynchronously, without requiring a human engineer to initiate and guide each task. This is not a productivity improvement to the existing workflow â it is a new workflow that changes the queue-clearing capacity of an engineering organization.

---

## 4. Product Mechanics

Cosine offers two primary products. Genie (the agentic SWE) is an AI agent that reads a ticket description, explores the relevant codebase, writes an implementation, runs the test suite, handles failures iteratively, and opens a pull request for human review. The agent operates asynchronously â it can work on multiple tickets simultaneously without requiring an engineer to guide it through each step. Engineers review and merge completed PRs rather than writing the code themselves. The product integrates into existing workflows (GitHub, Jira, Linear) so adoption does not require workflow restructuring.

Lumen (the coding model) is a proprietary model described as trained for maintainable code, real benchmarks, and production workflows. Rather than running Genie on top of a general-purpose frontier model (Claude, GPT-4o), Cosine has trained a specialized coding model optimized for the specific tasks Genie performs â reading large codebases, generating idiomatic code in the style of the existing codebase, and writing code that is correct on the first pass rather than on the tenth iteration of a feedback loop.

The 'one coding agent across every surface your team uses' framing from the Cosine 3.0 launch suggests a push to integrate Genie into multiple developer touchpoints â IDE extensions, CI/CD pipelines, Slack, project management tools â rather than requiring engineers to interact with a standalone interface.

---

## 5. Key Wedge and Differentiation

Cosine's primary differentiator is the combination of asynchronous parallel execution and a purpose-trained coding model. Most AI coding tools (GitHub Copilot, Cursor, Devin) operate within a single context window attached to a single user session â they cannot genuinely work on five tickets simultaneously without five human engineers initiating five separate sessions.

The Lumen model differentiation is strategically important: training a specialized coding model rather than wrapping a frontier model represents a capital-intensive bet on proprietary model quality. If Lumen genuinely outperforms general-purpose models on production coding tasks (maintainability, consistency with existing code style, test coverage), it creates a quality moat that is hard to replicate without equivalent training investment. The August 2024 benchmark lead over Devin provides initial evidence that this bet has paid off, though the market has moved rapidly since then.

The London-based team with YC pedigree is an operational differentiator for European enterprise sales: many US-based AI coding tools have weak European sales motions and face GDPR and data residency concerns that a UK-based company can address more credibly.

---

## 6. Customer Profile

Primary customer: a software engineering team of 5-100 engineers at a growth-stage technology company (Series A-D) with a significant, persistent ticket backlog and a product velocity problem. The team uses GitHub for version control, Jira or Linear for project management, and has an existing CI/CD pipeline. Engineering leadership is actively looking for ways to increase throughput without proportional headcount growth. The company has enough codebase complexity that Copilot-style autocomplete has provided some value but does not fundamentally change sprint outcomes.

Secondary customer: an enterprise software team managing a large, complex legacy codebase with significant technical debt. The technical debt backlog represents an ideal use case for Genie: well-defined, bounded tasks (update this library version, refactor this module, add tests to this function) that are important but low in priority relative to feature work, and therefore perpetually deferred.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on the product profile and competitive set, the likely models are per-seat subscription (analogous to GitHub Copilot's $19/seat/month or Cursor's $20/seat/month, but likely priced higher given the more complete automation capability), per-ticket or per-PR pricing (charges per task completed by Genie rather than per seat â aligns pricing with value delivered but creates unpredictable revenue), or a platform subscription (enterprise tier priced per team or per organization). With 5 open job postings and 12 team members in mid-2026 (three years post-YC), Cosine is a small team for a company with a credible AI coding agent. The Cosine 3.0 launch naming convention suggests multiple product iterations, consistent with a company that has been iterating since 2022.

---

## 8. Competitive Landscape

Devin (Cognition AI) is the highest-profile AI software engineer, raised $175M at a $2B valuation, and was the first to achieve widespread attention for autonomous coding. Cosine's 'Move over, Devin' positioning was validated by a benchmark lead in August 2024. GitHub Copilot and Copilot Workspace are Microsoft-backed with the distribution advantage of GitHub's 100M+ developer user base, but have historically been autocomplete-first rather than truly agentic. Cursor is a rapidly growing AI code editor with strong developer community adoption, focused on the individual developer experience rather than team-level ticket automation â different use case but competing for the same engineering team budget. Open-source autonomous coding agents (SWE-Agent, OpenDevin) remove pricing friction but require significant engineering overhead to deploy and maintain. The risk is that frontier model providers (OpenAI, Anthropic, Google) improve their tool-use and web search capabilities to a point that commoditizes the agent layer.

Cosine's defensibility depends on the Lumen model quality advantage being sustainable as frontier models improve, and on the workflow integration depth (Jira, GitHub, Slack, CI/CD) creating switching costs that pure model quality cannot overcome.

---

## 9. Expansion Path

Near-term: deepen the integration surface across the developer toolchain (additional project management tools, additional version control systems, expanded CI/CD pipeline integrations) to increase stickiness and reduce the friction of adopting Genie alongside existing workflows.

Medium-term: expand from the every-ticket use case into adjacent high-value workflows: security vulnerability remediation (scan for CVEs, generate and test patches, open PRs automatically), technical debt liquidation (systematic refactoring and library upgrades), and compliance-driven code changes (GDPR, accessibility, SOC 2 code-level requirements).

Long-term: the Lumen model is the strategic asset that could extend beyond the Genie product. Licensing Lumen as an API for other development tools, or expanding into adjacent markets (code review intelligence, test coverage optimization, documentation generation) leverages the training investment across more revenue streams. European enterprise sales â an underserved market for AI coding tools â is a natural expansion given the London base, and is increasingly important as European enterprises adopt AI with GDPR compliance requirements.

---

## 10. What Is Missing from Public Data

The public data does not disclose ARR, customer count, or net revenue retention â the three metrics most critical for assessing whether Cosine has found durable product-market fit. The specific benchmarks on which Genie/Lumen outperformed Devin in August 2024 are referenced in the VentureBeat headline but not detailed publicly â understanding whether those benchmarks reflect real production coding performance or curated evaluation tasks is important. The pricing model is entirely undisclosed. The Lumen model's training data, architecture, and relationship to open-source base models would clarify the defensibility of the model differentiation. No funding beyond YC is publicly referenced, which given the capital intensity of training proprietary models raises a question about whether Cosine has raised additional rounds quietly or is operating on bootstrapped revenue.

---

## 11. Founder Interview Questions

1. It is three years since YC W23 â what is the current ARR, and what has the growth trajectory looked like from 2023 to today? How many teams are actively using Genie in production (not trial or POC)?

2. The VentureBeat headline from August 2024 said Genie beat Devin on benchmarks â what specific benchmark, and how has Genie's benchmark position evolved relative to Devin, Copilot Workspace, and other agents since then? Benchmark performance in AI coding has shifted rapidly.

3. Lumen is described as purpose-trained for production coding â is Lumen a fine-tuned version of a public base model (Llama, Qwen, Mistral), or trained from scratch? What is the ongoing cost of training and maintaining Lumen as new base models improve?

4. Working on every single ticket at once asynchronously is the value proposition â in practice, for a team of 20 engineers, how many tickets per sprint does Genie currently complete without requiring significant human revision, and what is the PR acceptance rate (merge without major changes)?

5. Cognition AI (Devin) raised $175M. GitHub has unlimited distribution. What is Cosine's moat in 18 months if OpenAI or Anthropic release a frontier-model-powered coding agent that achieves comparable benchmark performance to Lumen?

6. What does the customer churn story look like? Have engineering teams adopted Genie and then churned, and if so, what were the reasons? Conversely, what is the profile of the teams that have had the most success?

7. Tom Blomfield (YC partner, Monzo founder) backed you â what has that relationship provided beyond capital, and has it opened any specific enterprise customer introductions or strategic relationships?

8. Enterprise software teams often have significant concerns about proprietary code being sent to a cloud AI system â what is your data handling and model training policy, and have you built an on-premise or VPC deployment option?

9. Yang, you have experience scaling consumer products (Mobike to 220M MAUs, Ziglu) â how does that background map to the B2B developer tools GTM motion, and what has been the hardest part of that translation?

10. Alistair, with 15 years of software engineering experience, you have strong intuitions about what makes AI coding agents fail in production â what is the most common failure mode that causes an engineer to reject a Genie-generated PR, and how are you systematically addressing it?
