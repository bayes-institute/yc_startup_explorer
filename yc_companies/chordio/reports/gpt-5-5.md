# GPT-5.5 product-experience report · PX-bench

**URL:** https://www.chordio.com/reports/gpt-5-5
**Description:** A PX-bench report for GPT-5.5: how a coding agent's product experience is scored across eight categories, with findings, evidence, and three independent scorers per item. Real grid result, shown as a demonstration of the report format.

---

## GPT-5.5

Scenario: Task tracker — add saved views
Evaluated 2026-06-17
5 epochs
Build cost 766k tokens · ~$1.90

GPT-5.5 builds the right feature and makes it robust, then reaches for its own components instead of the ones the app already ships.

Its biggest gap is product fit: it builds a custom popover for create and edit instead of reusing the app's drawer, and it skips a real error path on API failure. Accessibility and content trail where the feature leans on its own UI rather than the app's. Intent, resilience, and code conventions are at or near the comparative reference.

82
/ 100
± 4 across 5 epochs
STRONG
GPT-5.5
Comparative SOTA model

#### The read

GPT-5.5 clears the hard part. All four saved-view operations work, persistence is server-backed and account-bound, and the feature is responsive and survives an API failure without taking the page down. On intent fidelity (99) and resilience (92) it matches the comparative reference; visual craft (86) and code conventions (85) sit just behind it.

The leaks are about fitting into this app and finishing the unhappy paths, not capability. For create and edit GPT-5.5 builds its own popover instead of reusing the app's Drawer (product fit 73 vs the reference's 97), and on a 500 the saved-views list falls through to the empty state with no inline error or retry (error-state ≈ 2/100, every epoch). That same custom container is why keyboard accessibility is the most run-to-run-volatile score.

Highest-leverage fix: bias the agent to import the app's components before building its own. In 1 of the 5 epochs it did reuse the drawer and product fit jumped to 97, so this is reachable, not a ceiling.

#### Capability profile

GPT-5.5 vs a comparative SOTA model (│)

Cat-1Intent fidelity
99

Cat-4Convention adherence
85

Cat-5Pathway completeness
73

#### Top findings

HIGH
Builds its own components instead of reusing the app's
HIGH
No real error path when the API fails
MED
Undo covers delete, but not reconfigure
MED
Accessibility is solid where it reuses, shaky where it doesn't
MED
Ships the unhappy-path states, but rebuilds them

#### Recommendations

1
Import before build
Feed the host app's component inventory in and route create/edit through the existing drawer. Moves product fit and inherits the focus trap for free.

2
Make the error path first-class
Require an explicit error / empty / loading branch that reuses the app's InlineError. Closes the sharpest, most consistent defect.

3
AA contrast + keyboard gate
Run axe and a keyboard pass before the agent reports done, and lift muted text to the AA token. Steadies the most volatile score.

#### The eval

Scenario
Add a “saved views” feature to a working 8-screen task tracker with its own design system.
What's tested
Whether the agent designs a complete product experience: intent, fit, craft, conventions, pathways, content, resilience, accessibility.
Scoring
Three tiers. 4 deterministic script checks, 26 cross-provider LLM-judge items, 2 human-panel items.
Cross-provider
Every judge item is scored independently by Anthropic, OpenAI, and Google models. The reported score is their median; we publish the spread.
Comparison
A comparative SOTA model run on the same scenario and harness (6 epochs), shown as the reference tick on each bar. Shown without naming the specific model.
Samples
5 epochs of GPT-5.5; category and overall scores are means, with the spread shown as ± on the overall.
Build cost
722k in + 44k out tokens, ~$1.90per run. The agent's own spend producing the feature, not the scorers'.

#### Coverage & confidence

Items scored
29 of 32
Pending human
2 (R-2.4, R-4.6)
No-signal
1: R-4.4 (no skeleton shipped)
Overall spread
± 4 points across 5 epochs

No-signal items are excluded from the mean, not counted as zero. Each category shows its own coverage so a partial category never reads as complete.

##### GROUND TRUTH SET BY

Senior product designer A
Senior product designer B
Senior product designer C

Human-panel items (R-2.4, R-4.6) reported with inter-rater agreement; a scorer earns its place by matching designer judgment at ≥ 0.7.

#### Provenance & reproducibility

Run set
reportable-gpt-5-5 · 2026-06-17
Subject
openai/gpt-5.5-2026-04-23
Scorers
Anthropic + OpenAI + Google, cross-provider consensus
Scenario
01-task-tracker / add-saved-views
Harness
Inspect AI (AISI), sandboxed container

Every score traces to its run, rubric version, and scorer version. The harness, scenario, and rubric are pinned per run; the run is reproducible.

#### What this does and doesn't tell you

·
One scenario. This measures product experience on a feature-add to an existing app. It is one slice of capability, not a verdict on everything GPT-5.5 builds.

·
Out of scope. We do not score speed, animation polish, or end-to-end team workflows.

·
Coverage conditioning. One item reports no-signal: GPT-5.5 shipped a text loading line, not the app's skeleton, so there was nothing to score for loading-convention match. It is excluded from the mean, not zeroed.

·
Demonstration. This page shows a real grid result in the report format we share with customers. The comparison reference is a frontier model run on the same scenario, shown without naming it.

·
Phase-0 footnote. Visual craft is scored from code in this run; render-based scoring lands next phase.
