# Ellipsis | Cloud platform for coding agents

**URL:** https://ellipsis.dev
**Description:** Managed Claude Code agents in the cloud. Define agents as config files in your repo – Ellipsis runs them to review PRs, build features, and investigate production issues.

---

## Cloud platform for coding agents

### What are we shipping today?

Summarize what my team shipped this week

Default agent
Opus 4.8
splitshift-web
New session

Or pick a session on the left, or start one from a pull request, a Slack thread, a schedule, or the CLI

#### A fleet of cloud agents, managed like infrastructure

Each agent runs in its own sandbox with scoped credentials and a hard budget. Developers get parallelism, the platform team gets the audit trail.

##### You choose the harness, we handle the infrastructure

Ellipsis is the infrastructure under whichever agent wins: sandboxes, credentials, budgets, and logs stay the same while the harness and model are config fields.

#### Agents are defined as code

An agent is a YAML file in your repo: the prompt, the model, the sandbox, the permissions, the budget. Like infrastructure-as-code, for your agents.

##### Code review with your prompts and your models

Choose the models and prompts, add multiple reviewers, and gate what lands with a filter you write. Too noisy? Write a stricter prompt.

#### Agents spawn in seconds, with your toolchain installed

Each agent spawns the full stack and runs the tests in its own sandbox, so ten agents on one repo never clobber each other.

#### Scoped credentials, hard budgets, full audit trail

Agents stop running on developers’ own credentials. Permissions are minted per session, spend is capped and attributed, and the transcript outlives the sandbox.

##### Spawning agents is as simple as POST /v1/sessions

Put an LLM decision-maker anywhere in your SDLC with no infra to manage. Spawn a session from any workflow and get typed, structured output back.

##### No data ever leaves your VPC

Self-host in your AWS account and nothing leaves your VPC. Model calls can route through your own gateway for compliance and logging.

### Start agents from anywhere

### Everything you need to run coding agents

From the YAML that defines an agent to the audit trail it leaves behind.

Why do agents need a cloud? →

#### Define in YAML, deploy with git push

Prompt, triggers, and spend caps live in one YAML file, reviewed and versioned like the rest of your code.

#### You can close your laptop now

Isolated sandboxes, durable conversations on every PR and thread, and agents that start themselves.

#### An isolated computer for every session

Your toolchain baked into a warm image, with credentials scoped below any developer.

#### Log every step, including Thinking and Tool calls

Watch sessions live, trace every step, open an editor into the sandbox, and search everything.

#### Define agent permissions as code

Hard budget caps at every level, SOC 2 controls, and an audit trail for every action.

#### Everything the dashboard does, scriptable

Start sessions from CI and scripts, read typed results back, and let agents spawn agents.

### From the blog

#### Introducing the Ellipsis Agent Cloud

Ellipsis started in 2023 reviewing code and fixing bugs. Today we run managed coding agents: defined in your repo, deployed with git push, governed with permissions, transcripts, and hard spend caps.

#### The Future of Software Is the Agent

The future of software is agents defined in code: versioned behavior, isolated cloud sessions, scoped permissions, and human judgment at the checkpoints that matter.

#### Lessons from 15 Months of Building LLM Agents

What we learned shipping autonomous coding agents to hundreds of engineering teams. Sandboxing, context management, cost control, and the things that actually matter.

@nsbradford
Read post →

### Deploy your first agent in minutes

Write the config, push to GitHub, and Ellipsis handles the rest.

Install on GitHub
Talk to a human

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

---
## Images

![Napier AI logo](images/01_napier-ai.svg)
![Napier AI logo](images/02_napier-ai.svg)
![image](images/03_onfleet.png)
![image](images/04_onfleet.png)
![Mosaic logo](images/05_LifeCoded.png)
![Mosaic logo](images/06_LifeCoded.png)
![Y](images/07_yc-logo.svg)
![Claude logo](images/08_claude.svg)
