# Enterprise

**URL:** https://www.nitrode.com/research
**Description:** Spatial reasoning data and evaluations for teams building world models, multimodal systems, and agentic AI — designed around real environments and failure modes.

---

## GameEngineBench

#### Start state

Each task begins from a buildable Unreal project — no scaffolding to invent.

#### Scoped edit

The agent edits a constrained set of native C++ files against a behavior spec.

#### Programmatic tests

Tests run programmatically against the real Unreal build and runtime after the agent finishes.

#### Judge audit

LLM-as-judge checks requested behavior, not a match to a reference diff.

#### Zombie System

Requires AI control, round-state updates, server-authoritative damage, and replicated feedback to all agree — models solve pieces but rarely the whole coordination.

#### Map Orchestrator

Procedural generation, actor pooling, and readiness signaling — failures are almost always ordering and lifecycle bugs, not generation logic itself.

#### Save / load lifecycle

Plausible serialization code that still loses actor identity or state across streaming levels and engine-managed teardown boundaries.
