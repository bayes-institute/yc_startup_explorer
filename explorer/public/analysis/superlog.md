# Investment Memo: Superlog

**Batch:** P26 | **Stage:** Pre-Seed | **Location:** San Francisco | **Team:** 2
**Website:** https://superlog.sh
**YC Partner:** David Lieb

---

## 1. Industry Reality and Underlying Pain

Software observability has a paradox at its center: the tools built to tell engineers what is wrong have themselves become a source of operational burden. Sentry, Datadog, New Relic, and their peers generate enormous volumes of alerts -- most of which are duplicates, most of which lack sufficient context, and all of which still require a human engineer to investigate and fix the underlying issue. The on-call experience at software companies is widely understood to be exhausting: pages at 3am, alert storms with hundreds of near-identical entries, and no structured path from "alert fired" to "problem solved" without significant manual investigation.

The market has responded with incremental improvements -- smarter grouping, anomaly detection, SLO monitoring -- but the fundamental workflow has not changed: an alert fires, an engineer investigates, an engineer writes a fix. The human-in-the-loop for both investigation and remediation has been treated as immutable.

Meanwhile, AI coding agents have become capable enough to write production-quality code fixes, and LLMs can now synthesize context across logs, traces, deployment history, and codebase content in ways that approximate an experienced engineer's debugging workflow.

## 2. Why This Problem Deserves a Company Now

Three things are simultaneously true in 2026:

First, AI coding agents have crossed a credibility threshold. The statement "leading teams merge 9 out of 10 Superlog PRs" would have been implausible 18 months ago. If accurate, it means fix quality is high enough that automated remediation has moved from curiosity to operational practice for early adopters.

Second, the observability tool stack was built for human operators navigating dashboards. As software development accelerates through AI-assisted coding, the volume of code shipped per engineer is increasing dramatically -- more surface area for bugs, more deploys per day, more alert volume -- all piling onto the same on-call humans.

Third, OpenTelemetry has matured as a vendor-neutral standard. Superlog auto-installs proper OpenTelemetry instrumentation, meaning the telemetry they produce is portable and not locked to their platform. This lowers the barrier to evaluation for enterprises.

## 3. What Customers Did Before

Engineering teams facing production bugs historically followed this workflow:

- Receive a Sentry or Datadog alert (or many identical alerts for the same underlying issue).
- Triage the alert: is this new? Is this a duplicate? What is the severity? This triage can take 15-30 minutes per incident.
- Investigate: pull logs, search for related traces, check recent deployment history, look for similar past incidents in Slack or Confluence.
- Write a fix: identify the root cause, write corrective code, open a PR, wait for review.
- Optionally: manually add instrumentation if the current observability was not sufficient -- a step that usually does not happen under time pressure.

The total cycle time from alert to merged fix is measured in hours to days for most engineering teams. Before Superlog, teams either invested heavily in internal tooling to bridge the gap between alerts and fixes, resigned themselves to manual on-call workflows, or attempted to use AI assistants (ChatGPT, GitHub Copilot) to help write fixes but without the observability context that makes diagnosis possible.

## 4. Product Mechanics

Superlog's product has three interconnected components:

**Instrumentation wizard:** Scans the codebase and installs appropriate OpenTelemetry instrumentation without manual configuration. It runs daily to keep instrumentation current as new code ships. This solves a real problem: most codebases are under-instrumented because adding instrumentation is tedious low-priority work.

**Incident intelligence:** When errors occur, Superlog groups related errors into single incidents rather than flooding Slack with individual alerts. It assigns severity scores (SEV1-3) and impact assessments. The grouping and severity logic is calibrated against custom evaluation suites maintained by the team.

**Automated remediation with PR output:** For each incident, Superlog prepares a resolution PR. The agent has access to logs, traces, recent deployment history, past Slack threads, custom MCPs, Notion knowledge bases, and Linear tickets -- contextual inputs that mirror what a senior engineer would gather before writing a fix. If confidence is high, the PR is posted in Slack for review and merge. If confidence is low, Superlog posts its findings and pulls in engineers with relevant context.

**Vendor-neutral architecture:** All telemetry data is exposed through MCP, meaning the observability data is accessible to any AI tool and is not locked to Superlog's platform. Existing Datadog or Sentry error streams can be imported rather than replaced.

## 5. Key Wedge and Differentiation

The wedge is **closing the loop from alert to merged PR without human investigation.** No existing observability tool does this -- Sentry, Datadog, and their peers stop at "alerting and context." Superlog's bet is that combining good instrumentation, strong incident grouping, and AI-generated PRs with full codebase context can automate the most time-consuming part of the on-call cycle.

Differentiation:
- **Self-installing instrumentation:** Auto-installing OpenTelemetry on repo scan and keeping it current is genuinely novel. The friction of adding instrumentation has always been a barrier to good observability.
- **Memory system:** Every PR comment and code review fed back into the system improves future fix accuracy. This creates a compounding learning loop tied to each customer's specific codebase patterns.
- **PR autopilot:** The agent follows up on open PRs, responds to review comments, and pushes changes through the review cycle.
- **Vendor neutrality as trust signal:** Positioning telemetry data as accessible via MCP and not locked to the platform lowers procurement risk for IT buyers.

