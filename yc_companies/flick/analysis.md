# Flick -- VC Investment Memo

**Batch:** F25 | **Status:** Active | **Team:** 2 | **HQ:** San Francisco, CA
**Raised:** $6M Seed (May-Jun 2026) | **YC Partner:** Garry Tan

---

## 1. Industry Reality and Underlying Pain

Hollywood spent roughly $15B on feature film production in 2023 alone, and the global film and video production market exceeds $50B annually. The craft of filmmaking, however, has been locked behind two nearly insurmountable barriers for anyone outside the industry: capital and technical skill. A single short film by professional standards requires camera operators, lighting technicians, actors, casting directors, editors, colorists, sound designers, and composers -- often dozens of people and tens of thousands of dollars for even a modest production.

The generative AI wave created an apparent solution: tools like Runway, Pika, Kling, and Sora can produce 4-15 second video clips from text prompts. These tools are technically impressive but suffer from a fundamental mismatch with the actual unit of filmmaking. Films are not 8-second clips. They are narrative arcs with consistent characters, evolving cinematography, scene-to-scene continuity, and intentional pacing. Stitching individual AI clip generators into a coherent story is currently an expert-level task requiring deep prompt engineering knowledge, multiple paid tools, manual timeline editing in professional software, and hours of iteration to maintain character consistency across scenes.

The result: thousands of creators have experimented with AI filmmaking, produced fragmented short-form content for social media, and been unable to graduate to the medium they actually aspire to make -- a real, story-driven, cinematic short film.

---

## 2. Why This Problem Deserves a Company Now

The timing argument for Flick is unusually strong. Three converging factors make 2025-2026 the inflection point:

First, the underlying generation models (video diffusion, character consistency, controllable cinematography) have reached a quality threshold where festival-caliber output is achievable by non-specialists. Zoey Zhang's AI films winning awards at MIT AI Film Hackathon and the OMNI AI Film Festival in 2025 -- and being published at SIGGRAPH -- are proof points that the output is no longer a novelty but a recognized artistic medium.

Second, the creator economy is maturing from content production (short-form social video) toward IP creation (serialized stories, character-driven films). Platforms like YouTube and emerging AI-native streaming channels are creating distribution infrastructure for long-form AI-generated content. The demand side is ahead of the production tooling.

Third, this is a category-definition moment. The winner of "the Figma for AI filmmaking" will likely be determined in the next 24-36 months, before the major incumbents (Adobe, Runway, DaVinci Resolve) have integrated end-to-end AI workflows. Flick's window to establish the category and the canonical workflow is narrow but real.

---

## 3. What Customers Did Before

Before Flick, aspiring AI filmmakers had three painful alternatives:

- **Stitching multiple point tools:** Using Runway for clips, Midjourney for storyboards, ElevenLabs for voice, CapCut or Premiere for editing. Each tool has a separate learning curve, pricing model, and output format. Character consistency across scenes is nearly impossible without manual prompt engineering per clip.
- **Professional hybrid production:** Hiring human actors for reference footage, then AI-stylizing the output -- requiring both production budget and technical expertise, defeating the purpose of AI democratization.
- **Accepting social-media-grade output:** Producing disconnected 15-second clips optimized for TikTok or Instagram Reels rather than narrative film -- a creative ceiling that frustrates filmmakers with real storytelling ambitions.

Flick's description explicitly notes that existing tools leave users "stuck" -- a signal that high-intent users are starting projects and abandoning them, not that the demand is absent.

---

## 4. Product Mechanics

Flick is described as "Figma for AI filmmaking" -- a canvas-based interface that handles the entire filmmaking workflow in one place:

