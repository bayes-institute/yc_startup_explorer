# Kite -- VC Investment Memo

**Company:** Kite
**Batch:** YC S23
**Stage:** Early-stage / Active
**Location:** San Francisco, CA
**Team Size:** 2
**Founded:** 2023
**Website:** https://kite.video

---

## 1. Industry Reality and Underlying Pain

Every software product needs a demo video. Every startup needs a launch video. Every SaaS company needs changelog updates, feature release announcements, and social media content showing their product in action. The demand for high-quality product demo videos has never been higher -- driven by the proliferation of software products, the rise of product-led growth motions that depend on self-serve conversion from video content, and the competitive pressure on every company's landing page.

The problem is that making a great product demo video is genuinely difficult. Capturing clean screen recordings is straightforward; making them look professional is not. Raw screen recordings are cluttered (notification banners, cursor jitter, accidental windows), lack visual context (no device mockup), and require significant post-production to add zooms, smooth transitions, cursor highlighting, annotations, and music. The production quality gap between a raw screen recording and what OpenAI or Figma produces for their product launches represents hundreds of thousands of dollars in agency time and motion graphics expertise.

This has created a structural market gap: companies that cannot afford a video production agency -- or whose output volume is too high for agency economics to work -- have no good option. The alternatives are either too crude (raw screen recordings or basic screen capture tools like Loom) or too complex and time-consuming (bringing a designer into CapCut or Adobe Premiere to hand-craft animations).

## 2. Why This Problem Deserves a Company Now

Three forces converge to make this a compelling market moment.

Content volume requirements have exploded. The rise of product-led growth, the popularity of changelog-driven marketing, and the democratization of social media distribution have all increased the cadence at which companies need to produce demo video content. What was once a quarterly or annual marketing production is now expected to be a weekly or monthly output.

AI has made voiceover and music generation cheap and high-quality. The two remaining costly components of professional demo video production -- narration voiceover and background music -- can now be handled by text-to-speech models and licensed AI music libraries at near-zero marginal cost. This removes the last barrier to making professional-quality demo videos without a production crew.

3D rendering and motion graphics pipelines are now accessible via software abstraction. What previously required a motion graphics designer fluent in After Effects can now be parameterized: given a screen recording and a device type (MacBook, iPhone), generate a professional 3D device mockup with cinematic camera movements and smooth cursor animations. This is a solvable engineering problem, not an art form.

The addressable market is every company that ships software -- which is effectively every company.

## 3. What Customers Did Before

Before Kite, product teams and marketers assembled demo video production from a fragmented toolchain. Raw screen recordings using macOS native tools, QuickTime, or Cleanshot captured content but required extensive post-production. Loom served async video communication -- functional but not designed for external-facing demo polish. ScreenFlow and Camtasia were capable but had steep learning curves and were time-intensive. Adobe Premiere or After Effects with motion graphics templates produced professional quality but required significant design expertise and hours of work per video. Video production agencies charged $5,000-$50,000+ per video with timelines of weeks or months. Canva was good for static design and basic video but not purpose-built for screen recording with 3D device mockups.

The highest-quality demo videos were produced by agencies or in-house design teams. The lowest-quality were raw screen recordings shared via Loom or Twitter. There was no middle path that combined ease of use with Apple-commercial-level production quality.

## 4. Product Mechanics

Kite is a purpose-built screen recorder and video editor that automates the most labor-intensive aspects of demo video production.

Intelligent Recording: Kite records screen activity -- including iPhone recordings -- while simultaneously tracking cursor position, keyboard inputs, and click events. This metadata is what enables intelligent post-production.

Automatic Zoom and Animation: Using the captured cursor and keyboard data, Kite automatically identifies action moments and applies professional 3D zoom animations centered on the relevant UI element. This eliminates the need to manually identify and keyframe zooms -- a multi-hour task in After Effects.

3D Device Mockups: Recordings are automatically composited onto 3D models of the device being recorded (MacBook, iPhone, etc.) with realistic lighting and perspective. This gives every Kite video the visual context of a professional agency production that typically requires a 3D motion graphics artist.

AI Voiceover: Text-to-speech voiceover generation using state-of-the-art models, allowing teams to narrate their demo without hiring voice talent or recording their own audio.

Editing and Assembly: Multiple recordings can be combined into a single video, with text scenes, annotations, speed adjustments, and trim controls. The editing interface is designed for non-professionals -- comparable in simplicity to Canva.

Brand Kit: Companies can upload their logos, colors, and fonts, which are applied consistently across all videos. This ensures that even non-designers produce on-brand output.

Template Library and Music: Pre-built templates reduce the blank-page problem for new users. A free music library provides licensed background audio.

The key insight is that Kite does not try to replace Premiere Pro for professional video editors -- it replaces the agency for the use case where the content is a screen recording that needs to look polished.

## 5. Key Wedge and Differentiation

Kite's wedge is the YC community -- the company reports being used by hundreds of YC companies. This is a high-credibility, high-density early adopter base of exactly the people who need to produce launch videos and demo content constantly. YC companies launch products, iterate publicly, and post changelog updates; they are perpetual demo video consumers.

The technical differentiation is the combination of cursor and keyboard tracking enabling automatic zoom and the 3D device mockup pipeline. These two features together -- neither of which is trivially replicable -- produce the Apple commercial visual quality that distinguishes Kite from Canva, Loom, or raw recordings. A competitor would need to build both of these pipelines from scratch to match the output quality.

The simplicity positioning -- as easy as Canva, looks like OpenAI's product -- is a deliberate reference to two widely understood quality bars in the target market: ease of use from Canva, output quality from one of the most admired product video producers in the industry.

