# Corgi Insurance â VC Investment Memo

**Batch:** S24 | **Status:** Active | **Location:** San Francisco, CA | **Team:** 250 | **Founded:** 2024
**YC Partner:** Jared Friedman | **Website:** corgi.com

---

## 1. Industry Reality and Underlying Pain

Insurance for startups is a fragmented, broker-dominated industry built on legacy infrastructure that predates modern company archetypes. A two-year-old SaaS company with 15 employees, cloud-native infrastructure, and a PLG motion does not fit neatly into underwriting models designed for mid-market manufacturers or professional services firms. Standard commercial carriers struggle to underwrite novel risk profiles â AI companies with large model liability exposure, data-heavy products with privacy risk, and software businesses whose operational risk shifts rapidly with each product release.

The broker ecosystem adds friction rather than clarity. Startups cycle through three to five intermediaries before reaching an actual carrier, often waiting weeks for coverage quotes on commodity lines like D&O, E&O, cyber, and general liability. Coverage terms are frequently generic, poorly matched to the startup's actual risk surface, and priced based on stale data inputs. This is a structural deficiency: insurance is being sold to a fast-moving, data-rich cohort by an industry that moves at the pace of paper forms.

The problem compounds at critical moments â when a startup raises a priced round, when an enterprise customer demands proof of coverage as a procurement condition, or when a board member requests updated D&O terms before a liquidity event. These are time-sensitive, high-stakes moments where the gap between what startups need and what the broker-carrier model delivers is most visible.

Separately, the document workflow surrounding fundraising, due diligence, and investor relations has its own pain point: founders manage pitch decks across Dropbox links, DocSend subscriptions, email attachments, and ad hoc Google Drive shares, with no unified audit trail and no real visibility into who read what. This creates both a security problem and an engagement intelligence problem for deals where attention signals matter.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this moment viable for a full-stack AI insurance carrier targeting startups.

First, AI-native underwriting is now technically feasible. Machine learning models trained on claims data, company metadata, funding histories, industry verticals, and real-time risk signals can price startup risk more accurately and more quickly than human underwriters reviewing paper applications. The marginal cost of underwriting a new policy can approach near-zero as models improve.

Second, the startup cohort has become large enough to constitute a defined risk pool. YC alone produces 200+ companies per batch, and the broader startup ecosystem generates tens of thousands of insurable entities annually. This is a segment that can be underwritten as a class with sufficient statistical depth to manage loss ratios.

Third, the document and data infrastructure layer â represented by Corgi's Dataroom product â creates a distribution channel and data moat simultaneously. By owning the document workflows around fundraising and diligence, Corgi sits at the moment when a startup most acutely needs insurance coverage: when investors are scrutinizing the company's risk profile and vendors are asking for certificates of insurance as a procurement condition.

---

## 3. What Customers Did Before

Before Corgi, startups obtained insurance through one of three paths, all slow and expensive. Most used a traditional broker â either a firm like Woodruff Sawyer or a startup-adjacent specialist â who served as an intermediary with multiple carriers. This process typically took two to six weeks for initial coverage and required founders to answer lengthy questionnaires designed for different company types. Renewals were annual events with significant re-underwriting friction.

A second path was through embedded insurance modules in software platforms â some banks, HR platforms, and accounting tools began offering lightweight insurance referrals, but these rarely provided the breadth of coverage a growth-stage startup needs.

The third path was self-service through emerging insurtech brokers like Next Insurance, Embroker, or Vouch â which offered faster digital experiences but were still broker models, lacking the ability to underwrite directly or tailor coverage terms dynamically. For documents, founders used DocSend, Notion, Google Drive shares, or similar tools, none of which integrated with the broader deal workflow.

---

## 4. Product Mechanics

Corgi operates as a full-stack insurance carrier, meaning it holds its own insurance licenses, maintains regulatory capital reserves, and underwrites policies directly â it does not act as an agent or broker sitting between a startup and a third-party carrier. This structural choice eliminates the handoff friction endemic to brokered insurance while giving Corgi full control over policy terms, pricing, and claims handling.

The AI component sits at the underwriting layer: Corgi's models ingest company-specific data (funding stage, revenue model, industry vertical, team composition, technology stack signals, prior claims history if available) and produce real-time coverage recommendations and pricing. This enables faster binding â policies can be issued in hours rather than weeks â and more precise coverage terms calibrated to the startup's actual risk profile.

