# Stateful environments - Archal

**URL:** https://docs.archal.ai/environments/overview
**Description:** Choose from 22 provider-shaped environments and 110 versioned starting states.

---

### On this page

Environment catalog
Five starting states per environment
What provider-shaped means

## Stateful environments

### ​
Environment catalog

Environment	Channel	Transport	Starting state
Apify	Preview	REST	JSON
Cal.com	Preview	REST and MCP	JSON
ClickUp	Preview	REST and MCP	JSON
Customer.io	Preview	REST	JSON
Datadog	Preview	REST	JSON
Discord	Preview	REST and MCP	JSON
GitHub	Public	REST and MCP	JSON
GitLab	Preview	REST and MCP	JSON
Google Workspace	Preview	REST and MCP	JSON
HubSpot	Preview	REST	JSON
Jira	Preview	REST and MCP	JSON
Linear	Public	REST and MCP	JSON
OwnerRez	Preview	REST	JSON
PriceLabs	Preview	REST	JSON
Ramp	Preview	MCP	JSON
Sentry	Preview	REST	JSON
Slack	Public	REST and MCP	JSON
Stripe	Preview	REST and MCP	JSON
Supabase	Public	REST and MCP	JSON or SQL
Tavily	Preview	REST	JSON
Unipile	Preview	REST	JSON
Webflow	Preview	REST and MCP	JSON

Every row is included in Archal’s environment catalog. That does not prove the hosted lifecycle is available. Public is the intended GA channel. Preview means upstream coverage is incomplete. Local catalog validation: 110 passed. Archal checks current hosted certification before admitting new sandboxes.

### ​
Five starting states per environment

The catalog includes exactly 110 versioned samples, five for each environment. The set spans small baselines, team-shaped state, larger corpora, edge cases, and multi-step workflows.

Every environment page shows what each sample is for, the first read, a representative mutation, the expected changed paths, reset expectations, limits, and the verified state artifact.

archal sample list
archal sample list github
archal sample show github.small-project.v1

### ​
What provider-shaped means

Archal does not turn every provider into one generic API. GitHub requests remain GitHub-shaped. Linear keeps its GraphQL surface. Supabase accepts database-shaped operations. Your existing provider client should need a different base URL and scoped test credentials, not a rewrite around an Archal data model.

After launch, the authenticated catalog is authoritative. Run archal environment list or call GET /api/environments before relying on an environment in automation.
