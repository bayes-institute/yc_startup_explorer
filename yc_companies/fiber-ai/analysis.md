# Investment Memo: Fiber AI

**Prepared by:** VC Analyst
**Date:** August 2026
**Batch:** YC S23
**Stage:** Seed / Series A

---

## 1. Executive Summary

Fiber AI is a B2B data API company providing real-time access to 40M+ companies, 850M+ people, and 30M+ job listings -- positioned as 10x cheaper than incumbent data providers (People Data Labs, Cognism, CoreSignal) and 4x cheaper than enrichment tools (Clay, Apollo, ZoomInfo). Founded 2023, YC S23, NYC, 8 people. APIs live for 3+ years. Enterprise clients include HubSpot, Ramp, Docusign, and Agent AI. $1M+ ARR confirmed via Elastic case study (August 2025). Founders are two Harvard/Cornell bestselling tech authors and former Google/Microsoft PMs. The central questions: can Fiber build a durable pricing moat as the data market commoditizes, and does the 8-person team have the depth to execute at enterprise scale?

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Fiber AI |
| Founded | 2023 |
| Batch | YC S23 |
| HQ | New York City, NY |
| Team Size | 8 |
| Website | fiber.ai/apis |
| Sectors | B2B Data, SaaS, AI Sales/Recruiting Infrastructure |

Fiber AI aggregates B2B company, people, and jobs data from 100+ sources (LinkedIn, Crunchbase, BuiltWith, SemRush, and others), normalizes and refreshes it at high frequency, and exposes it via REST API and webhooks. Core value proposition: price (dramatically below incumbents), data freshness (companies every 2-3 weeks, jobs every 2-3 days, people every 1-2 months), and novel endpoint capabilities competitors do not offer.

---

## 3. Problem & Market Opportunity

AI-powered GTM tools (AI SDRs, AI recruiting platforms, marketing automation, ABM tools) are proliferating rapidly, but all need a reliable, affordable, and fresh data layer. Existing providers (ZoomInfo, Apollo, Clay, PDL) are expensive, stale, and lack API flexibility. Companies building AI-native sales and recruiting products are either overpaying incumbents or building patchwork solutions from multiple lower-quality sources.

**Market opportunity:**
- Global B2B data market: ~$3-5B annually, growing 15-20% CAGR, driven by AI sales tools, outbound automation, and revenue intelligence.
- Every new AI SDR/BDR tool (Artisan, 11x, Amplemarket, Regie AI) is a potential Fiber customer -- a rising tide dynamic.
- Jobs data (30M+ listings updated every 2-3 days) is uniquely differentiated: hiring signals are among the highest-quality GTM intent signals available.
- 0% email bounce guarantee (instant refund) is a meaningful commercial differentiator -- email deliverability is a real operational pain point, and no competitor has matched this commitment publicly.

---

## 4. Solution & Product

**Core API Products:**
1. **Bulk API Search:** Advanced search across 40M+ companies, 850M+ people, 30M+ jobs with granular filtering. 10x cheaper than People Data Labs, Crustdata, Cognism.
2. **Contact Enrichment APIs:** Verified emails (4x cheaper than Clay/Apollo/ZoomInfo) and verified phones. 0% bounce guarantee with instant refund.
3. **Reverse Email Lookup:** Email-to-person API. Novel endpoint not available on PDL, Cognism, or Crustdata. Useful for inbound lead enrichment and CRM data hygiene.
4. **Real-Time LinkedIn Data:** Live LinkedIn company and people profiles via API -- programmatic access enabling real-time enrichment without manual exports.
5. **Partial/Incomplete Search:** Search with incomplete information -- useful for AI agents with partial context from emails, conversations, or documents.
6. **AI Agent Prospect List Building:** Endpoint for AI agents to build comprehensive prospect lists autonomously from 100+ data sources.
7. **Webhooks & Change Tracking:** Track changes on companies and people (job changes, funding events, headcount shifts). Enables event-driven outreach workflows.