- **Ideation and storyboarding:** Scene planning and narrative structuring within the canvas, enabling filmmakers to map story arcs before generating any video.
- **AI generation with creative control:** Video clip generation with parameters that go beyond single-prompt generation -- cinematography controls, shot type selection, scene context continuity.
- **Character consistency:** A core technical differentiator. Maintaining the same character's appearance, voice, and mannerisms across scenes is the hardest unsolved problem in AI filmmaking; Flick has built specific tooling around this.
- **Editing and assembly:** Timeline editing within the same canvas, eliminating the export-import loop that breaks creative flow in multi-tool workflows.
- **Community and templates:** A creator residency program produces AI short films weekly; well-known filmmaker collaborations generate "behind-the-scenes" workflow templates that function as both content marketing and product education.
- **Flick TV:** A distribution channel for AI-native original films, creating a closed loop from production to distribution.

The canvas metaphor is deliberate -- it suggests non-linear, visually-organized workflows familiar to designers but alien to traditional video editing software's timeline-first paradigm.

---

## 5. Key Wedge and Differentiation

The wedge is a combination of craft legitimacy and workflow integration. Most AI video tools are built by ML engineers optimizing for technical quality metrics. Flick is co-founded by an award-winning filmmaker -- Zoey Zhang brings the creative intuition needed to design interfaces that match how filmmakers actually think (in scenes, characters, and story arcs) rather than in frames, pixels, and clips.

The SIGGRAPH 2025 publication of Zoey's AI filmmaking paper is a meaningful signal: it suggests the team has developed novel techniques in AI-assisted filmmaking workflows that have passed academic peer review, creating IP and credibility that purely commercial competitors lack.

Festival validation (20+ awards before public launch) serves as both a proof point and a marketing moat -- in a world where "AI-generated" content still carries stigma in serious creative communities, festival recognition reframes the narrative from "novelty" to "legitimate medium."

The Flick TV distribution play is strategically important: by owning distribution, Flick creates a discovery funnel for new creators, a showcase for what the platform can produce, and eventually a direct-to-consumer content business separate from the SaaS tool revenue.

---

## 6. Customer Profile

**Primary:** Indie filmmakers and aspiring directors who have creative vision but lack production budget or crew. This includes film school graduates, YouTube creators with narrative ambitions, and screenwriters who want to visualize their scripts.

**Secondary:** Professional filmmakers using AI for rapid prototyping -- pre-visualization, pitch reels for investors or studios, and experimental creative projects where speed and cost matter.

**Emerging:** Brands and agencies producing branded short films or commercials -- a B2B angle where production cost reduction is quantifiable and ROI is clear.

**Not yet:** Casual social media creators producing quick clips -- Flick's proposition is overkill for this use case; Pika and Runway own that user.

The creator residency program suggests Flick is deliberately cultivating a power-user community first, building platform credibility before broader go-to-market.

---

## 7. Business Model and Pricing

The $6M seed raise with a 2-person team suggests this is very early stage -- primarily pre-revenue or very early ARR. The most natural monetization paths:

- **Subscription tiers:** Based on generation minutes per month, resolution quality, or number of projects. A freemium tier with a watermark drives virality (every Flick-produced film distributed publicly is an ad for the platform). Pro tiers at $30-100/month for serious creators.
- **Credit/usage model:** Pay-per-generation, aligned with compute costs and giving casual users a low-barrier entry point.
- **Studio/agency tiers:** Enterprise pricing for teams collaborating on branded content, with shared asset libraries, brand consistency controls, and commercial licensing of outputs.
- **Flick TV revenue share:** As the distribution platform grows, revenue-sharing with creators (similar to YouTube monetization) could create a flywheel where successful Flick TV creators reinvest in Flick subscriptions.

---

## 8. Competitive Landscape

