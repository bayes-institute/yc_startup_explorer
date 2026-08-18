# Investment Memo: CodeCanary

**Date:** August 2026
**Batch:** YC S22 | **Stage:** Seed | **Sector:** AI, B2B SaaS, Developer Tools, QA | **Location:** San Francisco, CA

---

## 1. Executive Summary

CodeCanary is an agentic QA platform that uses browser-based AI agents to find UI/UX bugs in web applications, generating human-reviewed bug reports with suggested fixes formatted for direct use in coding agents like Claude Code or Codex. The company runs daily automated QA sessions on a customer's live product, behaving like a real power user, and alerts engineering teams to bugs that unit tests and Playwright scripts systematically miss. Pricing starts at USD 99 per month with a clear tiered model. The company was formerly known as Atonomo (and before that, Bunting Labs and Mundi) and landed on its current agentic QA positioning in early 2026. The team brings strong technical credentials (MIT physics and AI, Node.js core team, IBM, Minio) and a product that addresses a real and growing problem: the QA gap created by AI-accelerated code generation. The pivot history and small team size are the primary risks.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | CodeCanary (formerly Atonomo, Bunting Labs) |
| Website | codecanary.ai |
| Founded | 2022 |
| Batch | YC S22 |
| Team Size | 2 |
| HQ | San Francisco, CA |
| Seed Round | Announced January 2026 |

CodeCanary rebranded from Atonomo in March 2026, signaling a clean break from its geospatial data pipeline past (Bunting Labs / Mundi). The current product is purpose-built for web application QA using browser AI agents. The company integrates with Statsig for product analytics and supports bug notifications via email or Slack.

---

## 3. Problem

AI-assisted coding tools (GitHub Copilot, Cursor, Claude Code, Codex) have dramatically accelerated code output velocity. Engineering teams are shipping dramatically more code than before. But QA infrastructure has not kept pace. The dominant QA approaches each fail to catch a specific class of bugs:

- **Unit tests** check discrete function behavior, not holistic user experience.
- **Playwright scripts** are deterministic and brittle -- they test the flows developers anticipated, not the flows real users actually take.
- **Manual QA** is expensive, slow, and cannot scale to daily regression testing.

The result is that bugs discovered by users -- tooltips that do not work, copy that undermines trust, multi-tab interactions that break, deep power-user flows that fail -- slip through every existing layer. In an era of high code velocity, this QA gap is widening, not closing.

---

## 4. Solution

CodeCanary trains browser AI agents to behave like real, sophisticated users. Key capabilities:

- **UI/UX understanding:** Tests hover states, tooltips, and user affordances; identifies likely causes of conversion dropoff; trained on thousands of computer use agent trajectories.
- **Site-wide textual analysis:** Spots inconsistencies, trust-undermining copy, and clarity gaps across the entire site.
- **Deep power-user interaction:** Executes hundreds of browser actions in sequence, including multi-tab sessions, file uploads, copy/paste, and complex user journeys that unit tests never reach.
- **Human-reviewed output:** Every bug report is reviewed by a CodeCanary engineer before delivery, maintaining signal quality.
- **Coding-agent-ready format:** Reports include screenshots, URLs, full descriptions, and suggested fixes formatted for direct use in Claude Code, Codex, or any coding agent.

Onboarding requires no code changes, no CI/CD integration, and no PII access. Agents register as standard users and test live applications as any external user would.

---

## 5. Market Opportunity

The software testing and QA market is large and growing:

- Global software testing market: estimated at USD 50B+ in 2024, growing at 7-9% annually.
- The sub-segment of AI-driven QA tools is nascent but accelerating rapidly given the coding AI tailwind.
- The addressable customer base is any company with a web application shipping code regularly -- tens of thousands of SaaS companies and startups.

The most compelling market dynamic is the AI coding tailwind: every team using Cursor, Copilot, or Claude Code is generating more code faster, directly increasing demand for automated regression testing. CodeCanary is riding this wave rather than fighting it.


---

## 6. Business Model

CodeCanary operates a transparent, tiered SaaS pricing model:

| Tier | Price | Tokens | Features |
|---|---|---|---|
| Startup | USD 99 per month | 50M QA tokens per month | Human-reviewed reports, email and Slack notifications |
| Scale | USD 249 per month | 150M QA tokens per month | Everything in Startup plus invoice billing and webhook reports |
| Enterprise | Custom | Custom | Custom volume and integration depth |

The token-based model aligns pricing with usage intensity. The Startup tier targets small teams explicitly (sub-USD 2M raised), creating a natural land-and-expand motion as companies grow to Scale and beyond. The human-review layer is a quality guarantee that differentiates from fully automated competitors.

---

## 7. Traction and Metrics

