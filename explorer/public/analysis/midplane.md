# Midplane — Investment Memo

**Batch:** S22 | **Stage:** Pre-Revenue / Early Traction | **Sector:** AI Agent Security / Database Safety Infrastructure | **Location:** Berlin, Germany | **Team:** 2

---

## 1. Industry Reality and Underlying Pain

AI coding agents — Cursor, Claude Code, GitHub Copilot Workspace, Devin, and dozens of others — are now routinely given direct access to production databases to debug issues, investigate customer complaints, write one-off scripts, and clean up stale data. The productivity gain from this workflow is real: an engineer can describe a problem in natural language and have an agent write and execute the SQL query in seconds rather than minutes. The risk, however, is severe and non-hypothetical.

The canonical failure mode: a Cursor agent, attempting to clean up stale rows, issues a WITH cleanup AS (DELETE FROM users RETURNING *) SELECT count(*) FROM cleanup. The CTE wrapper makes the query look like a SELECT, but the DELETE executes first. In under one second, 41,802 user records are gone from production. No warning, no confirmation, no rollback. The engineer who gave the agent database access thought they were granting read privileges. Postgres RBAC does not understand SQL query semantics; it cannot distinguish between a write buried in a CTE and a plain SELECT. By the time the incident channel pings, production is gone.

This failure mode was theoretical two years ago because agents with database tool access were rare. In 2024-2025, direct database access via MCP (Model Context Protocol) became standard practice. Anthropic's MCP standard, released in late 2024, created a uniform way for AI agents to access external tools including databases. Within months of the MCP release, tutorials and YouTube videos taught developers how to point Claude directly at their Postgres database. The attack surface expanded faster than the security posture followed.

---

## 2. Why This Problem Deserves a Company Now

**MCP created a new attack surface in a single product cycle.** The Model Context Protocol, by standardizing agent-to-tool communication, compressed what would have been a years-long organic growth in agent database access into a matter of months. Every developer following the Cursor or Claude Code setup guide is now one step away from giving an AI agent unrestricted Postgres access. The number of teams in this situation is in the hundreds of thousands globally.

**Existing controls are blind to agent behavior.** Postgres role-based access control, read replicas, and row-level security were designed for human users issuing predictable queries. None of them understand query semantics at the AST level. None can catch a destructive write wrapped in a CTE. None can mask sensitive columns on a per-query basis while still allowing the query to run. The problem is not that the right tools exist and nobody is using them — it is that the right tool category did not exist before agents started accessing databases.

**The regulatory and compliance environment is catching up.** SOC 2, GDPR, and emerging AI governance frameworks (EU AI Act) create audit requirements around data access by automated systems. Midplane's audit trail (every query logged before it runs, denials recorded) directly addresses these requirements in a way that is difficult to achieve with native Postgres tooling.

**Open-source MCP ecosystem is growing.** Midplane positions itself as an MCP server — meaning any MCP-compatible agent (Cursor, Claude, Claude Code, Claude Desktop, custom agents) can connect to it with no application changes. As the MCP ecosystem expands, Midplane's addressable market grows automatically.

---

## 3. What Customers Did Before

Before Midplane, engineering teams managing AI agent database access had a narrow set of imperfect options:

- **Read-only database replicas:** The most common approach. Give agents the replica's connection string, not the primary. This works for query-only access but creates problems with data freshness, increases infrastructure cost, and does not catch sensitive data exposure (the agent can still read every SSN, email, and salary in the replica).
- **Staging environment access only:** Give agents access only to a staging or development database. This works until the engineer needs the agent to investigate a production-only issue or process production data — at which point the restriction is bypassed.
- **Manual review of every agent query:** Have a human approve every SQL query before execution. This eliminates the productivity benefit of the agent workflow entirely. Engineers who have done this once typically stop doing it after a day.
- **Custom Postgres role setup:** Create a restricted Postgres user with specific table grants. This provides table-level access control but does not prevent CTEs, does not mask sensitive columns, does not provide an audit trail, and does not catch injection patterns. A determined or confused agent can still cause significant damage within its granted permissions.
- **Not using agents for database work:** Simply prohibiting agents from database access. This is the approach of risk-averse organizations, at the cost of the entire productivity category.

None of these approaches combined parser-level semantic enforcement, sensitive data masking, and a complete audit trail in a single, zero-infrastructure-change deployment.

---

## 4. Product Mechanics

Midplane is a proxy that sits between any MCP-compatible AI agent and a Postgres database. The architecture is deterministic and parse-first:

