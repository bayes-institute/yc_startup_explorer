# Investment Memo: Gooseworks
**YC Batch:** W23 | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 5

---

## 1. Industry Reality and Underlying Pain

Performance marketing at scale is a creative volume problem that human agencies cannot solve economically. Meta and TikTok algorithms favor fresh creative rotated frequently - static ad sets fatigue within days, and the platforms reward testing hundreds of variants to find the marginal winner. A typical DTC brand running aggressive paid social needs dozens of new creatives per week to maintain efficiency; a growth-stage company may need hundreds. Traditional agencies bill by the hour and cannot produce at that velocity without equivalent headcount growth. The result: performance marketers are perpetually bottlenecked on creative supply, running stale ads and watching CPMs climb as frequency rises.

Good performance creative is not just about aesthetics. It requires blending brand guidelines, prior top-performing formats, competitor intelligence, and platform-specific best practices into each generation. Humans do this intuitively but slowly; existing generative AI tools produce volume but require significant post-production to maintain brand coherence.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge in 2024-2025 to make this a viable standalone business:

First, multimodal foundation models have crossed the quality threshold where AI-generated short-form video is indistinguishable from human-produced UGC in A/B tests. The creative output is no longer obviously AI-generated.

Second, Meta and TikTok have both doubled down on algorithmic ad delivery that rewards creative diversity and iteration. Advantage+ and TikTok Smart Performance Campaigns select winning creative automatically but require a large creative pool to test against - a demand signal no human creative team can satisfy at scale.

Third, the ad performance data layer is now rich enough to close the loop. Platform APIs expose impression, click, and conversion data at the creative level, which allows a system to learn which creative elements drive outcomes.

---

## 3. What Customers Did Before

Prior to solutions like Gooseworks, brands had three options: (a) maintain large in-house creative teams - expensive and slow; (b) engage traditional performance creative agencies on retainer, typically $15K-$50K/month for 20-40 creatives; or (c) use fragmented point tools (Canva, CapCut, AI writing) stitched together manually with no learning loop. None of these approaches compounded. Each campaign started from scratch. Brand consistency degraded as team members turned over. Performance learnings sat in spreadsheets and were never systematically applied.

---

## 4. Product Mechanics

Gooseworks operates as an AI creative engine in two layers:

**Context Layer:** The system indexes the brand's existing materials - videos, product shots, testimonials, past ad creative - along with historical ad performance data from connected ad accounts. This creates a proprietary brand model unique to each advertiser.

**Generation and Learning Loop:** The engine generates short-form creative for Meta and TikTok at volume, drawing on the brand context layer plus external inputs (competitor creative, platform trends). The system learns from ad performance feedback - which hooks, formats, and messages drove outcomes - and applies those learnings to the next generation cycle. The agent framework means it operates with memory across campaigns, not as a one-shot generator.

**Delivery Model:** Positioned as human-guided and done-for-you - the AI does the generation and optimization, humans provide editorial judgment and brand oversight. This hybrid positions Gooseworks above pure self-serve tools and below full-service agencies in both price and autonomy.

The index.md also reveals a secondary offering: 200+ growth skills and API access (web scraping, lead finding, influencer discovery), suggesting the platform is expanding into a broader GTM automation layer.

---

## 5. Key Wedge and Differentiation

The core wedge is the compounding creative intelligence layer: each dollar of ad spend generates performance data that makes the next creative cycle better. A brand on Gooseworks for six months has a model that understands which product angles, hooks, and formats convert for their specific audience - a data asset no agency relationship produces at this granularity.

Secondary differentiation: the founders previously built Athina AI, an LLM observability platform used by Perplexity, Doximity, and others. They have deep experience designing evaluation frameworks for AI outputs - directly applicable to measuring and improving ad creative quality programmatically.

Founder Shiv Sakhuja built 20M+ impressions and 70K+ followers as a content creator, meaning the team understands performance content from both the technical and practitioner angles.

---

## 6. Customer Profile

Primary buyer: performance marketers, growth leads, and founders at DTC brands and venture-backed startups spending $50K-$500K/month on paid social. Secondary profile: marketing agencies looking to increase creative throughput without proportional headcount increases.

