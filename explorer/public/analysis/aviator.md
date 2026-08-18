# Aviator — VC Analyst Investment Memo

**YC Batch:** S21 (Summer 2021) | **Location:** San Francisco, CA | **Category:** Developer Tools / Engineering Productivity
**Team:** 6 | **Founded:** 2021 | **Website:** aviator.co
**Data Confidence:** High — website fully crawled with detailed pricing page, feature descriptions, about page, and specific customer names confirmed

---

## Industry Reality and Underlying Pain

Software engineering teams at scale face a specific and expensive dysfunction at the boundary between individual code contributions and production deployment: the pull request bottleneck. In the era before AI-generated code became widespread, this bottleneck was bad but manageable. Engineers wrote code, opened pull requests, waited for reviews, addressed feedback, and eventually merged. The average PR review cycle at a mid-sized engineering team takes 24 to 48 hours. The average engineer loses significant productive time context-switching between their current work and the cognitive overhead of managing PRs in various states of review.

AI coding tools — GitHub Copilot, Cursor, Claude Code — have radically increased the rate at which individual engineers produce code. An engineer who might previously have opened three to five PRs per week can now open fifteen to twenty. This acceleration creates a multiplicative problem: if the review process was already struggling to keep pace with human-written code velocity, it is now completely overwhelmed by AI-generated code velocity. The result, which Aviator's website articulates directly: "AI made code easier to write, not easier to ship."

The specific breakdown points are well-documented in developer experience research. The merge process — the moment when a PR is approved and needs to be integrated into the main branch — is the highest-risk step. In teams with active development, multiple PRs merge daily, and the interaction between simultaneous merges can break the build in ways that are difficult to diagnose and slow to fix. "Main branch breakage" events are expensive: the engineer who broke the build must stop what they are doing to fix it, but so must every engineer who pulls the broken main branch before it is fixed. A single breakage event can cost a team of 20 engineers an hour of productivity each. At larger scale, the cost of a broken main branch is measured in engineering-hours-per-incident.

Code review routing is a second expensive dysfunction. Who should review a given PR? The answer depends on who owns the code being changed, who has relevant context for the change, who has available review bandwidth, and what the urgency of the change is. Most teams handle this through manual assignment or simple round-robin schemes that do not account for these variables. The result is PRs sitting in queues while the person best positioned to review them is not aware they need reviewing, and the person assigned to review them lacks the context to do so efficiently.

## Why This Problem Deserves a Company Now

Aviator was founded in Summer 2021, which was prescient but perhaps ahead of the AI coding wave. The merge queue and developer experience problems existed before AI coding, but the scale of the problem has increased dramatically with the proliferation of AI code generation. Aviator's recent repositioning — "built for the volume AI creates" — is a smart recognition that the wind is now blowing much more strongly behind the original thesis.

The ex-Google founding team credential is directly relevant here. Ankit Jain's bio describes leading the Xoogler (ex-Google alumni) network and having worked as an engineer at Google — a company that is famous for its internal developer productivity tooling, particularly its merge queue infrastructure (TAP, the test and code submission system) and code review tooling (Critique). The thesis that "every engineering team deserves Google-level tooling" is not a generic claim but a specific product vision informed by firsthand experience with what the best internal developer tooling looks like.

The timing benefit of AI coding is large and real. Every startup that adopts Cursor or Claude Code is now facing the shipping velocity problem at a scale they did not have before. The TAM for merge queue and review automation has grown substantially as the number of PRs-per-developer-per-week has increased with AI coding adoption.

## What Customers Did Before

Engineering teams managed merge complexity through a combination of process discipline and manual tooling. The most common approach for teams with active codebases was branch-based development strategies (GitFlow, GitHub Flow) combined with manual merge serialization — an engineer or tech lead who watches the merge queue and approves merges in sequence to avoid conflicts. This is effective but requires human attention that does not scale.

For code review routing, teams used GitHub's CODEOWNERS file to assign reviewers based on code ownership, supplemented by manual assignment for cross-team changes. This system works at small scale but breaks down when codebases are large, team structures are complex, and PR volume is high. The result is long review queue times and misrouted reviews that sit untouched.

