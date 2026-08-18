# ReasonBlocks

**URL:** https://reasonblocks.com/
**Description:** Agents that remember how they solved problems. Less time on bugs, less money on tokens.

---

## Every agent run,
made smarter.

## Toggling ReasonBlocks on the same agent loop delivers measurable lifts.

## Six capabilities. One runtime.

## Reasoning reuse

## Semantic file memory

## Loop detection

## Tool supervision

## Context compression

## Reasoning-aware context pruning

## Six capabilities.
One runtime.

ReasonBlocks catches failures mid-run, cuts tokens, and compounds intelligence across every agent you deploy.

Same agent code, same prompts, same models. The only variable is whether ReasonBlocks is wrapping the client. Run on SWE-bench Pro.

Full methodology — token counts, latency measurement, agent loop — in the whitepaper.

Each one targets a specific failure mode. None require changes to your agent code.

Past run resolved the same shape of problem. agent decides whether to use it (LLM keeps judgment)

Loads AUTH_TOKEN via os.getenv, validates JWT, exposes authenticate() and refresh().

Parses .env and merges with defaults. Returns Config dataclass.

Mounts auth + rate-limit middleware on FastAPI app.

Agent recalled meaning without re-reading bytes. context stays lean across long horizons

Same approach, no new information retrieved. suggested redirect: src/config/ (matched a resolved run)

The agent is re-fetching files and re-running searches that are still in its context window. work with what you have (no new fetch needed)

18 turns folded into 1 summary. Same agent state, 74% less context. horizon stays open for the next 18 turns

Problem: A factory makes 12 widgets per hour. After the first 4 hours, output halves— but this throttle only applies on weekdays. Today is Saturday. The factory runs for 6 hours. How many widgets are produced?

Step 1: Base rate is 12 widgets per hour, before any adjustments.

Step 2: After 4 hours, the throttle would halve output to 6 per hour for the rest of the shift.
