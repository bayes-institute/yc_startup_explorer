# Boundary (BAML) — VC Analyst Investment Memo

**YC Batch:** W23 (Winter 2023) | **Location:** Seattle, WA | **Category:** Developer Tools / AI Infrastructure / Generative AI
**Team:** Vaibhav Gupta (Co-Founder, ex-Microsoft HoloLens CV, ex-Google ARCore), Aaron Villalpando Gonzalez (Co-Founder, ex-AWS distributed systems, ex-Prime Video) | **Founded:** 2023 | **Website:** https://www.boundaryml.com
**Data Confidence:** Medium — Website is technically detailed and the product positioning is clear. Open-source GitHub repository (github.com/boundaryml/baml) is publicly verifiable. No financial data, customer count, or ARR is publicly available. The company pivoted from "Gloo" (domain-specific LLM knowledge enrichment) to BAML (a programming language for AI agents). Team of 10 reported.

---

## Industry Reality and Underlying Pain

Software development is undergoing a transition analogous to the shift from assembly language to C, and then from C to higher-level languages like Python. Each generation of abstraction made programmers more productive by handling lower-level concerns automatically — memory management, type coercion, compilation targets — so developers could focus on logic rather than plumbing.

LLM-powered applications demand a new generation of abstraction that does not yet exist at production quality. Python and TypeScript were designed for deterministic, synchronous computation. An LLM function is neither. It is probabilistic, latency-variable, provider-dependent, and output-structured (requiring parsing). Failure modes require retry logic, fallback providers, and output validation. When an agent makes 50-200 LLM calls per workflow, every one of these failure modes compounds.

The current developer experience for building LLM applications is a patchwork: Pydantic for output validation, LangChain or LangGraph for orchestration (frequently criticized for abstraction leakiness and poor debuggability), OpenAI SDK for API calls, and OpenTelemetry or Langfuse for observability — all stitched together with custom retry logic, error handling, and boilerplate. The result is verbose, fragile, hard to test with real data, and essentially impossible to trace comprehensively.

The fundamental insight driving BAML is that these problems are not solvable by better libraries on top of Python — they require a language designed from first principles for the probabilistic, multi-provider, always-traced reality of AI-native applications.

## Why This Problem Deserves a Company Now

The agent era has arrived, and it has made the existing toolchain failure modes visible and painful:

1. **Complexity has crossed a threshold.** Simple LLM-call-plus-prompt applications could get by with Python and Pydantic. Agents making hundreds of calls with conditional branching, parallel execution, retries, and structured outputs cannot. The toolchain that was adequate in 2022 is inadequate in 2025.

2. **Observability is broken at scale.** The BAML team claim that their tracing is 6x faster than OpenTelemetry in Rust and 200x faster in Python, producing traces 1000x smaller, is technically significant if accurate. The implication is that always-on tracing — instrumenting every function call rather than sampling — becomes economically viable. This changes the observability paradigm entirely: instead of sampling-based inference about what happened, you have a complete record.

3. **Type safety matters more when 50% of business logic is AI-generated.** The anti-slop type system — no any, no unchecked casts, no escape hatches — is a design philosophy that makes BAML code auditable and maintainable in ways that LangChain code fundamentally is not.

4. **Cross-language portability is genuinely differentiated.** BAML compiles to client libraries for any target language — Python, TypeScript, Ruby, Go, and others — providing a single standard for AI function definitions that works across a polyglot codebase. This is the OpenAPI for LLM code value proposition.

## What Developers Did Before

The pre-BAML developer experience for building production AI agents:

- **Orchestration:** LangChain or LangGraph (powerful but leaky abstractions, poor debuggability, versioning instability), or custom-built orchestration in Python
- **Structured outputs:** Pydantic with custom parsers, or the Instructor library — both require boilerplate per function
- **Observability:** Langfuse, Weave, or Braintrust for LLM tracing (sampled, not complete), or OpenTelemetry with custom LLM spans (expensive overhead per trace)
- **Provider abstraction:** LiteLLM or provider-specific SDKs — no standardized provider-switching logic
- **Testing:** Manual prompt engineering and eyeball testing; production traces used ad-hoc, not systematically for test generation
- **Parallelism and retries:** Custom asyncio or concurrent.futures code written per application, not abstracted

