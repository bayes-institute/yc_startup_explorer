# Investment Memo: Greptile (YC W24)

**Tagline:** AI code review agent with complete context of your codebase
**Batch:** W24 | **Founded:** 2023 | **Team:** 35 | **Location:** San Francisco
**Website:** greptile.com | **YC Partner:** Brad Flora
**Known Raises:** USD 4M seed (TechCrunch, June 2024); Series A announced September 2025

---

## 1. Industry Reality and Underlying Pain

Software engineering teams face a structural mismatch: AI coding assistants have dramatically accelerated code production, but the systems for validating that code have not kept pace. GitHub Copilot, Cursor, Windsurf, and Claude Code are now responsible for a material and growing fraction of code committed to production codebases. The PR merge rate is rising. The quality problem is not going away.

The fundamental failure of existing code review is one of context. Human reviewers read a diff. They see the lines that changed but not how those changes propagate through import graphs, service boundaries, API contracts, or shared data models elsewhere in a large monorepo. A bug introduced in a utility function may only surface when a different team's service calls it in a specific sequence weeks later. Human reviewers miss these cross-file logical bugs not because they are careless but because holding an entire codebase in working memory is not a human cognitive capability.

Traditional static analysis tools (SonarQube, Checkmarx, Snyk) operate on rules and patterns. They catch known vulnerability patterns and linting violations but cannot reason about emergent behavior. They also generate high false-positive rates that degrade developer trust and lead to alert fatigue.

The engineering bottleneck this creates is real and measurable. PRs queue behind reviewer availability. Senior engineers become review bottlenecks because junior engineers cannot be trusted to catch subtle issues. Code ships with insufficient test coverage because no one has time to write tests when a feature must land. The cumulative effect is compounding technical debt, slower iteration cycles, and periodic quality regressions.

---

## 2. Why This Problem Deserves a Company Now

Three developments converge at this moment to make a codebase-aware AI code review agent technically feasible and commercially urgent.

Foundation models with large context windows can now read and reason about entire codebases in a way that was not possible before 2023. The shift from 4K to 128K to multi-million token context windows, combined with advances in code-specific pretraining, means a model can reason about dependencies across files.

Graph-based code indexing has become an engineering-buildable component rather than a research project. Greptile constructs a graph index of the codebase -- capturing import relationships, call graphs, and type hierarchies -- giving an AI system a structured representation of cross-file dependencies that enables reasoning beyond raw retrieval.

AI code generation is creating an acute validation crisis right now. As AI writes more code, the probability that any given PR contains AI-generated code with subtle errors increases. A validation layer purpose-built to operate alongside AI code generators is not a future need -- it is being demanded today by engineering leaders managing the quality consequences of Copilot adoption.

---

## 3. What Customers Did Before

Engineering teams attempting to maintain code quality before Greptile relied on a combination of approaches, none of which addressed the full problem.

Human code review remains the dominant approach. It is time-consuming, creates bottlenecks around senior reviewers, and fails to catch cross-file semantic issues. Teams set review requirements (two approvals minimum) that slow velocity without proportionally improving quality.

Rule-based static analysis tools (SonarQube, Checkmarx, ESLint, Snyk) catch known pattern violations and security CVEs. They miss novel bugs, have no understanding of business logic, and produce false positives at rates that erode developer compliance.

Early AI code review tools (CodeRabbit, PR-Agent/CodiumAI) applied LLM review to diffs without deep codebase indexing. They could catch obvious issues visible in the diff but lacked the codebase context to catch cross-file implications.

Test coverage requirements were the blunt instrument of last resort: mandate that PRs include tests. This works as a policy but is poorly enforced in practice, and writing tests is itself a cognitive burden that competes with feature delivery.

---

## 4. Product Mechanics

Greptile's core architecture rests on two technical foundations: a graph index of the entire codebase and a swarm of agents that execute the review.

The graph index is built when a repository is connected to Greptile. It encodes not just the files but the relationships between them -- imports, function call chains, type dependencies, shared data models. This graph is the substrate that gives reviewers visibility into cross-file implications of any change, distinguishing Greptile from diff-only LLM review tools.

When a PR is opened, a swarm of specialized agents analyzes the change against this graph, each looking for a different category of issue: style violations relative to the team's established patterns, security risks identifiable only in codebase context, multi-file logical bugs where changed code interacts with unmodified code to produce a problem, and test coverage gaps.

