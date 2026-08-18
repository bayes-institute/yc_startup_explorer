# Random Labs

**URL:** https://randomlabs.ai/security

---

## Security

Last updated: July 2025

### Data handling

Slate supports two privacy modes that control how your data is handled across our infrastructure. If you are part of an organization, Private Mode is enabled by default.

PRIVATE MODE
·
No code data is logged to Braintrust
·
No code is stored or retained by any provider
·
Zero data retention across all LLM providers
·
Your code is never used for training
·
Enabled by default for organization members
NON-PRIVATE MODE
·
Prompts and responses may be logged to Braintrust for quality and debugging
·
OpenRouter does not retain prompts or requests
·
No model providers retain your data
·
Your code is never used for training

### Subprocessors

We depend on the following subprocessors to operate the Service, listed roughly from most critical to least critical.

OpenRouter
Sees prompts and code context

Routes LLM requests to model providers. Sees prompts and code context during request processing. Does not retain prompts or requests.

LLM Inference Providers
See code data via OpenRouter

The following model providers may process your prompts and code context during LLM inference, accessed via OpenRouter. None of these providers retain your data.

Anthropic
OpenAI
Google Vertex
Google AI Studio
xAI
Amazon Bedrock
Groq
Together
Baseten
Cerebras
Parasail
Braintrust
Private Mode: no data logged

Observability and logging platform. In Private Mode, no data is sent to Braintrust. In non-private mode, prompts and responses may be logged for quality monitoring and debugging purposes.

Cloudflare Workers
Sees request data

Hosts application infrastructure. Sees request data during processing. Does not persist request content beyond the life of the request.

Railway
Hosts infrastructure

Hosts application infrastructure. All servers are in the US.

Neon
Stores account data

PostgreSQL database provider. Stores account and billing data. Does not store code data.

Stripe
Sees payment data

Payment processing. Sees payment information only. Handles data in accordance with Stripe's privacy policy.

PostHog
Anonymized usage data

Product analytics. Collects anonymized usage data on randomlabs.ai. Does not see code data, prompts, or suggestions.

#### OpenRouter

Sees prompts and code context

#### LLM Inference Providers

See code data via OpenRouter

#### Braintrust

Private Mode: no data logged

#### Cloudflare Workers

#### Railway

#### Neon

#### Stripe

#### PostHog

Anonymized usage data

### Account deletion

To delete your account and all associated data, contact us at team@randomlabs.ai. We guarantee complete removal of your data within 30 days of your request.

### Contact

For security-related questions or to report a vulnerability, please contact security@randomlabs.ai.

For privacy-related inquiries, see our Privacy Policy.

For details on how LLM requests are routed and data retention policies across model providers, see OpenRouter's Zero Data Retention policy.

---
## Images

![image](images/05_glyph_35.svg)
