# Automate Everything with Cloud Agents — Ellipsis

**URL:** https://www.ellipsis.dev/use-cases/automations
**Description:** Spawn agent sessions from the CLI, the API, webhook events, or a cron schedule. Every run gets an isolated sandbox, cached dependencies, full logging, scoped permissions, and hard budget caps.

---

## Automate everything with cloud agents

Agent sessions are defined in code, and can be spawned via CLI, API, in response to webhook events, or on a cron. All the benefits of cloud agents included: isolated sandbox, dependencies installed, full logging, permission limits, and budget caps.

#### Every session comes from a config in your repository

The prompt, the trigger, the repositories it clones, and its spend caps live in one file. Creating or changing it is a pull request, live on merge, so the review process you already have becomes the change-control process for your automation.

#### An unattended run can build and test your code

Each session gets its own container with your repositories cloned and gh authenticated. Dependency installs bake into a cached image, so the nightly run boots the snapshot in seconds instead of installing from scratch, and nothing it writes reaches the next session.

#### Read what the 3am session actually did

Every tool call, every turn, and the exact instructions the agent launched with are recorded, with cost and duration per step. An automation nobody watched is still fully auditable, and the whole history downloads as first-party records.

#### Find the run that already looked into this

One query covers transcripts, recaps, and the pull requests your automations produced, by keyword or by meaning. Months of unattended work becomes something the team can ask questions of instead of a folder of logs.

#### It cannot touch what you did not grant

Scope each agent's GitHub token down to read-only, or to a single repository. GitHub enforces the narrowing when the token is minted, so nothing running in the sandbox can exceed it, and every credential is revoked at teardown.

#### A runaway automation stops itself

Cap what one session can spend, and what this agent can spend across a day, a week, or a month. A session that reaches its cap stops cleanly and records budget_hit, which is not an error, and a run blocked by a trailing limit never gets a sandbox at all.

### More ways teams use agents

Development

Cloud coding agents unlock parallelization

Code review

Code review is an agent you define

Every use case runs on the same platform. See how it works

#### Development

Cloud coding agents unlock parallelization

#### Code review

Code review is an agent you define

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
