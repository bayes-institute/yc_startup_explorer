# Graphify · the code knowledge graph for AI coding assistants

**URL:** https://www.graphify.com/
**Description:** 104k+ GitHub stars. Graphify turns your codebase into a knowledge graph your AI assistant queries instead of grepping: no embeddings, just a graph it can trace and cite. Open source, on-device, Apache 2.0.

---

## The knowledge graph your AI can reason over.

Open-source and on-device. One command maps your repo into a graph your AI assistant traverses instead of grepping. Every answer traces to a path you can audit.

### Install → graph → query.

#### Run /graphify . in the assistant you already use

Graphify installs as a skill. No extension, no account. Pick your assistant for the exact commands.

WHAT ARE YOU CODING WITH?

Claude Code
Cursor
Copilot
Codex
Gemini CLI
Amp
AI
Aider
Other
$ graphify
INSTALL
QUERY
MCP
COPY
$ uv tool install graphifyy
$ graphify install  # add the skill
> /graphify .  # inside Claude Code

package is graphifyy(yes, two y's)

Copy setup for your agent

Then  star it on GitHub · join the Discord

#### Get the graph

graph.html
GRAPH_REPORT.md
graph.json

One run maps the repo into three local files your assistant reads from.
graph.html, GRAPH_REPORT.md, and graph.json.

#### Query, don't grep

$graphify query "who owns billing?"
→ 1 path · 2 hops · EXTRACTED

Your assistant follows real paths through the graph with query, path, and explain.

#### The answer is a path, not a vibe

Your assistant cites the edges it walked, each one tagged with where it came from, so you can check it instead of trusting it.

### Your whole codebase, as one graph.

### It started with a Karpathy post.

Andrej Karpathy floated the idea of an LLM-readable “wiki” for a codebase: a map an assistant could read instead of re-deriving structure from scratch every session. Graphify is the open-source take on that idea: one command, a real knowledge graph, entirely on-device.

We didn't have to say so ourselves; the community traced the lineage in the open.

AS COVERED BY

AwesomeFOSS
Analytics Vidhya
Data Science in Your Pocket

### In their words.

The adopters under the hero each link to public proof. This is one integration up close, plus results the community reported.

### Written up across the community.

No press kit. Engineers found it, benchmarked it, and wrote it up themselves. Every link goes to the original.

#### From Karpathy's LLM Wiki to Graphify: AI Memory Layers Are Here

Riya Bansal · Apr 11, 2026

#### This Tool Fixes AI Coding at Scale with 70× Fewer Tokens (Graphify)

#### Cut Your Claude Token Consumption By 70x

Lorenzo Zarantonello · Jun 3, 2026

#### Turning Your Incident Data into a Knowledge Graph

Sylvain Kalache · Apr 10, 2026

#### Graphify hits 63.2K stars: turning codebases into queryable knowledge graphs

#### Graphify + MemMachine: 79× Token Reduction, Zero Vector Database

Steve Scargall · May 10, 2026

#### Turn Any Codebase Into a Knowledge Graph with Graphify

Prem Chandak · May 2026

#### Graphify featured in HelloGitHub Vol.121

#### Graphify: 48 Hours After Karpathy's Post, Someone Built the Tool

### Try it on your codebase.

One command, about five minutes, entirely on-device.

### Every answer traces to a real path.

Grep hits and fuzzy chunks make your assistant guess. A knowledge graph gives it structure to reason over.

Grep reads files and forgets them. Every session starts from zero.
The graph persists. Your assistant opens already knowing the architecture.
RAG retrieves fuzzy chunks and hopes the model guesses right.
Your assistant traverses connected entities, hop by hop.
Answers backed by an opaque similarity score.
Answers backed by a path you can audit, tagged extracted, inferred, or ambiguous.

GRAPH_REPORT.MD

God nodes
The most-connected files in the repo, ranked. Change these carefully.
Surprising connections
Cross-module dependencies you didn't know you had, ranked by unexpectedness.
The “why”
NOTE, WHY, and HACK comments become nodes attached to the code they explain.

### Graph, chunks, or grep.

### Every edge says how it knows.

Graphify tags each relationship it maps with the evidence behind it. When your assistant answers from the graph, you can tell what was read from source and what was reasoned.

#### The rest of the toolkit

graph.json
The whole repo as entities and relationships, parsed by 36 tree-sitter grammars and stored on disk.
/graphify .
Installs as a skill in 17 assistants, including Claude Code, Cursor, Copilot, Codex, Gemini CLI and Aider.
graphify prs
A PR dashboard in the terminal: CI status, AI triage, merge-conflict risk.
MCP server
Serves the graph over stdio on one machine, or over HTTP for the whole team.
On-device
Parsing runs locally, no telemetry. Bring your own model, or run Ollama.

### Developers run it. The whole team reads it.

#### Map your codebase in one command

Run /graphify . in your coding assistant, query with graphify query and explain, and drop the MCP server into Claude Code, Cursor, and 15 more.

Understand a new codebase. Query god nodes instead of reading 100 files.
Review PRs faster. graphify prs triages CI, reviews, and merge-conflict risk.

Install in one command

#### The graph is a file your team can share

Graphify writes graph.json into the repo. Commit it, or serve it over HTTP with graphify.serve. A new hire asks "who owns billing?" and gets a two-hop path through the actual code, not a week-old Slack thread.

Onboard engineers. NOTE, WHY, and HACK comments become linked nodes to follow.
Ground your AI assistant. Answers come from real paths, tagged extracted or inferred.

Set it up for your team

### Your code never leaves your machine.

Every hosted indexer asks you to ship your repo to someone else's cloud first. Graphify doesn't, because it can't: there is no server in the loop.

#### On-device

Parsing runs locally: 36 tree-sitter grammars over your repo, on your hardware. The graph is a file on your disk, not rows in a hosted index.

#### No telemetry

No usage pings, no crash reports, no analytics. There's nothing to opt out of, because nothing is sent.

#### Apache 2.0, auditable

The entire source is Apache 2.0-licensed on GitHub. You don't have to trust this page; read what the code does.

#### Self-host the MCP server

Serve the graph over stdio on one machine, or over HTTP on your own infrastructure for the team. We host nothing.

### Start free. Scale per seat.

Free for one developer, Pro per seat when your team outgrows the caps, and Enterprise self-hosted in your own infrastructure.

### The questions we get first.

Straight answers for the reader deciding right now. The full set, for people and for the assistants reading this page, is on the FAQ.

### Try it on your own repo.

>
Get started
$
uv tool install graphifyy
, copy install command

104,439 stars on GitHub. Read the code.

Evaluating for a team? See Graphify Enterprise →

---
## Images

![graphify's interactive graph.html rendering the FastAPI repository: a dark force-directed knowledge graph of colored symbol nodes and relationship edges, with a Communities sidebar listing auto-detected clusters (APIRouter with 96 nodes, SecurityBase with 71, v2 with 56, FastAPI with 46), each with a checkbox filter and color swatch.](images/01_graph-fastapi.webp)
