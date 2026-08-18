# Investment Memo: Gauge

**Batch:** S24 | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 6

---

## 1. Industry Reality and Underlying Pain

Search engine optimization is being disrupted by AI search. When users ask ChatGPT, Gemini, Perplexity, or Google AI Overviews for software recommendations, the AI constructs synthesized answers mentioning three to five brands -- selected not by auction mechanics but by training data, retrieval weighting, and citation signals. A brand invisible in AI-generated answers loses pipeline it cannot see, measure, or attribute.

Marketers have no instrumentation for this channel. Search Console shows which queries drove clicks; GA4 shows post-click behavior. No native tool reveals which prompts are mentioning your brand inside ChatGPT, with what sentiment, in what competitive context, or whether that mention produced a conversion. The data is structurally inaccessible without a third-party intermediary querying models at scale.

A secondary pain is agentic software development. Coding agents (Claude Code, Cursor, OpenAI Codex) autonomously select libraries, SDKs, and APIs. Developer-facing companies have no visibility into whether their product is being recommended by these agents, whether implementations deviate from official docs, or why a competitor SDK was preferred. No prior analytics tool was built for this surface.

---

## 2. Why This Problem Deserves a Company Now

Three timing factors converge in 2024-2026. First, AI search adoption crossed a marketing relevance threshold -- ChatGPT has hundreds of millions of monthly actives, Google AI Overviews appear in the majority of informational searches. Early adopters (Braintrust, PostHog, Vellum, LedgerUp, Sanctum) report visibility improvements of 5x to 41x from content optimized for AI citation.

Second, no incumbent has a defensible position. Traditional SEO platforms (Semrush, Ahrefs, Moz) were not architected to query LLMs, parse generated responses, attribute citations, or recommend content based on AI citation mechanics. They are adding GEO features from a design debt disadvantage.

Third, ChatGPT introduced in-chat advertising in late 2024, creating a paid media dimension with no native competitive intelligence tooling -- a direct wedge for Gauge.

---

## 3. What Customers Did Before

Before Gauge: (1) Manual prompt testing -- marketers periodically queried ChatGPT and screenshotted results with no trending or causal connection to content changes. (2) Inferring from referral traffic -- teams noticed chatgpt.com traffic in GA4 but could not identify which prompts drove visits. (3) Generic AI writing tools -- used without grounding in what AI platforms actually cite in a specific competitive category. (4) Traditional SEO proxies -- Semrush and Ahrefs rankings applied speculatively to AI visibility, missing the structural differences between how search engines and LLMs surface content.

---

## 4. Product Mechanics

Gauge operates as a closed-loop intelligence and execution platform across four integrated layers.

**Prompt Tracking:** Hundreds of prompts per customer run daily across ChatGPT, Gemini, Perplexity, Claude, Copilot, and Google AI Overviews. Two core metrics: mention rate (brand appears in response) and citation rate (brand domain cited as source). Trends over time; benchmarks against competitors. Both category-discovery queries and branded queries are tracked.

**Action Center:** Scores every visibility gap and surfaces ranked action cards with supporting evidence (topic visibility, tracked prompts, monthly AI answers, keyword volume, competitor sources winning the space). Users accept or dismiss; accepted actions become tasks. Post-execution impact is measured against projected impact -- creating an attribution loop, not just a to-do list.

**Content Engine:** AI-assisted workflow from brief to draft to publication. Identifies which content structures AI platforms reward, writes drafts, supports review, and publishes to Webflow, Framer, Sanity, or via GitHub PR. Tracks whether published content improves citation rates.

**Ask Gauge and ChatGPT Ads:** Conversational interface grounded in live data (GA4, GSC, DataForSEO, prompt tracking) for ad-hoc queries and prioritized recommendations. A parallel module tracks competitor ad placements inside ChatGPT, maps them to triggering prompts, and overlays customer OpenAI Ads API data for campaign optimization. Also available as a Slack bot and MCP server.

**Agent-Led Growth Module:** Instruments coding agent sessions by tracing tool calls and web requests to identify how agents evaluate and select products, why they favor certain SDKs, and where generated implementations deviate from documentation.

---

## 5. Key Wedge and Differentiation

The primary wedge is daily at-scale prompt execution combined with an execution layer that closes the action loop. Most emerging GEO tools stop at analytics -- they show the visibility gap but leave remediation to the customer. Gauge converts insight into executed output and measures the result, structurally closer to a performance marketing tool than an analytics tool.

The secondary wedge is ChatGPT Ads intelligence. No other tool offers competitive intelligence on AI-native ad placements at the prompt-attribution level.

The most defensible potential wedge is agent-led growth analytics. No prior SEO or GEO platform was built to instrument agentic reasoning sessions. If coding agents become the primary procurement path for developer tools, the company owning the measurement and optimization layer occupies a highly strategic position.

Named customers with public case studies (PostHog, Braintrust, Vellum, Sanctum, LedgerUp, Eco, Standard Metrics) validate both the measurement methodology and reproducibility of outcomes.

