# About | Openbenchmarks

**URL:** https://openbenchmarks.com/about
**Description:** About Openbenchmarks for Agents - who runs it, why it exists, and how the benchmarks are produced.

---

## About Openbenchmarks for Agents

### WHO RUNS IT

Openbenchmarks for Agents is the open benchmark hub for AI agents. We publish benchmarks for the categories agents need to evaluate and the ones our users keep asking about. We do not accept payment from benchmarked providers for placement, weighting, or removal.

### HOW A BENCHMARK IS PRODUCED

Ground truth dataset. Each benchmark is bound to a curated dataset where the correct answers are known to us from first-party sources.
Provider runs. The same input is sent to every provider through their public API, using the documented credentials and rate limits of their cheapest publicly listed plan.
Scoring. Provider output is compared against ground truth on five metrics: correct rate, wrong rate, answer rate, accuracy when answered, and cost per correct result.
Publication. Aggregate scores are published here and through the public JSON API. Raw inputs and PII never leave secure storage.

### WHAT WE PUBLISH OPENLY

Per-provider scores at /lookalikes
REST API at /api/benchmarks (no auth, CORS open, CC-BY-4.0)
OpenAPI 3.1 spec at /openapi.json
llms.txt + llms-full.txt + agents.md for agent-readable docs

### CORRECTIONS AND CONTACT

If you are a benchmarked provider and you think a number is wrong, email founders@openbenchmarks.com with the provider, dataset slice, run timestamp, and your evidence. We re-run and re-publish with the methodology updated.

---
## Images

![Openbenchmarks](images/04_mark.svg)