For the build stability problem, teams used CI/CD systems (GitHub Actions, Jenkins, CircleCI) that test each PR in isolation but do not test the interaction between multiple simultaneous merges. The standard workaround was to require PRs to be rebased against main before merge, but this creates a serialization bottleneck and does not solve the underlying merge interaction problem.

Named customers including Slack, Square, Benchling, Figma, and DoorDash (mentioned in the YC profile) represent exactly the category of teams that have hit these limits and needed better tooling.

## Product Mechanics

Aviator's platform has three major product areas organized under the brand language of Review, Verify, and Ship.

The Review layer includes a PR inbox (personal and team view), smart routing with service level objectives for review turnaround, dynamic ownership-based routing, and cross-team review minimization. The inbox function gives engineers a prioritized view of every PR that needs their attention across all repositories they contribute to — solving the problem of PRs getting lost in GitHub notifications.

The Verify layer is positioned as the AI-era product innovation: "deterministic verification against intent." This is the most forward-looking part of the platform — rather than just running CI tests (which verify that code passes automated tests), Verify compares the code change against the intent described in the PR description, catching cases where the code does something different from what was asked or described. This addresses the specific failure mode of AI-generated code: an AI can write code that passes tests but does not implement what was asked, and Verify is positioned to catch this. Pricing for Verify on the Scale tier is 50 PRs per user per month with $1 per PR thereafter — this confirms the product is real and in active use.

The Ship layer includes MergeQueue — Aviator's core historical product — which serializes merges, runs pre-merge tests, and handles the queue management logic that prevents simultaneous merges from breaking the build. The queue supports parallel lanes, batching (merging multiple PRs together to reduce CI runs), flaky test handling (automatically rerunning tests that fail intermittently to distinguish true failures from noise), and monorepo-aware affected-targets logic (only running tests affected by the specific code change rather than the entire test suite). The Releases module provides deployment tracking, rollback orchestration, and cherry-pick management.

The pricing is the most complete confirmed data: Free tier for individual developers (up to 3 repos), Team tier (up to 10 repos), Scale tier (unlimited repos, 50 verified PRs per user per month, then $1 per PR), and Enterprise (self-hosted, bring-your-own AI keys, SOC 2, dedicated CS).

## Key Wedge and Differentiation

The key wedge for Aviator is depth in the merge infrastructure problem — specifically the MergeQueue product, which addresses the core stability problem that no other developer tool tackles directly. GitHub's native merge queue feature exists (added in 2023) but is primitive compared to Aviator's queue, which includes parallel lanes, batching, flaky test handling, and monorepo-aware affected targets. The engineering complexity of building a reliable merge queue is underestimated: it must handle concurrent state correctly, integrate with every CI system in use, and be resilient to every type of CI failure mode. Aviator has been building this for four years.

The second wedge is the move into AI verification — the Verify product that checks code against intent rather than just against tests. This is precisely the wedge needed in a world where AI-generated code is prevalent: tests validate syntax and logic but not intent, and a tool that can verify intent fills a gap that no incumbent addresses.

The named customer roster — Slack, Square, Figma, DoorDash, Notion, Verkada (visible in page images), Anrok — is a strong signal of product quality. These are engineering organizations with sophisticated developer experience requirements, and they would not use Aviator if it were not genuinely better than the alternatives for their use case.

## Customer Profile

The buyer is the VP of Engineering, Head of Developer Experience (DevEx), or Engineering Director at a software company with more than 15 engineers. The DevEx function — which Aviator is explicitly building a community around through The Hangar podcast and community — is the internal champion and the budget owner at larger companies. At smaller companies (20 to 50 engineers), the buy decision may be made by the CTO directly.

The user is every engineer on the team, which makes adoption dynamics interesting: unlike many B2B tools that have a small power-user base, Aviator is used by every engineer who opens PRs. This creates broad organizational awareness and makes the tool sticky — once engineers are relying on the PR inbox and the merge queue, removing it would disrupt every engineer's daily workflow.

