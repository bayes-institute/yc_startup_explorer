# SDKs overview - Amika

**URL:** https://docs.amika.dev/sdks/overview
**Description:** Official client libraries for the Amika API.

---

### On this page

Available SDKs
When to use the SDK vs. the CLI
What the SDK does not do

## SDKs overview

### ​
Available SDKs

TypeScript
@amika/sdk — sandboxes, sessions, secrets, agent invocations.
TypeScript source
Read the source on GitHub.

More languages are coming. In the meantime, you can call the HTTP API directly — see API reference for the OpenAPI spec.

### TypeScript

@amika/sdk — sandboxes, sessions, secrets, agent invocations.

### TypeScript source

Read the source on GitHub.

### ​
When to use the SDK vs. the CLI

Use case	Tool
Day-to-day shell work, ad-hoc sandbox creation	CLI
Building automated pipelines, web apps, or background jobs	SDK
One-off scripts to drive an agent through a task	Either — see Programmatic usage
CI: spin up a sandbox per PR	SDK (or CLI in a job that has AMIKA_API_KEY set)

The Guides in this site show both side-by-side, so you can pick whichever matches the surface you’re working in.

### ​
What the SDK does not do

It does not source credentials for you. The TypeScript SDK doesn’t read AMIKA_API_KEY from your environment or from disk — you pass a token via accessToken or tokenSource.
It does not run shell commands. Use SSH (via getSSH or the SSH guide) when you need a shell.
It does not stream agent output. agentSend blocks until the agent finishes and returns the full result.
