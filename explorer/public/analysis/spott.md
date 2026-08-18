# Spott — Investment Memo

**Batch:** W25 | **Founded:** 2024 | **Team:** 15 | **Location:** Leuven, Belgium
**Tagline:** AI-native ATS/CRM for recruiting firms
**Website:** https://spott.io
**YC Partner:** Tom Blomfield (Monzo founder)

---

## 1. Industry Reality and Underlying Pain

The recruitment and staffing industry runs on information — candidate profiles, client relationships, job orders, placement history — but the software designed to manage that information has become a structural liability rather than an asset. The dominant ATS/CRM platforms serving recruitment agencies (Bullhorn, Vincere, Jobadder, Carerix) were architected a decade or more ago, before modern AI capabilities existed. They were designed to store and retrieve records, not to understand relationships, surface insights, or automate judgment-intensive tasks.

The consequence is a workflow tax that compounds daily. A typical agency recruiter spends 40–60% of their working hours on administrative tasks: updating candidate records, logging call notes, formatting CVs, searching the database with Boolean strings, sending email templates, generating client reports, and managing compliance documentation. The ATS was supposed to reduce this burden; instead, it has often increased it by creating a mandate to keep records current that adds work without removing it.

The problem is not that recruiters use the wrong tools — it is that the tools available are structurally incapable of doing what modern AI can do. Boolean search is the current standard for matching candidates to job orders in most ATS platforms; semantic matching has been technically feasible for years but is absent from legacy systems. CV parsing errors require manual correction. Email outreach templates exist but do not personalize automatically based on candidate profile context.

The legacy vendors know they have a problem. Their response has been to acquire or partner with AI point solutions — chatbots for candidate outreach, separate matching engines, standalone analytics platforms — and integrate them via APIs on top of existing architecture. The result is a bolt-on experience: the AI capabilities are disconnected from the core data model, require separate logins, and create rather than eliminate workflow friction. As one customer articulated: "AI as a bolt-on will always be a bolt-on unless they set fire to it and start again."

---

## 2. Why This Problem Deserves a Company Now

**Incumbent technical debt creates a window.** Bullhorn, Vincere, and their peers have codebases built over 10–15 years on pre-AI architectures. Rebuilding from scratch is existentially threatening to them — it would disrupt existing customers, require cannibalizing current revenue, and take years. Spott, building with no legacy constraints, can embed AI at the data model level from day one.

**The replacement cycle is accelerating.** Recruitment firms that tried to add AI to legacy systems are experiencing firsthand why it does not work. The customer evidence is accumulating: Alexander Lyons Solutions replaced 15+ bolt-on tools with Spott and eliminated team complaints entirely. This pattern is repeating across the industry.

**Recruiting is a highly measurable workflow.** Every placement is a revenue event. The connection between software capability and business outcome (more placements, faster) is direct and quantifiable. This makes it easier to demonstrate ROI and shorter to close enterprise contracts than in workflows where software impact is diffuse.

**EU regulatory environment favors compliant AI-native vendors.** GDPR, ISO 27001, and emerging EU AI Act requirements create compliance overhead that legacy platforms handle patchwork. Spott's EU-native architecture (ISO 27001 certified, GDPR compliant, EU-hosted) positions it favorably with European agencies that face regulatory scrutiny on how candidate data is stored and processed.

---

## 3. What Customers Did Before

Recruitment firms have addressed the gaps in legacy ATS/CRM platforms through an accumulation of bolt-on tools:

**The bolt-on stack:** A typical firm using Bullhorn or Vincere would add: a separate matching engine for AI-powered search, a separate email automation tool for outreach, a separate analytics/reporting tool, a separate data enrichment service to fill profile gaps, and a separate communication platform for WhatsApp or SMS outreach. Alexander Lyons Solutions had 15 such tools before switching to Spott.

The cost is not just the sum of subscription fees — it is the integration overhead (broken APIs, data sync delays, record duplication), the training burden (each tool has its own UX), and the cognitive load on recruiters who must switch contexts across tools for every action.

