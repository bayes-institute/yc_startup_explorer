# AI Code Review You Configure — Ellipsis

**URL:** https://www.ellipsis.dev/use-cases/code-review
**Description:** Deploy a review agent in YAML. It reacts on every push, reviews only the commits it has not seen, runs your test suite in a sandbox, and comments on the exact lines.

---

## Code review is an agent you define

Deploy a review agent in YAML: it reacts on every head advance of a pull request, reviews only the commits it has not seen, and runs the suite before it comments. Any coding agent can write slop; yours is the one that catches it before merge.

#### Write the review standard into the agent

The prompt, the model, the repositories it watches, and the spend caps are all yours, in one file in your repository. Tune what it flags and what it ignores the way you tune a linter, and ship the change as a pull request.

#### Every push is reviewed once

The agent reviews only the commits it has not seen yet, anchored at the head it reviewed last. Authors get feedback on what they just pushed instead of the same comments on the same lines, so a long-running branch never turns into review noise.

#### A reviewer with a sandbox, not just a diff

The agent gets your repository on disk with the toolchain installed, so it can run the suite, reproduce the failure, and check the behavior it is worried about. A finding it verified is a finding worth reading.

#### Reply on the PR and it answers

The review is a durable conversation that remembers the whole pull request. Push back on a finding, ask it to fix what it found, or tell it to use the staging database, and it picks up with its working tree intact. Merge closes the conversation.

### More ways teams use agents

Development

Cloud coding agents unlock parallelization

Automations

Automate everything with cloud agents

Every use case runs on the same platform. See how it works

#### Development

Cloud coding agents unlock parallelization

#### Automations

Automate everything with cloud agents

#### USE CASES

Development
Code review
Automations
Overview

#### PRODUCT

Agents as code
Templates
Cloud sessions
Sandboxes
Observability
Security & budgets
Analytics
API & CLI

#### RESOURCES

Documentation
Blog
Brand
vs GitHub Actions
vs Claude on a laptop

#### COMPANY

About
Pricing
Enterprise
Startups
Support
