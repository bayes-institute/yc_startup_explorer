# Reference - Rivet

**URL:** https://docs.rivet.design/mcp-guide
**Description:** Rivet's MCP tools, CLI commands, JSON envelope contract, and exit codes.

---

## Reference

### ​
MCP tools

The MCP server exposes three tools.

#### ​
rivet_status

Read-only session state for a project: server health, active work with workIds, and per-variant progress. Fast (~10ms) — poll it after starting work; there is no blocking wait. When a response carries a nextAction, follow its instructions. While variants.starting is true, a start is still provisioning — keep polling rather than retrying.

project (string, optional) — project root path; defaults to the server for the current directory
include (array, optional) — "history" adds past variant sets; "auth" adds signed-in state

#### ​
rivet_variants

Drives the variant lifecycle (“directions” in the UI).

action (required) — start | complete | commit | cancel
project (string, optional) — project root path

instruction (string) — what to vary and how
runLabel (string) — 1–3 word batch summary (required unless fresh)
briefs (array) — one per direction; length sets the count (required unless fresh). Each brief:
label — 1–5 word direction title (distinct across the batch)
body — subtitle of at most 10 words
notes (optional) — richer implementation intent (design tokens, motion specs, constraints), delivered verbatim to that direction’s worker
visualReferenceUrl (optional)
count (number) — number of variants
element (string) — CSS selector scoping the variation
files (array, max 12) — known project files for workers to inspect first
fresh (boolean) — zero-to-one run ignoring prior context; Rivet authors the directions server-side, so briefs/runLabel may be omitted
fidelity — low (fast sketch-grade) | medium (balanced default) | high (frontier-model authorship, up to a few minutes)
contextImages (array, 1–6) — local reference image paths (png/jpg/webp/gif/avif)
referencePages (array, 1–3, fresh only) — reference page URLs, rendered server-side
referenceVideos (array, 1–2, fresh only) — local video paths, sampled into keyframes server-side
target (string) — sessionId:variantId to refine an existing variant in place

For action: "complete" (host-executed work items): workId, status (succeeded | failed | cancelled), plus optional output, error, title, description, sessionId.

#### ​
rivet_design_context

Gathers design context from a URL. Routing is automatic: Pinterest (pinterest.com / pin.it) and Are.na URLs return the connected account’s reference data (boards, pins, blocks); any other URL is rendered live and captured as visual evidence (screenshot plus rendered-page metadata). Slow — network/render bound.

url (string, required)
screenshot (boolean, optional) — capture a screenshot (render path only)
width, height (numbers, optional) — viewport (render path only)
project (string, optional)

### ​
CLI commands

rivet                    Start Rivet interactively (auto-login if needed)
rivet open               Start or attach the project's Rivet server
                         [--project <path>] [--agent claude|codex|cursor]
rivet stop               Stop the CLI-owned server
rivet status             Session, runner, and variants status [--watch]
rivet wait <workId>      Block until a work id settles [--timeout N]
rivet variants start     --instruction <text> [--count N] [--element <sel>]
                         [--fresh] [--fidelity low|medium|high]
                         [--target <sessionId>:<variantId>]
rivet variants status|cancel <sessionId>
rivet variants commit <variantId>
rivet variants list      [--history]
rivet evidence capture   --url <url> [--screenshot] [--width N --height N]
rivet reference fetch    <url>            Pinterest / Are.na references
rivet auth status        Report signed-in state
rivet login / logout     Browser sign-in / sign-out
rivet install [name]     Set up agents (claude|claude-desktop|cursor|codex) [--mcp]
rivet uninstall <name>   Remove Rivet from one agent (or `all`)
rivet update             Refresh agent guidance and allowlists
rivet mcp serve          Resident stdio MCP server [--project <path>]

Useful flags on the interactive rivet command: --user-port (your dev server’s port, default 3000), --rivet-port (Rivet’s port, default 4000), --framework (override detection), --no-git, --no-browser, --debug, --no-telemetry.

### ​
JSON envelope & exit codes

Every control-plane subcommand prints exactly one JSON envelope on stdout and routes human-readable progress to stderr:

{"schemaVersion": 1, "ok": true, "command": "status", "data": { "…": "…" }}

{"schemaVersion": 1, "ok": false, "command": "variants.start",
 "error": {"code": "AUTH_REQUIRED", "message": "Run `rivet login` first."}}

MCP tool results carry the same envelope verbatim, with ok: false mapped to an MCP error result.

Exit code	Meaning
0	Operation completed
1	Operation failed — see error.code (OPERATION_FAILED)
2	Usage error: unknown command, missing argument, invalid flag (USAGE_ERROR)
3	Authentication required — run rivet login (AUTH_REQUIRED)
4	No server for the project and one could not be started (SERVER_UNAVAILABLE)
5	rivet wait timed out with work still pending or running — not a failure (WAIT_TIMEOUT)

### ​
Supported frameworks

Rivet auto-detects the framework and dev-server port when it opens a project, and you can override with --framework:

Next.js (nextjs)
Vite (vite)
Create React App (cra)
Remix (remix)
SvelteKit (svelte)
Static HTML (static — no dev server required; set the entry with --entry)

### ​
Questions

Message the founder directly at sam@rivet.design anytime!

### On this page

MCP tools
rivet_status
rivet_variants
rivet_design_context
CLI commands
JSON envelope & exit codes
Supported frameworks
Questions