The aggregate result: a production LLM agent codebase of meaningful complexity requires thousands of lines of boilerplate plumbing, is fragile across model updates, and is essentially undebuggable when it fails because traces are incomplete.

## Product Mechanics

BAML is a domain-specific language (DSL) that compiles to target language client libraries. Key capability clusters:

**Type system (anti-slop):**
- TypeScript-like syntax (unions, generics, lambdas) with stricter constraints — no any, no unchecked casts, no arbitrary imports
- Pattern matching for structured outputs
- Every LLM function return type is statically declared and enforced at parse time

**Observability (always-on tracing):**
- Every function is traced and profiled automatically — not sampled
- Traces are 1000x smaller than OpenTelemetry (enabling always-on rather than sampled)
- 6x faster than OpenTelemetry in Rust, 200x faster in Python
- Agents can read their own traces (enabling self-reflective agent behavior)

**Agent-first toolchain:**
- Built-in concurrency, retries, cancellation, sandbox mode, and codemode
- Streaming, batching, WebSocket, voice, and any provider support
- Compilation speed faster than Go, binary size smaller than Bun

**Testing infrastructure:**
- Test generation from production data or traces
- Grading of AI functions over many runs (handles non-determinism by evaluating distributions)
- CI/CD integration for regression testing of LLM behavior

**Cross-language compilation:**
- BAML code compiles to idiomatic client code in Python, TypeScript, Ruby, Go, and others
- Explicitly excludes JavaScript

## Key Wedge and Differentiation

The technical wedge is the observability performance breakthrough. Always-on tracing is a paradigm shift: every production LLM call is recorded, not a statistical sample. This enables post-hoc debugging of specific failures, systematic A/B testing of prompts across production traffic, and agent self-reflection. No existing tool offers this at production scale because the overhead of existing tracing frameworks makes always-on economically infeasible.

The secondary wedge is the type system strictness. The explicit design decision to have no escape hatches makes BAML code auditable. An engineering manager or security reviewer can read BAML code and verify what data flows where, what outputs are possible, and what providers are called. This is not possible with Python and LangChain, where the actual execution path is opaque without running the code.

The open-source distribution model (GitHub: github.com/boundaryml/baml) is the go-to-market wedge: individual developers adopt BAML on their own projects, build expertise, and create internal demand for enterprise standardization.

## Customer Profile

**Early adopters:** Individual engineers and small AI-native teams building agents and LLM-powered products in Python or TypeScript. Self-serve adoption via open source, driven by the performance and observability differentiation.

**Enterprise expansion target:** Engineering organizations with multiple teams building AI features, compliance requirements that make code auditability important (fintech, healthcare, regulated industries), polyglot codebases where cross-language standardization has value, and production AI agents at scale where observability gaps are actively causing incidents.

**YC cohort alignment:** W23 means BAML was built at the exact moment LLM application development was emerging as a practice area — the founders observed the toolchain dysfunction firsthand and built the solution they needed.

## Business Model and Pricing

The likely model follows the classic developer-tools land-and-expand pattern:

- **Open-source community tier:** Free, self-hosted, full BAML language capabilities — drives individual and team adoption
- **Cloud-hosted enterprise tier:** Managed tracing infrastructure (storing and querying always-on traces at scale requires infrastructure), team collaboration features, access controls, SSO, SLA support
- **Potential: BAML Cloud Runtime:** Managed execution environment for BAML agents — taking the language through to managed deployment, creating a higher-margin infrastructure revenue stream

At 10 people, Boundary is pre-meaningful-revenue or very early revenue. Raises at this stage are driven by open-source adoption metrics and enterprise pipeline.

## Competitive Landscape

BAML occupies a genuinely unusual position — there is no direct competitor building a compiled, cross-language DSL for AI agents. The adjacent competitive landscape:

