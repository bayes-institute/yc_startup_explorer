# Investment Memo: GetCrux (getcrux)
**YC Batch:** W24 | **Stage:** Seed | **Location:** San Francisco, CA | **Founded:** 2022

---

## 1. Industry Reality and Underlying Pain

Performance marketing has become a creative-first discipline. As targeting precision eroded following Apple's ATT changes in 2021 and the ongoing fragmentation of third-party data, the creative itself -- not audience targeting -- has emerged as the primary lever for cost-per-acquisition on Meta, TikTok, and Google. Brands running 7-8 figure annual ad budgets now generate hundreds to thousands of creative variants per quarter, yet have no systematic framework for understanding why a given creative performs or underperforms. The result is a world of expensive guess-and-check iteration: a performance marketer observes that one ad is outperforming, attempts to isolate the variable, attempts to replicate the winning element, and watches the next version underperform for reasons they cannot articulate.

The core pain is attribution at the creative element level. Platforms provide aggregate impression and conversion data but no decomposition of why -- what hook, what pacing, what music, what CTA structure, what emotional arc drove the conversion. Marketing teams have historically tried to solve this with manual tagging spreadsheets, custom naming conventions, and periodic creative review sessions that produce gut-feel hypotheses rather than replicable, data-grounded insights.

---

## 2. Why This Problem Deserves a Company Now

Two structural changes converge. First, multimodal AI -- vision-language models capable of analyzing video frame-by-frame, transcripts, and audio concurrently -- has matured enough to analyze creative at a granular parameter level. The ability to auto-tag 100+ creative attributes across thousands of video ads and correlate those attributes with performance metrics at scale is a genuinely new capability. Second, the creative testing volume required to win on modern ad platforms has grown dramatically. The playbook of testing 3-5 ads per campaign and optimizing the winner is obsolete; sophisticated performance teams now run 50-200+ creative tests per month. This volume generates more data than humans can manually process, creating a forcing function for analytical tooling.

---

## 3. What Customers Did Before

Before GetCrux, performance marketing teams attempted to solve creative intelligence through: (a) manual creative tagging in spreadsheets -- time-intensive, inconsistent, and unscalable; (b) platform-native reporting, which shows what performed but not why; (c) periodic manual creative reviews with qualitative hypotheses and limited analytical backing; (d) competitor scraping tools like Facebook Ad Library browsing; (e) hiring dedicated creative strategists who develop pattern intuition over time -- expensive, slow to develop, and not transferable when they leave. None of these solutions provide the systematic, scalable pattern recognition that modern creative volume demands.

---

## 4. Product Mechanics

GetCrux ingests performance data from connected ad platforms (Meta, Google, TikTok) and first-party data sources (BI tools, databases, MMPs/attribution platforms like AppsFlyer or Adjust). For each creative, the system:

- **Analyzes 100+ creative parameters:** These span visual, auditory, and narrative dimensions -- hook type (testimonial, shock, question), music tempo, pacing (cuts per minute), on-screen text, emotional register, storyline structure, product placement timing, and more.
- **Correlates parameters with performance metrics:** CPA, CTR, hook rate, hold rate, ROAS -- the system identifies which parameter combinations are associated with which outcomes at statistically meaningful confidence.
- **Surfaces competitor intelligence:** Analyzes how competitors' creative strategies differ and what patterns they are exploiting.
- **Generates recommendations:** Tells the team specifically what to launch next -- not just 'more UGC' but 'testimonial hooks under 3 seconds with warm color grading and a direct price anchor in the first CTA.'
- **SOC-2 compliant:** Data handling meets enterprise security standards.

The product positions as a creative strategist in software -- replacing or augmenting the role of a human creative strategist who synthesizes data into directional recommendations.

---

## 5. Key Wedge and Differentiation

The wedge is analytical depth at the creative element level. Platform native tools and basic dashboards answer 'what won'; GetCrux answers 'why it won and what to do next.' This is a fundamentally different and more valuable question for teams making resource allocation decisions on creative production (which can cost $5,000-$50,000 per video at the high end).

The secondary moat is the combination of multi-platform data ingestion (not just Meta, not just Google) with proprietary AI tagging. Most competitors in creative analytics are dashboard-focused; GetCrux's analytical intelligence layer is harder to replicate quickly and improves with more customer data.

The IIT Bombay founding team's ML engineering background -- Himank previously led NLP initiatives at J&J -- means the analytical core was built with real ML rigor, not prompt-wrapped heuristics.

---

## 6. Customer Profile

**Primary buyer:** Performance marketing teams and growth teams at DTC brands, consumer apps, and agencies with meaningful paid social budgets -- typically $500K-$50M+ in annual ad spend. This team already has dedicated creative production capacity and a rigorous testing process; they are not solving whether to test but how to interpret test results faster and with more confidence.