**Manual database management:** Many firms have large candidate databases (50,000–500,000+ records) that have become effectively unusable because records are incomplete, email addresses are outdated, and LinkedIn URLs are missing. Without automated enrichment, these databases decay rather than compound in value.

**Boolean search:** The standard for database search in legacy ATS platforms. Boolean strings are powerful but require training, are time-consuming to construct, and miss semantically equivalent candidates who used different terminology in their CV.

---

## 4. Product Mechanics

Spott is designed as a unified platform eliminating the need for the bolt-on stack:

**Unified ATS and CRM:** All core ATS functions (job order management, candidate tracking, pipeline stages, placement recording) and CRM functions (client contacts, relationship history, BD pipeline) in a single data model. No separate systems, no API sync, no context switching.

**AI candidate matching:** Semantic search replaces Boolean. A recruiter posts a job order and Spott surfaces the most relevant candidates from the database using language-model-level understanding of skills, roles, and context. The Alexander Lyons case study reports that finding suitable candidates went from complex Boolean string construction (minutes to hours) to seconds.

**Data enrichment:** Spott automatically enriches candidate profiles — filling in missing LinkedIn URLs, email addresses, and phone numbers — in the background without recruiter intervention. A firm with 150,000 candidates and missing contact information finds those records becoming usable overnight without manual effort.

**Candidate engagement automation:** Outreach that feels personalized but does not require manual composition for each candidate. Spott maintains conversation history in context, surfaces relevant candidates based on real-time job orders, and automates follow-up sequences.

**Business development tools:** Tracks client relationships, surfaces marketable candidates to pitch to clients, and generates polished candidate presentations on behalf of the recruiter.

**Analytics and reporting:** Pipeline visibility at the firm and individual recruiter level — placement rates, retainer fee tracking, bottleneck identification.

**AI workflow agents:** Agents that run across the recruitment workflow — generating job descriptions, suggesting outreach timing, flagging stale pipeline stages, producing weekly digests. The July 2026 update introduced the Marketing Suite, DocuSign eSignatures, Ask AI for job descriptions, multi-language job posts, and automatic Company Portal publishing.

**Migration path:** Spott's 4-week structured migration process handles data transfer from legacy systems, including field mapping, data validation, and parallel operation during transition.

---

## 5. Key Wedge and Differentiation

**AI as architecture, not feature:** The central positioning claim — validated by the Alexander Lyons Solutions case study — is that Spott's AI capabilities are structurally different from bolt-on AI because they share the same data model as the core ATS/CRM. When the matching engine, the enrichment service, and the outreach tool all read from and write to the same candidate record, they compound rather than conflict.

**Speed of product development as a differentiator:** Alexander Lyons Solutions specifically cited Spott's feature velocity as a purchasing criterion — a requested feature was delivered within hours, not weeks. For an early-stage SaaS company competing against entrenched incumbents, shipping speed is a product moat that incumbents cannot easily replicate without disrupting their existing customer base.

**EU-native compliance posture:** ISO 27001, GDPR compliance, and EU-hosted infrastructure give Spott a cleaner compliance story with enterprise customers doing security reviews. The BeNeLux market (Belgium, Netherlands, Luxembourg) is Spott's home geography and represents a defensible initial beachhead where EU data sovereignty concerns are acute.

**Founder domain depth:** The three founders come from McKinsey, Bain, and BCG — with specific experience in HR tech, recruitment agency data, and ML pipeline building for recruitment firms. Samuel Smeys (CTO) specifically built data and ML pipelines for UK, US, and EU recruitment agencies at BCG — the product architecture decisions reflect first-hand knowledge of what data actually looks like in production recruitment databases.

---

## 6. Customer Profile

