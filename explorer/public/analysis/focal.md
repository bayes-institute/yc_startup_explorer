# Investment Memo: Focal

**YC Batch:** W24 | **Founded:** 2023 | **Location:** San Francisco, CA | **Team:** 2 | **Status:** Active
**Founders:** Robert Cunningham (MIT math/physics), Felix Wang (Stanford math/CS)
**Website:** focalml.com

---

## 1. Industry Reality and Underlying Pain

Creating professional-quality video has historically required three things that most people do not have: time, money, and specialized technical skill. A produced YouTube episode takes 8-20 hours of editing for every 10 minutes of output. A short film requires cinematography, lighting, sound design, and post-production — each a specialized craft. Professional video production studios charge $5,000-$50,000 per minute of polished content.

This has created a two-tier video market: a professional tier (studios, production houses, high-end marketing agencies) that can afford the tools and talent, and a consumer tier (individual creators, small businesses, educators) that is left with either low-quality output or no output at all. Even powerful consumer editing tools like Adobe Premiere or DaVinci Resolve have learning curves measured in months, not hours.

The demand for video content is accelerating, not decelerating. Short-form video dominates social media engagement. Long-form YouTube content is monetized at scale for individual creators. TikTok, Instagram Reels, YouTube Shorts, and podcasts with video components have created an enormous supply-demand gap: far more people want to produce quality video content than have the skills or time to do so. The bottleneck is creation infrastructure, not distribution infrastructure.

The underlying pain is not just the editing burden but the end-to-end creation barrier: generating a concept, writing a script, casting characters, shooting or generating scenes, adding voice, and assembling the final cut. Each step is a separate skill that has historically required a separate professional.

---

## 2. Why This Problem Deserves a Company Now

The specific timing of Focal's founding (2023, YC W24) coincides precisely with the commercial maturity of foundational AI video generation models. This is not a problem that could have been addressed at scale in 2021 — the models were not good enough. By 2023-2024, a new class of video diffusion models (Sora, Runway Gen-2, Kling, Seedance, Hailuo) reached the point where AI-generated video is visually coherent, temporally stable, and directable enough to serve as a production primitive.

Focal's insight is that no single model solves the full video production pipeline. Veo and Seedance generate video; GPT Image generates stills; no single provider does all of these at best-in-class quality simultaneously. A platform that orchestrates across the best available models — and manages the workflow between them — creates more value than any individual model provider can. This multi-model orchestration play becomes more powerful, not less, as the underlying model landscape improves and fragments.

Character and location consistency — the ability to reuse the same AI-generated character or environment across multiple scenes — is a specific technical capability that crossed a viability threshold in 2023 and is directly required for long-form narrative content. Without it, AI video tools are useful for ads and short clips but cannot support episodic storytelling. Focal explicitly supports this capability.

---

## 3. What Customers Did Before

Video creators attempting to produce narrative content without Focal had several inadequate options:

**Traditional editing software.** Adobe Premiere Pro, Final Cut Pro, and DaVinci Resolve are powerful but require professional training, have steep learning curves, and do not address the content generation problem — they assume you already have footage.

**Stock footage platforms.** Shutterstock, Getty, and similar platforms provide licensed footage that can substitute for original shooting. They are expensive for commercial use and limited in narrative flexibility.

**Single-model AI tools.** Runway ML, Pika Labs, and individual model platforms generate video clips but are not integrated into a full storytelling workflow. A creator still needs to manually stitch clips, generate voiceover separately, manage consistency of characters across scenes, and assemble a timeline — all in separate tools.

**Text-to-video tools for short content.** Tools like HeyGen and Synthesia are designed for talking-head corporate videos and explainer content, not narrative film or episodic TV-style storytelling.

**Hiring professionals.** The most capable but most expensive alternative. A production crew for a short episode costs thousands to tens of thousands of dollars. This option is inaccessible to the vast majority of individual creators.

**Not creating at all.** The most common outcome. Most people who have a creative vision for a video show or film simply do not execute it because the production barrier is too high.

## 4. Product Mechanics

Focal is an agentic video creation platform that handles the full pipeline from script to finished episode. The product integrates multiple generation and editing capabilities into a single workflow:

**Script-to-video pipeline.** Users can start from a concept or bring a finished script. Focal can generate a script from a prompt and then use that script as the production blueprint for the entire episode. This addresses the creative starting-point problem, not just the production problem.

**Multi-model video generation.** Focal integrates Veo, Seedance, Kling, and Hailuo for video generation, allowing users to select the appropriate model for each shot. Models differ in visual style, motion quality, and prompt adherence — having access to multiple models allows routing tasks to the best tool for each scene requirement.

