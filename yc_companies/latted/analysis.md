# Latted Investment Memo

**Batch:** W24 | **Stage:** Early | **Team:** 2 | **Location:** San Francisco, CA
**Tagline:** A Unified Editor For AI Video
**Website:** https://latted.com/

---

## 1. Industry Reality and Underlying Pain

AI video generation has exploded as a capability. Models like Runway, Sora, Kling, Pika, and Luma can generate short clips of impressive quality from text or image prompts. But a critical gap has emerged between what these models can produce (5–10 second clips) and what creators, marketers, and educators actually need (1–10 minute structured videos).

The core pain is workflow fragmentation. A professional AI video project requires: multiple generation passes across different models, managing dozens to hundreds of generated clips and images as raw assets, manual stitching and sequencing in a traditional video editor (Premiere Pro, DaVinci, CapCut), iterative regeneration when clips do not match the intended narrative, and audio sourcing and synchronization.

Today's workflow forces creators to context-switch between an AI generation interface, a file manager, and a non-AI-native video editor. The result is that producing a polished AI video takes hours or days, and most creators who try AI video generation abandon it because the gap between generating a clip and shipping a finished video is too large.

---

## 2. Why This Problem Deserves a Company Now

**The generative video capability is maturing rapidly but the tooling layer is years behind.** Every major text-to-video model was trained to generate individual clips, not projects. The coordination layer (timeline, asset management, prompt iteration, multi-model routing) is still entirely manual.

**Creator volume is surging.** Short-form video consumption on TikTok, YouTube Shorts, Instagram Reels, and LinkedIn has created commercial demand for video content that far exceeds the capacity of traditional video production. Marketing teams and independent creators cannot hire enough human editors; they need AI-native workflows.

**The editing layer is the hard problem, not the generation layer.** Generation capabilities are commoditizing. Competitive differentiation in AI video is moving toward who controls the creative workflow. A unified editor that routes across multiple generation models and manages the project lifecycle is a platform play, not a feature.

---

## 3. What Customers Did Before

Before Latted, professional AI video creators had no good options:

- **Generate clips on Runway/Pika/Kling, then edit in Premiere Pro or CapCut:** The dominant workflow. Requires exporting from AI tools, importing into a traditional NLE, manual trimming and sequencing, and re-importing when regenerating. Completely context-broken.
- **Use a single AI video platform end-to-end (Invideo AI, Synthesia, HeyGen):** These produce templated or avatar-based content. Fine for standardized output but creatively constrained and not suitable for high-quality custom projects.
- **Rely on traditional video production agencies:** Expensive ($5,000–$50,000+ per video), slow (weeks), and not scalable for teams needing weekly or daily content.
- **DIY stack (ChatGPT + Midjourney + ElevenLabs + Runway):** The power user approach. Requires technical fluency, constant context switching, and provides no unified timeline or asset management.

All of these approaches share a common failure mode: the production overhead is disproportionate to the creative output. Latted's pitch is that a unified editor eliminates this overhead.

---

## 4. Product Mechanics

Latted is described as an all-in-one tool to generate and edit professional AI video projects. Based on available information:

**Core capabilities:**
- **Long-form video generation:** Generate a 10-minute video from a single prompt, suggesting automated script breakdown, scene sequencing, and multi-model generation routing under the hood.
- **Project-based editing:** Manage hundreds of images and videos as a structured project rather than a flat file folder, implying a timeline, asset library, and scene organizational structure.
- **From-scratch editing:** Users can generate new clips or import existing assets and edit at the clip level, not just full-video generation.
- **Use case coverage:** Marketing videos, content creation, educational content.

**Pivot context:** The founders previously built Fume (AI SWE that solves bugs within Slack). The pivot to AI video suggests they identified a larger or more tractable market opportunity. The technical foundations from Fume (LLM orchestration, workflow automation) are likely reusable.

---

## 5. Key Wedge and Differentiation

**Unified editor as the wedge.** Rather than competing on generation model quality (a race against foundation model labs with billions in compute), Latted competes on the workflow layer. The unified editor combining generation, asset management, timeline, and iteration is the differentiated position.

**Multi-model routing.** A unified editor that can call the best generation model for each task (Runway for motion, Kling for realism, ElevenLabs for voice) has structural advantages over any single-model platform.

**Project persistence.** By treating video production as a project with memory (asset history, prompt iteration history, version control), Latted builds switching costs that individual generation tools cannot match.

**The 10-minute video from one prompt claim** is the boldest wedge. If the output quality is genuinely competitive, this compresses the production cycle from days to minutes for a meaningful segment of use cases.

---

## 6. Customer Profile

**Primary users (current):** Independent creators, freelancers, and small marketing teams using AI video for content creation. The "thousands of creators" mention suggests a bottom-up, self-serve adoption pattern.

**Segment breakdown:**
- **Marketing teams (SMB to mid-market):** Producing product explainers, social ads, brand content. High frequency, moderate quality requirements.
- **Content creators (YouTube, TikTok, Instagram):** Educational content, entertainment. Highly price-sensitive but volume-driven.
- **E-learning and training teams:** Module videos, onboarding content, instructional explainers. Longer-form, structured content. Potentially enterprise-viable.

