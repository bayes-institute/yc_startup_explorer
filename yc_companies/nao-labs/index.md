# nao | Open Source Analytics Agent Builder

**URL:** https://getnao.io/
**Description:** nao is the analytics agent builder for context engineering. Build, evaluate, and deploy reliable analytics agents with your own data stack.

---

## the Analytics Agent built for context engineering

Build your agent context like a file system.

Deploy a chat UI for anyone to run analytics on your data.

100% Open Source.

Get started

### Agent reliability depends on context. Engineer it.

### Engineer your agent's context

#### Create your context like a file system

Create the file system context for your agent.

Add anything you want in the context: data, metadata, rules, docs, tools, MCPs. No limit.

nao-agent
databases
docs
queries
repos
semantics
nao_config.yaml
RULES.md
nao_config.yaml
project_name: nao-agent
databases:
- name: bigquery-prod
  accessors:
  - columns
  - description
  - preview
  - profiling
  include: 
  - prod_silver.dim_users
  exclude: []
  type: bigquery
  project_id: nao-production
  credentials_path: /path/to/credentials.json
repos:
- name: dbt
  url: https://github.com/dbt-repo.git
notion:
  api_key: {{ env('NOTION_API_KEY') }}
  pages:
    - https://www.notion.so/naolabs/

#### Synchronize your existing context

Pull context from existing context sources automatically

DATABASES
databases
dim_users
columns.md
preview.md
profiling.md
description.md.j2
REPOSITORIES
repos
dbt
models
mart_docs.yaml
EXTERNAL SOURCES
notion
business_context.md

#### Measure your context reliability

Measure and monitor your context performance to improve it.

Create unit tests of questions to SQL and get instant metrics on context reliability and efficiency.

Test Summary
📊
Summary
|
✅
Tests: 9/11 passed (81.8%)
|
💯
Answer Rate: 11/11 (100.0%)
|
⏱️
Average Time: 79.91 seconds
|
🔢
Total Tokens: 964,814

### Deploy your agent to everyone

Deploy your agent with nao UI
$
nao chat
Execute
Ask questions in plain English

Claire, what do you want to analyze?

Exploring context: warehouse schema, metrics & models...

Ask anything about your data

Claude Sonnet 4.5
Create data stories
Monitor user chats

Bring your own key

Deploy a chat with your own LLM key.
Pay only token consumption.

Ask questions from anywhere

Slack, Teams, WhatsApp, Telegram, Claude, Codex, Cursor. Anywhere with nao MCP.

Self-host your agent

Self-host your analytics agent and use your own LLM keys to guarantee maximum security for your data.
Everything stays in your infrastructure, under your control.

#### Deploy your agent with nao UI

##### Ask questions in plain English

Claire, what do you want to analyze?

Exploring context: warehouse schema, metrics & models...

Ask anything about your data

Claude Sonnet 4.5

##### Create data stories

##### Monitor user chats

#### Bring your own key

Deploy a chat with your own LLM key.
Pay only token consumption.

#### Ask questions from anywhere

Slack, Teams, WhatsApp, Telegram, Claude, Codex, Cursor. Anywhere with nao MCP.

#### Self-host your agent

Self-host your analytics agent and use your own LLM keys to guarantee maximum security for your data.
Everything stays in your infrastructure, under your control.

### Learn Agentic Analytics

Learn how to choose your harness, build your context layer, plan your rollout, measure success, and get examples from 7 real-life companies.

---
## Images

![Data stories](images/01_stories.png)
![Chat replay](images/02_chat_replay.png)
![nao Slack](images/04_nao_slack.png)
![nao WhatsApp](images/05_nao_whatsapp.jpeg)
