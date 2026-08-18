# Fragno: full-stack encapsulation - ReJot

**URL:** https://rejot.dev/blog/fragno-home-page
**Description:** Fragno lets authors build portable full-stack fragments and lets users integrate them with routes, hooks, and optional database schemas included.

---

## Fragno: full-stack encapsulation

Fragno lets authors build portable full-stack fragments and lets users integrate them with routes, hooks, and optional database schemas included.

### What is a full-stack library made of?

Server-side API routes — Handle secure operations, API keys, and network orchestration close to the backend.
Client-side reactive hooks — Expose stateful UI primitives that keep the integration ergonomic in the app shell.
A database schema — Persist durable feature data so behavior survives sessions and deployments.

These three components make it so that a library can do much more: it can now dictate the entire user experience, a real vertical slice. This gives the author the opportunity to embed taste into the library.

Compare this to traditional libraries that only provide backend functions. The integrator still needs to create routes, define hooks, wire them up, and store data if needed.

Take Vercel’s aisdk, a clear example of a library that has to span both the frontend and the backend. The user interaction on the frontend is the heart of the experience, while the backend holds API keys and handles function calling. Contrast that to the openai library, which only provides the backend functionality and leaves the user to do the rest.

But even the aisdk library is limited. It provides backend and frontend, but does not include the data layer. As such, it doesn’t provide a way to store conversations, or have persistent LLM memory.

Fragno proposes a different unit of composition: the Fragment. A Fragment is a portable full-stack library slice that carries its own transport surface, optional schema, and client integration. Instead of teaching the developer to rebuild the same feature boundary in three places, it treats that boundary as one authored object.

### What can be built with Fragno?

Well, anything. But these are some examples from the Fragno ecosystem.

Pi Agents

Pi is the minimal agent runtime. With our fragment, you get durable agent sessions with easy tool calling and session management from the frontend.

View fragment →
Forms

Create forms using the form builder, and track submissions from your own backoffice or database.

View fragment →
Workflows

Package long-running orchestration with routes, durable state, and client controls together, so workflow behavior stays consistent across frameworks.

View fragment →

But that is not all. We have fragments for Stripe Billing, Telegram Bots, Resend Email, GitHub Apps, and S3 Uploads.

#### Pi Agents

Pi is the minimal agent runtime. With our fragment, you get durable agent sessions with easy tool calling and session management from the frontend.

#### Forms

Create forms using the form builder, and track submissions from your own backoffice or database.

#### Workflows

Package long-running orchestration with routes, durable state, and client controls together, so workflow behavior stays consistent across frameworks.

### How does it work?

Fragno is a full set of primitives: it contains handlers for all popular full-stack frameworks, as well as database integrations for popular ORMs and SQL databases.

Below you’ll find some examples of how fragments are constructed and used in production.

01_PI_AGENT
02_FORMS
03_TELEGRAM

AI AGENTS WITH DURABLE SESSIONS

This is from our backoffice. A Pi agent is defined with a system prompt, a model, and tools. The fragment creates durable workflow-backed sessions, so agent state survives restarts and tool calls are executed through normal workflow turns. The React client gets typed hooks for sessions and messages with zero glue code.

DEFINE THE AGENT RUNTIME
TS
import { createPiHarness, createPiWorkflows } from "@fragno-dev/pi-harness/factory";
import { createInteractiveChatWorkflow } from "@fragno-dev/pi-harness/workflows/interactive-chat-workflow";
import { createWorkflowsFragment } from "@fragno-dev/workflows";

const interactiveChat = createInteractiveChatWorkflow({
  harnesses: {
    support: {
      env,
      model,
      systemPrompt: "You are a helpful support agent.",
      tools: [bashTool],
    },
  },
});

const piConfig = { workflows: [interactiveChat] };
const workflowsFragment = createWorkflowsFragment(
  { workflows: createPiWorkflows(piConfig), runtime: defaultFragnoRuntime },
  { databaseAdapter: adapter, mountRoute: "/api/workflows" },
);