**Image and visual generation.** GPT Image 1.5, Nano Banana (Pro), Z-Image, Flux Klein, and Seedream for image generation. These are used for still shots, character reference images, and scene backgrounds.

**Voice synthesis.** ElevenLabs, InWorld, and OpenAI voice models for dialogue and narration. ElevenLabs for sound effects. This covers the full audio production layer.

**Character and location consistency.** Users can define characters and locations — effectively saving a reference profile — and reuse them across multiple scenes and projects. This is the feature that makes episodic storytelling possible: the same character looks the same in episode 1 as in episode 10.

**Chat-based editing.** Users can edit their timeline through natural language commands ("make this conversation shorter," "replace this with over-the-shoulder shots"). This abstracts away traditional timeline editing for non-technical users while preserving timeline tools for those who want precision.

Commercial licensing: anything created on a paid plan is owned by the user and can be used commercially. The free tier is personal use only.

---

## 5. Key Wedge and Differentiation

Focal's wedge is the agentic full-pipeline approach to narrative video creation, not a single-generation-model approach.

The competitive distinction against standalone model providers (Runway, Pika, Kling) is that Focal is not competing with them — it is orchestrating them. Focal's value increases as underlying models improve, because better models make Focal's outputs better without requiring Focal to build its own generation capabilities. This positions Focal as a platform play rather than a model play, which is strategically more durable as the AI model landscape commoditizes.

Character consistency is the most technically differentiated feature for the target use case (episodic narrative content). Without it, AI video is useful only for one-shot promotional content. With it, a creator can build a recurring cast, develop storylines across episodes, and create the kind of content that builds an audience over time.

The script-to-video pipeline design addresses the creation problem holistically. A user who starts with just an idea and ends with a finished episode has experienced the full value of the platform — not a partial solution that requires stitching together five other tools.

The community discovery feature — where users can browse and share community-generated content — creates a social network layer that generates organic discovery and retention signals.

---

## 6. Customer Profile

Focal's primary customer today appears to be the individual consumer creator — someone who has a story to tell, an artistic project in mind, or a social media content strategy that requires more video than they can produce manually. This includes:

**Indie filmmakers and narrative creators:** People who want to make episodic content or short films but cannot afford professional production. The YC launch described Focal as an "AI movie studio," which directly addresses this segment.

**Social media creators:** TikTok, YouTube Shorts, and Instagram Reels creators who need high-volume AI-generated content to maintain posting frequency. Focal supports vertical video formats explicitly.

**Educators and explainer content creators:** People producing educational video who need consistent visual presentation with voiceover.

**Hobbyist and enthusiast creators:** Focal's blog includes content on "How to Create AI ASMR Lava Cubes Mukbang Videos" — suggesting engagement with niche content communities where AI-generated novelty content is a creative form in itself.

The longer-term customer profile as the product matures is likely to expand toward marketing agencies, independent studios, and corporate communications teams who need to produce video content at scale without building large production teams.

---

## 7. Business Model and Pricing

Focal uses a freemium subscription model with credit-based consumption:

**Free tier:** Explore and create with limited credits. Personal use only; outputs cannot be used commercially. Serves as an acquisition funnel.

**Starter, Standard, and Pro tiers:** Progressively more credits for video, image, and voice generation. Paid plan outputs carry full commercial use rights. Specific pricing for each tier is not disclosed in public materials.

The credit-based model aligns Focal's revenue with actual usage rather than seat count. Heavy users — professional creators producing episodic content — consume more credits and pay more. Light users who produce occasional projects pay less.

The model has natural upsell dynamics: as a creator builds an audience and wants to produce more episodes or higher-quality content, they consume credits faster and upgrade tiers. Success for the creator directly drives revenue for Focal.

The commercial licensing included in paid tiers is a meaningful product feature: creators who earn money from their content (YouTube monetization, brand deals, licensing) need commercial use rights, and this creates a quality signal that paid creators on Focal are actively producing content for monetization purposes — which correlates with retention and higher credit consumption.

## 8. Competitive Landscape

**Single-model platforms:** Runway ML (Gen-3), Pika Labs, and Kling are the most visible AI video generation tools. They generate clips from prompts but are not full production pipelines. Focal integrates these models rather than competing directly against them.

**AI video for marketing:** HeyGen and Synthesia dominate AI video for corporate talking-head content. They are not narrative storytelling tools and serve a different use case with a different buyer (marketing teams, L&D departments).

**OpenAI Sora:** The most formidable potential competitor — if OpenAI builds a full production pipeline around Sora, it could commoditize the orchestration layer. However, Sora remains a generation tool without the full workflow, character consistency, and multi-model integration that Focal provides.

