# Overlap -- Investment Memo

**Batch:** S24 | **Status:** Active | **Team:** 6 | **Location:** San Francisco, CA
**Funding:** Undisclosed (YC) | **Website:** overlap.ai

---

## 1. Industry Reality and Underlying Pain

Digital media and content distribution have undergone a structural shift over the past five years: audience attention has migrated from long-form to short-form video at a pace that outstrips the production capacity of most media companies. TikTok, Instagram Reels, and YouTube Shorts now account for a substantial and growing share of total content consumption, but these platforms require a constant, high-volume supply of sub-90-second clips optimized for mobile viewing.

The economics of short-form content production are broken for any organization that also produces long-form content. A podcast network, a broadcast media company, or a sports league generates thousands of hours of raw footage annually. Each hour of raw footage contains dozens of potentially viral moments. Converting those moments into platform-formatted, captioned, branded clips requires a human video editor spending 30-45 minutes per clip -- selecting the moment, cutting and trimming, reformatting for aspect ratio, adding captions, applying branding, and scheduling for publication. Multiply that across hundreds of shows, dozens of stations, and multiple social platforms, and the required editing headcount becomes economically infeasible.

The result: most large media companies are severely undermonetizing their existing content libraries. They have the raw material for viral social video but lack the production capacity to turn it into distributed content at scale.

---

## 2. Why This Problem Deserves a Company Now

The enabling technology is multimodal AI capable of understanding video content -- what is being said, who is speaking, what the emotional tenor is, and whether a given moment is likely to drive engagement -- and then making autonomous editing decisions. This capability has crossed a commercial viability threshold in 2023-2025 with the maturation of video-language models, automated transcription at near-perfect accuracy, and AI-driven scene detection and importance scoring.

Before this threshold, AI video editing tools existed but were limited to mechanical tasks: silence removal, automatic transcription, rough cut assembly. They required significant human review and editing to produce content acceptable for publication. The current generation of agentic AI can watch a three-hour interview, identify the five moments most likely to perform on TikTok, cut and format those moments, write a caption, apply brand styling, and publish -- without human intervention on each clip.

This automation collapses the cost of a piece of short-form content from $75-$200 in human editor time to a few cents in compute. That cost reduction, combined with the ability to run continuously and at scale, changes the economic model of social media publishing for any organization with a content library.

---

## 3. What Customers Did Before

Large media companies had four primary options before Overlap:

- **In-house social editing teams:** Small teams of video editors manually clipping and formatting content for social. Throughput was bounded by headcount. The Breakfast Club had no TikTok presence despite millions of loyal listeners because no one had time to clip it.
- **Freelance editor networks:** Contracting editors at $25-$75 per clip. Economical for small volumes but impossible to scale to hundreds of pieces of content per week without significant management overhead.
- **Basic AI tools (auto-captioning, silence removal):** Tools like Descript, Otter.ai, or built-in platform features handled specific steps but did not automate the full pipeline from raw footage to published clip.
- **Do nothing:** Many media organizations simply accepted that they would be under-represented on short-form platforms, letting content libraries sit unmonetized.

The iHeart case study illustrates the problem vividly: America largest audio company had millions of listeners and thousands of hours of content, but Power 105.1 YouTube channel had sat dormant because clipping was too expensive at scale.

---

## 4. Product Mechanics

Overlap deploys AI clipping agents -- autonomous systems that monitor a content library, identify viral moments based on multiple signals (speech content, emotional tone, audience resonance), and execute the full post-production workflow. Each agent handles: scene detection and moment identification, clip extraction and trimming, aspect ratio reformatting for platform optimization (vertical for TikTok/Reels, horizontal for YouTube, square for Instagram), caption generation and styling, brand asset application, and publishing/scheduling.

Customers configure the agents with their brand guidelines, preferred clip lengths, topic filters, and platform preferences. Once configured, agents operate continuously without per-clip human intervention. The iHeart deployment involved 123 agents running simultaneously across hundreds of stations and shows.

The platform is described as end-to-end automation -- covering ingestion, editing, formatting, and publishing -- rather than a tool that automates individual steps. The workflows product allows custom configuration beyond default behaviors, and a lightweight editor is available for human review and adjustment where needed.

---

## 5. Key Wedge and Differentiation

The wedge is the full-pipeline automation stance: not a tool that helps editors edit faster, but a system that replaces the need for a human editor on the majority of clips entirely. This is a more aggressive positioning than competitors who position as AI-assisted editing.

The proof point that anchors the differentiation is the iHeart case study: 151 million views in 60 days with zero additional editors. This is a specific, verifiable, large-enterprise outcome that demonstrates the system can operate at scale in a real production environment, not just in demo conditions.

The agentic architecture -- parallel agents running autonomously rather than a queue of one-at-a-time processing requests -- is also a differentiator. A media company with 50 simultaneous shows can have an agent dedicated to each show rather than a shared bottleneck.

---

## 6. Customer Profile

Two distinct segments with different characteristics:

