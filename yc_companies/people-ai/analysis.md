# People.ai — VC Investment Memo

**Batch:** S16 (Summer 2016)
**Stage:** Late-stage growth (post-Series C)
**Team Size:** 300
**Location:** San Francisco, CA
**Website:** people.ai (current product brand: Backstory)
**Total Funding:** $100M+ (Lightspeed Venture Partners, Andreessen Horowitz, ICONIQ Capital, Mubadala)

---

## 1. Industry Reality and Underlying Pain

Enterprise sales organizations are sitting on a paradox: they have more data than ever — CRM records, email threads, call recordings, calendar events, sales engagement logs — and yet they are chronically unable to answer the questions that matter most. Which deals in the forecast are actually real? Which are going quiet? Why is this enterprise stuck? What should the rep do next?

The CRM is the canonical answer to "where does sales data live," but CRM data is notoriously incomplete and stale. Reps log selectively, update fields inconsistently, and spend meaningful time on data entry that has no direct bearing on closing deals. The result is that sales managers run their pipeline reviews off a system they do not fully trust, make forecasting decisions based on rep-reported optimism rather than observed activity patterns, and often discover deal risk only after it has become deal loss.

The underlying pain is not a lack of data — it is a lack of signal. Deal outcomes correlate with activity patterns: email response rates, stakeholder engagement breadth, meeting cadence, competitive mentions, champion behavior. Extracting those signals from raw communication data, connecting them to specific deals, and generating an actionable recommendation requires a level of synthesis that human managers cannot do at scale.

People.ai was built on the premise that AI could automate the ingestion of activity data from primary sources, map that data to CRM deals without requiring rep input, and surface actionable intelligence for sellers, managers, and operations leaders.

---

## 2. Why This Problem Deserves a Company Now

When People.ai was founded in 2016, the hypothesis was ahead of the market. By 2024-2026, the thesis has been both validated and stress-tested:

**The problem persists and has intensified.** Enterprise sales complexity has grown: more stakeholders per deal, longer buying cycles, more competing vendors, and more communication channels (email, Slack, Teams, video calls, Zoom recordings). The signal-to-noise problem in sales data is worse, not better.

**LLMs change the product surface dramatically.** The current "Backstory" product positioning — "get a direct answer on every deal, backed by evidence" — is a GPT-4-era upgrade from the original dashboards-and-signals product. Natural language answers to deal questions are a step-change in usability over chart-based analytics.

**The data moat has compounded for nearly a decade.** People.ai has been ingesting activity data from enterprise customers since 2016. The pattern recognition built on 300+ customer accounts and years of deal outcomes is a genuine competitive asset that a new entrant cannot replicate quickly.

---

## 3. What Customers Did Before

Before People.ai, enterprise sales teams relied on:

- **Manual CRM hygiene:** Reps logging calls, emails, and meeting notes by hand — universally despised, inconsistently done, and producing incomplete records.
- **Sales engagement platforms (Outreach, Salesloft):** Track outbound activity from the platform but miss organic email conversations and do not map activity to CRM opportunities.
- **Conversation intelligence (Gong, Chorus):** Record and transcribe sales calls, surface coaching insights, but focus on individual call quality rather than deal-level portfolio intelligence.
- **Manual pipeline reviews:** Weekly manager-rep conversations with accuracy dependent on rep candor.
- **Spreadsheet forecasting:** Bottom-up forecast rolled up through managers with significant subjective adjustment at each layer.

The gap People.ai targets is the synthesis layer — connecting all activity signals to deals, across all communication channels, and generating a forward-looking view of deal health.

---

## 4. Product Mechanics

The current "Backstory" product operates in three phases:

**Capture everything:** People.ai ingests communication and activity data from email systems, calendar, call recordings, and sales engagement platforms automatically, without requiring rep input. Data is mapped to CRM opportunities and accounts.

