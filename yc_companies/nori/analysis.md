# Nori — Investment Memo

**Batch:** F25 (Fall 2025) | **Stage:** Pre-seed/Seed | **Location:** New York City, NY | **Team:** 3 | **GP:** Garry Tan

---

## 1. Industry Reality and Underlying Pain

Personal health management is broken by fragmentation. The average health-conscious adult uses 4-7 apps to track different dimensions of their wellbeing: a sleep tracker (Oura, Whoop, Fitbit), a fitness app (Strava, Garmin Connect, Peloton), a nutrition logger (MyFitnessPal, Cronometer), a medical records portal (MyChart), and various wearable companion apps. Each generates data in its own silo, with its own UX, its own insight language, and no synthesis layer.

The result is that even motivated individuals — people who have already paid for expensive wearables and established tracking habits — cannot answer the most important health question: given everything I know about myself today, what is the single most impactful thing I should do differently? The data exists. The synthesis does not.

Concierge health services that do provide synthesis — longevity clinics, executive health programs, nutritionists, health coaches — cost $5,000-$50,000 per year and serve a tiny fraction of the population. The middle of the market has no equivalent.

---

## 2. Why This Problem Deserves a Company Now

The enabling conditions converged in 2024-2025:

- **LLMs are capable health reasoning engines**: Models can now interpret lab panels, wearable data, and lifestyle patterns with nuance that was not accessible to consumer software 18 months ago.
- **Health data APIs have matured**: Apple HealthKit, Google Health Connect, and the wearable ecosystem (Oura, Whoop, Garmin) now expose rich data programmatically, making aggregation tractable.
- **MCP (Model Context Protocol) enables composability**: Nori's HealthMCP server allows any AI assistant (Claude, ChatGPT) to query a user's health data, turning the aggregation layer into a platform play.
- **Consumer AI trust has crossed a threshold**: Post-ChatGPT, a meaningful segment of consumers trust AI for consequential guidance in ways they did not in 2021.
- **The longevity/biohacking consumer has been primed**: A decade of Quantified Self culture, podcast health discourse (Huberman, Attia, Rhonda Patrick), and wearable adoption has created a large segment of consumers who are data-rich and insight-hungry.

---

## 3. What Customers Did Before

Before Nori, health-motivated consumers managed their own synthesis through:
- **Manual aggregation**: Exporting CSVs from multiple apps, building personal spreadsheets, manually correlating sleep quality with workout load
- **Generic coaching apps**: Noom, Headspace, MyFitnessPal — apps that provide generic advice based on minimal personalization
- **Forum communities**: Reddit (r/longevity, r/whoop) where users post data and crowdsource interpretation from strangers
- **Expensive professional services**: Registered dietitians, personal trainers, longevity clinics — high-quality but $100-$500/session and inaccessible to most
- **Fragmented content consumption**: Following health podcasters and applying generic advice without knowing if it applies to their specific data profile

The founder's own story — spending six months obsessively managing health between startups using five different apps and spreadsheets — is the canonical customer journey.

---

## 4. Product Mechanics

Nori v2.0 is described as a full agent rewrite, not a dashboard:

- **Data ingestion**: Connects to Apple Health, Oura, Whoop, Peloton, Garmin, MyChart, lab results, and calendar (Google, Apple)
- **In-house memory and personalization stack**: A proprietary backend tuned for health context — tracking what worked, what did not, and what changed over time for each individual user
- **Proactive 2-way messaging**: Nori reaches users via iMessage and WhatsApp — not a passive app waiting to be opened but an active agent that initiates contact based on user patterns and data signals
- **Smart daily journal**: Captures subjective state alongside objective data, providing interpretive context
- **Personalized daily plan**: Synthesizes all inputs into a prioritized action list for the day

Published user outcomes: engaged users walk approximately 350 more steps per day (before vs. after, same users); 21% of users have lost more than 3% of body weight; early directionally positive signals on cardiometabolic markers (LDL, HDL, fasting glucose). DAUs up 65% and messaging up 131% in the last month at time of blog post; 50% of users remain active in week 4.

**HealthMCP**: An MCP server that exposes a user's health data to any compatible AI assistant. This is architecturally significant — it positions Nori as health data infrastructure, not just an app.

Future roadmap (stated publicly): Nori will book appointments, rebalance calendars around sleep, plan and order meals — moving from insight to execution.

---

## 5. Key Wedge and Differentiation

Nori's core wedge is the **personal health operating system**: a persistent, learning agent that knows more about a specific user's health than any single app or professional ever could, because it synthesizes across all sources over time.

Differentiation is three-layered:

1. **Breadth of data**: Nori is one of the few products attempting to unify wearables, labs, medical records, and lifestyle in a single coherent model
2. **Agentic architecture**: Proactive iMessage/WhatsApp outreach is a critical UX insight — health behavior change happens in the moment, not when a user opens an app
3. **HealthMCP**: By building an MCP server, Nori creates a platform layer that could become the default health data context provider for all AI assistants — a distribution advantage if AI becomes the primary health query interface

The founding team's history with Chartable (acquired by Spotify) and Octopart (YC W07, acquired by Altium) is a differentiation signal: these are repeat founders who have built, scaled, and exited data-and-insights platforms.

---

## 6. Customer Profile