## Business Model and Pricing

Confirmed pricing from the crawled page: Free tier (individuals, up to 3 repos), Team tier (no price confirmed for Team), Scale tier (Verify at 50 PRs per user per month then $1 per PR, Enterprise custom). The 14-day Team trial does not require a credit card. The per-PR pricing for Verify is a usage-based model that aligns Aviator's revenue with the actual value delivered (more AI-generated PRs = more verification usage = more Aviator revenue). This is a clever alignment given the AI coding wave.

## Competitive Landscape

The primary competitors in the merge queue space are GitHub's native merge queue (inferior feature set, bundled with GitHub which creates switching cost for the repository but not for the merge infrastructure layer), Mergify (French company offering similar merge automation features for smaller teams), and LinearB (which focuses on engineering metrics and has some merge management features). In code review, CodeRabbit and Graphite are the closest AI-native competitors — Graphite focuses on stacked PRs and review, while CodeRabbit provides AI review comments on PRs.

The risk from GitHub is the classic platform risk: GitHub could expand its native merge queue to match Aviator's feature set. The counter is that GitHub moves slowly in infrastructure features, prioritizes breadth over depth, and does not have the product focus that a dedicated company has. The Aviator team has built features like flaky test handling and monorepo-aware affected targets that GitHub's generic merge queue will likely not match without significant investment.

## Expansion Path

The Verify product represents the most natural expansion into the AI coding era — from queue management (a developer operations problem) to intent verification (a code quality and security problem). If Verify can demonstrate that AI-generated code that passes the Aviator Verify check has materially lower defect rates in production, it becomes a compelling enterprise security and quality product with a different and potentially larger buyer (CISOs and engineering leadership, not just DevEx teams).

A second expansion is the release management and deployment tracking layer that Aviator has already partially built (the Releases module). Engineering teams that trust Aviator for merge management are natural targets for deployment management — keeping track of what is deployed where, managing rollbacks, orchestrating multi-environment promotions.

## What Is Missing from Public Data

The Team and Scale tier prices are not specified in the crawled pricing page beyond the $1-per-PR Verify overage. The total customer count is not specified. ARR and growth trajectory are not public. The $2.3 million seed round announced in May 2022 is the only confirmed funding; no subsequent rounds are mentioned, which suggests the company has been capital-efficient but raises questions about the capital available for sales and marketing investment against a growing competitive field.

## Founder Interview Questions

1. GitHub launched a native merge queue in 2023. What specific customer conversations have you had about the decision to use Aviator versus GitHub's native feature, and what are the one or two features that most often tip the decision to Aviator?

2. The Verify product is positioned as deterministic verification against intent. What does this mean technically — are you comparing code diffs against PR descriptions using an LLM, and what is the false positive rate on flagging intent mismatches?

3. Your named customers include Slack, Figma, and DoorDash. What is the typical ACV at companies of that size, and what percentage of your ARR comes from your top 10 customers?

4. You raised a $2.3 million seed round in May 2022. Have you raised subsequently, and what is your current cash position relative to your burn rate?

5. Aviator's team is six people with a significant product footprint (Review, Verify, Ship, plus the Hangar community). How is that headcount allocated, and what is the highest-leverage hire you would make with additional capital?

6. The DevEx function is still relatively new in engineering organizations. What percentage of your customers have a dedicated DevEx team, versus selling to VPs of Engineering or CTOs who own DevEx as a secondary responsibility?

7. CodeRabbit and Graphite are both raising significant capital to address adjacent problems (AI code review and stacked PR management). How are these companies positioned relative to Aviator in your competitive encounters?

8. You describe the AI coding wave as expanding your TAM. What is the actual data you see — have your MergeQueue metrics shown an increase in PRs-per-developer-per-week as customers adopt AI coding tools, and by how much?

9. What is your current ARR and net revenue retention rate?

10. The Hangar community for DevEx leaders is a community-led growth investment. How many DevEx leaders are in the community, and what is the correlation between community membership and eventual Aviator adoption?
