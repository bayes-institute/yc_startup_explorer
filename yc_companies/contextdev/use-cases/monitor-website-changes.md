# Monitor Website Changes - Website Change Detection API | Context.dev

**URL:** https://www.context.dev/use-cases/monitor-website-changes
**Description:** Monitor any website for changes with one API call. Watch a page, sitemap, or extracted data on a schedule and get a signed webhook when something actually changes. Exact diffs or semantic change detection.

---

### Context.dev

## Watch Any Website for Changes

Point a monitor at a page, a sitemap, or a whole site and get a signed webhook the moment something actually changes. Checks as often as every 10 minutes. No cron jobs, no scrapers, no diffing infrastructure.

### From "did this website change?" to one API call

##### Create a monitor

Pick a target and a schedule in one API call. The first run captures a baseline that every later run is compared against.

await client.monitors.create({
  target: { type: "page",
    url: "acme.com/pricing" },
  schedule: { frequency: 6,
    unit: "hours" } })

##### We check it on schedule

Context.dev handles the crawling, diffing, judging, and retrying in the background — as often as every 10 minutes.

06:00  baseline captured
12:00  no change
18:00  no change
00:00  change detected

##### React to changes or every run

Subscribe to change.detected for change-only alerts, or run.completed to confirm every check, including runs that found no change.

"event": "change.detected",
"change": {
  "title": "Acme pricing
    page changed" }

### Three ways to watch a website

#### Page monitors

Re-scrape a single URL on schedule and diff the visible text exactly. Good anywhere a literal change is the signal: pricing pages, terms of service, changelogs, docs.

Pricing pages
Terms of service
Changelogs

#### Sitemap monitors

Watch a site's sitemap and get notified when URLs are added or removed. Catch new product pages, new blog posts, or delisted content the moment they ship. Scope with include and exclude patterns.

New product pages
Competitor blogs
Delisted content

#### Extract monitors

Describe what you care about in plain language, like "track pricing plans and their monthly cost". Each run extracts structured data from the relevant pages and semantically compares it to the last run. Cosmetic edits don't fire it; meaningful changes do, each with a confidence score you can threshold.

Competitor pricing
Product catalogs
Job listings

### An event source for agents, not just an alert tool

Wake an agent, refresh an index, or re-run an enrichment the moment the web changes — instead of re-scraping everything on a timer and hoping.

Signed webhooks

Every delivery carries an X-Context-Signature header (HMAC-SHA256 over the timestamp and body) so you can verify it actually came from us.

Full run & change history

No webhook? Poll instead. Pull text diffs, added and removed URLs, and semantic evidence with confidence scores from the API — per monitor or account-wide.

AI monitor generator

Type "tell me when Stripe changes their pricing" in the dashboard and get a fully configured monitor. Tune it from there or use it as-is.

Creating and managing monitors is free. Runs cost 1 credit for page and sitemap checks, 10 for semantic extract.

##### Signed webhooks

Every delivery carries an X-Context-Signature header (HMAC-SHA256 over the timestamp and body) so you can verify it actually came from us.

##### Full run & change history

No webhook? Poll instead. Pull text diffs, added and removed URLs, and semantic evidence with confidence scores from the API — per monitor or account-wide.

##### AI monitor generator

Type "tell me when Stripe changes their pricing" in the dashboard and get a fully configured monitor. Tune it from there or use it as-is.

### Teams that need to know when the web changes

##### Competitive Intelligence

Tracking competitor pricing, products, and messaging

##### AI Agent Developers

Building agents that act on the live web

##### RAG & Search Engineers

Keeping indexes and vector stores fresh

##### E-commerce & Pricing Teams

Watching competitor catalogs, prices, and availability

##### Compliance & Legal Teams

Monitoring terms of service, policies, and guidance

##### SEO & Content Teams

Tracking competitor publishing and site structure

##### Sales & RevOps

Surfacing buying signals from account websites

### Ship an agent that actually knows things.
