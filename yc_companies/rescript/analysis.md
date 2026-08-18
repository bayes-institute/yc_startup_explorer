# Rescript -- Investment Memo

**Batch:** S24 | **Stage:** Early / Seed | **Location:** Washington, DC
**Tagline:** AI for Legal & Public Policy Teams
**Website:** https://rescript.ai
**Funding:** YC, General Catalyst, Floodgate

---

## 1. Industry Reality and Underlying Pain

Regulatory compliance is one of the most expensive, consequential, and inefficiency-laden functions
in large enterprises and law firms. The global regulatory environment has compounded in complexity
for two decades: healthcare companies must simultaneously track FDA guidance, CMS rules, state-level
pharmacy regulations, and emerging AI governance frameworks; retailers must monitor labeling laws,
sustainability regulations, and consumer protection rules across dozens of US states and international
jurisdictions; financial services firms track CFPB, OCC, SEC, CFTC, and FINRA -- each changing constantly.

The volume of regulatory change is staggering. The US federal government alone publishes tens of
thousands of pages in the Federal Register annually. State legislatures collectively pass thousands
of bills per session. Regulatory agencies issue guidance documents, no-action letters, enforcement
actions, and interpretive rules that have practical compliance implications even without carrying
the formal weight of enacted law. Each change potentially requires legal review, stakeholder
notification, and policy or process updates within the organization.

The fundamental problem is that this is a text-processing problem disguised as a legal problem.
Teams of lawyers and compliance officers at large enterprises spend thousands of hours per year
manually monitoring regulatory sources, reading documents, and making relevance determinations.
At AmLaw100 law firms, associates performing this work bill $300-$700/hour for tasks that are
primarily reading and summarization.

---

## 2. Why This Problem Deserves a Company Now

LLMs in 2023-2024 crossed the capability threshold needed to make autonomous regulatory
intelligence tractable at scale:

**Reading dense legal text.** Foundation models can now parse regulatory documents -- statutes,
agency guidance, proposed rules, comment letters -- with sufficient comprehension to extract
material provisions and interpret their practical implications. Earlier NLP approaches (keyword
search, named entity recognition) could identify that a document existed and flag it for human
review; they could not interpret its meaning or applicability.

**Cross-jurisdictional reasoning.** An LLM can determine that a California Privacy Rights Act
provision applies to a specific product feature in a way that Colorado's Consumer Data Protection
Act does not -- and explain the distinction. This is genuinely agentic reasoning about legal
content, not document retrieval.

**Proactive monitoring.** Agentic frameworks allow continuous monitoring of regulatory sources --
scraping federal registers, state legislature databases, and agency websites -- and triggering
interpretation workflows automatically when new material is published.

The founder backgrounds -- Nikhil Ajjarapu (Princeton CS + Public Policy, Salesforce Public Sector,
Air Force Cloud) and Alexander Pesendorfer (Princeton CS + Stats + ML, derivatives marketplace) --
are unusually well-matched to this problem.

---

## 3. What Customers Did Before

Large enterprises and law firms had three primary categories of regulatory intelligence tools:

**Document repositories and search platforms.** Bloomberg Law, Westlaw, and LexisNexis provide
comprehensive regulatory databases with sophisticated search. These are powerful for known-universe
searches but require the user to know what to search for. They do not proactively monitor for
changes, identify organizational impact, or recommend action. Annual subscriptions run $10K-$100K+
per seat depending on the platform and access tier.

**Specialized regulatory tracking services.** MultiState Associates, StateTrack, Quorum, and
FiscalNote aggregate regulatory and legislative activity and deliver it via alerts and dashboards.
These are better at continuous monitoring but are primarily aggregation and alert services -- they
deliver the document with minimal interpretation.

**Outside counsel at AmLaw100 firms.** For the most consequential regulatory questions, corporations
engage outside counsel at $300-$700/hour for associate-level regulatory analysis. This is the gold
standard for quality but prohibitively expensive for routine monitoring.

---

## 4. Product Mechanics

