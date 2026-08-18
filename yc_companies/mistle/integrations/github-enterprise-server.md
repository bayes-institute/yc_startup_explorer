# GitHub Enterprise Server Repository Integration for Background Agents

**URL:** https://mistle.dev/integrations/github-enterprise-server/
**Description:** Connect GitHub Enterprise Server repositories to Mistle so agents can inspect code, prepare branches, and hand work back through pull requests.

---

## GitHub Enterprise Server integration for background agents

### Integration details

Connection
Repository connection via API key
Repository connection via GitHub App installation
Agent actions
Work with repositories and pull requests
Work from enterprise repository source

Use connected GitHub Enterprise Server repository source as sandbox context.

Use GitHub CLI

Run GitHub CLI commands against the configured enterprise host.

#### Connection

Repository connection via API key
Repository connection via GitHub App installation

#### Agent actions

Work with repositories and pull requests
Work from enterprise repository source

Use connected GitHub Enterprise Server repository source as sandbox context.

Use GitHub CLI

Run GitHub CLI commands against the configured enterprise host.

##### Work with repositories and pull requests

Work from enterprise repository source

Use connected GitHub Enterprise Server repository source as sandbox context.

Use GitHub CLI

Run GitHub CLI commands against the configured enterprise host.

### Credential-less sandboxes

Mistle lets agents access connected services without placing provider credentials inside the sandbox. Approved outbound requests are routed through Mistle's credential proxy, where authentication happens outside the agent runtime.

Credentials stay encrypted in Mistle's control plane and are applied only when a request is authorized for the calling sandbox and organization.

Read the credential-less sandboxes article
