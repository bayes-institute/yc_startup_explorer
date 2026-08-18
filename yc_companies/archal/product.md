# Product | Archal

**URL:** https://archal.ai/product
**Description:** Create isolated sandboxes with one or more stateful environments, inspect every change, and reset to a known starting state.

---

## Sandboxes and stateful environments

Create a sandbox with the API environments your CI, tests, and evals need. Your coding agent can start the sandbox & environments, connect to your API integrations, run tests, and inspect state changes. Sandboxes and environments are provisioned within seconds and take milliseconds to reset.

“But with 10x more code and 10x more services, integration tests are going to become the most important part of your quality strategy.”
Adam Bender, Google
Software engineering at the tipping point
01 / 05

### A sandbox contains environments

Sandbox
A reusable, time-bounded isolation boundary for tests and rollouts. It holds one or more environments, their state, and scoped credentials.
Environment
Archal's stateful implementation of one external service interface, such as GitHub or Slack. Supported writes persist until reset. Its supported REST or MCP operations, state formats, and reset behavior are documented. It is not a live provider account.

State is the data an environment carries between supported API calls, such as repositories and issues in GitHub or channels and messages in Slack. Writes persist, so later steps can observe earlier actions. Resetting restores the same starting point, making test runs repeatable and comparable.

### Three common uses

Connector and harness teams

Repeat one cross-service task from the same starting state to compare models, prompts, tools, and harness changes.

Integration and QA teams

Run each CI job against isolated service data and assert on final records without maintaining shared test accounts.

RL and post-training teams

Create parallel rollouts from declared states. Your trainer owns the policy and reward; Archal supplies the repeatable task state.

Where Archal fits
Archal provides
Sandbox lifecycle, scoped credentials, cleanup, and each environment's supported APIs and state operations.
You keep
Agent or integration code, harness, CI, eval platform, observability, and verifiers.

#### Connector and harness teams

Repeat one cross-service task from the same starting state to compare models, prompts, tools, and harness changes.

#### Integration and QA teams

Run each CI job against isolated service data and assert on final records without maintaining shared test accounts.

#### RL and post-training teams

Create parallel rollouts from declared states. Your trainer owns the policy and reward; Archal supplies the repeatable task state.

### Where Archal fits

Archal provides
Sandbox lifecycle, scoped credentials, cleanup, and each environment's supported APIs and state operations.
You keep
Agent or integration code, harness, CI, eval platform, observability, and verifiers.
