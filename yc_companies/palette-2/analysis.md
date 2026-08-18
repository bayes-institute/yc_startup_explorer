# Palette — VC Investment Memo

**Company:** Palette | **Batch:** YC S26 | **Team Size:** 2 | **Location:** San Francisco, CA
**Website:** palettelabs.com | **Industries:** Generative AI, Video, AI
**Founders:** Josephine Lee (CEO, MIT CS) and Serena Pei (CTO, MIT CS)

---

## 1. Industry Reality and Underlying Pain

The generative AI creative tools market has fragmented into a combinatorial nightmare. A creative team trying to produce a branded video campaign in 2025 must navigate Midjourney or Flux for image generation, Runway or Kling or Sora for video, ElevenLabs for voiceover, Suno or Udio for music, CapCut or DaVinci Resolve for editing, and a separate prompt engineering workflow for each. There is no through-line: a character generated in one tool cannot be reliably ported to another. A creative brief written for one generation step has no connection to the next. The workflow is a copy-paste marathon across browser tabs.

This fragmentation creates three compounding problems. First, context loss at every handoff — the creative director's intent must be re-expressed in a new prompt at each tool boundary, and each re-expression introduces drift. Second, character and style inconsistency — maintaining a consistent visual identity across shots and formats requires heroic manual effort or expensive custom model fine-tuning. Third, format proliferation overhead — the same creative asset must be resized, re-paced, and reformatted for Instagram Reels, YouTube, LinkedIn, TikTok, and more, with each format requiring separate production work.

For enterprise creative teams (marketing agencies, brand studios, in-house creative departments), this fragmentation creates a cost and time problem that grows super-linearly with the number of formats and channels they need to produce for.

---

## 2. Why This Problem Deserves a Company Now

The generative AI video and image quality inflection has finally arrived. As of 2025, AI-generated video is commercially viable at a quality level that clients will accept for marketing and content production use cases. This quality threshold is what makes Palette's wedge possible — there is now something worth unifying.

Two years ago, the quality was too low for most enterprise use cases. Two years from now, the underlying models will likely be commoditized APIs. Palette is building in the window when model quality is good enough to replace significant portions of the creative workflow, and the coordination and workflow layer is not yet solved by any incumbent.

The enterprise buyer has also become motivated. Marketing teams are facing pressure to produce more content for more channels with flat or shrinking budgets. Any platform that can demonstrably reduce the per-asset production cost while maintaining brand consistency will have a clear ROI story to tell.

The founding team's MIT computer science and multimodal AI research background positions them to do the hard technical work of making cross-model workflows actually function coherently — not just to build a UI layer over existing APIs.

---

## 3. What Customers Did Before

Creative teams producing video and multimedia content historically relied on:

- **Manual multi-tool workflows** — Adobe Creative Suite (Premiere, After Effects, Photoshop), supplemented by individual generative AI tools accessed separately. Each tool required distinct expertise and handoffs between them were manual.
- **Motion design agencies** for brand video — expensive (tens of thousands per campaign), slow (4-8 week cycles), and impossible to iterate rapidly.
- **Template-based tools** (Canva, Adobe Express) — fast and cheap but not generative, not customizable for unique creative briefs, and not capable of character consistency.
- **Individual generative AI tools** in isolation — Runway for video, Midjourney for images — used by teams but without workflow integration, forcing context re-expression at every step.
- **Custom fine-tuned models** for brand consistency — technically sophisticated teams could fine-tune LoRA models on their brand characters, but this required ML expertise and per-brand investment that most creative teams cannot sustain.

The status quo is genuinely painful: a creative team producing a campaign for 10 formats from 1 brief might spend 3-5 days per campaign in tool-switching overhead alone.

---

## 4. Product Mechanics

Palette positions as a self-improving video studio with a conversational interface as its primary UX paradigm:

**Unified Canvas:** A single workspace where users can generate, edit, and storyboard images, videos, music, and structured content without leaving the platform. The canvas tracks the creative session context — brief, reference materials, generated outputs — so each generation step is informed by prior steps rather than starting cold.

