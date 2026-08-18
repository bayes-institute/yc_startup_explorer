# Centralize — VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** AI Sales Intelligence / Enterprise Revenue
**Team:** 9 | **Founded:** 2023 | **Website:** usecentralize.com
**Data Confidence:** Medium — YC W24 company with a live product, public pricing structure, and named customer logos visible in marketing materials (Arkose Labs). No public revenue figures, ARR, or funding disclosures beyond the YC round.

---

## Industry Reality and Underlying Pain

Enterprise B2B sales — deals with six-to-seven figure ACVs, multi-month cycles, and five-to-fifteen-person buying committees — is fundamentally a relationship problem masquerading as a process problem. CRM systems are designed to track activities and stages, not to model the human trust networks that actually determine whether a deal closes. A rep CRM may show "Champion: identified" and "Economic buyer: engaged" while the real power broker — the CISO who will block the deal, the VP Engineering who already vetted a competitor — is entirely invisible.

The failure mode is predictable: deals stall in late stages because someone the rep never engaged voted no. Or a deal closes because a CS leader from a reference customer happened to know the CFO — a relationship that existed but was never surfaced. Enterprise deals are won and lost through relationship graphs that exist in people heads, email threads, LinkedIn connections, and Salesforce activity logs, but are never synthesized into a coherent map.

The result is that enterprise sales remains deeply dependent on individual rep experience and network. New reps — even excellent ones — need 12-18 months to build enough contextual knowledge to work a territory effectively. Senior reps become irreplaceable (and expensive). Coverage gaps in large accounts are invisible until a deal slips.

## Why This Problem Deserves a Company Now

Three structural shifts have made this the right moment:

1. **Enterprise sales has gotten harder, not easier.** Average B2B buying committees have grown from 5 to 10+ stakeholders over the past decade. Economic uncertainty has added CFO scrutiny to every deal. Multithreading — engaging multiple stakeholders simultaneously — is now table stakes for any enterprise rep, yet most CRM systems still model a single "contact" per account as the primary entry point.

2. **AI is finally capable of synthesizing unstructured relationship signals.** Building org charts from email metadata, call transcripts, LinkedIn connections, and CRM data requires understanding language, entity resolution, and graph inference. LLMs and modern NLP have made this tractable in a way that was not possible three years ago.

3. **The shift to product-led and hybrid sales motions has paradoxically increased the need for relationship intelligence.** When a product lands through a self-serve motion, enterprise expansion requires identifying the economic buyer who was never in the original loop. Centralize stakeholder mapping is precisely what CS and expansion teams need to navigate upsell paths.

## What Customers Did Before

Enterprise sales teams tried five approaches, all inadequate:

- **Manual research:** Reps spend hours on LinkedIn, company websites, and news to build mental models of org charts. This is slow, stale, and not shared with the team.
- **CRM activity data:** Salesforce and HubSpot record who has been contacted, not who matters or who is missing. No inference about organizational influence.
- **LinkedIn Sales Navigator:** Provides org chart data and contact search, but no synthesis across active deals, no team-wide relationship graph, and no warmpath routing.
- **ZoomInfo / Lusha:** Contact data enrichment, but static and not integrated into the deal workflow. Tells you who exists, not who matters or who you are missing.
- **Executive-to-executive calls:** Companies try to paper over coverage gaps with exec sponsorship, but this is ad hoc and does not scale.

None of these approaches synthesize relationship data into an actionable, deal-specific stakeholder map.

## Product Mechanics

Centralize operates as an overlay on the existing sales stack, pulling data from CRM (Salesforce/HubSpot), email (Gmail/Outlook), and call recordings to construct a living stakeholder graph for each account:

**Auto-built org charts:** The system infers organizational hierarchy and relationships from email patterns, call participants, CRM data, and enrichment sources. The org chart updates as new signals arrive.

**Buying committee coverage map:** Beyond the org chart, Centralize identifies who is in the active buying committee for each deal — and critically, who is missing. The product surfaces contacts the team has not engaged who, based on company role and deal patterns, are likely to be decision-relevant.

**Warmpath routing:** The platform maps the team collective network (across sales, CS, and leadership) to find warm introduction paths to missing stakeholders. "Who on our team knows the CISO?" becomes answerable in seconds rather than requiring a team-wide email.

**Centra (AI strategist):** A conversational AI layer that answers deal-specific questions: "Who owns the budget?" "How do I get to the CRO?" "What has changed in this account this week?" The answer draws on the synthesized data, not generic CRM fields.

**Team workspace:** The stakeholder map is shared across the full deal team — AE, SE, CS, management, and even champions — enabling coordinated outreach and visible strategy.

## Key Wedge and Differentiation

Centralize wedge is the accumulated relationship graph across all deals in a customer organization. Each deal that runs through Centralize adds data to a network graph of who-knows-whom across the customer entire go-to-market team. Over time, this becomes a genuinely defensible asset:

- The warmpath suggestion ("Your CFO golf-ed with their CFO") is only valuable if the system knows about both relationships — which requires adoption across the entire team, not just individual reps.
- The multi-deal relationship graph compounds: knowing that a champion from a closed-won deal is now at a new company, or that a previously ghost-contact has moved into a decision-making role, is a retention and expansion alert.

This is distinct from LinkedIn Sales Navigator (which is per-rep, not team-level) and ZoomInfo (which is contact enrichment, not relationship synthesis). The "GPS for enterprise deals" framing correctly signals that the product is dynamic and route-specific, not a static directory.