**Primary target:** Boutique-to-mid-size recruitment and staffing agencies, typically 5–100 recruiters, operating a 360 model (consultants own both client and candidate relationships) or specialized vertical staffing models. The ideal customer:
- Has an existing ATS they are frustrated with (Bullhorn, Vincere, Carerix, Jobadder)
- Has a candidate database that has become a historical archive rather than an active working tool
- Has added multiple bolt-on tools to compensate for ATS gaps and is paying the maintenance and integration overhead
- Is growing and needs tech infrastructure that grows with the business

**Named customers/case studies:** Alexander Lyons Solutions (~15 recruiters, 20-year firm, 360 model, previously on Vincere), McIlwain Solutions (Savanna McKellar), March Consultants (Mark Maynard), United Consulting (Kristof Stevens), FreelanceRepublik (Guillaume Lepercq — 150,000 candidates), HW Anderson (Peter Henry).

**Geography:** Primarily UK and BeNeLux markets based on customer names and company location. UK is the largest market for independent recruitment agencies in Europe by count, making it a natural expansion market from Belgium.

**Economic buyer:** Firm owner or MD (as in Alexander Lyons Solutions, HW Anderson). The decision to switch ATS is a firm-level decision because it involves data migration and workflow disruption for the entire team.

---

## 7. Business Model and Pricing

No public pricing is disclosed. Reasonable inferences based on the market and product positioning:

**Per-seat SaaS subscription:** Standard in the recruitment software market. Likely priced per recruiter per month, with annual contracts preferred. Comparable products (Bullhorn, Vincere) price in the range of $100–$300/recruiter/month depending on module selection and contract length.

**Minimum seat thresholds:** Enterprise-style contracts likely require a minimum number of seats to ensure the data network effects (more users = richer database = better AI matching) function properly.

**Migration and onboarding fees:** The structured 4-week migration process represents real labor cost for Spott. Whether this is charged as a setup fee or absorbed as a customer acquisition cost affects unit economics.

**Add-on modules:** The Marketing Suite, DocuSign integration, and Company Portal features suggest a modular pricing model where core ATS/CRM is the base and functional modules are priced as add-ons.

**Revenue model considerations:** A 15-person firm that replaces 7+ tools at $50–$200/month per tool would be paying $350–$1,400/month previously. If Spott captures that consolidated spend at higher efficiency, the economic case for the customer is strong.

---

## 8. Competitive Landscape

**Bullhorn:** The category leader for mid-to-large staffing agencies, particularly in the US. Strong in temp/contract staffing workflows, deep integration ecosystem, broad market penetration. Architecturally legacy — AI capabilities are acquired or bolted on. High implementation cost and complexity.

**Vincere:** Popular in the UK and ANZ markets for boutique-to-mid recruitment agencies (the exact Spott target). Alexander Lyons Solutions specifically moved from Vincere to Spott, providing detailed product comparison data.

**Carerix:** BeNeLux market leader. EU-native, long-established. Spott's blog explicitly compares Carerix vs. Spott, suggesting direct competitive overlap in the home geography.

**Salesforce-based tools (Bullhorn Recruitment Cloud, Byner, Seven20, Asymbl):** Salesforce platform-based recruiting tools. Strong in customization and enterprise integration but carry the platform tax of Salesforce licensing and the bolt-on AI limitations.

**Teamtailor, Greenhouse, Lever:** ATS tools primarily designed for internal HR/talent acquisition teams, not recruitment agencies. Different use case.

**Loxo, Crelate:** US-focused AI-enhanced ATS/CRM for recruiting agencies. Earlier movers on AI-native positioning. Spott's primary geographic competition in expansion to the US market.

**Key competitive question:** How does Spott defend against Bullhorn releasing a genuine AI-native rebuild and leveraging its customer base to block Spott's expansion? The incumbent response is the primary competitive risk.

---

## 9. Expansion Path

**Geographic expansion:** From BeNeLux home base to UK (natural — English-language market, Europe's largest recruitment agency market), then to ANZ (Vincere's stronghold), and ultimately the US (the largest recruitment agency market globally).