Rescript is an agentic AI platform operating across three functional layers:

**Aggregation.** Continuous ingestion of regulatory content from federal agencies, state
legislatures, and international regulatory bodies. The coverage breadth -- "global regulations"
-- is a significant data infrastructure investment. Sources include the Federal Register, agency
dockets, state legislative databases, and international regulatory bodies.

**Tracking and monitoring.** Automated diff tracking between prior and current regulatory
versions. When a rule is amended, Rescript identifies what changed, not just that something
changed. This is a materially different capability from services that alert users to new document
filings without showing what substance changed.

**Interpretation and action recommendation.** The AI interprets the relevance and organizational
impact of regulatory changes relative to the customer's business context -- not just "this
regulation changed" but "this change affects your product in these three states and requires
updating these policies." The platform accepts natural-language questions and returns answers
grounded in specific documents, with citations and jurisdictional context.

---

## 5. Key Wedge and Differentiation

**Regulatory data coverage as a moat.** Aggregating and maintaining comprehensive regulatory
coverage across jurisdictions (federal, state, international) requires years of investment in
data infrastructure and source relationships. The companies that have done this at scale
(Bloomberg, LexisNexis, FiscalNote) have multi-decade head starts, but they built their data
infrastructure for search, not AI-native interpretation.

**AI interpretation vs. AI search.** The critical differentiation from Bloomberg Law and Westlaw
-- which are adding AI features -- is the nature of the AI application. Those platforms add AI
search (find me documents relevant to this query). Rescript builds AI interpretation (here is
what this regulatory change means for your organization and what you should do). This is a
higher-order capability requiring domain expertise built into the prompting, retrieval, and
reasoning architecture.

**Customer base diversity.** Having validated customers across AmLaw100 law firms, Fortune 100
corporations, and trade associations in healthcare, retail, and fintech demonstrates multi-vertical
applicability. Most regulatory tech companies have deep penetration in one vertical but struggle
to generalize across sectors. Rescript's breadth, if genuine, is unusual and valuable.

---

## 6. Customer Profile

Rescript has identified three distinct customer archetypes:

**AmLaw100 law firms.** Regulatory practice groups that currently deploy associates to perform
monitoring and summarization work. For a law firm, Rescript is an efficiency and quality tool --
it reduces the associate hours billed to clients for routine monitoring while freeing attorneys
for higher-value interpretation and strategy work. The complication: law firms are conservative
technology adopters and have historically resisted tools that appear to reduce billable hours.
The framing must be "enhances quality and throughput" rather than "replaces associates."

**Fortune 100 corporations.** In-house legal, regulatory affairs, and government relations teams.
The value proposition is reducing outside counsel spend and increasing the in-house team's speed
and coverage. Buying decision: General Counsel, VP of Regulatory Affairs, VP of Government
Relations. These buyers have meaningful discretionary budgets and are motivated by cost reduction
and competitive intelligence.

**Trade associations.** Organizations (PhRMA, NRF, SIFMA, US Chamber affiliates) that track
regulation on behalf of member companies. For a trade association, Rescript is a member service
platform -- it enables the association to deliver faster, more comprehensive regulatory
intelligence to members as a competitive differentiator for membership.

---

## 7. Business Model and Pricing

Not publicly disclosed. The most likely model given the customer profile is enterprise SaaS with
annual contracts. Given AmLaw100 and Fortune 100 customers, ACV is likely $50K-$500K+ per
customer. Early design-partner contracts may be lower while validating the product, with
ratcheting terms as usage grows. A professional services component (onboarding, customization)
is likely in early enterprise deals -- common in regulatory tech.

At 2 team members and backed by General Catalyst and Floodgate, Rescript appears to be in the
design-partner phase -- working closely with a small number of reference customers before a
broader sales motion. This is the correct approach for an enterprise regulatory intelligence
product, where reference customers and case studies are the primary sales tool.

---

## 8. Competitive Landscape