The product skews toward companies already running paid social who understand creative testing - not first-time advertisers. This is a sophisticated buyer who can evaluate performance outcomes and is frustrated by creative bottlenecks.

---

## 7. Business Model and Pricing

Gooseworks uses a credit-based pricing model (Lite / Starter / Pro / Business tiers) where credits pool across static ads, videos, and data API calls. Usage-correlated revenue aligns pricing with delivered value. The done-for-you service layer likely commands a monthly subscription or retainer on top of credit consumption.

The credit model is smart for unit economics: unlike agency pricing tied to headcount, marginal cost of AI generation scales at a fraction of revenue growth, enabling strong gross margin expansion as the customer base grows.

---

## 8. Competitive Landscape

- **Traditional performance creative agencies** (Thumb Media, Atria): human-led, expensive, slow, no compounding learning
- **AI ad creative tools** (AdCreative.ai, Pencil, Smartly): generate volume but lack persistent brand modeling and cross-campaign learning loops; typically self-serve without the done-for-you wrapper
- **In-house creative plus AI tools** (Canva, CapCut, ChatGPT): fragmented, no integration, no performance feedback loop
- **Platform-native creative tools** (Meta Advantage+ Creative, TikTok Symphony): limited to platform generation capabilities, no brand context depth

The strongest competition risk is from ad platforms building vertically integrated creative tools. Meta Advantage+ Creative is rapidly absorbing functionality, though it lacks cross-brand learning and external brand asset integration.

---

## 9. Expansion Path

**Near-term:** Expand platform coverage from Meta and TikTok to YouTube Shorts, Pinterest, and Snap - incremental growth without new product development.

**Medium-term:** The 200+ growth skill layer signals ambition to be a full GTM automation OS for growth teams. If the credit wallet becomes the single growth budget, Gooseworks owns more of the customer stack.

**Long-term:** The indexed brand model could expand into brand consistency enforcement across all marketing channels and eventually become a proprietary creative performance dataset that trains better models.

The risk is category fragmentation - trying to be both a creative engine and a GTM data platform may dilute focus before either flywheel is established.

---

## 10. What Is Missing from Public Data

- Current revenue and customer count are not disclosed; the W23 batch makes this a 2+ year old company with no public ARR signal
- Pricing tiers are named but not quantified - unclear if economics support the done-for-you margin structure
- The YC launches listed are for the prior company (Athina AI), raising a pivot flag - Gooseworks-specific traction is unclear
- No disclosed customer names, case studies, or retention metrics for the Gooseworks product
- The breadth of the product (ads, growth skills, API gateway) raises focus questions for a 5-person team
- No public validation of whether the self-improving loop produces measurable performance gains

---

## 11. Founder Interview Questions

1. You launched Athina AI as your W23 YC project and appear to have pivoted to Gooseworks - what drove that decision, and what did you carry forward from Athina's customer learnings into the creative engine?

2. The self-improving claim is central to the pitch - can you walk through a specific customer's creative performance data over three to six months and show the measurable improvement in ROAS or CTR attributable to the learning loop?

3. What does your current revenue look like, and what is the split between done-for-you service revenue and self-serve credit consumption?

4. How do you think about the competitive threat from Meta Advantage+ Creative and TikTok Symphony - platforms that have native access to performance data you have to pull via API?

5. The product page references 200+ growth skills and data APIs beyond ad creative - are these already generating revenue, or is this roadmap? How do you prioritize given the team size?

6. What is your current cost structure for generating a video creative - compute cost per video - and what does the margin look like at your current price points?

7. Which customer segment converts and retains best - DTC founders running their own ads, growth agencies, or in-house marketing teams at venture-backed startups?

8. Shiv has 70K+ followers and deep content expertise - is organic distribution part of your GTM, and what has the conversion looked like from audience to paying customers?

9. How do you handle the brand safety and quality control problem - what percentage of AI-generated creatives require human revision before going live, and how has that ratio changed over time?

10. If a large competitor such as Smartly or AdCreative.ai copies your compounding learning loop architecture, what is the durable moat - is it data, brand relationships, or something else?
