# Codag | Log compression for AI agents

**URL:** https://codag.ai/
**Description:** Drop-in log compression for AI agents. Codag cuts huge logs down to the lines that matter, so your agent debugs from the lines that matter at a fraction of the tokens.

---

## 95% fewer log tokens
Same debugging signal

$curl -fsSL https://codag.ai/install.sh | sh

### Agents are great at debugging
until they hit the logs

CONTEXT USAGE
claude code
compacting...
codex
compacting...

FOR INDIVIDUALS

Too costly to read

Every read burns tokens and context. The window fills with routine noise before your agent reaches the answer.

PRODUCTION · 1,248 PODS

FOR PLATFORM & INFRA

Too big to read

Millions of lines a day, more than any agent can hold. Most of it never fits the window at all.

#### Too costly to read

Every read burns tokens and context. The window fills with routine noise before your agent reaches the answer.

#### Too big to read

Millions of lines a day, more than any agent can hold. Most of it never fits the window at all.

### Not a summary
Just the lines that matter

Codag returns compact text. The lines that matter, grouped into ranked patterns with counts and real line numbers, plus the nearby context. Nothing summarized away, nothing invented.

cited to the line

Every pattern references real line numbers. No invented evidence.

ranked by signal

Suspect patterns first, with nearby context lines. Your agent gets the shape of the incident, not a flat dump.

drops into any agent

Plain compact text at a fraction of the tokens. Paste into Claude, GPT, or your MCP tools.

##### cited to the line

Every pattern references real line numbers. No invented evidence.

##### ranked by signal

Suspect patterns first, with nearby context lines. Your agent gets the shape of the incident, not a flat dump.

##### drops into any agent

Plain compact text at a fraction of the tokens. Paste into Claude, GPT, or your MCP tools.

### Your agent reads logs
We hand it what matters

Set up once, then wrap any log fetch your agent already makes.

claude code

Hooks + MCP, wired automatically

codag setup installs the hook and the MCP server. Claude reads logs through Codag from then on.

Same Claude. Sharper evidence on big logs. Fraction of the token bill.

$ codag setup
detected Claude Code
registered MCP server: codag

claude tail_kubernetes
returns the lines that matter

codex

MCP, drop-in

Point Codex at the Codag MCP server. Same prompts, compressed logs.

Sign in once. No agent config files to edit.

$ codag mcp serve
tools: tail_aws_logs, tail_vercel, wrap

codex wrap docker logs api
raw logs stay out of the prompt

#### Hooks + MCP, wired automatically

codag setup installs the hook and the MCP server. Claude reads logs through Codag from then on.

Same Claude. Sharper evidence on big logs. Fraction of the token bill.

#### MCP, drop-in

Point Codex at the Codag MCP server. Same prompts, compressed logs.

Sign in once. No agent config files to edit.

### Wrap any log command
We handle the rest

Drop-in over HTTPS. Point Codag at any log stream you already run, and your agent gets back just the lines that matter.

$ codag wrap -- kubectl logs -n prod api
$ codag wrap -- vercel logs --since 1h
$ codag wrap -- aws logs tail /prod/api
$ codag wrap -- railway logs
$ codag wrap -- docker compose logs api
$ codag wrap -- journalctl -u api -f
→ compact text · 1.2M lines → 3.3k tokens
vercel
aws cloudwatch
railway
kubernetes
docker
datadog
sentry
journalctl
any stdout

### Questions, answered

What is Codag?

Codag is a developer tool that compresses infrastructure logs so AI agents can read them. It cuts a huge log window down to the few lines that matter, as compact text, in seconds, so your agent debugs from the lines that matter at a fraction of the tokens.

How is Codag different from raw logs or Drain3?

Codag keeps every line that matters, grouped into ranked patterns with a pointer to the real log line number. Nothing is summarized away and nothing is invented. Against Drain3, codag-drain finds the same template groups on LogHub-2.0 and renders more accurate templates. Against raw logs with grep, Codag Pro answered 98 to 99% of incidents in our paired eval versus 81 to 85%, using 5.9 to 7.5x fewer agent tokens.

Does Codag replace my LLM?

No. Codag sits in front of your LLM. Send raw logs to Codag, get back just the lines that matter as compact text, then pass that to whatever agent you already use: Claude, GPT, Gemini, or a local model.

Which log formats does Codag support?

Anything line-oriented: JSON logs, syslog, framework-specific formats like Hadoop, Spark, HDFS, and Kubernetes, and unstructured application logs. Preprocessing handles parsing and PII redaction before templating.

How much does Codag cost?

Codag Free includes 20 MB per month with inference, then deterministic drain. Codag Pro starts at $19 per month for inference-based compaction, and Team / Startup starts at $499 per month plus usage. Pricing is by compute, not seats.

#### What is Codag?

Codag is a developer tool that compresses infrastructure logs so AI agents can read them. It cuts a huge log window down to the few lines that matter, as compact text, in seconds, so your agent debugs from the lines that matter at a fraction of the tokens.

#### How is Codag different from raw logs or Drain3?

Codag keeps every line that matters, grouped into ranked patterns with a pointer to the real log line number. Nothing is summarized away and nothing is invented. Against Drain3, codag-drain finds the same template groups on LogHub-2.0 and renders more accurate templates. Against raw logs with grep, Codag Pro answered 98 to 99% of incidents in our paired eval versus 81 to 85%, using 5.9 to 7.5x fewer agent tokens.

#### Does Codag replace my LLM?

No. Codag sits in front of your LLM. Send raw logs to Codag, get back just the lines that matter as compact text, then pass that to whatever agent you already use: Claude, GPT, Gemini, or a local model.

#### Which log formats does Codag support?

Anything line-oriented: JSON logs, syslog, framework-specific formats like Hadoop, Spark, HDFS, and Kubernetes, and unstructured application logs. Preprocessing handles parsing and PII redaction before templating.

#### How much does Codag cost?

Codag Free includes 20 MB per month with inference, then deterministic drain. Codag Pro starts at $19 per month for inference-based compaction, and Team / Startup starts at $499 per month plus usage. Pricing is by compute, not seats.

### Give your agent logs
it can actually read.

Drop-in over HTTPS. Wired into Claude Code and Codex in one command.

$curl -fsSL https://codag.ai/install.sh | sh

---
## Images

![Backed by Y Combinator](images/01_backed-by-yc.svg)
![Backed by Y Combinator](images/02_backed-by-yc.svg)
![Codag](images/03_codag-logo.svg)
![Codag](images/04_codag-logo.svg)
![Codag](images/05_codag-logo.svg)