**Document repository incumbents:** Bloomberg Law, Westlaw (Thomson Reuters), LexisNexis -- these
have decades of regulatory content and search infrastructure. They are adding AI features but
building on document-retrieval architectures not designed for AI-native interpretation.

**Regulatory aggregation platforms:** FiscalNote (public company, SPAC'd, ~$350M total raised,
struggled post-IPO) -- the most direct public market comparable. FiscalNote built a regulatory
intelligence business on aggregation and stakeholder mapping, not AI interpretation. Its post-SPAC
performance has been difficult, which informs both the ceiling risk and the opportunity.

**AI-native legal tools:** Harvey AI (legal AI, primarily transactional work -- M&A, contracts),
Lexion (contract management), Ironclad (contract lifecycle management), Norm AI (regulatory
compliance, more focused on policy interpretation for enterprises -- perhaps the closest AI-native
competitor to Rescript in the regulatory interpretation space).

---

## 9. Expansion Path

**Near-term:** Deepen coverage quality and interpretation accuracy within existing customer
verticals (healthcare, retail, fintech). Depth within a vertical is more defensible than breadth
across many verticals at low quality.

**Medium-term:** Expand jurisdiction coverage internationally. EU regulatory complexity (GDPR,
AI Act, Digital Services Act, pharmaceutical regulations) is enormous and a priority concern
for every Fortune 100 company with EU operations. UK, Canada, and Asia-Pacific regulatory
environments represent additional significant markets.

**Long-term:** The natural endpoint is a real-time regulatory nervous system for global
enterprises -- where any team member can ask "does this product feature comply with regulations
in these 10 markets?" in natural language and get a grounded, citation-backed answer in seconds.
Extensions into internal policy interpretation, M&A regulatory due diligence, and government
contract compliance represent adjacent TAMs that use the same underlying AI interpretation.

---

## 10. What Is Missing from Public Data

- Revenue and customer count -- at 2 founders and early stage, how many paying customers are live?
- Specific jurisdiction and regulatory domain coverage currently aggregated
- How "identifying how organizations should respond" works in practice -- structured action
  recommendations, AI-drafted memos, or policy change suggestions?
- The liability and error model -- if Rescript misinterprets a regulation that a customer acts on,
  what is the commercial and legal exposure?
- Differentiation depth vs. FiscalNote and Norm AI in a live customer evaluation
- The law firm go-to-market nuance -- are firms licensing for internal use, using for client
  deliverables, or reselling as a service offering?

---

## 11. Founder Interview Questions

1. How many paying customers do you have today, and what is your current ARR -- broken down by
customer type (law firms, corporations, trade associations)?

2. What jurisdictions and regulatory domains does your platform currently cover, and what is your
data sourcing strategy -- scrapers, official APIs, licensed databases, or direct partnerships?

3. When your AI identifies how an organization should respond to a regulatory change, what does
that output look like in practice -- a structured alert, an AI-drafted memo, a list of policy
actions -- and how does the customer actually use it?

4. What is your liability model if the AI makes a material error in interpreting a regulation
that a customer acts on -- have you encountered this scenario, and how did you handle it?

5. How does your interpretation capability compare to FiscalNote, which has been building
regulatory intelligence infrastructure for over a decade with substantial funding?

6. Walk me through a specific real example -- a regulatory change your system identified, how
it interpreted the organizational impact, and what action it recommended.

7. What does the law firm sales motion look like specifically -- are AmLaw100 firms using Rescript
to reduce associate hours, to provide better client deliverables, or both -- and how do you
navigate the concern that you are compressing billable work?

8. Nikhil, your background spans both CS and Public Policy at Princeton -- what does the policy
training specifically contribute to how you think about interpretation quality and the edge cases
that matter most to customers?

9. General Catalyst and Floodgate are both on the cap table -- what are their expectations for
the next 12-18 months, and how are they specifically helping beyond capital?

10. The regulatory intelligence market has incumbents (Bloomberg, LexisNexis, Westlaw) with
decades of content moats and financial resources to build AI in-house -- what is your path to
becoming the default platform rather than a niche tool, and what is the milestone that signals
you have won the category?