**Data Freshness:** Companies: 2-3 weeks. Jobs: 2-3 days. People: 1-2 months. Stale data is the top complaint about incumbents; job change notifications are among the highest-converting outbound triggers.

---

## 5. Business Model & Unit Economics

**Revenue Model:** API usage-based pricing (per-lookup, per-enrichment, per-search); bulk API search subscriptions (uncapped search tiers); enterprise agreements for high-volume clients.

**Evidence of Economics:**
- $1M+ ARR (Elastic case study, August 2025)
- Enterprise clients: HubSpot, Ramp, Docusign, Agent AI, Flatfile, Karat, Centralize, Fonzi
- 100s of enterprises and startups served

**Unit Economics:** Data API businesses have attractive gross margins when the underlying data is aggregated and the pipeline is automated. The 0% bounce guarantee is a meaningful cost commitment -- if bounce rates are higher than priced-in, refunds could erode margins. At 8 people and $1M+ ARR, revenue per employee is approximately $125K+ -- efficient but with significant growth headroom.

---

## 6. Traction & Metrics

- **$1M+ ARR** (confirmed via Elastic case study, August 2025)
- **APIs live for 3+ years** (since 2023 -- operational stability signal)
- **100s of enterprises and startups** served
- **Named enterprise clients:** HubSpot, Ramp, Docusign, Agent AI, Flatfile, Karat, Centralize, Fonzi
- **4 YC product launches** (tracking, bulk search, verified contacts, outbound automation)
- **Forbes 30 Under 30** Marketing & Advertising 2024 (Adi Agashe)
- **Elastic partnership** (case study published August 2025)

**Key gaps:** Exact ARR, MRR growth rate, net revenue retention, customer churn, gross margin by product line, API call volume, number of active API customers.

---

## 7. Team

**Adi Agashe -- CEO & Co-Founder:** Cornell CS (Rawlings Scholar, top 1.5%). Three-time global bestselling tech author ("Swipe to Unlock," "Bubble or Revolution?," "PM's Sacred Seven") -- translated into 11 languages. Built a profitable 7-figure e-commerce business. Five years as PM at Microsoft (Azure hybrid revenue). Forbes 30 Under 30 Marketing & Advertising 2024.

**Neel Mehta -- CTO & Co-Founder:** Harvard CS (John Harvard Scholar, top 5%). Former APM then PM at Google. Co-authored the same bestselling books. Built the same 7-figure e-commerce business alongside Adi.

**Assessment:** Unusually polished founding team for a data API startup. The co-author dynamic signals deep collaboration history. Adi's product/commercial orientation (Microsoft PM, e-commerce, book distribution) pairs well with Neel's technical depth (Harvard CS, Google PM). Lean and efficient at $1M+ ARR with 8 people. Risk: does the founding team's background translate into the B2B enterprise account management motion needed to reach $10M+ ARR?

**YC Partner:** Harj Taggar

---

## 8. Competitive Landscape

| Competitor | Coverage | Price vs. Fiber | Key Weakness |
|---|---|---|---|
| People Data Labs | 800M+ people | 10x more expensive | Less fresh; no jobs at Fiber's cadence |
| ZoomInfo | 100M+ contacts | 4x more expensive | Stale data reputation; email deliverability issues |
| Apollo.io | 275M+ contacts | 2-4x more expensive | Email deliverability issues; less API-first |
| Clay | Enrichment platform | 4x more expensive | Enrichment tool vs. infrastructure API |
| Cognism | EU-focused | 10x more expensive | Limited US coverage at Fiber's freshness |
| Crustdata | API-first | 2-5x more expensive | Less coverage; no bounce guarantee |

Fiber's strongest claims are price and freshness. The 0% bounce guarantee is a hard-to-match commitment that creates trust with enterprise buyers burned by deliverability issues. Novel endpoints (reverse email lookup, real-time LinkedIn, AI agent prospect lists) provide product differentiation beyond pure price competition.

---

## 9. Investment Thesis

