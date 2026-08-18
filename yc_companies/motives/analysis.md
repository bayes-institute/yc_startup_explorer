# Motives -- VC Investment Memo

**Batch:** YC S25 | **Location:** London, United Kingdom
**Website:** motives.ai | **Industries:** AI, B2B, Marketing, Market Research

---

## 1. Industry Reality and Underlying Pain

The market research industry is an $80B+ global market. Traditional qualitative research -- focus groups, in-depth interviews, ethnographies -- is time-consuming, expensive, and scales poorly. A typical qualitative study takes 4-8 weeks from brief to deliverable and costs $15,000-$100,000 or more depending on scope. Consumer brands, product teams, and marketers need to move faster in the age of social commerce and rapid product iteration. The fundamental economics of qual research have created a structural market failure: the brands that most need qualitative insight (fast-moving DTC brands, product-led SaaS companies, mid-market consumer goods) are precisely those that cannot consistently afford or wait for traditional qual methods.

The cost drivers of traditional qual research are almost entirely human: participant recruitment and incentives, a trained moderator for each interview session, transcription and coding of recordings, and a researcher synthesizing themes across hundreds of pages of notes. Each of these steps is labor-intensive, sequential, and difficult to compress below a certain time floor even with money. A 10-person focus group requires a physical or virtual facility, a skilled moderator, and days of analysis afterward. The output is a slide deck and a findings report that may or may not reflect nuances that emerged in conversation.

The result: qual research is systematically underused. Teams default to surveys (fast, cheap, but shallow) or skip consumer validation entirely, making product and marketing decisions on assumptions rather than evidence.

---

## 2. Why This Problem Deserves a Company Now

AI video analysis, real-time transcription, and LLMs capable of thematic synthesis have arrived simultaneously, making it possible to automate the most expensive parts of qualitative research. Specifically, three capabilities are now tractable:

First, AI moderation of video interviews. LLMs can conduct structured interviews with follow-up questions that adapt to participant responses, probe for elaboration, and maintain conversation flow -- the core skill of a human qualitative researcher.

Second, automated analysis at scale. Transcription (Whisper-class models) + thematic coding (LLMs) can process 50 video interviews in the time a human researcher would finish reviewing 5. The cross-analysis problem -- finding patterns across many responses -- is exactly what LLMs are well-suited for.

Third, participant recruitment via digital channels. Online panel recruitment has been automated for quantitative research for years. The same infrastructure now works for qual interviews conducted asynchronously via video.

The combination unlocks a research delivery model that is 10x faster and 10x cheaper than the traditional agency approach, while maintaining the depth and texture that makes qualitative research valuable in the first place.

---

## 3. What Customers Did Before

Before Motives, brands seeking qualitative consumer insight had two options: expensive-and-slow or cheap-and-shallow.

**Traditional qual agencies (Ipsos, Nielsen, Kantar, specialist boutiques):** Full-service research including recruitment, moderation, analysis, and reporting. Turnaround of 4-8 weeks, costs ranging from $15K to $100K+ per study. High quality but prohibitive for regular use.

**DIY quantitative tools (Qualtrics, SurveyMonkey, Typeform):** Fast and cheap, but surveys cannot capture the nuance, emotion, and unprompted language that makes qual research valuable. Surveys tell you what people say they prefer; qual research reveals why they actually behave the way they do.

**Emerging qual platforms (UserTesting, UserZoom, Dscout, Respondent.io):** These platforms help recruit participants for user research and provide basic video recording tools, but the analysis burden remains on the researcher. Teams still spend days watching videos and coding themes manually.

**AI-augmented analysis tools (Dovetail, Marvin, Speak.ai):** These help researchers analyze existing interview recordings more efficiently but do not automate the interview itself. The moderation bottleneck and recruitment overhead remain.

Motives represents a different category: a full end-to-end automation of the qualitative research workflow, not just a point solution for one step in the process.

---

## 4. Product Mechanics

Motives is described as a team of AI agents that runs qualitative research projects end-to-end. The workflow, inferred from public positioning, is:

1. **Study design:** The client defines research objectives, target participants, and key questions. Motives may assist with questionnaire design using AI.
2. **Participant recruitment:** Participants are recruited via digital channels (online panels, targeted outreach). Motives handles incentives and scheduling.
3. **AI moderation:** An AI agent conducts video interviews with each participant, following the discussion guide while adapting follow-up questions based on responses. Sessions are recorded.
4. **Analysis:** AI transcribes and thematically codes all sessions, runs cross-analysis to identify patterns and outliers across participants.
5. **Delivery:** A synthesized findings report with key themes, representative quotes, and recommendations -- delivered in hours to days rather than weeks.

The company claims delivery in hours instead of weeks, positioning the turnaround speed as the primary value driver. Targeting consumer brands, insights teams, and marketing teams who need to understand preferences and test ideas rapidly.

---

## 5. Key Wedge and Differentiation

The wedge is end-to-end automation of the qual research workflow at a speed and cost that fundamentally changes the economics. Traditional qual research is gated by the availability and cost of human moderators. Motives removes that constraint entirely -- an AI agent can conduct 100 interviews in parallel at the cost of running 1.

This unlocks two distinct markets:

**Existing qual research buyers** (brands already spending on agencies) get 10x faster turnaround at lower cost. This is a straightforward displacement story for planned research budgets.

**Latent demand** (brands that want qual insights but currently skip them due to time/cost) represents a much larger market expansion. If Motives makes qual research as fast and affordable as a survey, every brand decision that today relies on intuition or surveys becomes a candidate for AI-moderated qualitative validation.