- **LangChain/LangGraph (Sequoia-backed):** The most commonly referenced alternative. Python-native, orchestration-focused, large community. Criticized for abstraction leakiness and poor debuggability. Does not compile to other languages, has no native type system for LLM outputs.
- **DSPy (Stanford research project):** Programmatic LLM optimization through automatic prompt engineering. Different paradigm — optimizes prompts, does not provide a type system or tracing infrastructure.
- **Instructor (open source):** Pydantic wrapper for structured LLM outputs. A library, not a language; no tracing, no concurrency primitives, no cross-language compilation.
- **Vercel AI SDK:** TypeScript-native, excellent for web/Next.js applications, does not generalize to other languages or to production agent infrastructure.
- **Langfuse, Braintrust, Weave:** Observability-only products. BAML tracing is embedded in the language itself, not an add-on layer.

The competitive risk is less from existing players and more from major AI providers (OpenAI, Anthropic) building first-party SDKs with better structured output support, or from Python frameworks evolving toward tighter type safety.

## Expansion Path

1. **Open-source community growth:** Star count, contributor count, and documentation quality are the leading indicators. The "21 days to launch" program and live Thursday onboarding sessions suggest active community building.
2. **Enterprise standardization:** As BAML adoption spreads through individual developers, engineering leaders at AI-native companies will standardize on BAML for all LLM code — creating enterprise licensing opportunities.
3. **Cloud tracing infrastructure:** The always-on tracing value proposition requires managed infrastructure to store and query trace data at scale. This is the natural enterprise upsell and the highest-margin component.
4. **BAML-native deployment:** Managed cloud runtime for BAML agents — eliminating the complexity of deploying agent infrastructure entirely.
5. **Acquisition target:** BAML is a plausible acquisition target for LLM providers seeking to improve the developer experience on their platforms, for cloud providers seeking to own the AI development stack (AWS, Azure, GCP), or for developer tools companies (JetBrains, GitHub/Microsoft).

## What Is Missing from Public Data

- GitHub star count and contributor velocity (the primary early signal of developer adoption)
- Number of production BAML deployments or enterprises using BAML
- ARR or revenue
- Team composition beyond the 2 founders — the remaining 8 people on a 10-person team are entirely invisible from public data
- Benchmark methodology for the observability performance claims — these claims need independent verification
- Whether the pivot from "Gloo" (LLM domain knowledge enrichment) to BAML was driven by user feedback, competitive dynamics, or a fundamental insight shift
- Enterprise customer names or reference letters of intent

## Founder Interview Questions

1. The BAML observability claims are striking — 6x faster than OpenTelemetry in Rust, 200x faster in Python, traces 1000x smaller. Can you walk through the specific benchmark methodology and point to reproducible test results, and what architectural decisions produce this performance?

2. Always-on tracing changes how developers debug and understand their agents. Can you describe a specific real production incident at a BAML user where always-on tracing revealed something that sampled tracing would have missed?

3. You pivoted from "Gloo" (domain knowledge enrichment for LLMs) to BAML (a programming language for agents). What specifically did you learn from Gloo users that made you confident a new language — rather than a better library — was the right solution?

4. The decision to explicitly exclude JavaScript is a principled and somewhat provocative stance. What is the actual technical rationale, and how often does this come up as an objection in enterprise conversations?

5. BAML compiles to multiple target languages. What does the maintenance burden of supporting Python, TypeScript, Ruby, Go, and additional language targets look like for a team of 10, and which targets are you actually prioritizing?

6. Open-source adoption is your go-to-market wedge. What are the current GitHub metrics — stars, weekly downloads, active contributors — and what does the funnel from open-source user to enterprise conversation look like?

7. LangChain has a massive installed base and significant funding. When a developer considers BAML, they are choosing to replace or compete with tooling their team already knows. What is your migration story — how hard is it to port an existing LangChain application to BAML, and do you have migration tooling?

8. The anti-slop type system with no escape hatches is a strong design stance. What is the most common request you receive from users for an escape hatch, and how have you handled that pressure while maintaining the design philosophy?

9. You are targeting engineers building AI agents. The AI agent market is moving extremely fast — new model capabilities, new orchestration paradigms, new provider APIs. How do you build a language that stays relevant as the underlying model capabilities change rapidly?

10. At 10 people and approximately 3 years post-founding, what does the capital situation look like, and what are the milestones you need to hit to raise a meaningful Series A — specifically, what open-source adoption metrics or enterprise revenue targets define that raise?