- **Runway ML:** The incumbent in AI video generation for creative professionals. Strong brand, large model, but clip-centric. Runway is increasingly enterprise-focused; Flick is filmmaker-focused.
- **Pika Labs:** Consumer-grade video generation, optimized for short social clips. Not a direct competitor for narrative filmmakers.
- **Sora (OpenAI):** The highest-quality single-clip generator, but no native editing or multi-scene workflow. Flick can potentially use Sora as a generation backend while owning the workflow layer.
- **Adobe (Firefly Video + Premiere):** The likely long-term threat. Adobe has the professional video editing distribution and trust, but moves slowly on AI integration and risks Innovator's Dilemma from feature-adding into existing products rather than redesigning workflows.
- **CapCut / Jianying (ByteDance):** Dominant in consumer video editing with aggressive AI feature adoption. Consumer-facing, not filmmaker-facing.
- **Kling (Kuaishou) / Wan (Alibaba):** Chinese video generation models catching up quickly on technical quality. Risk of commoditization of the generation layer; Flick's defensibility must be in the workflow, community, and distribution layers.

---

## 9. Expansion Path

Near-term: Build the creator community, generate more festival-winning films as proof points, and reach product-market fit with professional indie filmmakers. Flick TV serves as both a marketing asset and distribution experiment.

Medium-term: Expand to branded content and agency use cases where willingness to pay is higher and production timelines are defined. Build B2B collaboration features (multi-user projects, brand asset management, commercial rights licensing).

Long-term: If Flick TV scales, it becomes a genuine streaming platform for AI-native content -- think early Netflix's strategy of being both a production tool and a distribution network. The platform that controls both production and distribution for AI films captures disproportionate value from the new creative economy.

Adjacent: Localization and dubbing at scale (AI-powered multi-language versions of films), interactive narrative (branching story films), and integration with VR/XR platforms as spatial video demand grows.

---

## 10. What Is Missing from Public Data

- Active user count and monthly generation volume -- the key early engagement metrics.
- Whether festival-winning films drove meaningful inbound interest or the creator community remains small and curated.
- Specific character consistency technique -- is this a novel model architecture or a workflow abstraction over existing models? The SIGGRAPH paper would clarify this.
- Pricing structure and early conversion rates from free to paid.
- Ray Wang's specific role in the product vs. Zoey Zhang's -- the founding pair spans engineering and filmmaking craft, but it is unclear how technical leadership is divided.
- Whether Flick generates video natively or is a workflow layer orchestrating third-party models (Runway, Kling, Sora) -- this determines gross margin and model dependency risk.
- Flick TV content library size and viewer metrics.

---

## 11. Founder Interview Questions

1. Zoey, your SIGGRAPH 2025 paper on AI filmmaking workflows -- what is the core novel technique you developed, and how is it implemented in Flick's product rather than just as a research artifact?
2. Ray, you grew Instagram Stories from zero to 400M DAU -- what specific distribution and growth insights from that experience are you applying to Flick's creator community strategy?
3. Is Flick generating video with proprietary models, fine-tuned open-source models, or orchestrating third-party APIs (Runway/Kling/Sora) -- and how does that choice affect your gross margin and competitive moat?
4. Walk me through the character consistency feature technically -- what specifically allows a character to remain visually and behaviorally consistent across 10 scenes when all existing tools fail at this?
5. Of the 4 AI films that won 20+ festival awards, which one had the longest production time and what were the biggest bottlenecks -- and how much has Flick's own tooling reduced that production time since?
6. Who is the buyer for the "branded content" use case -- is it a creative director at an agency, a brand marketing manager, or a production company -- and how different is the product experience they need versus the indie filmmaker?
7. Flick TV is both a product strategy and a content play -- at what point does the distribution platform become a standalone business, and are you comfortable becoming a media company alongside being a software company?
8. Adobe will eventually integrate AI filmmaking natively into Premiere or a new product. What is your response to that scenario, and what moat will you have built by the time that happens?
9. The creator residency model is an unusual go-to-market for a SaaS company -- what is the conversion rate from residency participant to paying subscriber, and is it a scalable acquisition channel or a brand-building exercise?
10. In 3 years, if Flick is a breakout success, what does the product look like -- is it primarily a prosumer tool, an enterprise content platform, or has it evolved into something fundamentally different from today's vision?
