# What is Midplane? - Midplane

**URL:** https://midplane.ai/docs
**Description:** A safety layer between AI coding agents and your Postgres database. Parse, policy, audit.

---

### On this page

What Midplane blocks
Two ways to run it
How it works
Get started

## What is Midplane?

### ​
What Midplane blocks

Dangerous query shapes are denied at parse time; sensitive values are masked on the queries that do run:

What’s blocked	Example
Destructive writes	DELETE FROM users
Denied by default, even with a WHERE. Opt in per table with read_write.
Statement injection	SELECT 1; DROP TABLE users
Stacked statements are rejected at parse time — they never reach the database.
Hidden writes	WITH x AS (DELETE FROM ...) SELECT * FROM x
The recursive AST walk catches writes buried in CTEs.
Sensitive values	SELECT * FROM users
Runs, but emails, dates of birth, and salaries come back masked — the raw values never reach the agent.

See what Midplane blocks for the full list and the threat model for what’s in and out of scope.

### ​
Two ways to run it

Midplane is one engine with two ways to operate it. The policy model and agent setup are identical — you choose who hosts it.

Midplane Cloud
Hosted. Sign up, paste a database URL, get an MCP endpoint. Managed credentials, searchable audit log, a dashboard for policy. Fastest path.
Self-host
Open source, MIT. Run Midplane in your own environment — the same dashboard, policy, and engine — with your credentials never leaving it.

Not sure which? See Cloud vs self-host, which covers the operational trade-offs and the open-core licensing.

### Midplane Cloud

Hosted. Sign up, paste a database URL, get an MCP endpoint. Managed credentials, searchable audit log, a dashboard for policy. Fastest path.

### Self-host

Open source, MIT. Run Midplane in your own environment — the same dashboard, policy, and engine — with your credentials never leaving it.

### ​
How it works

Every query the agent sends takes the same path:

1

Parse

The SQL is parsed into an abstract syntax tree. Anything that can’t be parsed is denied — Midplane never enforces policy on text it can’t read.
2

Policy

The AST is checked against your policy: table access and the built-in injection guards. The first matching denial wins.
3

Audit

The attempt and the decision are written to the audit trail before the query runs. Denied queries are recorded too.
4

Execute

Only allowed queries reach your database. The result and timing are appended to the same audit trail.

Read the full walkthrough in how Midplane works.

### ​
Get started

Quickstart
Zero to a protected endpoint in a few minutes.
Connect your agent
Wire up Cursor, Claude Code, or Claude Desktop.
Write a policy
Grant the reads and writes your agent actually needs.

### Quickstart

Zero to a protected endpoint in a few minutes.

### Connect your agent

Wire up Cursor, Claude Code, or Claude Desktop.

### Write a policy

Grant the reads and writes your agent actually needs.