export const piFragment = createPiHarness(
  piConfig,
  { databaseAdapter: adapter, mountRoute: "/api/pi" },
  { workflows: workflowsFragment.services },
);
USE IT FROM REACT
TS
import { createPiFragmentClient } from "@fragno-dev/pi-harness/react";

const pi = createPiFragmentClient({ mountRoute: "/api/pi" });
const createSession = pi.useCreateSession();

const created = await createSession.mutateQuery({
  path: { workflowName: "interactive-chat-workflow" },
  body: { name: "Customer issue", input: { harnessName: "support" } },
});

const session = pi.useSession({
  path: { workflowName: created.workflowName, sessionId: created.id },
});

await session.sendCommand({
  kind: "prompt",
  input: { text: "Summarize the bug report and propose next steps." },
});
Fig. Production Fragno fragments in the wild: Pi agent sessions, Forms on Durable Objects, and Telegram bots.

For users, integration should be as frictionless as possible. For a library that spans the backend and frontend, the following is enough:

MOUNT THE FRAGMENT
TYPESCRIPT
import type { Route } from "./+types/example-fragment";
import { createExampleFragmentInstance } from "@/lib/example-fragment-server";

export async function loader({ request }: Route.LoaderArgs) {
  return await createExampleFragmentInstance().handler(request);
}

export async function action({ request }: Route.ActionArgs) {
  return await createExampleFragmentInstance().handler(request);
}
Fig. Mounting a fragment, the combination of loader and action makes sure all HTTP verbs are covered.

Fragments that use the optional database layer require slightly more boilerplate. By default, Fragno will use a local SQLite file to store the data. However, you can use any SQL database by providing a database adapter.

### Framework support

Mount the same fragment across modern full-stack frameworks with shared server and client contracts.

React
Vue
Svelte
SolidJS
Astro
Next.js
Nuxt
Node.js
More frameworks

### Authoring libraries on top of Fragno

Fragno takes inspiration from industry-leading frameworks such as Hono to provide features typically expected from a backend router framework.

End-to-end type safety

Keep input, output, client hooks, and database schema typed from route handlers to UI usage.

Frontend state management

Compose reactive stores and invalidation behavior as part of your library so users get ergonomic state. Based on Nano Stores.

Streaming support

Model long-running and incremental responses with NDJSON streams while preserving typed client-side consumption.

Middleware support

Let integrators add auth and cross-cutting behavior while preserving your fragment contract and runtime semantics.

#### End-to-end type safety

Keep input, output, client hooks, and database schema typed from route handlers to UI usage.

#### Frontend state management

Compose reactive stores and invalidation behavior as part of your library so users get ergonomic state. Based on Nano Stores.

#### Streaming support

Model long-running and incremental responses with NDJSON streams while preserving typed client-side consumption.

#### Middleware support

Let integrators add auth and cross-cutting behavior while preserving your fragment contract and runtime semantics.

### What does the data layer look like?

Letting third-party libraries write to an app’s database is a delicate thing. Fragno’s data layer is very opinionated. This makes it slightly more complicated for authors but gives users the safety they need.

Things that are not supported:

Interactive transactions — Long-lived, interactive transactions can hold locks unpredictably in user-owned environments, so Fragno has two-phased transactions with optimistic concurrency control instead.
Arbitrary joins — Arbitrary joins make query performance characteristics unpredictable, so Fragno only supports simple left joins.

In some way, Fragno is the most opinionated ORM. This is necessary to provide safety, consistency, and compatibility with several ORMs and databases. These are some features that Fragno does support:

Atomicity — Reads and writes run as one retryable unit using optimistic concurrency checks instead of lock-heavy interactive transactions.
Durable Hooks — Side effects are persisted in-transaction and dispatched after commit with retries and scheduled execution support. This makes interactions with third-party services and webhook ingestion from external systems reliable.
Cursor-based pagination — List endpoints page through stable index cursors, keeping large datasets efficient without offset drift. This works great with client-side state management. Pages are kept in memory to make pagination feel seamless.
Testing with a real database — Fragment tests run against real adapters so schema behavior, migrations, and hooks are validated end-to-end.

01_OCC
02_DURABLE_HOOKS
03_SCHEMA