- **Step 1 — Parse:** Every SQL query sent by the agent is parsed into an abstract syntax tree (AST). Midplane never enforces policy on text it cannot parse — unparseable queries are rejected outright. The AST walk catches destructive writes buried in CTEs, stacked statement injection, and other patterns that string-matching would miss.
- **Step 2 — Policy:** The AST is checked against the configured policy. Tables default to read-only. Write access is opt-in per table. Built-in injection guards check for destructive write patterns and stacked statements. The first matching denial wins and is immediate — the query never touches the database.
- **Step 3 — Audit:** The query, the policy decision (allow or deny), and the reasoning are written to the audit trail before the query executes. Denied queries are recorded too. The audit log is searchable and tamper-evident.
- **Step 4 — Execute:** Only queries that pass the policy check reach Postgres. The result, timing, and any masking applied are appended to the audit trail entry.
- **Masking layer:** Tables can be configured with column-level masking policies. Sensitive columns (email addresses, SSNs, dates of birth, financial data) are masked before results are returned to the agent — the raw values never leave Postgres in an unmasked form.
- **Deployment options:** Midplane Cloud (SaaS) — sign up, paste a Postgres connection URL, receive an MCP endpoint in minutes. Self-host (MIT licensed) — run the full product on your own infrastructure, with your credentials never leaving your environment.
- **Data residency:** EU or US regions, chosen at account creation. No cross-region data movement.

---

## 5. Key Wedge and Differentiation

**Parse-level (AST) enforcement closes the gaps that all existing controls miss.** The CTE-wrapped DELETE, the stacked-statement injection, the write buried three levels deep in a subquery — these all look structurally different at the AST level and can be deterministically caught. String matching and regex cannot catch them reliably. Postgres RBAC cannot catch them at all. This is not a heuristic or probabilistic defense; it is a structural guarantee for the defined threat model.

**MCP-native design.** Midplane deploys as an MCP server — exactly the interface that AI coding agents expect. There are zero changes required to the agent configuration beyond pointing at a different endpoint. The friction of adoption is as low as physically possible: paste a database URL, receive an MCP endpoint, update the agent config. This is a 2-minute deployment.

**Open-source trust in a security-sensitive category.** Security buyers are inherently skeptical of black-box products that claim to protect sensitive data. Midplane is MIT-licensed, every line of code is auditable, and the self-host option means credentials never leave the customer environment. This is a strong trust signal in an industry where "we secure your database connection" as a claim requires proof.

**Audit trail as compliance infrastructure.** Every query, every denial, timestamped and logged before execution. For SOC 2 Type II, GDPR data access records, and emerging AI governance requirements, this audit trail is directly reportable compliance evidence. Competitors offering native Postgres tooling produce no comparable artifact.

---

## 6. Customer Profile

Early adopters are engineering teams at companies that are actively deploying AI coding agents against production databases and are starting to worry about the risks:

- **Developer tooling and infrastructure companies** that move fast and have early agent adoption, with engineers who understand the failure modes.
- **Series A-C SaaS companies** where agents are standard in the engineering workflow but no formal security controls for agent database access exist yet.
- **Security-conscious startups** going through their first SOC 2 audit, where the auditor asks about automated system database access and there is currently no good answer.
- **Companies building AI agent products** that access customer databases on behalf of their own users — they need a compliant, auditable layer between their agent and customer data.

The enterprise buyer would be a CISO or security engineering team at a larger company formalizing AI agent governance policies.

---

## 7. Business Model and Pricing

Midplane Cloud is freemium: one project and one seat are free with no credit card required. This is an appropriate PLG motion for a developer-facing product — remove all friction from the first experience.

Paid tiers likely scale on:
- **Additional projects and agents:** Teams with multiple databases or multiple agent configurations.
- **Seat count:** For larger engineering teams.
- **Audit log retention:** Extended retention periods for compliance requirements.
- **SSO and enterprise access controls:** For larger organizations.
- **Self-host enterprise license:** For customers with strict data residency requirements who need the cloud dashboard and managed policy engine without Midplane's infrastructure handling their credentials.

The company is at an early stage (2-person team) with no disclosed revenue.

---

## 8. Competitive Landscape

No direct competitor occupies the "MCP proxy for database safety" category. Midplane is creating this market, which is both an opportunity (first mover, category definition) and a risk (the category may develop slowly, or the major platforms may build this natively).