**Conversational Editing:** The user interacts with Palette primarily through natural language. Instructions are executed within the workflow context, not as isolated prompts to a standalone model. This is the core UX insight: context is maintained across edits.

**Character Consistency:** Palette maintains visual consistency for characters and brand elements across shots and formats, addressing one of the most painful gaps in current generative tools. The founder team's multimodal research background likely applies here — this is a technically hard problem that has only recently become tractable.

**Intelligent Routing:** For a given creative output (image, video, voiceover), Palette routes the request through the optimal underlying model. The user does not need to choose a model; Palette chooses based on the content type and creative intent.

**API Access:** Palette exposes an API that allows programmatic access to its generation capabilities using the same credit balance as the web interface, enabling integration into existing production pipelines.

**One Bill, One Workflow:** Consolidates per-model subscription costs into a single Palette credit system, reducing the administrative fragmentation of multi-tool access alongside the workflow fragmentation.

---

## 5. Key Wedge and Differentiation

Palette's wedge is context persistence across the full creative workflow — the idea that an AI studio should remember the brief, the characters, the style intent, and the revision history, and use that context to make every subsequent generation step better without the user having to re-explain it.

This is meaningfully different from a feature aggregator that wraps multiple model APIs in a unified UI. The technical challenge is that different generation models have different input/output schemas, different concepts of character or style, and different quality-performance tradeoffs for different tasks. Building genuine contextual continuity across them requires the kind of multimodal systems research that the MIT-credentialed founders can credibly claim.

**Differentiation from horizontal incumbents (Adobe):** Adobe's Firefly and Premiere AI features are embedded in legacy editing software with professional-grade complexity and a bias toward editing existing assets. Palette is generation-first, prompt-first, and workflow-designed from scratch for AI-native creative teams.

**Differentiation from single-model tools (Runway, Midjourney):** These are excellent at what they do but are model-specific. Switching between them requires manual workflow reconstruction. Palette's value proposition is precisely the coordination across them.

**Differentiation from simple prompt orchestrators:** A pure API wrapper aggregator would lack the character consistency, context persistence, and intelligent routing that Palette claims to offer. The technical depth is the moat.

---

## 6. Customer Profile

**Primary buyers:**
- **Enterprise creative teams** — in-house marketing departments at brands producing high-volume content across digital channels. These teams face format proliferation pressure and need to produce more with flat headcount.
- **Marketing agencies and content studios** — particularly those serving clients who demand brand consistency across campaigns.
- **Content creators and media brands** — YouTube channels, newsletter brands, online education companies that need video content at a cadence they cannot sustain through manual production.

**Secondary buyers:**
- **Training and learning content producers** — companies producing e-learning content, instructional video, onboarding materials at scale.
- **Startups producing their own marketing content** without dedicated creative teams.

**Champion profile:** Creative Director, Head of Content, VP Marketing, Creative Technologist — people who own content production quality and throughput.

---

## 7. Business Model and Pricing

Palette uses a credit-based model. Users purchase credits that are consumed by generation tasks (images, videos, music), with a single credit balance used across both the web interface and the API.

This model has several advantages: it aligns cost with usage, avoids the all-or-nothing commitment of seat-based licensing, and allows Palette to serve both occasional creators and high-volume enterprise production workflows on the same pricing architecture.

Typical enterprise creative tools price in the 500-5,000 USD per month range for team subscriptions. If Palette targets enterprise creative teams, enterprise contracts likely carry custom pricing with volume discounts on credits.

The API access path opens a second motion: developers embedding Palette's generation capabilities into their own products, which could be a high-volume, lower-touch revenue stream.

Being a YC S26 company with 2 founders, Palette is in the earliest stages of commercial traction.

---

## 8. Competitive Landscape