**Primary user**: Health-conscious adults aged 25-55 who already own at least one wearable (Oura, Whoop, Apple Watch), have established tracking habits, and are motivated enough to invest in their health but cannot afford or access professional coaching.

**Psychographic**: The Attia/Huberman listener demographic — people who understand VO2 max, HRV, Zone 2 training, and CGM data, and who want their apps to match their sophistication level.

**Secondary user**: Busy professionals who need health synthesis to be effortless rather than a second full-time job.

The testimonial user "Jen" — tracking deep sleep, resting HR dropping to 43, improving recovery — is the archetype: already engaged with health data, willing to change behavior based on data-driven recommendations.

---

## 7. Business Model and Pricing

Nori's pricing is not publicly disclosed. The product is app-based, suggesting a **consumer subscription model** in the $10-$30/month range. HealthMCP is "included with your Nori account" — a feature to increase data connectivity and therefore retention, not a separate product.

Long-term monetization vectors:
- **Consumer subscription**: Direct-to-consumer recurring revenue, the primary current model
- **Platform/API**: HealthMCP could be offered to enterprise health platforms, insurance companies, or employer wellness programs
- **Agentic services**: Appointment booking or meal ordering would create transaction-based revenue
- **Healthcare partnerships**: Pharma or medical device companies pay meaningfully for a platform that can drive adherence at scale

---

## 8. Competitive Landscape

| Player | Approach | Gap vs. Nori |
|---|---|---|
| MyFitnessPal | Nutrition tracking | Single-dimension; no synthesis; generic advice |
| Whoop | Sleep/recovery coaching | Single wearable ecosystem; proprietary data only |
| Oura | Sleep/readiness | Same single-ecosystem limitation |
| Hims/Hers | Async health coaching | Clinical focus, not behavioral/holistic |
| Noom | Behavioral weight loss | Single goal; not data-driven in the wearable sense |
| Signos | CGM-based coaching | Single biomarker (glucose) focus |
| January AI | Glucose prediction | Narrow scope |

The space Nori is defining — multi-source data synthesis into agentic, proactive health coaching — has no direct incumbent. The closest analogs are executive health programs at 100x the price. The primary existential risk is Apple (Apple Intelligence + Health app) or Google (Gemini + Fitbit) building this natively into the OS health layer, making third-party aggregators obsolete.

---

## 9. Expansion Path

**Phase 1 (current)**: Consumer acquisition of health-motivated early adopters; prove behavior change outcomes with real data.

**Phase 2**: Scale to mass market via iMessage/WhatsApp distribution — behavioral health tools that live in existing messaging interfaces have significantly higher retention than standalone apps. The messaging channel is also a cheaper re-engagement vector than push notifications.

**Phase 3**: HealthMCP becomes a platform play — position Nori as the standard health data context layer that other AI applications query, rather than an app competing for home screen space.

**Phase 4**: Move upstream into clinical and employer markets. A product that demonstrably improves cardiometabolic markers has a compelling case for employer wellness programs and insurance incentive structures.

---

## 10. What Is Missing from Public Data

- Pricing and current subscriber count — no public disclosure
- Revenue or ARR — unknown; critical for understanding whether strong engagement translates to willingness-to-pay
- Churn curve beyond week 4 — 50% week-4 retention is good for consumer health but 3-month and 6-month curves determine habit formation
- Data source negotiation complexity — Apple HealthKit has restrictive terms; lab result integration (MyChart) is a complex HL7/FHIR problem; how much integration breadth is live vs. roadmap?
- HealthMCP adoption — how many users have configured it, and which AI assistants are seeing health queries through it?
- Team composition — with only 3 people, the distribution of technical capacity across backend, mobile, and ML is unclear
- Clinical validity — are any health outcomes being validated with clinical partners, which would be necessary for any regulatory claims?

---

## 11. Founder Interview Questions

1. You cite strong engagement metrics — DAUs up 65%, messaging up 131%, 50% week-4 retention. What is your 90-day retention, and what is the primary driver of churn for users who leave?
2. What is current MRR, monthly subscriber growth rate, and CAC across your primary acquisition channels?
3. HealthMCP is architecturally interesting as a platform play. How many users have configured it, and what is your theory for why AI assistants querying health data via MCP would drive users back to Nori specifically rather than to the underlying data source?
4. Apple Health and Apple Intelligence are the obvious existential risk — they own the data, the OS, and increasingly the AI layer. What is your specific thesis for why Nori survives an Apple build-out of AI-powered health synthesis?
5. You mention early signals in cardiometabolic markers. How are these being tracked — are users self-reporting lab results, and do you have a methodology for attributing changes to Nori interventions vs. other life changes?
6. The agentic roadmap (booking appointments, rebalancing calendars, planning meals) raises liability questions if the AI makes a bad health recommendation. How are you thinking about the regulatory surface as you give Nori more agency?
7. With a team of 3 shipping a full agent rewrite in 8 weeks, what are the reliability and data accuracy tradeoffs you are making, and what breaks first if you 10x your user base in 30 days?
8. Dave was cofounder/CEO and Harish was cofounder/president at Chartable — how is leadership structured between the two of you at Nori, and where does the third team member fit?
9. Consumer health apps face a specific LTV problem: users get healthier, achieve their goal, and churn. How does Nori sustain engagement beyond initial goal completion?
10. Who is your next strategic hire, and what does your runway look like relative to the milestones you need to hit before your next financing round?