The Dataroom product (dataroom.corgi.com) is a strategically adjacent offering: a document workspace for founders and finance teams that handles pitch deck sharing (with per-page heatmaps), sales rooms, M&A diligence rooms, board reports, investor updates, and client portals. It replaces the patchwork of DocSend, Dropbox, email attachments, and ad hoc Google Drive shares that founders currently use. Pricing is aggressive at $9.99/month per organization plus $5/seat (three seats included), versus $25-65/seat at incumbents. Dataroom includes verified visitor tracking, real-time session analytics, e-signatures, NDA gates, watermarking, and an append-only audit log.

The two products together form a data flywheel: companies using Dataroom for fundraising and diligence are already in the insurance-relevant moments of their lifecycle, and the document engagement data provides Corgi with behavioral signals that can inform underwriting models.

---

## 5. Key Wedge and Differentiation

Corgi's primary wedge is being a carrier, not a broker. This is a harder business to build (capital requirements, licensing, regulatory compliance) but creates a fundamentally different competitive position: Corgi controls policy terms, can iterate on coverage faster than brokered products, and captures the full premium rather than sharing economics with an underlying carrier. In insurance, owning the paper is owning the business.

The secondary wedge is the startup-native distribution channel. By embedding into the startup ecosystem â through YC relationships, the Dataroom product, and the Corgi Cafe physical presence in San Francisco as a brand and community touchpoint â Corgi meets founders at the moments and venues where insurance decisions are made, rather than waiting for founders to search for coverage reactively.

The Dataroom product is differentiated by price and integration scope. At $9.99/month, it is three to six times cheaper than comparable tools and integrates document sharing, e-signature, investor updates, and analytics in one workspace rather than requiring three to five separate tools. The per-page analytics and live session tracking are features borrowed from sales intelligence tools and applied to the investor context.

---

## 6. Customer Profile

Primary insurance customer: a venture-backed startup at the seed to Series B stage, headquartered in the US, operating in software, AI, fintech, or adjacent technology verticals. The company has raised institutional capital (or is actively raising), has at least one enterprise customer requiring proof of insurance as a procurement condition, and has a board that has requested D&O coverage. The founder is technically literate and strongly prefers self-service digital workflows over broker phone calls.

Secondary insurance customer: established startups approaching a liquidity event (late-stage, pre-IPO) or companies with AI-specific liability concerns (model errors, data privacy, hallucination risk) for which traditional carriers have inadequate or mispriced products.

Dataroom customer: founders actively in a fundraising process (seed to Series A), finance and legal teams managing due diligence, VC fund operators distributing LP communications, and startup founders running client portals or board communication. The Dataroom customer overlaps heavily with the insurance customer profile, enabling cross-sell.

---

## 7. Business Model and Pricing

Insurance: Corgi earns premium revenue as a carrier. The combined ratio (claims plus operating expenses divided by premiums) determines profitability. As a carrier, Corgi retains the full premium (typically 1-5% of insured value per year for commercial lines) rather than the 10-15% broker commission a middleman would earn. At scale, the AI underwriting model should improve loss ratios by more accurately pricing risk, with the potential for loss ratios materially below industry averages in the startup cohort if adverse selection is managed carefully.

Dataroom: SaaS subscription at $9.99/month per organization plus $5/seat (three seats included). Enterprise tier available with custom MSA, data residency, dedicated CSM, 99.99% uptime SLA, and audit log API access. At this pricing, a 1,000-organization customer base generates approximately $120K/year in base subscription revenue â thin on a standalone basis but strategically valuable as a distribution channel and data source for the insurance business.

The combination of insurance premiums (high ticket, recurring, scalable) and Dataroom SaaS (low friction, high-volume acquisition channel) creates a bundled revenue model where Dataroom serves as the top of funnel and insurance is the primary monetization event.

---

## 8. Competitive Landscape

In insurance, Corgi competes primarily with Vouch Insurance (the most direct startup-focused carrier/MGA), Embroker (MGA for startups), and Coalition (cyber-focused carrier). Traditional brokers like Woodruff Sawyer and startups using Next Insurance or similar SMB-focused insurtechs are secondary competitors. Vouch is the most comparable: it targets the same startup cohort and has direct carrier relationships, though it operates more as an MGA than a full-stack carrier. Corgi's claimed advantage is being the carrier itself, not a managing general agent with a fronting carrier.

