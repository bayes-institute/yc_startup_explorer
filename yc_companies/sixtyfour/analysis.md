# Investment Memo: Sixtyfour

**Batch:** P25 | **Stage:** Seed (~$4.1M raised) | **Team:** 12 | **Location:** San Francisco, CA

---

## 1. Industry Reality and Underlying Pain

Information about people and companies is abundant but fragmented. Public records, professional profiles, social media, news coverage, corporate filings, court records, domain registrations, and dark web data all exist independently across dozens of sources. Aggregating these signals into a coherent, decision-ready profile of a specific individual or entity requires hours of manual research -- or access to specialized data brokers whose products are expensive, slow, siloed, and designed for compliance workflows rather than programmatic, developer-friendly consumption.

This problem is acutely felt in several high-stakes contexts. Venture capitalists and private equity firms conduct founder and executive due diligence but rely on slow, expensive background check vendors (Kroll, S2 Verify, First Advantage) whose reports take days to produce and are presented in PDF format with no API access. Sales teams at enterprise companies want to qualify and understand prospects deeply before outreach but are limited to LinkedIn, Crunchbase, and ZoomInfo data that is stale, shallow, and not synthesized. Fraud and risk teams at fintech companies need KYB and KYC intelligence that goes beyond database lookups to synthesize signals from unstructured sources. Security teams investigating threat actors need entity resolution across pseudonyms, domains, and social identities. In all of these cases, the underlying need is the same: a structured, sourced, decision-ready intelligence profile on a person or entity, produced quickly enough to be actionable.

---

## 2. Why This Problem Deserves a Company Now

The technical prerequisites for AI-driven people and entity intelligence came together in 2023-2025. Large language models with web access can now synthesize information from dozens of unstructured sources into structured output with explicit citations. Identity resolution -- the hard problem of determining whether two records refer to the same person -- benefits from LLM reasoning in ways that earlier rule-based systems could not match. And the API-first developer ecosystem has made it feasible to expose a complex multi-source research capability as a simple API call.

The timing is also driven by demand-side shifts. Investor due diligence processes have accelerated as deal velocity increased; VCs want deep founder research in hours, not days. AI-native GTM teams are building automated enrichment and qualification pipelines that require machine-readable intelligence outputs, not PDF reports. And KYB/KYC regulatory requirements have tightened globally, increasing demand for automated compliance-grade entity research.

---

## 3. What Customers Did Before

The reference check and background investigation market has three incumbent tiers. At the high end, investigative and risk consulting firms (Kroll, Mintz Group, K2 Integrity) provide bespoke human-driven research at $5,000-$50,000 per engagement, taking 5-15 business days. In the middle, background check platforms (First Advantage, Sterling, Checkr) provide database-driven reports ($50-$500 per report, delivered in minutes) but are limited to structured records (criminal databases, sex offender registries, employment verification) and cannot synthesize unstructured signals from the open web, social media, or dark web. At the low end, analysts and sales reps do manual research using LinkedIn, Google, Crunchbase, and news search -- 30-120 minutes per subject -- producing inconsistent results that depend on the researcher's skill and time available.

None of these approaches combine speed, depth, structure, and API accessibility. The Sixtyfour thesis is that AI agents can operate at Kroll-like depth, Checkr-like speed, and via a developer API that none of the incumbents offer.

## 4. Product Mechanics

Sixtyfour exposes a people-intelligence API that accepts a subject's name, company, and optional LinkedIn URL, and returns a structured JSON profile. The agent conducts research across the open web, official records, Crunchbase, LinkedIn, and unstructured sources, resolves identity across these sources, and synthesizes findings into a predefined schema covering professional history, funding history, key investors, exit history, board roles, education, media coverage, reputation signals, controversies, legal or regulatory issues, and an overall verdict (clean, notable_concerns, or significant_red_flags).