**The economic buyer question:** In the SMB/creator segment, the same person generates and pays. In enterprise, the buyer is distinct from the user. Enterprise sales adds complexity but dramatically increases ACV.

---

## 7. Business Model and Pricing

No public pricing is available. Based on the competitive set:

- **Freemium + subscription:** Most likely model. Free tier for limited generation minutes, paid tiers for higher limits and advanced features. Comparable platforms charge $12–$76/month for creator plans.
- **Per-minute of output pricing:** An alternative that aligns cost with value delivered.
- **Enterprise licensing:** For teams and organizations needing collaboration, brand asset management, and SSO.

The "thousands of creators" user base without visible B2B enterprise announcements suggests a consumer/prosumer SaaS model currently. The scaling question is whether the ACV is high enough per user, or whether the path to revenue scale goes through enterprise.

---

## 8. Competitive Landscape

**Direct competitors:**

- **Runway:** The most sophisticated AI video generation platform, with strong creator adoption. Recently added timeline features. Well-funded ($236M+ raised). The most credible direct threat.
- **Pika:** Strong in consumer creative video generation. User-friendly but less project-oriented.
- **Kling (Kuaishou), Sora (OpenAI), Luma Dream Machine:** Foundation model capabilities that other platforms (including Latted) may consume as APIs. Threat: if these models build their own editors.
- **Invideo AI, Pictory, Synthesia:** Template-based or avatar-based video platforms. Different use case than custom projects.
- **CapCut (ByteDance):** Dominant mobile video editor now adding AI generation features. Massive distribution advantage.

**Platform risk:** OpenAI (Sora), Google (Veo), and Meta are all developing video generation models and could build editing workflows directly. This is the existential competitive risk for any AI video editor that relies on third-party generation APIs.

---

## 9. Expansion Path

**Phase 1 (Current):** Self-serve creator adoption. Build product-market fit in the prosumer segment, accumulate user feedback to sharpen the editing experience.

**Phase 2:** Enterprise marketing and content teams. Introduce collaboration features, brand asset libraries, team accounts, and workflow integrations. Moves ACV from approximately $20/month to $500–$2,000/month per seat.

**Phase 3:** Vertical-specific products. E-learning platforms need structured video templates, compliance review workflows, and SCORM-compatible exports. This is a high-value vertical with willingness to pay.

**Phase 4:** White-label or API access for platforms that want to embed AI video creation. This mirrors how ElevenLabs and Runway have grown: from end-user product to infrastructure.

---

## 10. What Is Missing from Public Data

- **Generation quality benchmarks:** No public samples demonstrating a 10-minute video generated from a single prompt. This is the central product claim and needs direct evaluation.
- **Revenue or paying user metrics:** The "thousands of creators" claim is vague. No disclosed MRR, conversion rate, or churn.
- **Which generation models are integrated:** Not disclosed. The quality of multi-model routing depends heavily on which APIs are connected.
- **Pivot rationale:** Why did the founders pivot from Fume (AI SWE) to Latted (AI video)? Understanding the decision reveals how they think about market opportunity.
- **Retention and engagement data:** AI video tools often see high initial curiosity but low retention as users hit quality ceilings.
- **Mobile or desktop application:** Unclear whether the product is web-only, desktop, or has mobile capability.

---

## 11. Founder Interview Questions

1. The pivot from Fume (AI SWE for Slack) to Latted (AI video editor) is a significant domain shift. What did you see in Latted that made you abandon Fume, and what evidence do you have that the AI video editing market is large enough to justify the switch?

2. Walk me through how the 10-minute video from a single prompt actually works end to end. What models are you calling, how do you handle scene transitions and narrative coherence, and what does the failure mode look like when output quality is poor?

3. You mention thousands of creators. What is your monthly active user count, your paid conversion rate, and what is the average monthly revenue per paying user today?

4. CapCut is adding AI generation features aggressively, and Runway is building both the generation model and the editor. How do you win in a world where the largest distribution platform builds an AI video editor natively?

5. What is the technical moat in the editor layer: is it the multi-model routing, the timeline UX, the asset management, or something else that would take a well-funded competitor more than 12 months to replicate?

6. How do you think about the risk of your generation API providers (Runway, Kling, etc.) raising prices, restricting API access, or competing directly with you in the editor market?

7. What is your current retention at 30 and 90 days for paid users, and what is the primary reason users give when they churn?

8. Have you identified any enterprise or prosumer customers with materially higher willingness-to-pay than your current creator segment, and if so, what would the product need to become to serve them?

9. Given that the YC launch was under the Fume brand, how do customers and investors perceive the brand continuity, and does the Latted name carry any IP or positioning challenges from that launch?

10. What does the ideal state of Latted look like in 5 years: is it a creator tool, an enterprise content platform, or a generation model marketplace, and which of those is most consistent with what you see in early user behavior?