In document workspace, Corgi competes with DocSend (Dropbox), Docsend alternatives (Pitch, Notion, Datasite), iDeals, Intralinks (for enterprise diligence), and Visible (for investor relations). None of these competitors bundle insurance, giving Corgi a unique cross-sell vector unavailable to pure-play document tools.

The $2.6B valuation (as of May 2026) implies the market is pricing in either significant insurance premium volume, a large Dataroom user base, or both â at revenue multiples consistent with high-growth AI-native businesses rather than traditional insurance carriers.

---

## 9. Expansion Path

Near-term: deepen coverage across all commercial lines relevant to startups (D&O, E&O, cyber, general liability, employment practices, product liability for AI companies) and expand into international coverage for YC-backed companies outside the US.

Medium-term: expand Dataroom into a broader financial workflow platform â cap table management, SAFE tracking, board approval workflows, and audit-ready document storage. This expands the addressable market from fundraising-moment tools to ongoing company administration.

Long-term: the 'AI financial infrastructure company' tagline suggests ambitions beyond insurance â potentially into corporate banking, treasury management, or credit products for startups. The combination of the insurance underwriting data (real-time company risk signals), the Dataroom engagement data, and a direct relationship with thousands of startup CFOs and founders creates a platform for multiple financial product categories. The physical brand presence (Corgi Cafe) and aggressive hiring (55 job postings, 250 employees) suggest a company building for platform scale rather than a niche insurance product.

---

## 10. What Is Missing from Public Data

The public data does not clarify whether the Dataroom product was built as a customer acquisition tool for insurance or as a standalone revenue line â this distinction matters enormously for understanding the unit economics and strategic coherence of the business. The rapid team growth to 250 employees for a company founded in 2024 is unusual and warrants understanding of burn rate, revenue per employee, and whether the headcount reflects underwriting, engineering, sales, or regulatory compliance staff. The valuation doubling from $1.3B to $2.6B in a matter of weeks (per Forbes, May 2026) suggests either a secondary transaction, a new primary raise, or a significant revenue milestone â none of which are fully explained by public data. The loss ratio and combined ratio for the insurance book are unavailable, making profitability assessment impossible from public information. The California Department of Insurance certificate of authority (or equivalent) for Corgi as a carrier is not referenced in public materials, leaving open the question of whether Corgi is truly a carrier or operating through a fronting arrangement.

---

## 11. Founder Interview Questions

1. You describe Corgi as a 'full-stack insurance carrier' â does this mean you hold your own AM Best-rated paper and maintain regulatory capital reserves, or are you operating as an MGA or Program Administrator with a fronting carrier? What is the current licensed state footprint?

2. The Dataroom product appears to be a fully separate business from startup insurance â what is the strategic relationship between the two? Is Dataroom a distribution channel for insurance leads, a standalone revenue line, or an experimental product testing distribution before consolidation?

3. With 250 employees in roughly two years, what does the headcount breakdown look like across underwriting, engineering, compliance/legal, and sales? What is the current monthly burn rate and runway at the last raise?

4. The company doubled its valuation from $1.3B to $2.6B in a matter of weeks in May 2026 â what drove that revaluation? Was it a new primary capital raise, a secondary transaction, or a revenue milestone that triggered a repricing?

5. Insurance for startups requires managing adverse selection carefully â early-stage startups have highly variable risk profiles. What is the current loss ratio on your in-force book, and what underwriting guardrails prevent high-risk companies from accessing coverage at mispriced rates?

6. AI-specific liability (model errors, data poisoning, hallucination-driven decisions) is a nascent and poorly actuarialized risk category. How does Corgi underwrite AI companies for these risks, and are you reinsuring that exposure or retaining it net?

7. Vouch Insurance has been targeting the same startup cohort for longer â what is your win rate against Vouch when competing for the same account, and what is the primary reason a startup chooses Corgi over Vouch?

8. The Corgi Cafe in San Francisco is an unconventional marketing investment for an insurance company â what is the CAC and LTV of customers acquired through that channel versus digital, and how does it fit into the broader brand strategy?

9. Dataroom pricing at $9.99/month is dramatically below DocSend at $45+/month â is this priced to penetrate and cross-sell into insurance, or do you believe Dataroom is independently viable as a business at these price points at scale?

10. What is the single biggest regulatory or capital constraint on growth right now â is it state licensing expansion, reinsurance capacity, capital ratios, or something else â and what does the path to removing that constraint look like over the next 18 months?