Fiber AI is building the data infrastructure layer for the AI GTM wave. As AI SDRs, AI recruiters, and AI marketing agents proliferate, every one of them needs a reliable, affordable, and fresh B2B data feed. The incumbents (ZoomInfo, PDL, Apollo) are expensive and slow; newer aggregators have data quality issues. Fiber attacks this gap with a price-and-freshness wedge backed by novel API capabilities that incumbents have not bothered to build.

The 0% bounce guarantee is a particularly smart commercial move -- it shifts risk onto Fiber and signals confidence in data quality in a way no competitor has matched. If the economics work (real bounce rates significantly below the guaranteed threshold), this becomes a durable trust and switching-cost mechanism.

Broader tailwind: every new AI sales tool, AI recruiting platform, and GTM automation startup is a potential API customer. Fiber can grow revenue by growing the number of these downstream tools, not just by winning share from incumbent buyers. This is a rising-tide market dynamic.

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Data quality / accuracy at claimed scale | High | Rigorous diligence on actual email bounce rates, phone connect rates, data match accuracy; request sample datasets |
| LinkedIn scraping legal/ToS risk | High | Real-time LinkedIn data is subject to LinkedIn's ToS; potential legal action requires legal diligence |
| Commoditization of B2B data APIs | High | Freshness infrastructure and novel endpoints are differentiators; must continuously ship new capabilities |
| Pricing pressure as data markets mature | Medium | Lock in enterprise contracts with volume commitments; build switching costs via webhook integrations |
| Gross margin compression at scale | Medium | Diligence required on underlying data costs and bounce refund rates |
| 8-person team may lack enterprise sales depth | Medium | Hire enterprise AEs and customer success before or alongside fundraise |
| Dependence on third-party data sources | Medium | If upstream providers restrict access, data freshness advantage erodes |

---

## 11. Recommendation

**Strong Interest -- Move to Term Sheet Discussion**

Fiber AI has the hallmarks of a capital-efficient, product-led B2B API business operating in a structurally growing market. $1M+ ARR with 8 people, 100s of enterprise clients including Ramp and Docusign, and 3+ years of API stability is a credible foundation. The pricing strategy (10x cheaper on bulk data, 4x cheaper on enrichment, 0% bounce guarantee) is both commercially aggressive and potentially margin-supportive if data costs are well-managed.

The go-forward narrative is compelling: every AI sales and recruiting tool is a potential Fiber customer, and that market is expanding rapidly. The novel endpoints position Fiber as a forward-looking infrastructure provider, not just a cheaper version of an existing commodity.

Critical diligence items: gross margin by product line, MRR growth chart, bounce rate data vs. guarantee, LinkedIn data acquisition method and legal posture, and net revenue retention by cohort.

**Suggested next step:** Two-hour deep dive with both founders on data sourcing, gross margin, and enterprise contract structure.

---

## 12. Founder Questions

1. What is your current MRR, and what has been the month-over-month growth rate over the last 6 months?
2. What is your gross margin by product line (bulk search, email enrichment, phone enrichment, LinkedIn data)? How does the 0% bounce guarantee affect margin in practice -- what is the actual email bounce rate across your customer base?
3. How do you source real-time LinkedIn data? What is your legal posture on LinkedIn ToS compliance, and have you received any cease-and-desist notices?
4. What is your net revenue retention? Are existing customers expanding their API usage month over month?
5. What are your underlying data costs as a percentage of revenue? Which data sources are you most dependent on, and what happens if one restricts access?
6. How do HubSpot, Ramp, and Docusign use Fiber specifically? Are they API integration partners or direct buyers for internal GTM workflows?
7. You mention 100s of enterprises -- what is the breakdown between enterprise (more than $5K/month) and long-tail self-serve customers? What is the ACV for your top 10 customers?
8. What novel endpoints are you planning to launch in the next 12 months? How do you prioritize feature development with an 8-person team?
9. Who are the first sales/GTM hires you plan to make? How are you currently closing enterprise deals?
10. What is your long-term moat thesis -- in 3 years, why will a customer choose Fiber over a well-capitalized competitor that matches your price and freshness?