**Enterprise media companies:** Networks, podcast publishers, sports leagues, broadcast companies with large content libraries and existing social audiences. High ACV potential, longer sales cycles, require enterprise integrations and compliance. The iHeart relationship (America largest podcast publisher) validates this segment.

**Creator economy:** Individual creators, podcasters, and YouTube channels looking to expand to short-form platforms without adding editing staff. Lower ACV but high volume, faster sales cycles, product-led growth potential.

The company appears to be pursuing both segments, which is ambitious for a team of 6 but makes sense given that the creator economy provides volume and social proof while enterprise accounts provide revenue.

---

## 7. Business Model and Pricing

The blog content on the site references Overlap pricing in the range of $29-$99/month based on video volume and exports for AI-native post-production tools. This appears to be creator-tier pricing. Enterprise accounts (like iHeart with 123 agents) would command significantly higher pricing -- likely five to six figures annually per account.

The natural monetization architecture is: a self-serve creator tier with usage-based pricing (per clip generated or per video hour processed), and an enterprise tier with custom pricing based on agent count, content volume, and integration requirements.

Margins should be healthy: the core cost is cloud compute for video processing and AI inference, with no human labor per clip at scale.

---

## 8. Competitive Landscape

- **Opus Clip:** AI-native clipping tool for creators. Strong in the individual creator segment, widely used for podcast-to-TikTok workflows. More creator-focused than enterprise-focused, less emphasis on fully autonomous agent architecture.
- **Descript:** Video editing platform with strong AI features (overdub, automatic captions, script-based editing). Positioned as an editor tool that AI assists, not full automation. Different use case.
- **Vidyo.ai / Munch:** AI clipping tools with auto-highlight detection. Earlier generation of the technology; less emphasis on full-pipeline automation and distribution.
- **Adobe Premiere Pro (AI features) / Final Cut Pro:** Professional editing tools adding AI features. Require human operators; not designed for autonomous scale.
- **Spotter / Jellysmack:** Creator economy companies that help YouTubers maximize monetization. More services-oriented than product-oriented.

The enterprise media segment is the most defensible position: if Overlap can establish itself as the infrastructure of choice for large media companies social video operations, the switching costs are high (integrations, agent training on brand guidelines, workflow dependencies).

---

## 9. Expansion Path

Near term: deepen the enterprise media relationship with additional large publishers and networks, building reference customers in broadcast, sports, and podcasting. Use the iHeart case study as a door-opener.

Medium term: expand the agent capabilities beyond clip selection to include performance analytics feedback loops -- agents that learn from which clips actually drove views and adjust future selection criteria accordingly. Add multi-language support for international markets.

Longer term: Overlap could become the social distribution layer for any video-producing organization. As the agent infrastructure matures, capabilities could expand to fully generative content or to other video use cases like live sports highlight generation, event recap videos, or product marketing clips from raw footage.

---

## 10. What Is Missing from Public Data

- **Revenue and growth rate:** No ARR or growth trajectory is disclosed. The iHeart case study is impressive but it is unclear how many similar-scale customers exist.
- **Creator tier traction:** The claim of tens of thousands of creators is notable but the revenue contribution and retention of the creator segment relative to enterprise is unknown.
- **Agent quality and human review rates:** What percentage of AI-generated clips require human editing before publication in real production deployments?
- **Retention and churn:** Are large media customers renewing and expanding, and what is the typical expansion path within an account?
- **Competitive win rate vs. Opus Clip:** In the creator segment, Opus Clip has significant market penetration. Understanding where Overlap wins vs. loses would clarify the competitive dynamics.
- **Year founded:** The company.yaml notably does not list a founding year, which is unusual.

---

## 11. Founder Interview Questions

1. What is your current ARR, how many enterprise accounts like iHeart do you have, and what does account expansion typically look like over the first 12 months?

2. In the iHeart deployment with 123 agents, what percentage of the clips that agents generated were published without human review, and what percentage required human editing or rejection?

3. How does Overlap differentiate from Opus Clip in your sales conversations -- when a prospect is comparing the two, what is the decisive factor in your favor?

4. The creator-tier pricing and the enterprise tier (iHeart scale) serve very different buyers. How are you managing the go-to-market complexity of pursuing both simultaneously with a team of 6?

5. What does your agent architecture look like technically -- are these running on your own infrastructure, and how are you managing GPU compute costs as you scale to larger deployments?

6. How do you measure the quality of AI clip selection in production -- do you have a feedback loop where engagement data trains future selection behavior?

7. What is the biggest failure mode you have observed in production -- clips that agents selected that performed badly or created brand risk for the publisher?

8. Which verticals beyond podcasting and talk radio have shown the most traction, and which have been harder to crack?

9. What does the data on creator-tier retention look like -- do creators who sign up for Overlap continue using it after the initial excitement, and what drives churn?

10. What capability would most significantly expand your addressable market -- full video generation, live event highlight automation, multi-language clip distribution, or something else entirely?