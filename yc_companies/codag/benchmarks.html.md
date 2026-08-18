# Benchmarks | Codag

**URL:** https://codag.ai/benchmarks.html
**Description:** How three ways of reading production logs compare on the same incidents: raw + grep, the free codag-drain parser, and Codag Pro, on debugging accuracy and agent tokens at 1k/10k/100k, with 95% bootstrap CIs and paired win/loss counts. Plus codag-drain's reproducible parser benchmark vs Drain3.

---

## Run the tests yourself

raw + grep vs codag-drain vs Codag Pro, on the same incidents (51 × 2 agent backends), paired, at 1k / 10k / 100k lines.

### Does compaction help an agent debug?

51 synthetic incidents injected over real LogHub2 windows, read three ways by two agent backends (gpt-5.4, claude-opus-4-8), paired on identical inputs.

### Run the deterministic benchmark yourself.
