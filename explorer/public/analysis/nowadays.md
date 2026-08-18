# Nowadays — Investment Memo

**Batch:** S23 | **Stage:** Seed | **Sector:** AI, B2B SaaS, Corporate Travel and Events
**Location:** San Francisco, CA | **Team Size:** 9 | **YC Partner:** Jared Friedman

---

## 1. Company Overview

Nowadays is an AI-native platform for corporate meetings and events management. Unlike legacy platforms that have bolted AI features onto decades-old infrastructure, Nowadays was architected from the ground up to let AI do the actual work of event planning, not just assist human planners. The platform emails and calls venues, negotiates rates in 22 languages, parses complex hotel proposals into standardized comparisons, and surfaces unmanaged meeting spend across an organization. Clients include Google, Airbnb, BlackRock, Anthropic, Pylon, and Mintlify.

---

## 2. Problem

Corporate meetings and events management is a multi-hundred-billion-dollar category characterized by manual, error-prone, and inefficient processes:

- **Fragmented and manual sourcing.** Event planners spend hours emailing and calling venues, gathering proposals in incompatible formats, and manually comparing rates. A single large event can require outreach to 20-50 venues.
- **Opaque and variable pricing.** Hotel and venue rates are negotiated, not listed. Most organizations lack the leverage, time, or data to negotiate optimally, particularly for smaller or more frequent meetings.
- **Unmanaged spend.** A significant fraction of corporate meeting spend bypasses official procurement channels entirely, making it invisible to finance and compliance teams. Analysts estimate 30-60% of meeting spend is unmanaged.
- **Legacy platform rigidity.** Cvent, the dominant incumbent, was built in 1999 and has accumulated two decades of technical debt. Its AI capabilities are retrofits onto an enterprise workflow system designed for a world before LLMs.
- **Multilingual complexity.** Global companies host events in non-English markets where venue negotiations require fluency in local language and business customs, a capability most corporate travel teams lack.

---

## 3. Solution

Nowadays replaces the human-intensive event sourcing workflow with an AI-native stack:

- **AI-driven venue outreach:** The system autonomously emails and calls venues on behalf of planners, eliminating the most time-consuming part of event sourcing.
- **Multilingual negotiation:** Negotiates rates in 22 languages, enabling global companies to apply consistent procurement discipline regardless of event location.
- **Proposal parsing:** Converts 50-page hotel proposal documents into clean, apples-to-apples comparisons, a task that typically requires hours of analyst time.
- **Spend visibility:** Surfaces unmanaged meeting spend across the organization by integrating with corporate spend data sources, enabling finance teams to see and control a category that was previously opaque.
- **End-to-end workflow:** From planning one annual company kickoff to running thousands of meetings per year, the platform handles the full lifecycle from venue discovery through negotiation and booking.

The key architectural insight is that this is not an AI assistant that helps humans do the work; it is an AI agent that does the work itself. This distinction is the core competitive claim against both legacy platforms and AI-augmented alternatives.

---

## 4. Market Opportunity

- **Corporate meetings and events market:** Estimated at $500B+ globally (GBTA data), with the managed portion representing the immediately addressable segment.
- **Unmanaged meeting spend recovery:** A significant fraction of the TAM is currently invisible to procurement systems. The opportunity to manage the unmanaged is itself a large, high-margin value proposition.
- **Corporate travel technology market:** $9-12B in software/platform spend annually, growing as companies demand better visibility into travel and event budgets.
- **Venue negotiation as a service:** Historically delivered by TMCs (Travel Management Companies) with 5-15% commission models, a fee structure that Nowadays can undercut with software margin economics.

Secular tailwinds include the post-COVID return to in-person events (conferences, offsites, team retreats) and increasing corporate procurement scrutiny on meeting spend following cost-cutting cycles. The PhocusWire recognition as a Hot 25 Travel Startup for 2026 and the BTS America Innovation Faceoff win validate market positioning.

---

## 5. Business Model

Likely SaaS subscription with potential transaction or commission layer on negotiated savings. Two monetizable angles:

1. **Platform subscription:** Companies pay to access the AI-native planning and sourcing platform, replacing Cvent or similar tools.
2. **Negotiated savings share or transaction fee:** The platform can capture a portion of savings generated through AI negotiation, a value-based pricing model aligned with customer ROI.

The presence of enterprise clients like Google, Airbnb, and BlackRock suggests the platform is sold at the enterprise level with meaningful ACV. The $2M raised (December 2024) is consistent with a seed stage focused on proving unit economics before scaling GTM.

---

## 6. Competitive Landscape

| Competitor | Positioning | Nowadays Differentiation |
|---|---|---|
| Cvent | Legacy enterprise event management | Built from scratch for AI era; Cvent is constrained by 1999 architecture |
| Tripactions/Navan | Business travel + meetings | Broader travel scope but meetings is adjacent to core product; less AI-native |
| Splash | Event marketing platform | Front-end focused; not an operational sourcing/negotiation platform |
| American Express Global Business Travel | TMC with event services | Human-delivered service model; Nowadays provides software margin economics |
| Bizly | AI meeting room booking | Narrower scope (room booking vs. full venue sourcing and negotiation) |

