# Kalpa Speech API — Documentation

**URL:** https://docs.kalpalabs.ai/
**Description:** Speech models that speak in context — one API for text-to-speech and multi-speaker conversation.

---

## Kalpa Speech API

Speech models that speak in context — one API for text-to-speech and multi-speaker conversation.

### At a glance

ENDPOINT	WHAT IT DOES
POST /v1/tts	Text in, speech out
POST /v1/converse	Complete the open turn of a conversation
POST /v1/converse/stream	The same, streaming audio over server-sent events
wss://api.kalpalabs.ai/v1/converse/stream	Stateful streaming conversation over WebSocket
GET /v1/voices	The named-voice catalog
GET /v1/models	The public model registry
GET /v1/info	Backend info, default params, request limits
GET /v1/usage	Your key's metered usage
GET /health	Liveness (no auth)

Base URL: https://api.kalpalabs.ai. All /v1/* endpoints require a key (Authentication). HTTP errors before streaming begins use one standard envelope (Rate limits & errors); SSE and WebSocket failures after a stream starts use their protocol-specific error events.

### Built for agents

These docs assume your first reader may be a model. Every page is plain markdown at a stable URL — append .md to any path (this page is /index.md). The whole site is indexed in /llms.txt, concatenated in /llms-full.txt, and the full contract is machine-readable at /openapi.json — the same committed artifact the API reference and our clients are generated from. Point your agent at any of them.

### Getting access

The API is in early access. Write to hello@kalpalabs.ai for a key, or try the models interactively first at studio.kalpalabs.ai.
