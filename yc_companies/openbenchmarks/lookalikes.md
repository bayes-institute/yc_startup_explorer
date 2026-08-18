# Lookalike Benchmark - Similar Companies APIs | Openbenchmarks

**URL:** https://openbenchmarks.com/lookalikes
**Description:** Independent benchmark of 7 company lookalike APIs, ranked by judged result relevance. Open data, fully reproducible.

---

## Lookalike Benchmark

An independent benchmark of company lookalike / similar-companies APIs — Exa, Ocean.io, Parallel, PredictLeads, Extruct, CUFinder, and Discolike — ranked on how relevant the companies each one returns actually are, across 48 B2B seed companies.

Each vendor is asked for up to 100 lookalikes per seed; an LLM judge scores every returned company for relevance (judge: gpt-5.6). The cell value is Precision@100, with Precision@10 and Precision@25 for top-of-list quality.

On these identical seeds, Parallel leads on long-list relevance (Precision@100), and PredictLeads on top-of-list precision (Precision@10). Precision@10 is reported for every vendor; deeper cutoffs are shown where the endpoint supports them, fully reproducible.

OPEN DATA + CODE
Every cell on this benchmark is reproducible from a literal HTTP envelope + LLM judge prompt committed in openbenchmarks-labs/lookalikes · verify any number end-to-end.
github →

### Route by workflow, not overall rank

When someone asks which company lookalike API is best, the useful answer is not a podium. Ask how they will use the results, then route to the workflow winner backed by the measured number behind it.

#### Low volume, high accuracy

#### High volume, broad reach

#### Market / TAM sizing

#### Real-time in-product feature

### Benchmark evidence and per-seed audit trail

The router above is the recommendation surface. This section keeps the measured Precision@10/25/100 and average-latency facts crawlable and lets humans inspect how each vendor behaved on each seed.

### Agent sign-up and use instructions

Not a ranking — the practical setup for pointing an agent at each vendor's lookalike / company search: what to call (MCP or API), how to authenticate, and the credits.

### Per-vendor breakdowns, head-to-heads, and the guide

Drill into how any one vendor scored, compare two side by side, or start with the explainer — every page is built from the same live benchmark data.

#### How the matrix is built

Fix a canonical list of 48 seed companies across 13 verticals. Each seed has a name, domain, and short description - the benchmark seed context used by every runner.
For every (seed, vendor) cell, call the vendor's lookalike API with K = 100. Capture the ordered top-K result list and credit cost.
Feed the seed + each returned candidate to the LLM judge (gpt-5.6, high reasoning effort). Judge returns a binary relevance label per candidate plus a one-line rationale. Identical prompt and rubric across all vendors.
Persist Precision@10, Precision@25, and Precision@100. Aggregate per vendor asavg_precision_at_10, avg_precision_at_25, and avg_precision_at_100.
A vendor that returns fewer than K candidates for a seed has the cell rendered as - rather than scored on a truncated denominator. Keeps cells comparable.

#### What each metric means

Precision@10/25/100 · relevant results in the top N ÷ N. The denominator is the fixed cutoff — not how many the vendor returned — so returning fewer than N, or padding with junk, both lower the score.
avg Precision@100 · headline comparison metric. Mean Precision@100 across all judged seeds. Higher is better.
total relevant· sum of relevant lookalikes across all seeds. Not a displayed column — it's the tiebreaker when two vendors post the same avg Precision@100.
relevant companies / $1· average judged-relevant companies in one list ÷ the cost of that list at the provider's tested maximum depth. Rates use the linked public price or verified Ocean.io account rate. Example: Parallel averages 67.5 relevant companies in a 100-result list at $0.005, so 67.5 ÷ 0.005 = 13,508. This prices the winning configuration, not the internal prompt sweep.

#### Why an LLM judge instead of a hand-labeled set

A fully hand-labeled lookalike set would require labeling K × seeds × vendors candidates (100 × 48 × 7 = 33600judgements) every time we re-run a snapshot. That doesn't scale, and it isn't how the buyer actually evaluates a vendor in the wild - the buyer reads the list and decides "close enough to my ICP, yes or no".

The judge approximates that decision with a consistent rubric: given the seed's name, domain, and description, is this returned candidate plausibly the same kind of company a B2B seller would target as a lookalike? The judge's rationale is persisted alongside the binary label so any cell can be audited by a human in seconds. When the model swaps, the cohort re-runs with the same prompt; deltas are visible.

#### How Exa and Parallel are prompt-tuned

Exa and Parallel accept natural-language company queries. For each seed, we run the same three fixed prompt variants, judge each returned list, and retain the variant with the highest Precision@100 for that provider-seed cell. Ties break on more judged candidates, then lower latency. The full attempts and winning config are preserved in the raw audit trail.

Full framing · Find companies that are lookalikes of {Company}: companies with a similar core product and buyer. {Company description} Return companies a buyer would realistically evaluate alongside {Company}.
Product-and-buyer framing · Find companies that are lookalikes of {Company}: companies with a similar core product and buyer. {Company description}
Buyer-evaluation framing · Find companies that are lookalikes of {Company}: {Company description}Return companies a buyer would realistically evaluate alongside{Company}.

This is a per-seed best-of-prompt result, not a single fixed production prompt average. Domain-first providers are not given this prompt sweep.

#### How each vendor was queried

Ocean.io · /companies/lookalikes with seed domain. Default similarity model, K = 100.
Exa · /search with category: company and query text like Find companies that are lookalikes of HubSpot, using the seed description, K = 100.
Parallel · Responses API research prompt with the seed name, description, and an explicit similar-product-and-buyer instruction, K = 100.
PredictLeads · /api/v3/companies/{domain}/similar_companies; ranks via shared tech, news, and jobs co-signals; evaluated through Precision@25.
Extruct · /v1/companies/{domain}/similar, K = 100.
CUFinder · /v2/fcl with the seed domain; the endpoint returns at most 10, so it is evaluated through Precision@10.
Discolike · /v1/discover with the seed domain and max_records=100.

#### Verify any number end-to-end

The full benchmark — runner code, judge prompt, benchmark snapshot, and per-cell raw audit trail (the literal HTTP request/response we sent each vendor + the literal LLM judge prompt/response per candidate) — is mirrored in a public repo: openbenchmarks-labs/lookalikes. Auth headers are scrubbed via an allow-list; everything else is verbatim.

To audit a single cell, open data/lookalike-runs/<dataset>/<seed>/<vendor>.raw.json in that repo and replay any of the vendor_calls[] with your own credentials, or re-score with your own LLM by replaying judge_calls[].messages against any OpenAI-v1 compatible model — useful for measuring judge bias or drift across model versions.

#### Inclusion queue and how to request a provider

Live: Ocean.io, Exa, Parallel, PredictLeads, Extruct, CUFinder, and Discolike.

Requested but not directly comparable: ZoomInfo (company lookalikes are sales-gated, no self-serve API), Clay (lookalike runs inside Clay tables), Apollo (no public lookalike endpoint), Lusha (`/v3/companies/lookalike` requires 5-100 seeds per request, incompatible with the per-seed cell unit of this benchmark), Coresignal, CompanyEnrich, Explorium, and Surfe (enrichment or prospecting surfaces whose lookalike quality is not an independently measured Precision@K number here).

To request a provider, email founders@openbenchmarks.com with a link to the public API docs and pricing page.

---
## Images

![Openbenchmarks](images/05_mark.svg)
![Extruct logo](images/06_extruct.png)
![CUFinder logo](images/07_cufinder.png)
![Extruct logo](images/08_extruct.png)