The competitive positioning against Cvent is particularly strong: Cvent technical debt makes a ground-up rebuild infeasible, and its enterprise sales motion is slow. Nowadays can win on speed and AI capability while Cvent is constrained by legacy architecture.

---

## 7. Team

**Anna Sun (CEO):** MIT Computer Science graduate with engineering and PM roles at Datadog, DoorDash, and Amazon. A technically grounded CEO with direct experience in enterprise software and marketplace dynamics, both highly relevant to corporate event management.

**Amy Yan (COO):** Former strategy and operations roles at Google, Meta, and McKinsey and Company. A complementary profile covering enterprise GTM, operations scaling, and consulting-derived industry relationships.

**Assessment:** An exceptionally well-matched founding pair. Anna brings technical credibility to build a reliable AI-native platform; Amy brings enterprise relationships and operational discipline to navigate Fortune 500 procurement. The MIT/McKinsey/Google/Meta/Amazon/Datadog pedigree opens doors in the exact buyer community they are targeting. Google, Airbnb, and BlackRock as early customers validate the network.

---

## 8. Traction

- **Named enterprise customers:** Google, Airbnb, BlackRock, Anthropic, Pylon, Mintlify, a strong proof-of-concept set spanning tech, finance, and high-growth companies.
- **$2M raised** (December 2024), demonstrating investor confidence post-YC.
- **Awards:** BTS America Innovation Faceoff winner (October 2025), validating industry credibility.
- **Media recognition:** PhocusWire Hot 25 Travel Startups 2026, Rippling founder spotlight.
- **6 active job postings** at time of analysis, the largest of any company in this memo set, suggesting active growth investment.
- Scale claims: Some customers run thousands of meetings annually through the platform.

Specific revenue figures are not publicly disclosed, but the enterprise customer roster and active hiring signal meaningful traction for a 9-person team.

---

## 9. Risks

1. **Venue relationship complexity.** AI-driven negotiation requires that venues engage with automated outreach. Some large hotel brands and venues may resist or deprioritize AI-sourced RFPs, creating friction that degrades the product core value proposition.
2. **Incumbent integration depth.** Cvent has 30+ years of venue data, supplier relationships, and enterprise workflow integrations (SAP Concur, etc.). These data moats are difficult to replicate quickly.
3. **Enterprise procurement cycles.** Displacing a tool like Cvent requires IT security reviews, procurement approvals, and multi-stakeholder change management, elongating the sales cycle.
4. **AI reliability in high-stakes negotiations.** A hallucinated rate or AI-generated miscommunication during venue negotiation could create legal or reputational liability. Enterprise buyers will scrutinize error rates carefully.
5. **Category education burden.** Many enterprise event teams have not yet considered that AI can replace their sourcing workflow. Changing buyer mental models alongside selling software is a dual GTM investment.
6. **Thin team for enterprise sales.** 9 people serving Google and BlackRock implies significant customer success burden; scaling without customer churn requires careful headcount planning.

---

## 10. Investment Thesis

Nowadays has identified a large, under-digitized market (corporate events), identified the incumbent structural weakness (Cvent legacy architecture), and built an AI-native alternative at exactly the right moment in the AI adoption cycle. The enterprise customer roster is disproportionately impressive for a 9-person S23 company. Google and BlackRock as paying customers at seed stage is a strong signal of genuine product-market fit.

The founding team pedigree (MIT, McKinsey, Google, Meta, Amazon, Datadog) gives them credibility and warm intros into the exact buyer profile they are targeting. The multilingual negotiation capability creates durable differentiation that is difficult for pure software competitors to replicate.

The critical question at the next funding stage is whether the platform can scale from working with the best companies to managing all meeting spend for the enterprise. That requires deeper integration with corporate travel programs, expense management systems, and T&E policy engines.

---

## 11. Recommendation

**Strong Interest — Proceed to Full Diligence**

This is the most de-risked company in this group: real enterprise customers, a credible founding team, media validation, and a clear incumbent to displace. Key diligence: (1) revenue and net revenue retention, (2) how venue engagement with AI outreach actually works in practice, (3) Cvent displacement rate in competitive deals, (4) product roadmap to expand beyond sourcing into full event lifecycle management.

---

## 10 Founder Questions

1. What is your current ARR and MoM growth rate? What is the average ACV for an enterprise customer like Google or BlackRock?
2. How do venues respond to AI-driven outreach and negotiation? Are there categories of venues or markets where the model breaks down?
3. What is the typical displacement story: are you replacing Cvent, replacing manual spreadsheets, or capturing net-new use cases that were not managed before?
4. What does net revenue retention look like for customers in their second year on the platform?
5. What is the ROI narrative for the customer? How much do customers actually save in time and money, and do you have documented case studies?
6. You mention surfacing unmanaged meeting spend. What data integrations does this require, and how do enterprise IT and procurement teams respond to that request?
7. What does the AI negotiation failure rate look like in practice? How often does the AI produce an error or suboptimal outcome, and what is the human fallback?
8. How do you handle multilingual markets where model quality degrades? Are there languages among the 22 where the product is materially weaker?
9. With 9 people and enterprise customers like Google, how are you managing customer success without burning out the team?
10. What would you build next with a $10M Series A? Where does the product go beyond sourcing and negotiation?
