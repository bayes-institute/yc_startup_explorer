# Perseus · Codebase search at perseus speeds - Perseus

**URL:** https://perseus.computer/
**Description:** Perseus is the retrieval engine that grounds coding agents in real code: multi-hop search across your codebase, answers with exact file-and-line citations, warm in about a second. Built by Efficient Systems.

---

## Codebase Search for Coding Agents.

## Perseus in the coding session gives your agent cited code context before it edits.

## The Perseus console lets you run a query, watch the planner search your codebase live, and open any citation it finds, all in one place.

## Give every agent a
repo-trained search model.

With Perseus
Api/Webhooks/
Handler.Ts
:L18-29
Core/
Limiter.Ts
:L42-71
Core/
Limiter.Ts
:L12-20

add rate limiting to the webhook endpoint, matching how we already do it

Already enforced in the shared limiter, called from the webhook handler before dispatch.

add rate limiting to the webhook endpoint, matching how we already do it

Could not find an existing limiter. Added a new in-memory counter in the handler.

add rate limiting to the webhook endpoint, matching how we already do it

Already enforced in the shared limiter, called from the webhook handler before dispatch.

A few of my dashboard routes seem to not redirect you to login when un-authenticated

I need the auth boundary before editing. Start with a narrow semantic search, then follow the route into the proxy and tests.

Ran 
perseus query
Finds the right code by meaning before the agent opens files or edits anything.
Query: auth enforcement on query route
Answer:
[
  {
    "path": "console/lib/server-auth.ts",
    "line_range": "80-86",
    "code": "export async function requireServerPerseusAuth(...) { const auth = await getServerPerseusAuth(); if (!auth) redirect(...); }"
  },
  {
    "path": "console/app/api/query/route.ts",
    "line_range": "45-53",
    "code": "const result = await submitQuery({ index_id: v.index_id, query: v.query, top_k: v.top_k });"
  }
]
 "auth enforcement on query route"

01 console/lib/server-auth.ts:31-77 session helper

02 perseus/core/routes/query.py:82-139 backend bearer boundary

03 console/app/api/query/route.ts:9-45 console proxy

The hit order says the helper owns the decision, the backend enforces it, and the console proxy is only transport. I should not edit the proxy unless the contract forces it.

Ran 
perseus research
Combines linked questions so the agent sees the files, tests, and contract together.
Query: where auth is checked; tests for query auth
Answer:
[
  {
    "path": "console/lib/server-auth.ts",
    "line_range": "40-46",
    "code": "const session = await getServerSession(authOptions); if (session?.tenant_id && session.user_id) { const bearerToken = await signTenantJwt({"
  },
  {
    "path": "console/lib/server-auth.ts",
    "line_range": "60-64",
    "code": "return { bearerToken, tenantId: session.tenant_id, userId: session.user_id };"
  }
]
 "where auth is checked" "tests for query auth"
