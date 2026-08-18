# Guides overview - Amika

**URL:** https://docs.amika.dev/guides/overview
**Description:** Task-oriented walkthroughs for the CLI and the TypeScript SDK.

---

### On this page

Where to start
CLI and SDK in one place
What you need
See also

## Guides overview

### ​
Where to start

Create a sandbox
Spin up a sandbox loaded with your repo and agent credentials.
Send a message to an agent
Run Claude, Codex, or another agent inside a sandbox synchronously.
Manage secrets
Store API keys and OAuth credentials in the Amika vault.
Inject credentials
Wire stored credentials into a sandbox at create time.

### Create a sandbox

Spin up a sandbox loaded with your repo and agent credentials.

### Send a message to an agent

Run Claude, Codex, or another agent inside a sandbox synchronously.

### Manage secrets

Store API keys and OAuth credentials in the Amika vault.

### Inject credentials

Wire stored credentials into a sandbox at create time.

### ​
CLI and SDK in one place

Every guide shows the same step with a <CodeGroup>: the CLI snippet first, the TypeScript snippet second. Use whichever tab matches the surface you’re working in.

CLI
TypeScript
amika sandbox create --name dev-box --preset coder

### ​
What you need

An Amika account on the hosted platform at app.amika.dev.
For the CLI: install it (see Install) and run amika auth login.
For the SDK: an Amika API key from app.amika.dev/settings and npm install @amika/sdk.

The SDK does not read AMIKA_API_KEY from your environment or disk. The caller is responsible for sourcing the token. The CLI handles credential storage for you.

### ​
See also

TypeScript SDK
Method-by-method reference, types, and errors.
CLI reference
Full flag listing for every amika command.
HTTP API
Interactive docs and OpenAPI spec for the hosted API.

### TypeScript SDK

Method-by-method reference, types, and errors.

### CLI reference

Full flag listing for every amika command.

### HTTP API

Interactive docs and OpenAPI spec for the hosted API.