TREX (Test REvision eXecution) is a distinct agent that writes tests for each PR and runs them in a sandbox, catching bugs and missed edge cases before merge. TREX is priced at 3 credits versus 1 credit for a standard review, reflecting the greater compute cost of test generation and execution.

Continuous learning is built into the review loop. Greptile adapts its review behavior to team-specific rules and coding conventions that it infers and is taught over time, reducing irrelevant feedback and increasing signal-to-noise ratio.

The deployment model is a meaningful enterprise differentiator. Greptile runs as a cloud service or fully self-hosted in a customer's AWS environment with their own LLM providers in an air-gapped VPC. SOC2 Type II compliance, SSO, and audit logging are included. This configuration is specifically designed for defense, healthcare, and financial services customers who cannot send code to an external SaaS.

---

## 5. Key Wedge and Differentiation

The primary differentiation is full codebase context via graph indexing. All other AI code review tools operate on diffs or at best recent file history. Greptile's graph index gives reviewers visibility into the entire codebase's structure, enabling bug detection that requires understanding how a changed function is called, what data it shares, and what contracts it depends on across the rest of the system.

TREX extends Greptile from review to validation: instead of telling developers they need tests, it writes and runs them. This moves the product from advisory to active, and from a developer experience tool to a quality infrastructure component.

The enterprise deployment model (self-hosted, air-gapped, bring-your-own-LLM) unlocks verticals that generic SaaS code review tools cannot serve. Defense contractors, regulated financial institutions, and healthcare technology companies have code isolation requirements that eliminate cloud-only competitors from consideration.

The positioning as the Central Validation Layer for all code changes -- including AI-generated code -- is strategically astute. As AI coding agents proliferate, engineering organizations need a single trusted validation checkpoint. Greptile is explicitly positioning itself as that layer, independent of which coding agent produced the code being reviewed.

Customer breadth already visible at W24 stage: PostHog, Raycast, Vouch, Podium, YC internal, NVIDIA, Substack, Klaviyo, Retool, Scale, Mintlify. NVIDIA using Greptile on 3 repositories with 8,600+ GitHub stars signals credibility at scale.

---

## 6. Customer Profile

The current customer base spans developer tooling startups (PostHog, Mintlify, Raycast) to large enterprise (NVIDIA, Scale). The common characteristic is engineering-led organizations that value code quality and have enough PR volume that manual review is genuinely costly.

The ideal initial customer is an engineering team of 20-200 developers at a software company where code review throughput is a recognized bottleneck. At this scale, the productivity impact of faster, more thorough reviews is immediately measurable, and a champion engineer or engineering manager can drive adoption without a prolonged procurement process.

Enterprise segments -- defense, healthcare, financial services -- are a distinct motion enabled by the air-gapped deployment model. These customers have regulatory constraints that make cloud code review impossible and pay substantial premiums for a trusted, auditable solution. The sales cycle is longer but deal sizes are proportionally larger and churn is low once a self-hosted instance is deployed.

Open source maintainers are a third segment served through discounted or free access. NVIDIA, Meta PyTorch, and Solana using Greptile on major open-source repositories serves as social proof and drives awareness among the engineering community.

---

## 7. Business Model and Pricing

Greptile operates a freemium-to-paid credit model with a clear conversion funnel.

The Starter tier is free for one active developer with 50 credits per month and unlimited repository connections. This is a generous free tier that serves individual developers and small teams and functions as a top-of-funnel acquisition channel.

Pro is $30 per seat per month, including 50 credits per seat. Additional credits are $1 each. One standard review costs 1 credit; one TREX review costs 3 credits. A team of 10 Pro developers at $30/seat generates $300/month in base subscription revenue plus incremental credit consumption, yielding ARPUs that scale with usage intensity.

Enterprise pricing is custom contract-based, sized by seat count, module mix, and deployment complexity. Self-hosted deployments with dedicated support represent the highest-value tier.

The economics of the credit model are favorable: TREX reviews generate three times the revenue per review and represent the higher-value interaction. As engineering teams adopt TREX, revenue per active developer increases without requiring a seat price increase. The model also naturally expands ARR with engineering headcount growth.

---

## 8. Competitive Landscape

CodeRabbit is the closest direct competitor: an AI code review product with strong developer adoption and similar workflow integration. CodeRabbit operates primarily on diff context without graph-indexed full codebase understanding.

GitHub Copilot code review integrates directly into GitHub's PR workflow and benefits from Microsoft's distribution. It represents the most dangerous long-term competitive risk. The counter-argument is that Greptile's independent deployment model (self-hosted, air-gapped) and graph indexing depth represent differentiation that Copilot, constrained by Microsoft's data governance commitments, is unlikely to replicate quickly.

