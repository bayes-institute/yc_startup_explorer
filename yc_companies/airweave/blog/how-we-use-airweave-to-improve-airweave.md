# How we use Airweave to improve Airweave

**URL:** https://airweave.ai/blog/how-we-use-airweave-to-improve-airweave
**Description:** About Donke: our Airweave-powered intelligent error monitoring agent.

---

## How we use Airweave to improve Airweave

##### Enter Donke: Our Intelligent Error Monitoring Agent

We built Donke, an LLM-powered agent that runs every 30 minutes and uses Airweave to transform raw error logs into actionable, enriched alerts. Here's how it works:

1. Error Detection & Clustering

Donke fetches errors from Azure Log Analytics and uses Claude to semantically cluster similar errors together. A flood of 500 raw logs might reduce to just 10 distinct issues worth investigating.

2. Code Context via Airweave

For each error, Donke queries Airweave to search our synced GitHub codebase. It finds the exact modules and files where the error originated, complete with line numbers, so we can dive straight into the relevant code.

3. Linear Search via Airweave

##### The Results

This has enabled us to 10x the volume and quality of improvements we push. We often resolve problems before customers even realize they occurred, then proactively reach out to let them know an issue they never experienced has already been fixed.

But most importantly, building Donke forced us to test the limits of our own software. We stepped into our users' shoes and battle-tested our solution at scale. Donke now handles ~40,000 Airweave queries per month.

#### See similar articles
