# Moots — VC Investment Memo

**Batch:** W22 (Winter 2022)
**Stage:** Post-YC (founded 2021, active)
**Team:** 2 founders
**Location:** New York City, NY
**Website:** https://www.moots.ai
**Category:** B2B SaaS / AI-Powered Event Intelligence / CRM

---

## 1. Industry Reality and Underlying Pain

High-value business events — sector summits, client dinners, advisory retreats, investor gatherings, donor cultivation galas — are not networking opportunities. They are deliberate capital allocation decisions. A Fortune 500 CMO's time at Cannes Lions, a boutique investment bank's annual sector dinner in Park City, a law firm's client retreat — each represents tens of thousands of dollars in event cost with the expectation of generating pipeline, deals, or relationships that justify the spend multiple times over.

The fundamental operational failure is intelligence asymmetry: event organizers invest enormous energy curating a guest list but walk into the room with almost no structured knowledge about who is present, who should meet whom, and what outcomes to engineer. A guest relations team at a 200-person financial services dinner may have done six to seven hours of manual research per banker — LinkedIn, Salesforce, trade press — producing uneven coverage that misses the "middle 60%" of guests where strategic value actually concentrates. Walk-ins are effectively invisible. Post-event follow-up happens in weeks, not hours, by which time conversation warmth has dissipated. The ROI of events is asserted rather than measured.

---

## 2. Why This Problem Deserves a Company Now

Three forces create the current timing. First, data availability: enrichment APIs (LinkedIn, PitchBook, Crunchbase, public filings, social signals) now enable real-time profiling of attendees at a depth that previously required a research analyst — what took six hours manually takes seconds computationally. Second, AI quality threshold crossed: LLM-generated briefings, talking points, and follow-up drafts are now good enough to be actionable without heavy editing. Third, CRM integration maturity: bidirectional syncs with Salesforce and HubSpot allow event relationship data to flow directly into revenue attribution pipelines, making the ROI case to leadership straightforward rather than anecdotal.

Events are a $1T+ global industry. The high-value event segment — corporate hospitality, financial services entertainment, luxury brand activations — commands disproportionate spend per event and disproportionate sensitivity to outcome quality.

---

## 3. What Customers Did Before

Event teams historically assembled guest intelligence through:

- **Manual research:** Associate-level staff spending six-plus hours building individual dossiers from LinkedIn, CRM exports, and trade press for high-priority guests only. The bottom half of the guest list received little to no preparation.
- **Generic event platforms (Eventbrite, Cvent, Hopin):** Registration and logistics management with zero guest intelligence capability. These tools tell you who showed up; they cannot tell you whether they should have met the CEO.
- **CRM exports plus spreadsheets:** Salesforce or HubSpot contact records pulled into Excel, sorted by revenue potential, distributed to account teams with no enrichment, no scoring, and no briefing structure.
- **Static guest lists with name badges:** Physical programs distributed at the door with names and titles — no talking points, no relationship mapping, no real-time walk-in identification.
- **Post-event manual CRM entry and email follow-up:** Business cards photographed and manually entered days later. Follow-up drafted from memory with inconsistent quality and timing.

The case study from Moots' own materials is illustrative: a boutique investment bank reduced pre-event banker research from six-to-seven hours per person to minutes while covering the full guest list rather than just the top 20-30%.

---

## 4. Product Mechanics

The Moots workflow operates in four phases:

**Import and Enrich:** Upload attendee lists (CSV, CRM export, Luma calendar, manual entry). Moots enriches every contact across external intelligence sources — professional background, recent activity signals, relationship context, philanthropic history, social reach (depending on event type). Scale: 200 to 3,500 profiles processed in seconds.

**Score, Brief, and Approve:** Client defines event objectives (deal sourcing, LP cultivation, brand awareness, donor development). AI scores every guest 0-100 against stated objectives with written rationale. Generates approval decks for leadership sign-off. Sends invitations from the platform.

**Connect at the Event:** Team members receive personalized briefing packets (PDF or mobile): who to meet, what to discuss, shared connections. Walk-in intelligence: unknown attendees identified in real time, scored for commercial relevance, routed to the appropriate team member. Introductions engine pairs guests based on complementary objectives.

**Follow Up and Track Outcomes:** Personalized follow-up drafted within hours of event close. Push to CRM (Salesforce, HubSpot) or send directly from Moots. Pipeline attribution tracking across 12-36 month cycles. Guest satisfaction, return intent, and connection quality captured in-app.

Guest-side: a mobile app providing pre-event briefing on who is in the room, curated match suggestions, in-event messaging, and post-event community continuity.

---

## 5. Key Wedge and Differentiation

Moots occupies a category it named: Guest Intelligence. This is not event management (Cvent) or event ticketing (Eventbrite) or networking apps (Lunchclub) — it is the operational intelligence layer that turns a curated room into a measurable revenue input.

Key differentiators: bilateral optimization (Moots explicitly optimizes for both the organizer's outcome and the guest's experience simultaneously); the compounding data advantage (each event adds to a relationship graph — the tenth event is materially smarter than the first); "Out of Office!" as a product-led proof of concept (Moots operates its own invitation-only executive club, applying its own intelligence stack to curated rooms); and walk-in intelligence (real-time identification and routing of unregistered attendees — a capability no legacy event tool offers).

---

## 6. Customer Profile

**Corporate Event Teams:** Fortune 500 brand activation and corporate hospitality teams running Cannes Lions, Art Basel, SXSW, and Davos branded houses. High event budgets, strong ROI accountability pressure.