**Secondary buyer:** Performance marketing agencies managing multiple client accounts, where GetCrux's analysis compounds across clients and where a winning formula identified for one client can inform cross-account strategy.

The buyer is often a VP of Growth, Head of Performance Marketing, or Creative Strategist -- someone who is accountable for CPAs and has budget authority. They are quantitatively oriented and already use multiple martech tools.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed but GetCrux confirms a free tier (1 ad account from Google and Meta, up to 100 questions). Paid tiers are described as custom-designed plans, suggesting enterprise-style negotiated contracts, consistent with selling to teams managing 7-8 figure ad spend. Industry benchmarks for comparable creative intelligence tools suggest pricing in the range of $1,500-$10,000/month depending on ad spend under management, number of connected accounts, and team size. Revenue structure is likely pure SaaS subscription, potentially with a usage component tied to the number of creatives analyzed per period. Annual contracts with large performance marketing teams would be the ideal structure for retention and cash predictability.

---

## 8. Competitive Landscape

- **Motion (formerly Marpipe acquired features):** Creative analytics focused on dashboard visualization and automated naming. Less AI-native; describes creative performance but provides less prescriptive direction on what to create next.
- **Foreplay:** Competitive creative library and inspiration tools. Focused on research and discovery rather than analysis of own performance data.
- **Atria:** AI creative analytics for Meta ads specifically. Single-platform focus is a constraint relative to GetCrux's multi-platform approach.
- **AdCreative.ai / Pencil:** AI creative generation tools. Generate assets but do not analyze performance patterns -- complementary rather than directly competitive.
- **MMP/Attribution platforms (AppsFlyer, Adjust, Rockerbox):** Measure attribution but do not provide creative-level analysis.
- **Platform native tools (Meta Creative Compass, Google creative tools):** First-party data advantage but limited to single platform and not AI-native in analysis.

GetCrux's differentiated position is multi-platform creative intelligence with AI-generated strategic direction -- a combination no incumbent squarely occupies.

---

## 9. Expansion Path

**Near-term:** Deepen the creative recommendation engine -- moving from 'what patterns work' to 'here is the brief for your next creative' to eventually 'here is the AI-generated creative asset ready for production review.' The generation step creates a flywheel: more customers generate more data, improving the analytical model, improving recommendations.

**Medium-term:** Expand from creative performance analysis to full campaign intelligence -- creative, audience, bid strategy, and channel allocation -- becoming the operating brain for growth teams rather than a point solution.

**Long-term:** Aggregated cross-customer insights about what creative patterns work by category, audience segment, and platform become a proprietary dataset that improves the product in ways a new entrant cannot replicate. Agencies represent a meaningful expansion opportunity: an agency using GetCrux across 20+ client accounts compounds learnings in ways an in-house team cannot.

---

## 10. What Is Missing from Public Data

- **ARR and retention:** With 3 years of operation and 9 employees, the company should have meaningful revenue; public data does not disclose ARR, customer count, or net revenue retention.
- **Accuracy of AI tagging:** The company references checks to ensure accurate information, but independent validation of creative attribute tagging accuracy is not publicly documented. False tagging of creative parameters would systematically corrupt the analytical recommendations.
- **Actual attribution evidence:** Do customers who act on GetCrux recommendations see measurable CPA improvement? Are there documented case studies with before/after performance metrics?
- **Competitive differentiation trajectory:** As multimodal AI becomes commoditized, the moat needs to come from proprietary data network effects or workflow stickiness, not just model quality.
- **Agency go-to-market progress:** The customer reference mentions Motion (a performance creative agency) but the breadth of the agency channel is unclear.

---

## 11. Founder Interview Questions

1. What is your current ARR, how many paying customers are on the platform, and what is your net revenue retention at 12 months?
2. Walk me through the specific evidence that a customer acting on GetCrux's recommendations measurably improved their CPA -- do you have documented performance lift data?
3. How do you validate the accuracy of the AI's creative attribute tagging -- what is your ground truth and what is your error rate on tagging?
4. As multimodal AI capabilities become available to anyone via API, what prevents a well-resourced competitor from replicating your analytical layer in 6-12 months?
5. You describe yourself as the AI Creative Strategist -- how much of your value is the analysis versus the recommendation versus integration and workflow? Which element generates the most aha-moment for customers?
6. What is your primary acquisition channel and what does your CAC look like relative to first-year contract value?
7. The free tier is interesting -- what is your conversion rate from free to paid, and what is the trigger event that causes conversion?
8. How does the product handle advertisers whose creative library is too small to generate statistically meaningful patterns -- is there a minimum ad spend or creative volume threshold below which the product stops working?
9. You were founded in 2022 and are on your W24 batch -- what happened in 2022 and 2023 before YC, and what is materially different about the product and business today versus at YC application?
10. What is your view on the platform risk of Meta or Google building creative intelligence natively and locking out third-party tools -- is there a scenario where platform consolidation makes your position untenable?
