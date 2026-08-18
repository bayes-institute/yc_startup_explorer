# Midplane — Safe Postgres for your team's AI agents.

**URL:** https://midplane.ai/
**Description:** Midplane is a thin access layer in front of your existing Postgres. Read-only by default. Writes opt-in per table. Every query logged.

---

## Let your agent touch production. Without the postmortem.

Midplane sits in front of your Postgres as an MCP server and decides what each query can do — parser-level, audited, denied before it runs.

Start free →
no credit card · live in 2 minutes

#### Production gone in nine seconds.

# cursor agent, cleaning up stale rows
WITH cleanup AS (
  DELETE FROM users
  RETURNING *
)
SELECT count(*) FROM cleanup;

runs against your Postgres

POSTGRES · PROD
0.9 S
users · 41,802 rows deleted
production: gone

09:18 — #incidents · sev1 · “what happened?”

#### Denied before it runs.

# same agent, same query
WITH cleanup AS (
  DELETE FROM users
  RETURNING *
)
SELECT count(*) FROM cleanup;

hits midplane policy first

MIDPLANE · POLICY
TABLE_ACCESS
DENIED · users is not in the write-list
the DELETE in the CTE was caught at parse time

09:17 — audit logged · agent pivots to a SELECT

### See what it allows. And what it stops.

Pick a query an agent might run. Flip a table's access level. Watch the policy decide — live, right here.

### The agent broke nothing. Just every email and SSN, in a context you don't control.

Table access decides whether a read runs. Masking is the layer underneath — it decides what each column returns, redacting sensitive values before they ever leave Postgres.

### One layer. Six guarantees.

Where your data lives, who can decrypt it, how agents get in — and how you'd leave.

#### Audit trail

Every query on the record before it runs — denials included.

#### Data residency

EU or US, chosen once. Your data never moves.

#### Tenant isolation

Your keys, your rows — no path between accounts.

#### Scoped agents

Least privilege per agent, revoked in one click.

#### One endpoint

Any MCP client, OAuth sign-in, nothing to install.

#### Self-host

The whole product, MIT, on your infrastructure.

### Three ways in. Pick your door.

#### Read how it works

Concepts, the policy model, masking, audit, self-host — the full reference, from the cloud quickstart.

#### Read it on GitHub

MIT-licensed, top to bottom. Audit every line, or self-host the full product on your own infrastructure.

github.com/midplaneai →

#### Start free

Paste a database URL, get an MCP endpoint, point your agent at it. One project and one seat, free — no credit card.
