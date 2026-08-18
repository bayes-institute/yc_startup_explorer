# Overview - Corsair

**URL:** https://docs.corsair.dev/management/overview
**Description:** Mount Corsair's management API in your own app — the same routes app.corsair.dev uses, available to self-hosted dashboards.

---

### On this page

When to reach for it
The pieces
End-to-end flow
Auth

## Overview

### ​
When to reach for it

You are building a dashboard, an internal tool, or any UI that needs to see Corsair state from outside the agent runtime.
You want a typed HTTP boundary between a frontend and your Corsair server instead of calling corsair.* directly.

If you only run agents server-side, you don’t need this — keep using corsair.slack.api.* and friends.

### ​
The pieces

Handler
The 9 management routes, options, and error shapes. Mounting lives under Adapters.
Vanilla client
createCorsairClient — typed fetch wrapper. Works in any JS runtime.
React hooks
createCorsairReactClient — typed useTenants, useConnectionStatus, etc.
Connect / OAuth
One createLink API — hub or self-hosted, config-driven.

### Handler

The 9 management routes, options, and error shapes. Mounting lives under Adapters.

### Vanilla client

createCorsairClient — typed fetch wrapper. Works in any JS runtime.

### React hooks

createCorsairReactClient — typed useTenants, useConnectionStatus, etc.

### Connect / OAuth

One createLink API — hub or self-hosted, config-driven.

### ​
End-to-end flow

server.ts
// 1. Your existing Corsair instance
import { createCorsair } from "corsair";
import { github } from "@corsair-dev/github";
import { slack } from "@corsair-dev/slack";

export const corsair = createCorsair({
  plugins: [github(), slack()],
  database,
  kek,
});

app/api/corsair/[[...path]]/route.ts
// 2. Mount the management API on your framework
import { toNextJsHandler } from "corsair";
import { corsair } from "@/server";

export const { GET, POST, OPTIONS } = toNextJsHandler(corsair, {
  basePath: "/api/corsair",
});

app/dashboard/page.tsx
// 3. Use the typed React hooks in your dashboard
"use client";
import { createCorsairReactClient } from "corsair/client/react";

const { useTenants } = createCorsairReactClient({
  baseURL: "/api/corsair",
});

export function Dashboard() {
  const { data: tenants, loading } = useTenants();
  if (loading) return <p>Loading…</p>;
  return <ul>{tenants?.map(t => <li key={t.id}>{t.id}</li>)}</ul>;
}

That is the whole picture. The next pages cover each layer in detail.

### ​
Auth

The management API has no auth opinion. Wire your own — NextAuth, Clerk, an API key check, whatever already protects the rest of your dashboard. Put it in front of the handler:

import { managementHandler } from "corsair";

const corsairHandler = managementHandler(corsair);

export async function GET(req: Request) {
  const session = await getSession(req);
  if (!session) return new Response("Unauthorized", { status: 401 });
  return corsairHandler(req);
}

Corsair will not block you, prompt you, or guess. That is intentional.