The system has multiple research tiers: Low (fast, standard coverage), Medium (deeper press archives and fuller public records), and High (hardest-to-find private company data, available to Enterprise customers only). This tiering allows customers to choose speed vs. depth depending on use case.

The demo suite illustrates the target use cases: Founder Background Check, Competitive Org Intel, Threat Actor Footprint, KYB Report, ICP Qualifier, and Passive Candidate Finder. Each is a named workflow with a specific schema, meaning the API is not a generic research tool but a set of opinionated, use-case-specific intelligence products built on the same underlying agent infrastructure.

---

## 5. Key Wedge and Differentiation

The developer-first API is the primary wedge. Background check incumbents offer portals and PDF reports; they do not offer structured JSON via REST API. This means Sixtyfour can be embedded into automated workflows -- a VC firm's deal pipeline automation, a fintech's KYB onboarding flow, a GTM team's CRM enrichment pipeline -- in ways that incumbent products simply cannot support. The developer-first positioning mirrors how Stripe (vs. PayPal) and Twilio (vs. telcos) won by offering infrastructure-grade access to capabilities that previously required enterprise relationships.

The structured output schema is the second differentiator. Rather than returning a free-text narrative (which requires human interpretation), Sixtyfour returns typed fields with explicit values and a sourced reasoning chain. This makes downstream automation -- routing a deal based on background_verdict, enriching a CRM record with funding_history, triggering a compliance review based on legal_or_regulatory_issues -- straightforward to implement programmatically.

The multi-source synthesis across dark web data (in addition to open web and official records) positions Sixtyfour above purely surface-level intelligence tools and makes it credible for security and fraud use cases where deep investigation capability matters.

---

## 6. Customer Profile

The demo suite reveals five distinct buyer profiles:

- **Investors (VCs, PE, family offices):** Using the Founder Background Check and Competitive Org Intel workflows to automate due diligence on founders and management teams.
- **GTM and sales teams:** Using ICP Qualifier to enrich prospect profiles and qualify leads against ideal customer criteria before outreach.
- **Fintech compliance teams:** Using KYB Report to automate Know Your Business verification for new merchant or partner onboarding.
- **HR and recruiting teams:** Using Passive Candidate Finder to identify and profile passive candidates without manual LinkedIn research.
- **Security and fraud teams:** Using Threat Actor Footprint to investigate adversaries, fraud rings, or insider threat subjects.

The common thread across all five is that the buyer has a high volume of subjects to investigate, needs structured output that can feed downstream decisions or systems, and currently spends significant human time on manual research.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed, though the demo page references Low, Medium, and High research tiers, with High available to Enterprise customers only. This implies a usage-based model (per API call, per subject investigated) with tier pricing reflecting research depth. Enterprise customers likely have committed volume contracts with SLA guarantees on turnaround time. The API-first model is inherently consumption-based, making it easy for developer customers to start with a small number of investigations and scale volume as the integration proves value. High-volume use cases (fintech KYB for all new customers, GTM enrichment for all prospects) would generate predictable recurring revenue.

## 8. Competitive Landscape

The intelligence infrastructure market has several competitive dimensions. Traditional background check platforms (Checkr, Sterling, First Advantage) have scale and enterprise relationships but lack API-native structured output and AI synthesis capability. People data aggregators (ZoomInfo, Clearbit, Apollo, People Data Labs) provide structured professional data via API but are limited to database-driven fields and cannot synthesize across unstructured sources or produce investigation-grade intelligence. Newer AI enrichment tools (Clay, Datagma, PhantomBuster) focus on GTM enrichment rather than due diligence or compliance investigation. Specialized investigative tools (Babel Street, Palantir) serve government and enterprise security at price points and complexity levels that exclude smaller buyers.

Sixtyfour's positioning spans the gap between the lightweight enrichment tools and the heavy investigative platforms -- mid-market in price and complexity but enterprise-grade in depth. The risk is that large data aggregators (ZoomInfo, People Data Labs) add AI synthesis layers and eliminate the differentiation, or that Palantir or similar platforms develop more accessible pricing and APIs.

