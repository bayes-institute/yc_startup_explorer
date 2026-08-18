# Codag Pro | Codag

**URL:** https://codag.ai/pro.html
**Description:** Codag Pro is the paid path for large production logs. On LogHub2-scale 1k/10k/100k windows it answered 98-99% of incidents correctly (raw + grep 81-85%) while holding the agent's read to 8-11k tokens, 5.9 to 7.5x fewer than raw. Logs under 10 lines are returned raw.

---

## Debug large logs
without reading them all

Codag Pro hands your agent just the lines that matter, with the surrounding context, each one cited to a real line number, so it can debug a 100k-line window without grepping the whole thing. Same agent, same prompts.

$curl -fsSL https://codag.ai/install.sh | sh

See the benchmark
See pricing →

### From a 100k-line window to the lines that matter

01
Group similar lines
→
02
Rank by severity, rarity, query
→
03
Keep surrounding lines
→
04
Return compact text

### Codag Pro vs raw plus grep vs codag-drain

The same incidents, read three ways, paired at 1k / 10k / 100k lines.

#### One command, no surprises

Tiny logs pass through raw
Errors fall back to deterministic drain
Every kept line cites a real line number

### Give your agent logs it can actually read.

Start on the free tier. Go Pro when your windows get large.

$curl -fsSL https://codag.ai/install.sh | sh

See pricing
Full benchmarks
Sign in →
