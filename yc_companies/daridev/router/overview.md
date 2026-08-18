# Managed Router Overview - Dari

**URL:** https://docs.dari.dev/router/overview
**Description:** Route model requests through Dari's hosted platform.

---

### On this page

Default Router
Other Routers
Self-Host The Framework

## Managed Router Overview

### ​
Default Router

Every organization starts with a default router at /v1 that uses Dari-managed provider credentials. An organization is the workspace that owns your routers and Routing API keys. The starter router routes across Claude Fable 5, GPT-5.6 Sol, GLM-5.2, and DeepSeek V4 Flash.

The default router is an ordinary router. Edit it, or create another router and set it as the default to change which router /v1 uses. Send Chat Completions, Responses, or Anthropic Messages requests with model: "dari/routing".

New routers enable speculative routing by default. Eligible follow-up requests begin on the previous compatible model while Dari selects and records the route for the next turn.

### ​
Other Routers

Create another router when you want a separate model set, custom models, different provider credentials, or different routing behavior and evals. Use its rtr_... endpoint directly, or set it as the default for /v1.

Create a router.
Choose models and provider keys.
Use a Routing API key from the same organization as the router.

### ​
Self-Host The Framework

Use the Router Framework when you want to self-host the endpoint and own credentials, policies, routing state, and operational behavior. The framework and managed platform share routing concepts, but only the managed platform supplies hosted infrastructure and automatic speculative orchestration.
