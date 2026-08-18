# Topo â€” VC Investment Memo

**Batch:** W24 (Winter 2024) | **Stage:** Early Growth | **Sector:** AI Sales / Outbound Automation / GTM SaaS
**Location:** Paris, France | **Team Size:** 12 | **Website:** https://www.topo.io
**Founders:** Dan Elkaim (CEO, ex-Aircall strategic sales $10M to $120M ARR), Leonard Henriquez (CTO, AI master's degree), Robin Philibert (Co-Founder)
**Notable Customers:** Sifflet (booked Nike, Walmart, Bose), Cabinet (replaced $140K agency), 14.ai (saved 3+ hrs/day research), 150+ companies claimed

---

## 1. Industry Reality and Underlying Pain

B2B outbound sales is simultaneously one of the highest-ROI activities in a company's go-to-market motion and one of the most operationally inefficient. The math is brutal: a typical SDR (Sales Development Representative) spends 60-70% of their time on non-selling activities â€” researching prospects, building lists, cleaning data, updating CRM records, writing and scheduling email sequences, and monitoring campaign performance across disconnected tools. The remaining 30-40% is actual outreach and conversation. Fully loaded, a US-based SDR costs $80,000-$120,000 per year; a European SDR, $50,000-$80,000. For that cost, a company gets roughly 12-16 hours per week of actual selling activity.

The tooling problem compounds the labor problem. Modern outbound requires stitching together: a data provider (Apollo, ZoomInfo, Clay), a signal monitoring tool (Bombora, G2 intent, LinkedIn Sales Navigator), an email sequencing platform (Outreach, Salesloft, Instantly), a deliverability management tool, a CRM (Salesforce, HubSpot), enrichment tools (Clearbit, Lusha), and some form of campaign analytics. Each tool has its own pricing, its own data model, and its own interface. Data does not sync automatically. A GTM engineer is often needed just to keep the plumbing working. For a startup or scale-up without dedicated RevOps, this stack is either too expensive, too complex to operate well, or both.

The result: most B2B companies under-execute on outbound not because of lack of effort but because of structural inefficiency â€” the wrong activities absorbing too much SDR time, and the right activities (personalized, signal-driven outreach to high-probability buyers) being too resource-intensive to execute at scale.

---

## 2. Why This Problem Deserves a Company Now

Several forces have converged to make the current moment particularly consequential. First, LLM quality crossed the personalization threshold: until 2023, AI-generated outbound email was detectable as generic and impersonal. Modern LLMs, when fine-tuned on company-specific context (product knowledge, ICP definitions, successful call transcripts, CRM history), produce personalized outreach that is difficult to distinguish from hand-crafted messages. This quality step-change unlocks AI-generated outbound at scale without the corresponding quality degradation that made earlier attempts fail.

Second, buying signal data has become accessible: LinkedIn, G2, GitHub, and company websites now generate enormous volumes of behavioral signals indicating purchase intent â€” job postings suggesting a pain point, G2 reviews suggesting category exploration, GitHub activity suggesting technology adoption. These signals were always theoretically valuable but practically unusable because no human team could monitor them at scale across a full ICP. AI agents can.

Third, SDR headcount scaling is economically broken: VC-backed companies in 2021-2022 over-hired SDR teams as the dominant growth strategy. In the post-funding-winter environment of 2023-2025, those same companies are looking for ways to maintain or grow outbound pipeline without adding headcount. AI outbound is the answer to this constraint.

Fourth, the YC cohort effect: Topo has a particularly strong GTM angle within the YC ecosystem â€” multiple YC portfolio companies (14.ai is explicitly named as a customer) have adopted Topo, creating a flywheel where YC alumni refer Topo to other YC companies, the case studies are credible to the YC community, and the founders understand how to sell to technical, post-YC teams.


---

## 3. What Customers Did Before

Companies ran outbound through in-house SDR teams with a fragmented tool stack â€” Apollo or ZoomInfo for data, Sales Navigator for prospecting, Outreach or Salesloft for sequencing, Clearbit for enrichment, Salesforce or HubSpot as the system of record, and a RevOps function to keep the tools integrated. High labor cost, high coordination overhead, inconsistent execution.

Outbound agencies: third-party SDR agencies running campaigns on behalf of the company. Cabinet's example is illustrative â€” $140,000/year for an agency that "delivered little to no results" and did not understand the customer or brand voice. Agencies introduce communication latency, quality control challenges, and the fundamental problem that generic offshore SDR teams cannot absorb company-specific context well enough to execute high-quality personalized outreach.

Manual founder-led sales: at early-stage companies like 14.ai, founders spend hours per day on LinkedIn manually identifying and researching prospects â€” 3+ hours per day before adopting Topo. This is the most common "solution" at pre-SDR-hire stage but is clearly not scalable.

Point AI tools: Clay for enrichment automation, Instantly for email warm-up and volume, Apollo's native sequencing. These are capable tools but require significant integration work and do not provide the signal-based targeting or the personalization quality that Topo claims.

---

## 4. Product Mechanics

Topo is positioned as an all-in-one AI outbound platform that replaces the 12-tool GTM stack:

AI Agent trained on company context: The platform ingests the customer's knowledge base (product docs, positioning decks), CRM data (deal history, won/lost patterns, customer firmographics), and call transcripts. This training creates an agent that understands not just generic ICP attributes but the specific language, use cases, and objections relevant to that company's sales motion.

Signal-based lead discovery: The agent monitors company-specific signals across LinkedIn (followers, job postings, activity), G2 (reviews, category comparisons), GitHub (technology adoption), and company website visitor data. These signals identify buyers who are "in market" â€” actively researching solutions in the category â€” rather than targeting the full ICP regardless of intent.

Automated lead sourcing, enrichment, and sequencing: The agent finds prospects matching the ICP, enriches them with contact data and firmographic details, and loads them into sequences â€” end-to-end, without manual intervention from the SDR.

CRM-native execution: Deep integration with HubSpot (mentioned specifically in multiple customer case studies) and presumably Salesforce â€” leads are pushed into the CRM rather than managed in a separate outbound system.

Human expert overlay: Every customer gets a dedicated outbound consultant who sets up playbooks, reviews campaign strategy, coaches on messaging, and provides ongoing optimization. This is explicitly sold as a product feature â€” "one-to-one outbound consulting included."

Feedback-driven iteration: Campaigns are structured as test-and-learn loops â€” multiple hypotheses tested simultaneously, with messaging and ICP targeting adjusted based on early reply rates and engagement patterns. 14.ai used this to test positioning across multiple ICPs (FinTech, DevTools) simultaneously without hiring.

---

## 5. Key Wedge and Differentiation

Company-specific AI training: The agent trained on company-specific context (CRM history, transcripts, positioning) is significantly more differentiated than a generic outbound tool. A Topo agent trained on Sifflet's data observability positioning speaks differently from one trained on Cabinet's executive assistant software â€” and that specificity is what drives the 53% email open rates and enterprise meetings (Nike, Walmart, Bose) that generic outbound cannot achieve.

Signal-based targeting vs. static ICP lists: Most outbound tools work from static ICP definitions (company size, industry, title). Topo's signal monitoring layer adds the temporal dimension â€” not just "this type of company" but "this company right now, at the moment they are actively exploring solutions." This is a fundamentally different targeting logic that improves relevance and response rates.

One platform vs. tool stack: The consolidation pitch â€” one vendor replacing Apollo + Clay + Outreach + Salesloft + Clearbit + Sales Navigator + a dedicated RevOps resource â€” is compelling both on economics and operational simplicity. For companies managing 5-10 GTM tools, the reduction in coordination overhead is itself a significant value proposition.

The expert layer: Bundling outbound consulting with software creates defensibility. The consultant working with 150+ companies simultaneously develops pattern recognition across GTM motions that individual sales teams cannot accumulate. This expertise becomes a product differentiator that software-only competitors cannot easily replicate.

European base with global market focus: Based in Paris but selling to English-speaking B2B markets (all named customers are US or UK companies). The European base may provide a talent cost advantage while the market focus is where outbound sales tooling spend is concentrated.


---

## 6. Customer Profile

Primary buyer: Head of Sales, VP of Sales, or Founder at a B2B SaaS company with 10-200 employees that has a defined ICP, needs to build outbound pipeline, and either cannot afford a full SDR team or wants to augment an existing team without adding headcount.

Persona A â€” The lean GTM company: Early-stage B2B SaaS (post-Series A, pre-Series B) that needs outbound pipeline to reach the next milestone but cannot justify 3-5 SDR hires at current burn. Topo is the entire outbound function. (14.ai case study profile.)

Persona B â€” The enterprise outbound team: Mid-market B2B company (Series B+) with an existing SDR team and a fragmented tool stack. Topo consolidates the stack and adds AI augmentation. (Sifflet case study profile â€” enterprise targets including Nike, Walmart, Bose.)

Persona C â€” The agency replacement: Company that previously outsourced outbound to an agency and received poor results. Topo provides cost parity or savings with significantly better quality and ownership. (Cabinet case study â€” $140K agency replaced.)

Key buying trigger: A company that has tried DIY outbound and failed, or is spending significantly on an agency or SDR team without proportional pipeline results. The pain must be acute enough that a monthly SaaS fee plus onboarding investment is clearly justified.

---

## 7. Business Model and Pricing

Specific pricing is not publicly disclosed. Based on the product and customer profile, the likely structure is a monthly or annual SaaS subscription per seat or per user (likely $2,000-$8,000/month for a typical customer), possibly tiered based on number of AI sequences run, number of contacts enriched, or number of CRM seats integrated. The "one-to-one outbound consulting included" suggests the consulting is bundled into the platform price, not sold separately â€” this creates higher ACV but also higher cost-to-serve.

Competitive pricing context: Apollo Pro is $99/user/month; Outreach starts at $100+/user/month; Clay runs $149-$800+/month. A full DIY stack totals $500-$3,000/month before counting RevOps labor. Topo's positioning as a replacement for the full stack should command a premium justified by the consolidation and labor replacement value.

Target customer economics: If a customer is spending $140K/year on an SDR agency (Cabinet's case) and Topo charges $30-50K/year, the ROI is clear even before measuring incremental pipeline. For the early-stage company replacing 3 hours/day of founder time, the opportunity cost framing is even more compelling.

---

## 8. Competitive Landscape

Full AI SDR platforms: Artisan, 11x, Ava (Artisan's AI SDR) â€” AI-native SDR replacement tools positioning similarly to Topo. Artisan has raised significant venture capital and is growing rapidly. This is the most direct competitive set.

GTM tooling consolidators: Clay â€” the most sophisticated prospect enrichment and automation tool in the current stack. Clay is not end-to-end (no native sequencing, no CRM-native execution) but is extremely powerful and has a large developer/operator community. Apollo.io is now building toward a more complete platform with sequences, enrichment, and some AI features.

Sequencing platforms: Outreach, Salesloft â€” established enterprise outbound platforms adding AI features. High existing customer bases and enterprise relationships.

AI point tools: Instantly, Smartlead â€” high-volume AI email tools focused on deliverability and volume rather than personalization quality.

The key competitive differentiation question: what separates Topo from Artisan's Ava, which is raising significant capital and positioning nearly identically? The answers likely lie in customer segment focus, geographic presence (Topo is Paris-based, Artisan is US-focused), the consultant bundling model, and the specific model accuracy on company-trained context.

---

## 9. Expansion Path

Phase 1 (current): Land B2B SaaS companies with 20-200 employees through content marketing (customer case studies), YC network referrals, and direct outbound. Build product-market fit evidence across different company types and GTM motions.

Phase 2: Move up-market to Series B+ companies with established sales teams. The use case shifts from "replace the SDR" to "augment 10 SDRs and make them each 3x more productive." This increases ACV significantly without requiring a fundamentally different product.

Phase 3: Expand the platform from outbound to the full GTM motion â€” inbound lead scoring, account-based marketing (ABM) coordination, post-meeting follow-up automation, renewal and expansion signals. The outbound signal-and-sequence infrastructure naturally extends into other sales workflow automation.

Phase 4: Enterprise penetration â€” Salesforce-native integrations, SOC 2 compliance, SSO, admin controls, and the enterprise features required to sell to 500+ employee companies with formal IT procurement.

Geographic expansion: Currently selling to companies regardless of geography (US, UK, France evident in customer base). A Paris base could become a distribution advantage for European enterprise customers if positioned as a European-headquartered alternative to US-based GTM tools.

Platform / ecosystem play: CRM-native execution (HubSpot, Salesforce) is already the strategy. Building a marketplace of signal data sources or becoming the orchestration layer that third-party signal tools plug into creates platform-like defensibility.

---

## 10. What Is Missing from Public Data

ARR and growth rate are not publicly disclosed. The company claims 150+ companies but does not disclose revenue, churn, or expansion revenue metrics. Pricing is entirely undisclosed. The competitive differentiation from Artisan (the most well-funded direct competitor) is not articulated in public materials. The consultant bundling model is operationally intensive â€” how the consulting expertise scales as customer count grows (whether it is a bottleneck or a competitive advantage) is unknown. Data sourcing depth is unclear â€” what proprietary data sources Topo accesses vs. what is re-sold through standard providers (Apollo, ZoomInfo data is available to any tool at comparable cost). The Paris-based team creates some ambiguity about GDPR compliance for the data sourcing component. The email open rate claim from the Cabinet case study (53%) is an outlier â€” typical cold email open rates are 20-40%; whether this is cherry-picked or representative is important.


---

## 11. Founder Interview Questions

1. Dan, you scaled Aircall's strategic sales from $10M to $120M ARR â€” exceptional pattern recognition on enterprise GTM motion. How specifically does that experience translate to what Topo does: are you selling to people who look like who you sold to at Aircall, and are you building tools for how you managed your team?

2. Artisan has raised $25M+ and is building nearly identically positioned products with aggressive go-to-market. When you encounter Artisan in a deal evaluation, what is your win rate, and what are the dimensions on which customers choose Topo over them?

3. Your customer stories show impressive outcomes (Nike, Walmart, Bose meetings for Sifflet; 53% open rates for Cabinet). What does an underperforming Topo deployment look like â€” what are the most common failure modes, and what percentage of customers achieve outcomes significantly below the case study metrics?

4. The "dedicated outbound expert" bundled with the platform is compelling but operationally intensive. As you scale from 150 to 500 to 1,000 customers, how does that expert layer scale â€” is it a margin headwind, a competitive moat, or eventually a constraint?

5. Your signal monitoring covers LinkedIn, G2, and GitHub. What is the mechanism for accessing this data â€” are you scraping, using official APIs, or purchasing licensed data â€” and how does that data acquisition approach compare in cost and risk to what established data providers offer?

6. GDPR is material for a Paris-based company processing European contact data for outbound purposes. How do you handle GDPR compliance for your customers' outbound campaigns, and has it created any meaningful friction in selling to European companies?

7. Clay is often the first tool a sophisticated B2B operator builds their outbound stack on. Many of your potential customers might already be Clay power users with sophisticated enrichment workflows. How do you sell against "we already have Clay + Outreach and a RevOps person managing it" â€” and is Clay a competitor, a complement, or an acquisition target?

8. Your founding team has strong business and technical backgrounds. Given how technically sophisticated the data sourcing and AI training pipeline is, who are the key technical hires that built the current product â€” and what is the engineering team composition?

9. You describe training the AI agent on each customer's CRM, call transcripts, and knowledge base â€” but the quality and completeness of CRM data varies enormously between customers. How do you handle the cold-start problem when a new customer has poor CRM hygiene, few call recordings, and minimal structured positioning content?

10. What does "in-market" really mean in your signal detection â€” specifically, if a company posts a job for a data engineer and Sifflet (a data observability platform) targets them, how do you distinguish between a signal that suggests purchase intent vs. a hiring event that actually indicates the company is solving the problem in-house rather than buying software?