**Unified creative AI platforms:**
- **Adobe Creative Suite with AI (Firefly, Premiere AI)** — the incumbent with deepest enterprise relationships and broadest tool coverage, but hampered by legacy UX paradigm and slower AI adoption pace.
- **Canva Magic Studio** — strong for graphic content creation at scale, weak for video and non-template generation; targets SMBs more than enterprise.
- **Pika Labs, Runway** — leading video generation tools, excellent single-model quality but not unified workflow platforms.

**Emerging competitors:**
- **Kling AI, Hailuo, Minimax** — high-quality video generation models with potential to add workflow features.
- **Opus Clip, Descript** — video workflow tools with AI features, focused on editing existing footage rather than generation from scratch.

**Horizontal threat:** OpenAI Sora, if commercialized with strong API access, could commoditize the video generation layer and shift competition entirely to the workflow and interface layer — which is exactly where Palette is competing.

---

## 9. Expansion Path

**Near-term:** Establish product-market fit with a focused enterprise creative team segment, demonstrating measurable reduction in time-to-campaign and maintaining brand consistency at scale.

**Medium-term:**
- API business targeting developers building creative tools, enabling Palette's generation capabilities to be embedded in third-party products.
- Vertical expansion into specific high-value content categories: e-commerce product video, real estate virtual staging, enterprise training content.
- Team and agency features: project collaboration, brand kit management, client review workflows.

**Long-term:**
- **Brand intelligence layer:** Palette learns a brand's visual identity, voice, and style from its content history and automatically enforces it across all generations without explicit prompting.
- **Autonomous content production:** Given a content calendar and brand guidelines, Palette generates the week's social content autonomously, requiring human review but not human production effort.
- **Marketplace:** A creator marketplace where Palette users can sell or license their custom workflows, character models, and style configurations.

---

## 10. What Is Missing from Public Data

- Revenue, customer count, and any traction metrics — Palette is extremely early (S26, 2 founders), and no commercial metrics are available.
- Specific technical implementation: how character consistency is actually achieved across generation models, and whether this is a proprietary technical contribution or an assemblage of existing techniques.
- Model partnerships or licensing agreements — which underlying models power Palette, and what the commercial terms are.
- Pricing specifics: what do credits cost, how do credits translate to generation volume, and how does this compare to buying model access directly?
- Enterprise customer pipeline — whether any logos have adopted the platform, and whether the enterprise buyer has been validated.
- Team depth: only 2 founders listed. Building a credible enterprise creative AI platform requires engineering talent beyond the founders.
- Differentiation validation: the character consistency and context persistence claims need demonstration. Is this genuinely technically hard, or is it a UI design choice on top of existing model capabilities?

---

## 11. Founder Interview Questions

1. You describe character consistency across shots and formats as a core capability — can you walk me through the technical architecture that achieves this, and what the failure modes are today?

2. The generative AI tools market is moving extremely fast. If OpenAI Sora releases a native workflow interface, or Runway adds a conversational editing layer, what does your moat look like?

3. Who are your earliest enterprise customers, what are they paying, and what is the specific workflow they are using Palette for?

4. Your MIT multimodal AI research background is mentioned prominently — what research or novel techniques from that work are embedded in Palette's core product, and can that background be translated into a durable technical advantage?

5. The intelligent routing across underlying models is described as a feature — how do you handle quality inconsistencies when a model API changes its behavior or pricing, and how do you maintain output quality when your upstream providers change?

6. Your API offering opens up a developer/platform path alongside a direct enterprise path. Which do you believe will be your primary growth engine in the next 12 months, and why?

7. How do you address content rights and intellectual property concerns for enterprise customers who need guarantees that their generated content does not infringe third-party IP or appear in competitors' outputs?

8. You are 2 founders building a platform that enterprise creative teams need to trust for production work — what is your hiring plan, and when do you anticipate needing to grow the engineering team?

9. What is the biggest technical problem you have not yet solved, and what is your timeline to solving it?

10. You founded the company in 2026 — what were you each doing before Palette, what made you start it now, and was there a specific customer conversation or prototype moment that made you confident this was the right problem and right approach?