**Financial Services:** Boutique investment banks (sector summits, client dinners), wealth management firms (client retreats, prospect galas), VC firms (LP events, portfolio dinners), private equity (deal-sourcing events). High relationship ROI sensitivity; 12-36 month conversion cycles.

**PR Agencies and Consulting Firms:** Agencies managing client event programs at scale with centralized platform management.

**Legal and Professional Services:** Law firm client retreats where cross-sell white space and deepened partner relationships translate to expanded engagements over multi-year horizons.

**Nonprofits, Foundations, and Political Organizations:** Donor cultivation galas, fundraiser receptions, political finance committee events.

**Tech Communities:** Recurring events on Luma (founder dinners, community meetups) where the organizer's value proposition depends on curation quality.

---

## 7. Business Model and Pricing

Three-tier model: Starter (solo operators, freelancers, small nonprofits), Growth (PR agencies, boutique banks, VC firms, law firms, community businesses), Enterprise (Fortune 500 brands, global financial institutions, consulting firms, global nonprofits).

Pricing is usage-based, scaled to events volume, contacts database size, and internal process scope. No prices are published; a 20-minute discovery call serves as the qualification and pricing conversation — characteristic of a consultative sales motion with meaningful ACV variation across tiers. The guest app is bundled at every tier, maximizing the data network effect and justifying premium pricing for retention rather than acquisition.

---

## 8. Competitive Landscape

| Category | Competitors | Moots Position |
|---|---|---|
| Event Management | Cvent, Eventbrite, Hopin | Orthogonal — logistics vs. intelligence |
| Networking Apps | Lunchclub, Grip, Brella | Different buyer (enterprise organizer vs. individual attendee) |
| CRM and Sales Intelligence | Salesforce, HubSpot, Clearbit | Moots sits above and feeds these; not competitive |
| Executive Matchmaking | Tiger 21, YPO chapters, Soho House | Offline/physical; no software layer |
| Data Enrichment | ZoomInfo, Apollo.io | Point tools; Moots is the workflow, not the data |

No direct analog exists that combines real-time walk-in intelligence, AI guest scoring against stated objectives, seating optimization, bilateral briefing packets, in-event routing, and post-event CRM attribution in a single platform purpose-built for high-value events.

---

## 9. Expansion Path

**Near-term:** Deepen the financial services vertical — investment banking, wealth management, and private equity have the clearest ROI metrics (mandate generation, LP commitments) and highest willingness to pay. Establish marquee reference logos in each sub-vertical.

**12-24 months:** Hospitality vertical — hotel guest intelligence connecting Opera, Stayntouch, Mews with the Moots matching engine to surface high-value introductions between hotel guests. Become the system of record for how relationships form, not just what relationships exist.

**24-36 months:** Expand "Out of Office!" from a proof-of-concept to a revenue-generating members club network. International expansion is natural given the founder's European network and the global event calendar (Davos, Cannes, Art Basel explicitly named in the product).

---

## 10. What Is Missing from Public Data

- Revenue, MRR growth, and ACV distribution across tiers
- Customer count and retention and NRR data — whether events customers are renewing and expanding
- Whether the guest app has meaningful adoption and what the typical guest-side engagement rate looks like
- The quality of the enrichment data network — sources, freshness, accuracy rates, and coverage in non-US geographies
- How the walk-in identification technology works technically — facial recognition (significant regulatory surface area), NFC/QR, or other mechanism
- The conversion rate from the 20-minute discovery call sales motion
- Whether "Out of Office!" is profitable as a standalone offering or is a subsidized customer development cost
- Competitive moat defensibility: what prevents Salesforce or HubSpot from building event intelligence natively into their existing event integrations

---

## 11. Founder Interview Questions

1. The compounding data advantage is your strongest long-term moat argument — can you share specific metrics on how event performance improves across sequential events for a customer? Does second-event pipeline attributed to introductions meaningfully exceed the first event, and by how much?

2. Walk-in identification is described as real-time profiling of unknown guests. What is the technical mechanism — facial recognition, badge scanning, manual lookup by host — and what are the privacy and regulatory considerations you have navigated, particularly for GDPR-jurisdiction events or financial services?

3. What is your average ACV across Starter, Growth, and Enterprise tiers today, and what does the upsell motion look like from Starter to Growth?

4. You have operated "Out of Office!" as an invitation-only executive club. How many events have you run, what is the member count, and is this generating revenue, breaking even, or subsidized as a marketing channel?

5. Financial services is a high-value segment but carries enormous data sensitivity. How do you handle situations where a client's guest list contains material non-public information — for example, an M&A target's management team at a sector dinner?

6. Your platform ingests enrichment data from multiple external sources. What happens when that data is wrong — a guest has changed roles, has inaccurate financial information, or has a profile inconsistency — and how do you manage liability for decisions made on the basis of that intelligence?

7. Tonje, you are a second-time YC founder with Afrostream scaling to 28 countries. What specifically did you learn from that experience about scaling a B2B enterprise product versus a B2C subscription business, and what mistakes are you deliberately avoiding this time?

8. The guest app is bundled into every tier. What is the actual adoption rate among guests invited by your enterprise customers, and what does low guest-side adoption do to the compounding relationship graph thesis?

9. You describe the product as working for recurring tech communities on Luma alongside Fortune 500 brand activations. These are very different customers with very different willingness to pay. How do you segment and prioritize go-to-market resources, and is there a risk that the Starter tier cannibalizes positioning with enterprise prospects?

10. Who are your three largest current customers by ACV, what events do they run, and what specific outcome metrics have they attributed to Moots over the past 12 months?