---

## 9. Expansion Path

The near-term expansion is use case breadth: adding new investigation workflows (Employee Misconduct Review, Acquisition Target Profile, Vendor Risk Assessment) using the same underlying agent and schema infrastructure. Each new workflow captures a new buyer persona and expands the addressable market.

The medium-term expansion is the enterprise data platform vision: becoming the platform to deploy AI agents that unify social, contact, and proprietary data into decision-ready profiles. This suggests a broader ambition than per-investigation API calls -- a persistent intelligence layer that monitors subjects over time, updates profiles as new information emerges, and integrates with enterprise data stacks (Salesforce, Snowflake, HubSpot).

The longer-term thesis is that Sixtyfour becomes the identity resolution and intelligence infrastructure that powers AI agents which need to know who they are dealing with -- as autonomous agents increasingly conduct transactions, negotiations, and investigations on behalf of businesses, the need for reliable entity intelligence becomes critical infrastructure.

---

## 10. What Is Missing from Public Data

Seed funding of approximately $4.1M is disclosed, but investor names are not public, which limits the ability to assess the quality of the cap table and advisor network. The team of 12 for a P25 company is relatively large, suggesting either significant pre-seed capital or aggressive hiring, and the burn rate implied by that headcount at a $4.1M raise is a concern without disclosed revenue. There is no public information on API call volume, customer count, or revenue. The dark web investigation capability is referenced in the company description but not illustrated in the demo suite -- it is unclear whether this is genuinely live or aspirational positioning. The pricing for Medium and High tiers is not disclosed, making it impossible to assess whether the price-to-value proposition is competitive with alternatives.

---

## 11. Founder Interview Questions

1. The founder background check demo shows a sample output for Saarth Shah himself -- which is a clever trust-builder but also reveals the limitations of the Low tier output; what does a High tier investigation actually add beyond the Low tier, and can you walk through a specific case where the High tier surfaced a meaningful signal that Low tier missed?

2. Your positioning covers five distinct use cases (investor due diligence, GTM qualification, KYB compliance, recruiting, and security investigation) -- which of these is generating the majority of your current revenue, and which has the highest NRR and expansion behavior from early customers?

3. Background check and investigation results carry legal liability in many jurisdictions (FCRA in the US for employment decisions, for example) -- how does Sixtyfour's legal structure address liability for decisions made based on your intelligence output, and what guardrails do you have against misuse?

4. Identity resolution -- determining that two records refer to the same person -- is technically hard and error-prone, especially for common names; what is your false positive and false negative rate on identity resolution, and how do you handle cases where the agent conflates two different people?

5. The dark web investigation capability is listed in your company description but not demonstrated in the demo suite -- is this capability live in production today, and if so, what does it actually surface that open web research does not?

6. You are competing for enterprise deals in spaces (compliance, due diligence, security investigation) where procurement cycles are long, security reviews are intensive, and customer references matter -- what does your current enterprise sales motion look like, and how long is your average deal cycle?

7. Christopher Price previously built AI agents for GTM at Onyx (YC W24), and Saarth Shah was at Whatnot and Deepgram -- what specific experience from those roles directly informed the product decisions at Sixtyfour, and what did you get wrong early that you have since corrected?

8. Your High tier is described as available to Enterprise customers only -- is this a technical limitation (the research takes too long to run at scale for self-serve users), an economic decision (protecting margin), or a compliance decision (limiting access to the most sensitive investigation capabilities)?

9. As AI agents become more capable at open web research, the commodity floor for intelligence output will rise -- what are you building that will remain defensible when a well-prompted general-purpose AI with web access can produce a reasonable founder background check for free?

10. The team of 12 for a company that has raised approximately $4.1M at seed stage implies a high burn rate -- what is your current monthly burn, how many months of runway do you have, and what specific milestones are you targeting before your next raise?
