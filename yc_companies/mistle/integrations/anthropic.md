# Anthropic Model Provider for Background Agents

**URL:** https://mistle.dev/integrations/anthropic/
**Description:** Use Anthropic as an approved model provider for Mistle agents, with organization-managed credentials instead of per-run setup.

---

## Anthropic integration for background agents

### Integration details

Connection
Model provider via API key
Agent actions
Use Anthropic models
Run agent sessions with Anthropic models

Route model calls through the Anthropic provider connection.

#### Connection

Model provider via API key

#### Agent actions

Use Anthropic models
Run agent sessions with Anthropic models

Route model calls through the Anthropic provider connection.

##### Use Anthropic models

Run agent sessions with Anthropic models

Route model calls through the Anthropic provider connection.

### Credential-less sandboxes

Mistle lets agents access connected services without placing provider credentials inside the sandbox. Approved outbound requests are routed through Mistle's credential proxy, where authentication happens outside the agent runtime.

Credentials stay encrypted in Mistle's control plane and are applied only when a request is authorized for the calling sandbox and organization.

Read the credential-less sandboxes article