---

## 6. Customer Profile

Immediate buyer: growth marketer, head of marketing, or content lead at a B2B SaaS company in developer tools, fintech, legal tech, or any category where buyers use AI search to shortlist vendors. Company profile: Series A to Series C, 20-500 employees, existing content marketing and SEO investment. They have a GA4/GSC/Semrush stack and understand organic acquisition -- Gauge layers on top of that mental model.

The agent-led growth module specifically targets developer-facing companies, including open-source projects with commercial tiers driven by developer recommendation.

Champions are ICs (growth marketers, content managers); purchase authority sits at VP Marketing or CMO. Enterprise contracts may involve legal/IT review for data integrations.

---

## 7. Business Model and Pricing

SaaS subscription with freemium entry. Three tiers: Free (limited prompt volume, basic tracking, single user); Pro (higher volume, up to 5 team seats, API access, Jira/Linear/Slack integrations, custom rules); Enterprise (unlimited scanning, on-prem/private cloud, SSO/SAML with SCIM, dedicated account management, audit logs). Revenue scales with prompt volume, LLMs covered, brands tracked, and seat count. The content engine and agent-led growth modules likely represent premium add-ons.

The economic logic is compelling: a tool that demonstrably attributes pipeline to AI visibility improvements competes on ROI against content agencies, SEO retainers, and paid search -- all far more expensive than SaaS tooling.

---

## 8. Competitive Landscape

GEO/AEO tooling is early and fragmented. Semrush and Ahrefs have distribution but face design debt retrofitting LLM query capabilities. BrightEdge and Conductor have enterprise relationships but the same structural limitation. Point solutions (Profound, Otterly, Peec.ai, Rankscale) offer monitoring without the execution or agent-growth layers. Generic AI writing tools (Jasper, Copy.ai) lack visibility measurement entirely. No competitor offers ChatGPT Ads competitive intelligence at prompt-attribution level or coding agent instrumentation.

The strategic risk: OpenAI, Google, or Anthropic could build native analytics into their ad platforms, constraining the moat. This ceiling-on-moat question needs explicit founder response.

---

## 9. Expansion Path

1. Deepen measurement: more LLMs, more prompt categories, attributed conversion data -- toward system of record for AI-sourced pipeline.
2. Scale execution: Content Engine and Action Center evolve from analytics add-on to core content operations platform as AI citation becomes a primary acquisition channel.
3. Agent-led growth as standalone product: instrumentation for coding agent sessions sold separately to developer-facing companies.
4. AI advertising intelligence: as ChatGPT Ads and Perplexity Ads scale, competitive intelligence in AI-native advertising becomes a category.
5. International and vertical expansion: non-English GEO, healthcare/pharma AI visibility, financial services.

---

## 10. What Is Missing from Public Data

No public ARR or MRR data. Prompt execution infrastructure cost and methodology are undisclosed -- LLM API costs at scale could be material. ChatGPT Ads data collection methodology is unexplained and may carry OpenAI terms-of-service risk. Total customer count and churn are not public. Founder bios do not establish deep prior SEO/marketing analytics domain expertise. The agent-led growth module commercial traction versus vision-stage status is unclear.

---

## 11. Founder Interview Questions

1. What is your current ARR, and what does the revenue split look like between your monitoring/analytics tier and your execution/content engine tier -- and which cohort shows better net revenue retention?

2. How do you query LLMs at the scale of hundreds of prompts per day per customer across multiple models without the API cost structure eroding your gross margin, and what does your current infrastructure gross margin look like?

3. The ChatGPT Ads competitive intelligence feature depends on observing ad placements not exposed via public API -- what is your data collection methodology and have you received any legal or platform-policy feedback from OpenAI on this approach?

4. Semrush has significant distribution advantages and is already building GEO features -- what is your specific response to a scenario where Semrush ships AI visibility monitoring with comparable breadth in the next 12 months?

5. The case studies show dramatic percentage improvements in visibility metrics, but gains in a small base can be misleading -- can you share data on how AI visibility improvements have translated into measurable business outcomes (leads, pipeline, revenue) for at least three customers?

6. The agent-led growth module is differentiated -- does it currently have paying customers, what is the pricing model, and who is the buyer inside a developer-tools company?

7. Measurement of AI citations requires defining what counts as a mention -- how do you handle ambiguity (paraphrase without hyperlink, partial brand name matches, negative mentions) and how do customers understand the limitations of your methodology?

8. What is your data retention and privacy posture when connecting to customer GA4, GSC, and CMS accounts -- are you handling PII or commercially sensitive traffic data, and what are your SOC 2 certifications?

9. What is your current CAC and payback period, and what fraction of new customers are coming from inbound versus outbound versus PLG?

10. What is your theory on how this category evolves if major AI platforms build first-party analytics dashboards for brand visibility in generated answers -- and what is the durable moat you are building that survives that scenario?