CodiumAI (PR-Agent) is an open-source PR review agent with a commercial offering. It is an effective low-cost alternative but lacks the codebase graph indexing and enterprise deployment features of Greptile.

Traditional static analysis tools (SonarQube, Checkmarx, Snyk) are not AI code review products but compete for the code quality tooling budget line.

Sourcegraph Cody is codebase-aware but focused on code generation and search rather than review and validation.

---

## 9. Expansion Path

In the near term, TREX expansion from test generation to full test suite management -- identifying missing test coverage across a codebase, not just per-PR -- would significantly increase the product's value and stickiness. A tool that maintains codebase-level test health would be harder to displace.

The API partner motion -- integrating Greptile as the validation layer for third-party coding agents (Cursor, Windsurf, Claude Code) -- is a high-leverage distribution channel. If Greptile becomes the validation step within agentic coding workflows, it captures code review as a programmatic step in an automated loop rather than a human-initiated PR review. This could expand TAM by an order of magnitude.

Enterprise vertical depth in defense, healthcare, and financial services warrants dedicated GTM investment. These customers have long sales cycles but multi-year contracts, low churn, and tolerance for premium pricing.

International expansion to engineering hubs in Europe and Asia-Pacific is a natural geographic extension once the US market model is proven.

Longer term, the codebase graph index is a platform asset: it could power code search, architectural analysis, documentation generation, and security audit products beyond PR review. The index is the hardest thing to build and the easiest to expand products on top of.

---

## 10. What Is Missing from Public Data

- **Post-Series A ARR and growth rate:** The Series A was announced in September 2025, but the size and post-raise ARR are not disclosed.
- **TREX adoption and incremental quality metrics:** What percentage of PRs use TREX reviews, and what bug detection rate does TREX achieve beyond standard review?
- **Net revenue retention:** Whether existing customers are expanding credit consumption and seat count as their teams grow is unknown.
- **Customer breakdown by tier:** What fraction of revenue comes from self-hosted enterprise vs. cloud Pro vs. API partnerships?
- **Named enterprise customers:** The disclosed names are primarily developer-tooling companies and open-source projects. Whether Greptile has signed regulated-industry enterprise accounts (defense, healthcare, finance) is not public.
- **GitHub Copilot competitive win/loss rate:** As Copilot's code review features improve, whether Greptile is winning or losing head-to-head evaluations is a critical signal.
- **Headcount composition:** With 35 people at Series A stage, understanding the split between engineering, GTM, and customer success is relevant to execution risk.

---

## 11. Founder Interview Questions

1. What is your post-Series A ARR and current MRR growth rate, and what is the revenue split between cloud Pro subscriptions, enterprise self-hosted contracts, and API partnerships?

2. The TREX agent writes and runs tests in a sandbox -- what is the incremental bug catch rate of TREX reviews compared to standard reviews, and what percentage of your active Pro customers have adopted TREX?

3. The Central Validation Layer positioning implies API integration with coding agents like Cursor, Windsurf, and Claude Code -- have you signed any commercial integration agreements with those platforms, and what does that pipeline look like?

4. NVIDIA and Meta PyTorch appear as users -- are these paid enterprise accounts, open-source free plans, or individual champions using Pro seats, and if enterprise, what was the sales motion?

5. GitHub Copilot is expanding its code review capabilities aggressively -- where do you consistently beat Copilot in competitive evaluations, and have you seen any customer losses to Copilot review features in the last two quarters?

6. Self-hosted air-gapped deployment is a meaningful enterprise unlock, but it requires significant implementation work -- what is your average time-to-production for a new self-hosted enterprise customer, and what does your customer success and implementation team look like?

7. How does the codebase graph index handle monorepos at very large scale (millions of lines, hundreds of services), and what are the current practical limits on indexing completeness and review latency for your largest customers?

8. Your credit pricing model means revenue scales with usage intensity -- what is the average monthly credit consumption per Pro seat, and what percentage of Pro customers purchase additional credits beyond their monthly allocation?

9. As AI-generated code becomes the majority of code at many engineering organizations, how does Greptile specifically address the patterns of errors that AI coding agents produce versus human-written code, and is there a training data advantage from reviewing AI-generated code at scale?

10. What is the most significant technical or competitive risk you face in the next 18 months, and how does your current Series A deployment plan address it?