Seed round announced January 2026. Product Hunt launch in April 2026. Fondo START feature in April 2026 (co-founder interview with Fondo CEO). Statsig integration shipped February 2026. Active blog publication through April 2026 signals a live product and engaged team. The team documented fixing an onboarding bug in their own product using CodeCanary, demonstrating compelling dogfooding. Customer count and ARR are not disclosed. The pivot timeline and January 2026 seed announcement suggest commercial traction on the current product is relatively recent. The pipeline of integrations and publications indicates active market development.

---

## 8. Competitive Landscape

| Competitor | Approach | Weakness vs. CodeCanary |
|---|---|---|
| Playwright / Selenium | Script-based E2E testing | Deterministic; cannot find unanticipated failure modes |
| Testim / Mabl | AI-assisted test automation | Still script-driven; not agentic exploration |
| QA Wolf | Manual QA outsourcing | Human-in-the-loop but expensive; not agent-based |
| Reflect | No-code test recording | User-defined flows; cannot discover new failure modes |
| Applitools | Visual regression testing | Screenshot comparison; not behavioral understanding |
| Devin / SWE-agent | Coding agents with QA | General-purpose; not specialized for UX/bug discovery |

The strongest differentiation is the agent-explores-like-a-user approach combined with human review. The closest competitive threat is that general-purpose coding agents develop their own QA exploration capabilities.


---

## 9. Team

**Brendan Ashworth -- Co-Founder.** Physics and AI at MIT (Class of 2022). Former software engineer at IBM, Minio (open-source object storage), and contributed to the Node.js core team. This is an unusually strong open-source and systems engineering background for a QA startup, signaling deep understanding of how software breaks at the infrastructure level. Primary technical author on the CodeCanary blog.

**Michael Egan -- Co-Founder.** Focused on product and go-to-market. Featured in the Fondo START interview. Product Hunt launch organizer. Handles commercial and product marketing.

**Assessment:** The founding team is well-balanced between technical depth (Ashworth) and commercial execution (Egan). Ashworth's Node.js core background is distinctive -- he has concrete understanding of runtime behavior and edge cases that informs how bugs manifest in web applications. The pivot history is a concern, but the current product is the most technically coherent of any iteration.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Four pivots over four years | High | Current product is technically differentiated and market-timed |
| Coding agents developing QA capabilities natively | Medium | Specialized training and human review create defensible quality moat |
| Human-review bottleneck does not scale | High | Must develop AI-assisted review to preserve margins at scale |
| Low price point limits ARR ceiling | Medium | Tiered model and enterprise expansion address this |
| Developer tool customer acquisition is expensive | Medium | Product Hunt, Statsig partnership, and blog SEO are low-cost channels |

---

## 11. Investment Recommendation

**Verdict: Conditional Interest -- Right Timing, Needs Traction Validation**

CodeCanary is building on the right thesis at the right moment. AI coding tools are creating a QA gap in real-time, and agentic browser testing is a genuinely novel solution. The pricing model is accessible and transparent. The team has genuine technical depth. The human-review quality layer creates defensibility against fully-automated competitors.

The concerns are the pivot history and the uncertainty around current ARR and customer count. A company in its current configuration is at the earliest stage of commercial validation on this specific product. The investment thesis depends heavily on whether the current positioning is generating meaningful customer momentum.

**Recommended action:** Request ARR, customer count, and month-over-month growth metrics for the CodeCanary product specifically since the January 2026 launch. Speak to 2-3 current customers. If early commercial metrics show week-over-week growth and strong retention, invest at seed terms. Market timing is unusually favorable.

---

## Founder Questions

1. How many paying customers does CodeCanary have today, and what is your current MRR? What is the split between the Startup and Scale tiers?

2. What is your month-over-month growth rate since the January 2026 seed announcement? How much came from the Product Hunt launch, and what is the organic growth rate underneath?

3. What does the human-review step look like operationally? Who reviews the bug reports, how long does a review take, and how does this scale as you grow?

4. How do you think about the risk that coding agents (Claude Code, Codex) eventually develop the ability to run their own QA sessions autonomously? Does that make CodeCanary obsolete or more valuable as a specialist layer?

5. What has been the primary reason customers have churned or not renewed? What is your current monthly churn rate?

6. Why did you pivot from geospatial data pipelines (Bunting Labs to Mundi) to session replays (Atonomo) to agentic QA (CodeCanary)? What did you learn from each iteration that led you to the current positioning?

7. What does 50 million QA tokens per month mean in practical terms? How many test runs, how many pages, and how many bugs found per month does that translate to for a typical customer?

8. Who is your ideal customer profile today -- a 2-10 person startup, a 50-person growth-stage company, or larger? Who has the highest conversion rate and retention?

9. How does the Statsig integration change the product? Does product analytics data make your agents smarter about where to test, and does that create a data flywheel?

10. What does the path from USD 99 per month per customer to USD 5,000 per month look like? What additional product capabilities would justify enterprise pricing?