## 6. Customer Profile

Primary ICP: Startup founders, product managers, and marketing teams at software companies (seed through Series B) who need to produce product demo videos frequently and do not have a dedicated video production resource. The YC company cohort is a natural first market.

Secondary ICP: Developer advocates, growth marketers, and content teams at larger technology companies who manage high-volume content calendars and need to produce feature announcement videos, changelog posts, and social media content at a pace that agency production cannot support.

Individual user ICP: Solo founders, indie developers, and freelance product consultants who produce demo content for their own products or clients and previously had to choose between raw screen recordings and hiring a designer.

The buying motion is typically individual or small team self-serve. Enterprise sales are possible for brand kit and multi-seat access, but the primary growth vector is bottom-up PLG.

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on comparable tools and the product's positioning, the likely model is a freemium tier with limited exports or Kite watermark; an individual paid plan at $15-$30/month for unlimited exports, full template access, brand kit, and AI voiceover credits; and a team plan at $50-$100/month per seat or flat team fee for shared brand kits, collaboration, and higher export volumes.

The YC community traction suggests strong word-of-mouth virality: a launch video with Made with Kite branding in the footer is essentially free advertising to every viewer, creating a natural PLG loop.

## 8. Competitive Landscape

Loom is the dominant async video platform with a massive user base but is communication-oriented, not demo-polish-oriented, and has no 3D mockups. Screen Studio is a Mac-native tool with similar 3D mockup capability and strong design but is Mac-only and less feature-rich for team and marketing use cases. Cleanshot X is the best-in-class Mac screenshot and recording tool but has no 3D mockups, no AI voiceover, and no template library. Descript is an AI-powered video editor with a strong brand but is editing-heavy, not screen-recording-first, and has a complex UX. Canva has a massive user base and video templates but lacks native screen recording capability and is not demo-video-specific. Production agencies deliver the highest quality output but charge $5K-$50K per video with weeks of turnaround.

The most direct competitor is Screen Studio -- but Screen Studio is a desktop app, not web-based, and lacks AI voiceover and team collaboration features. Kite's web-native architecture creates collaboration and accessibility advantages.

Loom is the incumbent in the screen recording space but serves a different use case -- async communication to colleagues, not polished external demos. The two products serve the same user but for different jobs-to-be-done.

## 9. Expansion Path

Phase 1 (current): YC community and startup ecosystem. Product demo videos, launch videos, changelog content.

Phase 2: Expand into enterprise marketing teams and developer advocacy. Larger company content calendars require the brand kit and team collaboration features. This also allows for higher ACV through team and enterprise pricing.

Phase 3: Platform play. As AI video generation improves, Kite could integrate AI-generated footage directly into the demo video workflow -- becoming the interface where human screen recordings and AI-generated visual assets are combined.

International expansion: Demo video production is a global need with no geographic limitation. Localization of AI voiceover in multiple languages could accelerate international adoption.

Adjacent use cases: Sales prospecting videos (personalized screen recordings sent to prospects), customer success videos (product tutorials), and onboarding videos (step-by-step product walkthroughs) all follow the same workflow and could be addressed with minor product extensions.

## 10. What Is Missing from Public Data

- Revenue, ARR, and growth rate -- no public disclosure
- Number of paid users versus free users and conversion rate
- Retention metrics -- do users come back monthly or is this a one-time launch video tool?
- Specific export volume per active user -- understanding usage depth
- Whether Kite has raised external funding beyond YC, and at what valuation
- Technical details of the 3D rendering pipeline -- proprietary, or based on existing 3D libraries?
- The iPhone recording capability in detail -- whether it requires a physical cable connection or works via wireless mirroring
- Any enterprise customers or team plan traction beyond the YC startup cohort

## 11. Founder Interview Questions

1. You report hundreds of YC companies as users -- can you share what percentage are on paid plans versus free, and what the most common trigger for upgrade is? Is it the removal of a watermark, unlimited exports, or a specific feature?

2. Screen Studio is arguably your most direct technical competitor for the 3D mockup use case and has strong brand recognition in the Mac power-user community. How do you differentiate from Screen Studio in a conversation with a user who has already tried it?

3. The as easy as Canva positioning is aspirational -- Canva took a decade and hundreds of millions of dollars to achieve that simplicity. Where in your current UX are users dropping off or getting confused, and what is your plan to close the gap?

4. AI voiceover quality has become table stakes across many video tools. What is your text-to-speech provider, and how do you differentiate on voice quality or customization relative to tools that offer the same underlying models?

5. Your team is 2 people. What is the single highest-leverage hire you need to make to accelerate growth, and what is holding you back from making it?

6. The automatic zoom feature depends on tracking cursor and keyboard inputs. What percentage of your recordings successfully generate zooms that users keep without manual adjustment, versus recordings where users override or remove the auto-generated zooms?

7. Demo videos for software products have a natural freshness problem -- a video showing your UI is outdated every time you ship a major redesign. How are you thinking about making it fast and easy to update or re-record sections of existing videos rather than rebuilding from scratch?

8. Loom is the dominant brand in the screen recording space and has Microsoft as a backer. If Loom decides to build 3D device mockups and AI voiceover into their product, how does Kite's position hold up? Is there a segment of the market where you win regardless?

9. The YC community is a strong initial distribution channel, but it is finite. What is your plan for reaching product teams at companies outside the YC network? What growth channels are working beyond word-of-mouth?

10. You mention hundreds of YC companies -- this implies significant brand awareness within YC but modest absolute user counts given the size of the YC network. What does your monthly active user count look like, and what does a typical usage pattern look like -- one video at launch and done, or recurring monthly content production?