**Connect activity to deals:** The platform AI layer matches email threads, meetings, and call recordings to specific opportunities, identifies stakeholders, tracks engagement breadth (how many people on the buying side are engaged), and monitors activity patterns.

**Get a direct answer:** The Backstory interface delivers natural language answers to deal questions: which deals are going quiet, what is causing a specific deal to stall, whether the forecast is defensible, and what actions the rep or manager should take next.

The differentiation from the original People.ai product is the shift from "here is your activity data in a dashboard" to "here is a direct answer to your question, backed by evidence." The LLM layer does the synthesis work that previously required a manager or RevOps analyst to interpret charts.

**Key customers:** OpenAI, Red Hat, AMD, Zscaler, Databricks, Elastic, Cyberark, Cohesity — strong penetration in B2B tech sales organizations with large enterprise deal sizes and complex sales motions.

---

## 5. Key Wedge and Differentiation

**Activity capture as the data moat.** People.ai core infrastructure — capturing email, calendar, and meeting data without requiring rep action — is the foundational differentiation. This is technically non-trivial and has been refined over nearly a decade.

**Completeness of the activity record.** Gong captures calls; Outreach captures outbound sequences. People.ai captures everything, including organic email conversations and calendar events not logged in the CRM. This completeness is the input quality that makes downstream AI analysis trustworthy.

**Backstory natural language interface.** Positioning the product as delivering "direct answers, backed by evidence" rather than dashboards is a smart evolution. Revenue leaders do not want more charts — they want to know if the quarter is real.

**Enterprise brand and reference customer depth.** Ten years of enterprise relationships with Zoom, PTC, and Hexagon PPM create procurement credibility that is hard to replicate.

---

## 6. Customer Profile

**Primary buyer:** VP of Sales, Chief Revenue Officer, or VP Revenue Operations at a B2B enterprise company with a complex direct sales motion. Deal sizes typically $100K+ ACV, multi-stakeholder buying processes, and 30-90+ day sales cycles.

**End users:** AEs (deal intelligence, next steps), Sales Managers (pipeline review preparation, deal coaching), RevOps (forecast accuracy, process adherence), and CRO (portfolio health, forecast confidence).

**Ideal customer:** A 200-2,000 person B2B software or technology company with a field sales team of 50+ reps, using Salesforce or HubSpot as CRM, Zoom or Teams for calls.

---

## 7. Business Model and Pricing

No specific pricing is publicly available. Based on industry comparables:

- **Per-seat subscription:** The standard model in sales tech. Likely $50-150/user/month for AE seats, with higher tiers for manager and RevOps analytics.
- **Platform fee plus seats:** A base platform fee for the data infrastructure plus per-seat licensing.
- **Enterprise ACV:** Given the customer profile, ACV is likely $50K-$500K+ per customer, with upside from seat expansion.

The $100M+ in funding across Lightspeed, a16z, ICONIQ, and Mubadala implies significant revenue at scale. At 300 employees and a decade of operation, People.ai is a mature growth-stage company competing for market leadership in the revenue intelligence category.

---

## 8. Competitive Landscape

**Gong:** The dominant player in conversation intelligence, now expanding into deal intelligence and forecasting. Well-funded ($583M raised, $7.25B valuation at peak). Gong strength is the call recording and coaching use case; People.ai strength is full-activity-capture and cross-channel intelligence. These companies are converging.

**Clari:** The leading forecast management and pipeline intelligence platform. Competes directly with People.ai on deal intelligence and CRO-level forecasting.

**Salesforce Einstein / Revenue Cloud:** The CRM incumbent native AI capabilities. Distribution advantage is enormous, but native Salesforce AI has historically been weak on activity capture quality and cross-platform synthesis.

**New entrants:** AI-native competitors built entirely on LLMs are emerging that claim to do what People.ai does with less setup and lower cost.