**Temp and contract staffing:** The current product appears most focused on perm (permanent placement) recruitment workflows. Temp/contract staffing has additional complexity (timesheet management, payroll integration, contractor compliance) but represents a larger volume market.

**Staffing firm verticals:** Some staffing specializations (healthcare staffing, IT staffing, executive search, blue-collar logistics) have distinct workflow requirements that reward vertical-specific features. Building vertical modules on top of the core platform could expand the addressable market.

**AI agents for candidates:** The current product focuses AI automation on the recruiter workflow. Future expansion could include candidate-facing AI agents — chatbots that maintain candidate relationships, answer application status questions, and conduct initial screening.

**Analytics and business intelligence:** As Spott accumulates placement and pipeline data across a large customer base, there is potential for benchmarking and industry intelligence products — helping firms understand their performance relative to market peers.

---

## 10. What Is Missing from Public Data

- **Revenue and ARR:** No public figures. Founded 2024, W25 batch, 15 employees suggests early revenue stage but growing.
- **Customer count and average ACV:** The case studies reference firms of 15–50 recruiters. Understanding the distribution of firm sizes and average contract value is critical for projecting growth.
- **Geographic revenue split:** What percentage of revenue comes from BeNeLux vs. UK vs. other markets?
- **Churn rate:** ATS switching is painful, which creates stickiness once adopted, but the actual net dollar retention after the first 12 months is unknown.
- **Temp/contract staffing capability:** Current public materials focus on perm staffing workflows. Whether Spott supports temp billing and timesheet management is unclear and materially affects addressable market.
- **Competitive win rate vs. incumbents:** What percentage of new customers are greenfield vs. replacement of legacy systems? The replacement thesis is compelling but the win rate against entrenched Bullhorn/Vincere installs is unknown.
- **US market readiness:** Whether Spott has begun US sales motions and what the product gaps are for US compliance requirements (state employment law, W-2 vs. 1099, etc.) is unknown.

---

## 11. Founder Interview Questions

1. Your founding team came from McKinsey, Bain, and BCG. How much of your current product architecture came from first-hand experience with recruitment agency data at BCG (Samuel), and what did you get wrong in your initial assumptions about the product?

2. You currently have named customers in the UK and BeNeLux. What is your ARR today, what is your average ACV, and what does the revenue split look like between geographies?

3. The Alexander Lyons Solutions case study is compelling — 15+ tools replaced, zero team complaints. What does your churn rate look like in the first 12 months post-onboarding, and what are the top two reasons customers churn when they do?

4. Bullhorn is the category leader, particularly in the US. You are entering a market where Bullhorn has deep relationships and significant switching cost leverage. What is your specific strategy for winning against Bullhorn — and have you competed against them directly yet?

5. Your product appears focused on perm staffing. Does Spott support temp/contract staffing workflows (timesheet, billing, contractor compliance), and if not, is that on the roadmap? That market is significantly larger by transaction volume.

6. The US recruitment agency market is the biggest in the world, but you are based in Belgium and ISO 27001 certified for EU data hosting. How do you handle US data residency requirements, employment law differences (1099/W-2, state-specific compliance), and what is your US go-to-market timeline?

7. Tom Blomfield (Monzo) is your YC group partner. How has that relationship been practically useful — has he opened specific doors in UK fintech-adjacent recruiting firms, or is his value primarily in company-building advice?

8. You describe your feature velocity as a differentiator (a feature request delivered within hours). At 15 people, how do you maintain that as you scale? What is your current engineering team size, and what does your development process look like?

9. The AI matching and enrichment features are central to your value proposition. What is the accuracy of your semantic matching today — specifically, what percentage of top-3 match results would a senior recruiter agree are genuinely relevant, and how does that compare to Boolean search?

10. Recruitment software has a long history of failed AI bolt-ons. What is your specific technical approach to embedding AI in the core data model — and how do you prevent your own AI features from becoming siloed over time as the product scales in complexity?