TWO-PHASE OPTIMISTIC CONCURRENCY CONTROL

Instead of interactive transactions that hold locks, Fragno uses a retrieve → mutate pattern. Services read first, then schedule mutations. The .check() call pins version numbers — on conflict the entire transaction retries automatically with exponential backoff.

SERVICE: SOFT-DELETE WITH VERSION CHECK AND HOOK
TS
markFileDeleted({ provider, fileKey }: FileByKeyInput) {
  return this.serviceTx(uploadSchema)
    .retrieve((uow) =>
      uow.findFirst("file", (b) =>
        b.whereIndex("idx_file_provider_key", (eb) =>
          eb.and(
            eb("provider", "=", provider),
            eb("key", "=", fileKey),
          )),
      ),
    )
    .mutate(({ uow, retrieveResult: [file] }) => {
      if (!file) throw new Error("FILE_NOT_FOUND");
      if (file.status === "deleted") return file;

      // .check() pins the row version — retries on conflict
      uow.update("file", file.id, (b) =>
        b.set({ status: "deleted", updatedAt: uow.now(), deletedAt: uow.now() }).check(),
      );
      // Persisted in the same transaction. See Durable Hooks tab
      uow.triggerHook("onFileDeleted", { ...buildFileHookPayload(file) });

      return { ...file, status: "deleted" };
    })
    .build();
}
HANDLER EXECUTES THE SERVICE TRANSACTION
TS
handler: async function ({ input }, { json }) {
  const data = await input.valid();
  await this.handlerTx()
    .withServiceCalls(() => [
      services.markFileDeleted({ provider: data.provider, fileKey: data.key }),
    ])
    .execute();
  return json({ ok: true });
}
Fig. Fragno's data layer: schema definitions, OCC transactions, and durable hooks for reliable side effects.

#### Database & ORM support

Fragments that use the data layer work with the ORMs and databases your app already relies on.

K
Kysely
D
Drizzle
P
Prisma
PG
PostgreSQL
S
SQLite
MY
MySQL
Fig. Database portability: fragments declare a schema once; the user picks which ORM and engine runs it.

### Why all of this matters

Before Fragno, libraries did the bare minimum.

Now, developers of platforms such as Stripe, Telegram, and Resend can build opinionated, tasteful integration libraries that are not just wrappers around the API. The developers that know the platform best can ship libraries that own the entire integration surface: webhook ingestion, state persistence, and surfacing information to the end user.

### Start building using agent skills

Fragno ships Agent Skills that teach your AI coding assistant how to integrate or author fragments. Install a skill once and your agent knows the conventions, APIs, and best practices.

FOR USERS

Integrate existing fragments into your app. The skill includes a list of first-party fragments to make installing them easy.

npx skills add https://github.com/rejot-dev/fragno --skill fragno

FOR AUTHORS

Build your own fragments. The skill teaches your agent how to scaffold a package, define routes and hooks, set up code-splitting, and export framework clients.

npx skills add https://github.com/rejot-dev/fragno --skill fragno-author

### Our Fragno Claw-like agent

The Fragno website and our internal Claw-like agent tooling run on the same fragment primitives outlined in this article. We believe that the only way to build truly good software is by dogfooding it every day.

Stay tuned for more updates on our “Claw”.

View larger ↗
Fig. First-party fragments (pictured: Resend) in our own Claw backoffice.

function e(){document.querySelectorAll(`[data-screenshot-lightbox]`).forEach(e=>{if(e.dataset.initialized===`true`)return;e.dataset.initialized=`true`;let t=e.querySelector(`[data-screenshot-dialog]`),n=e.querySelector(`[data-screenshot-open]`),r=e.querySelector(`[data-screenshot-close]`);!t||!n||!r||(n.addEventListener(`click`,()=>t.showModal()),r.addEventListener(`click`,()=>t.close()),t.addEventListener(`click`,e=>{e.target===t&&t.close()}))})}e(),document.addEventListener(`astro:page-load`,e);

### Further reading

Fragno documentation for library authors
Fragno user quick start
The Resend fragment essay
Fragno on GitHub
Join the Fragno Discord