## Customer Profile

**Primary buyer:** VP of Sales, Head of Revenue, or CRO at a B2B SaaS company with enterprise sales motions and ACV of $50K+.

**User:** Enterprise account executives, SEs, and CS managers working active deals. Also sales leadership consuming pipeline visibility.

**Deal profile:** Companies selling to mid-market and enterprise accounts where buying committees have 5+ stakeholders and sales cycles exceed 60 days. The product is most valuable when a single relationship gap can kill a seven-figure deal.

**Named early signals:** Arkose Labs (enterprise fraud prevention platform) visible in marketing materials, suggesting the product is past pure seed-stage proof of concept.

## Business Model and Pricing

Centralize offers a freemium model with a 30-day Pro trial requiring no credit card. Pricing structure:

- **Free tier:** Limited to a defined number of "Smart accounts"
- **Pro/paid tier:** Per-user or per-seat pricing model (exact price not publicly disclosed)
- **Enterprise:** Custom pricing, likely per-seat or per-account with volume discounts

The freemium motion is smart for this category: reps try it on a single deal, see value when it surfaces a missing stakeholder, and the viral loop is activated when they want to share the map with their team. The "free for reps" positioning lowers adoption friction while the team collaboration features pull toward team-level budget.

## Competitive Landscape

| Competitor | Positioning | Gap vs. Centralize |
|---|---|---|
| LinkedIn Sales Navigator | Largest professional network, org chart data | Per-rep, not team-level; no deal-specific synthesis; no warmpath routing |
| ZoomInfo / Lusha | Contact enrichment, intent data | Static contact database; no relationship graph; no deal workspace |
| Clari / Gong | Revenue intelligence, call analytics | Focuses on deal stage and conversation data; not relationship mapping |
| People.ai | CRM data capture, activity tracking | Activity log, not relationship graph |
| Internal CRM customization | Bespoke, integrated | Slow, expensive, single-company; no network effect |

The closest direct competitor would be a LinkedIn Sales Navigator plus Salesforce Einstein combination, but neither company has built a deal-specific relationship graph with team-level warmpath routing.

## Expansion Path

**Near-term (0-18 months):**
- Deepen CRM integrations (Salesforce is table stakes; HubSpot, Microsoft Dynamics for mid-market)
- Build the relationship graph across more signal sources: LinkedIn, calendar data, deal rooms, Slack
- Expand Centra AI capabilities from question-answering to proactive deal coaching ("Your champion has gone quiet for 12 days — here is a suggested re-engagement")

**Medium-term (18-36 months):**
- Move up-market to serve CS and post-sale expansion teams in addition to new business AEs (the expansion motion is where most enterprise SaaS revenue is actually won or lost)
- Build a cross-company network effect: if Centralize has relationship data across 500 enterprise sales teams, it can begin offering "who else at your target company has been sold to by another Centralize customer" — a proprietary signal that no competitor can replicate

**Long-term:**
- The relationship graph becomes the B2B trust graph — a network-effect-driven data asset that could power entirely new products (reference customer matching, executive sponsorship platforms, account-based marketing targeting)
- Potential adjacency into procurement intelligence on the buyer side

## What Is Missing from Public Data

- ARR and month-over-month growth rate — critical for assessing whether the W24 cohort timing is on track
- Average contract value and sales cycle length
- Net revenue retention — do customers expand from individual rep to team to org level?
- The specific mechanics of how the relationship graph is populated: how much is inferred vs. explicitly entered
- Churn rate and stated reasons for cancellation
- Whether the free tier generates meaningful conversion to paid, or primarily serves as a demo vehicle

## Founder Interview Questions

1. Rachit, you were at AtoB and built founding-engineer-level product at Facebook Shops. Will, you launched Huddles at Slack — the fastest-growing product in Slack history. How has that specific experience shaped the product decisions you have made at Centralize, particularly around the adoption flywheel?

2. The relationship graph is only as valuable as it is complete. How do you solve the cold start problem for a new customer whose team has thin CRM data and minimal email history in the system?

3. LinkedIn Sales Navigator is the incumbent in this space and has the world largest professional network. What is your defensible answer to the question: "Why won't LinkedIn just build this?"

4. Your warmpath feature ("who on our team knows their CISO") requires broad team adoption to work. What does the adoption motion look like in practice — does it start with one rep and spread, or do you require org-wide onboarding upfront?

5. Walk me through your three best customers in terms of engagement depth. What does their usage look like, and what outcomes can you cite that would survive a reference call?

6. Enterprise sales intelligence is a crowded category with well-funded incumbents (Gong alone has raised over $600M). How do you avoid getting absorbed into a Gong or Clari roadmap, or commoditized by a Salesforce Einstein feature release?

7. The "free for reps" model is a smart PLG wedge, but PLG in enterprise sales tools has been hard to execute — most enterprise reps don't expense their own tools. What does your actual conversion funnel from free to paid look like?

8. You are 9 people. What is the current burn rate, how much runway do you have post-YC, and what is the milestone you are raising your next round against?

9. The relationship graph you are building has obvious value to buyers as well as sellers — procurement teams face the same stakeholder mapping problem. Is the buyer-side a deliberate future product, or have you consciously ruled it out?

10. If a large enterprise customer asked you to keep their relationship data entirely off any shared or aggregated graph — no cross-customer network effects — would you accommodate that, and what does it do to your long-term defensibility?