Adjacent categories that partially address the problem:
- **Database activity monitoring (DAM):** Imperva, IBM Guardium, SolarWinds DAM — these are enterprise products designed for human DBA access monitoring, not agent-specific threat models, and operate post-query rather than pre-execution.
- **Secrets management:** HashiCorp Vault, AWS Secrets Manager — manage credentials but do not enforce query-level policy.
- **Postgres native features:** Row-level security, column-level privileges — table-level access control without semantic query understanding or masking.
- **OPA (Open Policy Agent):** General-purpose policy engine that could theoretically be configured for SQL queries but requires significant custom engineering and is not MCP-native.

The existential competitive risk is not a startup but a platform: if Anthropic builds database safety natively into the Claude MCP implementation, or if Cursor ships native database guardrails, Midplane's market narrows significantly. The open-source MIT license hedges against this by making Midplane's policy engine available as a library that platforms could integrate.

---

## 9. Expansion Path

**Near-term:** Add MySQL, SQLite, and MongoDB support. Postgres is the dominant database for developer-facing use cases, but the problem exists across all major databases, and breadth increases addressable market.

**Medium-term:** Expand from database safety to broader MCP tool safety. The same parse-and-policy architecture that works for SQL can be applied to file system access, shell command execution, API calls, and other tools that agents commonly misuse. This would position Midplane as the canonical safety layer for all AI agent tool access, not just databases.

**Long-term:** Compliance reporting infrastructure. The audit trail Midplane generates is valuable not just for blocking bad queries but for producing compliance evidence — SOC 2 access logs, GDPR data access records, AI governance reports. Building automated compliance report generation on top of the audit trail creates a recurring value driver independent of the security enforcement layer.

**Enterprise motion:** Large enterprises are beginning to formalize AI governance policies that include requirements for auditable agent data access. Midplane, as open-source with an enterprise self-host option, is well-positioned for this market as it matures.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count.** No MRR or customer figures are disclosed. The 0 open job postings and 2-person team suggest this is very early, likely pre-revenue or very early revenue.
- **Production incident data.** The most compelling marketing for Midplane would be documented cases where the policy engine caught a query that would have caused a production incident. Anonymized "saves" data — N dangerous queries blocked across M customers — would validate the threat model empirically.
- **Pricing for paid tiers.** No paid tier pricing is publicly disclosed, making revenue modeling difficult.
- **Founder history context.** The company has operated under at least three names (Deekard — natural language DB queries, IvyCheck — AI risk guardrails, Midplane — database safety for agents). This pivot history suggests the team has been searching for product-market fit since the S22 batch. The current positioning is the most focused and the most directly tied to a concrete and growing market need, but the history warrants discussion.
- **Platform partnership or endorsement.** Whether Anthropic, Cursor, or another major agent platform has formally recognized or recommended Midplane would be a significant signal. The absence of visible partnerships is a gap.
- **Self-host adoption.** Understanding whether the open-source version has meaningful adoption (GitHub stars, forks, community contributions) would indicate market validation independent of the cloud product.

---

## 11. Founder Interview Questions

1. Your product has gone through at least three distinct positionings — Deekard (natural language database queries), IvyCheck (AI risk guardrails), and now Midplane (database safety for agents) — what specifically changed that made you pivot each time, and what evidence do you have that this positioning is the one that fits the market?

2. You have been a 2-person team since the S22 batch — have you raised any capital beyond YC, what is your current runway, and what milestone would trigger you to hire or raise?

3. The existential risk to Midplane is that Anthropic, Cursor, or another major agent platform builds database safety natively — have you spoken to any of these companies about this, and how are you thinking about building a defensible position if they do?

4. Walk me through your current customer base: how many production deployments do you have, what is the mix of cloud versus self-host, and what use cases are customers actually using Midplane for day-to-day?

5. You claim to catch destructive writes buried in CTEs at parse time — can you walk me through exactly how the AST walk handles a multi-level nested CTE with a DELETE, and what are the known edge cases or bypass patterns that your current implementation does not yet handle?

6. Your MIT open-source license means anyone can fork and run your entire product — what is your theory for why customers will pay for Midplane Cloud rather than self-hosting, and does the data support that theory so far?

7. Dustin has a PhD in database systems and 8.5 years at Amazon building data quality tools — how much of Midplane's technical architecture is informed by that background, and who is your co-founder and what is their background?

8. The audit trail is a potential compliance product in its own right — have any customers approached you specifically because they needed audit logging for SOC 2 or AI governance purposes, rather than primarily for safety enforcement?

9. What is the biggest category of dangerous query that your current implementation does not catch, and why?

10. In a world where AI coding agents become standard infrastructure for every engineering team — which seems like the direction the market is heading — what does the database safety market look like in 5 years, and why is Midplane the company that wins it?
