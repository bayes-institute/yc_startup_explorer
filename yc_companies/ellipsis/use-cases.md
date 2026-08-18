# Use Cases for Coding Agents — Ellipsis

**URL:** https://www.ellipsis.dev/use-cases
**Description:** What teams put agents to work on: shipping features from an issue to a pull request, reviewing every push, and automating the recurring engineering work.

---

## What teams put agents to work on

The same platform, three jobs. Ship changes from an issue to a pull request, review every push before it merges, and put the recurring work on a schedule.

#### Hand off a task from your terminal

One command from the repository you are standing in. The agent gets its own sandbox, runs your suite, and opens the pull request.

splitshift-web
streaming

$ agent session start "add rest-period warnings to the schedule editor" --watch

using config "Feature builder" (repo default)

session_7Hq2mX4p · sandbox ready in 8s · splitshift-web cloned

● Read src/schedule/editor.tsx

● Grep "restPeriod" (14 matches)

● Edit src/schedule/rest-period.ts

● Edit src/schedule/editor.tsx

● Bash (npm test)

⎿ Tests: 214 passed, 214 total

✓ opened PR #514 · 6 files · +212 −18

session_7Hq2mX4p · 9 turns · 88.4k tokens · $0.94

#### Write the review standard into the agent

The prompt, the model, and the repositories it watches live in one file you own.

agents/code_review.yaml
live on merge
ellipsis:
  version: v1
  kind: code_review
  name: Code review
pull_requests:
  repositories: [splitshift-web]
review:
  - name: correctness
    claude:
      model: claude-opus-4-8
      system: |
        Flag correctness bugs and unhandled
        edge cases. Fix on the exact line.
budget:
  run: 10.00

See the whole reviewer →

#### Say what you want enforced, in English

Describe the rule and pick when it fires. Path filters mean the agent only wakes up on the pull requests it applies to.

WHAT YOU ASK FOR

“Make sure every pull request that changes the frontend has a screenshot of the change.”

WHAT THE RUN DOES

● Bash (npx playwright screenshot)

⎿ schedule-editor.png · 1440×900

✓ commented on #518 · $1.42

agents/screenshot-check.yaml
live on merge
ellipsis:
  version: v1
  name: Screenshot check
claude:
  model: claude-haiku-4-5-20251001
  system: |
    Start the dev server, open the affected page with
    playwright, and comment with the screenshot.
trigger:
  type: react
  pull_request:
    on: [opened, pushed]
    repositories: [splitshift-web]
    paths: ["src/**/*.tsx"]
sandbox:
  repositories:
    - name: splitshift-web
  image:
    setup: |
      cd splitshift-web && npm install
      npx playwright install --with-deps chromium
  github:
    permissions:
      contents: read
      pull_requests: write
budget:
  session: 3.00

See what else you can automate →

### Explore the platform

Agents as code

Define in YAML, deploy with git push

Templates

Starter YAML templates for common tasks

Cloud sessions

You can close your laptop now

Sandboxes

An isolated computer for every session

Observability

Log every step, including Thinking and Tool calls

Security & budgets

Define agent permissions as code

Analytics

Engineering metrics for the age of AI

API & CLI

Everything the dashboard does, scriptable

#### Agents as code

Define in YAML, deploy with git push

#### Templates

Starter YAML templates for common tasks

#### Cloud sessions

You can close your laptop now

#### Sandboxes

An isolated computer for every session

#### Observability

Log every step, including Thinking and Tool calls

#### Security & budgets

Define agent permissions as code

#### Analytics

Engineering metrics for the age of AI

#### API & CLI

Everything the dashboard does, scriptable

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