## 6. Customer Profile

Target customer: engineering teams at software-first companies with active production systems, on-call rotations, and meaningful alert volume. The sweet spot appears to be teams of 5-50 engineers where on-call burden is felt acutely and where a dedicated SRE organization does not yet exist.

The product is particularly well-suited to teams shipping frequently (multiple deploys per day), since higher deploy frequency correlates with higher alert volume and greater time-to-fix urgency.

## 7. Business Model and Pricing

No pricing is publicly disclosed. The business model for observability-adjacent tools typically follows seat-based SaaS ($15-100/seat/month) or usage-based pricing (events processed, PRs generated).

Superlog's PR-generation model suggests usage-based pricing could align well -- the value is clearly tied to PRs generated and merged. A price-per-merged-PR model would create a direct alignment between Superlog's revenue and demonstrated customer value.

The two-person team suggests the company is pre-revenue or very early revenue, likely operating on YC funding.

## 8. Competitive Landscape

- **Sentry:** The dominant crash reporting and error monitoring platform. Strong developer brand. Does not generate code fixes. Would be the most natural incumbent to build in this direction.
- **Datadog:** The enterprise observability leader. Has acquired AI-assisted incident response capabilities. Formidable competitor if they prioritize this use case.
- **PagerDuty / Incident.io:** Incident management platforms focused on on-call orchestration, not code-level remediation.
- **New entrants:** Numerous startups building in "AI for DevOps" but most focus on AI-assisted investigation (chatbots that answer questions about logs) rather than autonomous fix generation.

The key competitive risk is that Sentry or Datadog ships a credible PR generation feature. Both have the observability data, the developer trust, and the engineering resources. The countermove is speed of iteration and the learning loop built from every reviewed PR.

## 9. Expansion Path

**Near-term:** Establish product-market fit with engineering teams at Series A-C companies. These teams feel on-call pain acutely but do not have the SRE infrastructure of large enterprises.

**Medium-term:** Move upmarket to larger engineering organizations and multi-service architectures. The MCP-based interface could expand from bug-fix generation to broader operational use cases: capacity planning, deployment risk assessment, and performance regression detection.

**Long-term:** As the memory system accumulates per-customer knowledge of codebase patterns and common failure modes, the product could evolve toward predictive bug prevention -- flagging risky changes before they deploy rather than responding after they fail.

## 10. What Is Missing from Public Data

- The "9 out of 10 PRs merged" claim is the most important number in the company's positioning, but it comes with no methodology, sample size, or definition of "leading teams."
- Revenue, customer count, and retention data are not public. As a 2-person P26 team, the company is likely pre-product-market-fit by conventional metrics.
- The self-installing instrumentation wizard's accuracy across different frameworks, languages, and infrastructure setups is unknown.
- The competitive response timeline from Sentry and Datadog is a critical unknown. Both have explicitly announced AI-assisted features.

## 11. Founder Interview Questions

1. "Leading teams merge 9 out of 10 Superlog PRs" is your headline claim. What is the sample size behind that number, how do you define "leading teams," and what happens to the 1 in 10 that does not get merged?

2. Arseniy built data pipelines and tooling at Datadog. How does that institutional knowledge specifically inform Superlog's architecture -- particularly around the instrumentation wizard and incident grouping logic?

3. The instrumentation wizard auto-installs OpenTelemetry by scanning the repo. What is the failure rate across different tech stacks (Node, Python, Go, Java), and how do you handle monorepos and systems with custom instrumentation already in place?

4. Your memory system means every PR comment and review improves future accuracy. At what customer tenure does accuracy meaningfully improve, and can you share a before/after example of accuracy at week 1 versus month 6?

5. Sentry and Datadog both have your telemetry data and strong developer trust. How long do you think you have before one of them ships a credible PR generation feature, and what will you have built by then that they cannot easily replicate?

6. You position the product as "AI-native observability that is meant not to be opened." What does your PR review rate look like -- do teams rubber-stamp Superlog PRs, or do they carefully review them? How do you think about liability when an AI-generated fix makes a production system worse?

7. Your vendor-neutral stance lowers the barrier to adoption but also lowers the barrier to switching. Is this a strategic choice to build trust early, or do you expect switching costs to emerge from the memory system and codebase-specific learning?

8. How do you divide responsibilities today, and what are the gaps in the founding team -- particularly on enterprise go-to-market?

9. You mention the product can import errors from Datadog or Sentry rather than replacing them. Does this mean Superlog can be deployed as a layer on top of existing observability stacks without rip-and-replace? How does this affect your sales motion?

10. What does success look like at 12 months -- a specific ARR number, a customer profile, a product milestone? And what is the one thing that would cause you to conclude the initial thesis was wrong?