The founder background is additive to the wedge: Sean Conley built AI tools at Google, Dataiku, and TrueLayer, and started professional life as a researcher at GiveWell -- giving him both the AI deployment experience and the research methodology foundation. Sam Stoll brings engineering depth from Palantir.

---

## 6. Customer Profile

The primary customer segments, based on the company website pages, are insights teams and marketing teams:

**Insights teams** at consumer brands: researchers who currently manage qual research projects with agencies or DIY tools, looking to increase the frequency and speed of research without increasing headcount or budget.

**Marketing teams** at consumer brands: marketers who need rapid consumer validation for campaign concepts, messaging tests, and product positioning -- but who typically cannot afford or wait for a full qual research engagement.

The London base suggests initial focus on the European market, where consumer brands and FMCG companies are dense. The global reach of digital qual research (asynchronous video interviews work across time zones and geographies) means the company can serve international clients without a physical presence.

Target company profile: mid-to-large consumer brands (CPG, retail, DTC, FMCG), marketing agencies running research for brand clients, and product teams at consumer-facing SaaS companies.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The market research industry uses several pricing models that Motives might adopt:

- **Per-study pricing:** A fixed fee per research project based on number of participants, interview length, and deliverable depth. This mirrors agency pricing and may be the most intuitive entry point for buyers familiar with the traditional model.
- **Subscription with study credits:** A monthly/annual subscription that includes a set number of studies or participant interviews. This builds recurring revenue and encourages ongoing use.
- **Usage-based:** Per participant interview or per insight delivered.

The website language (start your first study today) suggests some degree of self-serve is available or aspired to. The YC S25 batch suggests the company is at an early commercial stage, likely running early paid pilots or initial customers rather than at scale ARR.

---

## 8. Competitive Landscape

The qual research automation space is active but not yet consolidated.

- **Traditional agencies (Ipsos, Nielsen, Kantar, Savanta):** The incumbent model. High quality, high cost, slow. Not a direct technology competitor but the budget being displaced.
- **Qual platforms (UserTesting, UserZoom, Maze, Dscout):** Primarily UX research tools. Provide participant recruiting and video recording but not AI moderation or automated synthesis.
- **AI analysis tools (Dovetail, Marvin, Speak.ai):** Help researchers analyze existing recordings. Complement rather than replace the moderation step.
- **Survey platforms (Qualtrics, SurveyMonkey, Typeform):** Quantitative, not qualitative. Compete for budget but not for the same use cases.
- **Emerging AI qual competitors (Outset.ai, Remesh, Alchemer):** The most directly comparable. Outset.ai specifically uses AI to conduct and analyze qualitative interviews. The space is nascent enough that competitive positioning is still being established.

Motives differentiation likely rests on the quality of AI moderation (ability to probe and adapt in the moment), turnaround speed, and the end-to-end workflow (recruitment through deliverable) rather than being a point solution.

---

## 9. Expansion Path

The natural expansion sequence follows the breadth of research use cases.

1. **Current:** Qualitative consumer research for consumer brands -- concept testing, product validation, messaging research, brand perception.
2. **Near-term:** Expand into B2B research (customer interviews, win/loss analysis, ICP validation) and employee research (engagement, culture, exit interviews).
3. **Medium-term:** UX research for product teams -- bringing the same AI moderation capability to usability testing and feature discovery.
4. **Longer-term:** Become the standard platform for all qualitative insight gathering across the enterprise, replacing agency relationships with a continuously running research capability that generates insights on demand.

The digital delivery model scales geographically without incremental cost: a client in London or New York can run a study with participants in 10 countries simultaneously, a capability that would cost many multiples more through a traditional agency.

---

## 10. What Is Missing from Public Data

- Pricing model and any disclosed revenue or customer count
- Quality benchmarks: how does AI moderation quality compare to human moderation on standard qual research criteria (probe depth, rapport, adaptability)?
- Participant recruitment methodology and recruitment network
- Average study turnaround time in practice (hours vs. days vs. weeks)
- Customer names and reference accounts from early pilots
- Team size and composition (only two founders listed publicly)
- Funding beyond YC
- Specific verticals and geographies where the product has been tested

---

## 11. Founder Interview Questions

1. Sean, you started your career as a researcher at GiveWell -- how did that experience in rigorous empirical research shape your view of what makes qualitative research actually useful versus performative?

2. The AI moderation quality question is fundamental to the product: can an AI moderator genuinely probe the way a skilled human researcher does, or does it produce more structured but shallower conversations? How are you measuring and improving this?

3. What is your current participant recruitment model? Are you building your own panel, partnering with existing panel providers, or relying on client-provided participants?

4. How do you handle the informed consent and data privacy obligations that come with recording video interviews of consumers across different jurisdictions (GDPR in Europe, CCPA in California, etc.)?

5. The hours instead of weeks claim is the headline value proposition. Walk me through an actual completed study: what was the brief, how many participants, what was the actual time from kick-off to deliverable, and how much human review was required?

6. Outset.ai is arguably the most direct AI qual competitor. Have you run head-to-head comparisons, and where does Motives differentiate from their approach?

7. Market research agencies are protective of their relationships and often serve as strategic advisors to brands, not just research vendors. How do you sell to a brand whose CMO has a 10-year relationship with their Ipsos account manager?

8. The product positioning separates insights teams and marketing teams. Are these genuinely different buyers with different purchase processes, or do they share a budget owner at most companies?

9. YC S25 is summer/fall 2025. What does the business look like today in terms of paying customers, studies run, and revenue?

10. If you could run one study using Motives that would definitively prove the AI moderation quality matches or exceeds human moderation to a skeptical chief insights officer, what would that study look like?