**People.ai position:** Occupies the "full activity capture plus deal intelligence" niche with a decade of enterprise relationships. The risk is commoditization from above (Gong plus Salesforce expanding) and below (lightweight AI-native tools targeting mid-market).

---

## 9. Expansion Path

**Near-term:** The Backstory rebrand and repositioning as a "direct answer" platform rather than a dashboard is the key growth lever. If the LLM-powered interface drives higher activation and retention in existing accounts, upsell and NRR improvement is the primary growth engine.

**Product expansion:** Move up the revenue workflow stack — from deal intelligence to forecast management (competing with Clari), then to territory planning, quota setting, and compensation optimization.

**International:** Enterprise sales organizations are global; the activity capture infrastructure is language-agnostic. Expansion into EMEA and APAC is a natural path.

**Platform play:** As People.ai accumulates cross-company activity benchmarks (deal velocity, engagement patterns, win rates by segment), it gains access to benchmarking data that individual customers cannot generate internally. This becomes a data product.

**AI agent expansion:** From surfacing insights to taking actions — coaching reps in real-time, auto-drafting follow-up emails, auto-updating CRM fields, triggering escalation workflows. The move from intelligence to action is the next frontier.

---

## 10. What Is Missing from Public Data

- **Current ARR and growth rate.** People.ai raised its last disclosed round in 2021 (Mubadala-led). Post-2021 revenue trajectory is unknown from public sources.
- **The Backstory transition.** The website rebrand suggests either a major product evolution or a repositioning to escape competitive pressure. Understanding the strategic reasoning and how existing customers are responding matters.
- **Churn and NRR.** In a competitive market with well-funded alternatives (Gong, Clari), net revenue retention is the key health metric.
- **Competitive displacement wins.** Are current Backstory/People.ai deals won against Gong and Clari, or are they targeting a different buyer profile?
- **Profitability path.** At 300 employees, People.ai is burning meaningful capital. The path to profitability on a $100M-funded SaaS company matters.

---

## 11. Founder Interview Questions

1. The Backstory rebrand is a notable shift from the People.ai brand that has 10 years of enterprise recognition. Walk me through the strategic decision — is this a new product built on the same infrastructure, a full pivot, or a marketing repositioning, and how are existing customers responding?

2. Gong and Clari are both well-funded and expanding into territory adjacent to yours. Where specifically do you win against each of them today — in which deal types, company sizes, or use cases is People.ai/Backstory the clear choice?

3. You have been building since 2016, which means you have nearly a decade of enterprise deal outcome data across hundreds of customers. How are you using that longitudinal dataset to build prediction models that a new entrant starting in 2024 cannot replicate?

4. The "direct answer" positioning is compelling, but it depends on the quality of the underlying activity data. What percentage of relevant sales activity in a typical customer environment is actually captured by People.ai, and where are the capture gaps?

5. At 300 employees and $100M+ raised, you are past the stage where YC-style growth metrics apply. What does the current ARR look like, what is the growth rate, and what is the path to profitability or to a next financing event?

6. Enterprise sales organizations are being asked to do more with less headcount. How are you thinking about pricing Backstory in an environment where customers are cost-sensitive and have already invested in Gong, Salesforce Einstein, or other point solutions?

7. The "100,000+ sellers daily" claim on your website is an engagement metric. What does the underlying retention and activation look like — what percentage of licensed seats are actively engaging with Backstory on a weekly basis?

8. Salesforce has a product strategy advantage that no sales tech company can match: they own the CRM that every deal lives in. How is People.ai/Backstory thinking about the long-term relationship with Salesforce — partner, compete, or get acquired?

9. Oleg has been CEO since founding. How has the leadership team evolved over 10 years, and who are the key executives you rely on today for product, engineering, and go-to-market?

10. If you could rebuild People.ai from scratch with 2025 AI infrastructure — better LLMs, cheaper APIs, vector databases, better agent frameworks — what would you do differently, and how does that inform what Backstory is building today?