**Adobe and Canva:** Adobe has been integrating Firefly into Premiere and After Effects. Canva has acquired and integrated AI video capabilities. These are existential long-term threats — major incumbents with massive user bases adding AI generation to their existing toolsets. Focal's advantage is that it is purpose-built for narrative video from day one.

**Vertical video tools:** CapCut (ByteDance) is enormously popular for short-form video editing with AI features. It is primarily an editing tool rather than a generation platform, but its scale and user acquisition power make it a distribution threat.

Focal's clearest defensible space is the narrative, episodic storytelling use case — full-episode creation with consistent characters — where no incumbent or well-funded competitor is currently focused.

---

## 9. Expansion Path

The immediate expansion path is deepening the episodic creation workflow: more sophisticated character consistency across more scenes, better scene-to-scene continuity, improved dialogue synchronization, and richer editing controls for professional users.

The medium-term expansion is B2B. Marketing agencies, branded entertainment producers, and corporate video teams all need to produce large volumes of video content with consistent visual identity. Focal's character and location consistency features map directly onto brand consistency requirements.

A developer API for text-to-video workflows is mentioned as a roadmap item. This would open a third distribution channel beyond consumer subscriptions and enterprise direct sales: embedding Focal's generation capabilities into third-party applications.

The model provider landscape itself is an expansion lever. As new frontier video models emerge, Focal's multi-model architecture allows it to integrate them without rebuilding the product. Each new model integration potentially improves output quality in a specific domain without cannibalizing existing capabilities.

Long-term, the most valuable position for Focal is as the distribution layer for AI-generated narrative content — the platform where creators build audiences, not just where they generate individual clips.

---

## 10. What Is Missing from Public Data

Focal is an early-stage company with minimal public financial or operational data:

- Revenue: No ARR or revenue figures are disclosed. Given the W24 batch (early 2024), the company is likely pre-significant-scale.
- User count and retention: How many active users are on the platform, and what does the retention curve look like after a user generates their first episode?
- Credit economics: The cost of generating a minute of video using frontier models (Veo, Kling, etc.) is nontrivial. What is Focal's margin between the price it charges users per credit and the API cost it pays to model providers?
- Character consistency robustness: Character consistency is technically hard and partially dependent on the underlying model's capabilities. How robust is Focal's implementation across diverse character types, complex scenes, and long episode formats?
- Competitive moat on orchestration: If model providers (Runway, Kling, ElevenLabs) decide to build their own full-pipeline creation tools, Focal's orchestration advantage could be undermined.
- Content moderation: AI video generation for narrative content creates significant content moderation challenges around deepfakes, harmful content, and intellectual property violations.

---

## 11. Founder Interview Questions

1. Who is your highest-retention user archetype — what kind of creator comes to Focal, produces content, and comes back within 30 days? What does their content look like and what platform are they publishing it on?

2. Character and location consistency across episodes is technically the hardest part of what you are building. How does your implementation work under the hood — are you using consistent LoRA weights, reference image injection, or something else — and how robust is it for diverse character types or complex scenes?

3. The multi-model orchestration approach means your product quality depends on third parties' model improvements. What happens to your competitive position if one major model provider (Kling, ElevenLabs) decides to build a full-pipeline creation tool that competes directly with Focal?

4. What is your current blended compute margin — the difference between what you charge users per credit and what you pay model providers per API call — and how does that margin evolve as you scale?

5. OpenAI and Adobe both have ambitions in AI video creation and massive distribution advantages. What is the specific defensible moat that Focal has in the narrative storytelling use case that those companies cannot replicate by integrating generation into their existing platforms?

6. How do you handle content moderation — specifically, what prevents users from generating deepfake content using your character consistency features, and how does that risk affect your relationship with the model providers you depend on?

7. Your about page targets indie creators, marketers, and educators broadly. Which of those segments is converting to paid plans most reliably, at what credit consumption level, and what does that tell you about where to concentrate go-to-market investment?

8. The blog content references ASMR mukbang videos and niche AI content formats. Is that a deliberate SEO and discovery strategy, and does the user base creating that type of content look different from narrative film creators in terms of credit consumption and retention?

9. A community discovery feature is visible in your product. Is community-driven discovery a meaningful acquisition channel — meaning, do users discover Focal by seeing other users' content — and what percentage of new signups come from within-platform discovery versus external marketing?

10. What is the hardest creative problem your users are trying to solve that Focal cannot yet address — the use case where they open the platform, attempt something, and give up or go back to traditional tools?
