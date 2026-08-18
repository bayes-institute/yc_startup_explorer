# Knowlify -- VC Investment Memo

**Company:** Knowlify
**Batch:** YC S25
**Stage:** Pre-seed / Active
**Location:** San Francisco, CA
**Team Size:** 6
**Founded:** 2025
**Website:** https://knowlify.com

---

## 1. Industry Reality and Underlying Pain

Corporate learning and development (L&D) is a persistent organizational failure masquerading as a solved problem. Companies spend an estimated $370 billion annually on employee training globally, yet the majority of that spend produces content that employees ignore, forget, or never complete. The root cause is not a lack of willingness to learn -- it is a content format problem. Training is delivered in the formats that are cheap to produce: long text documents, static slide decks, hour-long recorded Zoom webinars, and PDF policy manuals. These formats are not how people consume information outside of work; they are holdovers from corporate production economics, not learning science.

Animated explainer videos consistently outperform text and talking-head recordings on engagement and retention metrics. Yet they have historically been prohibitively expensive to produce: a professional 2-3 minute animated explainer video from a production agency costs $5,000-$30,000 and takes 4-8 weeks. At those economics, a mid-size company with 500 employees and 50 distinct training topics cannot afford to animate even a fraction of its content library. The result is that high-quality video is reserved for one-time, high-value productions while the bulk of training stays in slides and PDFs.

The same problem extends beyond training to internal communications, onboarding, customer education, and marketing -- any context where a company needs to explain something clearly to an audience that would rather watch than read.

## 2. Why This Problem Deserves a Company Now

Generative AI has crossed three capability thresholds simultaneously, each necessary to make automatic animated video production viable.

Narration quality is now indistinguishable from professional voice talent in many use cases. ElevenLabs and comparable TTS models produce narration that passes casual listener scrutiny at near-zero cost per word. This removes the most talent-constrained component of explainer video production.

Animation and visual generation can be parameterized from text. The pipeline from a script or document to a structured visual narrative -- choosing scene layouts, generating background illustrations, applying motion -- can now be automated at a quality level acceptable for corporate use cases.

Document-to-script reasoning is a core LLM strength. Converting a training manual, SOP, or policy document into a structured, well-paced script suitable for a 2-3 minute video is exactly the kind of structured summarization and transformation task that current LLMs do exceptionally well. The hardest part of video production -- figuring out what to say -- is now largely automated.

Knowlify's launch tagline -- The ElevenLabs for explainer videos -- precisely positions this moment: ElevenLabs made professional-quality voice generation accessible to everyone; Knowlify intends to do the same for animated video.

## 3. What Customers Did Before

Before Knowlify (and tools like it), companies addressed the video production problem through several imperfect alternatives.

Production agencies: Professional quality at $5K-$30K per video with 4-8 week timelines. Viable only for high-value one-off productions. Not scalable for ongoing content needs.

In-house design teams: Requires Motion designers, animators, and scriptwriters. Only accessible to companies large enough to justify dedicated headcount. Content goes stale and requires expensive rework.

AI tools like InVideo or Synthesia: Video generation with AI avatars or basic templates. Functional but limited in animation quality and branded customization. InVideo is positioned more for consumer social content than corporate L&D.

Sora and Runway: Primarily generative video from text descriptions -- cinematic or creative video generation, not document-to-structured-explainer production.

PowerPoint-to-video converters: Low production quality, primarily useful for narrated slide presentations, not animated explainer videos.

Recorded webinars: Cheap to produce, poor engagement rates, not searchable or modular.

Knowlify's customer Pinnacle Flag explicitly evaluated InVideo and Sora before choosing Knowlify -- a strong signal that the target customer is sophisticated about the alternatives and actively seeking a better solution.

## 4. Product Mechanics

Knowlify operates as a two-channel business with a shared AI production engine.

Knowlify Platform (self-serve): Users upload a source document -- SOP, training manual, policy, blog post, slide deck -- or provide a prompt. The platform generates a narrated, animated video in minutes. Users can edit the result by chatting with the system, describing changes in natural language rather than using a traditional video editor. Output is compatible with major LMS platforms (Workday, Cornerstone, TalentLMS). Videos can be refreshed by updating the source document and re-rendering, eliminating the expensive reshoot cycle.

Knowlify Studio (managed service): For organizations that want a fully managed production experience, Knowlify's production team takes the project from source material through scripting, animation, and delivery. Timeline is 72 hours or less for a finished video. This is positioned as a managed service alternative to a production agency -- same quality outcome, fraction of the time and cost.

The two-channel model serves different buyer segments simultaneously: self-serve for teams that want control and high output volume, studio for teams that want quality assurance and delegation. The shared AI engine means studio work feeds back into platform quality improvement.

Key operational metrics from public data: CMS Vocational Training produced 241 learning videos in 6 weeks (June-July 2026), generating approximately 20 hours of finished content and saving an estimated 363 hours of production time. Pinnacle Flag converted their entire paper-based training library to short-form video, choosing Knowlify over InVideo and Sora.

## 5. Key Wedge and Differentiation

The initial wedge is L&D and training teams at companies with large content libraries and high update frequency -- organizations where content goes stale quickly and the cost of agency production prohibits regular refreshes. Corporate training, compliance, and onboarding content fits this profile precisely: it changes frequently and must be delivered consistently across large, distributed workforces.

Document-to-video as the primary input is a critical product decision. Unlike tools that start with a blank canvas or require users to write a script, Knowlify takes existing organizational documents as input. This is the correct starting point for a corporate buyer: they already have the content in some form, and they need it in a more consumable format.

LMS-native output supports export to Workday, Cornerstone, and TalentLMS -- the enterprise LMS platforms that L&D buyers already use. This is a feature that consumer-oriented video tools do not offer and that signals understanding of the enterprise buyer's workflow.

Chat-based editing allows edits via natural language conversation rather than a traditional video timeline. A compliance manager who needs to change a policy date in a training video can describe the change rather than learn a video editor.

Dual-mode delivery (platform plus studio) means Knowlify can serve both the I want to do it myself and I want it done for me buyer in the same product family -- a broader ICP than pure self-serve tools.

## 6. Customer Profile

Primary ICP: L&D managers, People Ops leaders, and compliance teams at mid-to-large enterprises (200-10,000 employees) who manage training content libraries and face constant demand for content updates. Decision-makers are typically L&D Directors or VP People. Budget comes from L&D or training budget lines.

Secondary ICP: Customer success and marketing teams at B2B SaaS companies who need customer education videos, product explainers, and onboarding content for users.

Emerging ICP (vocational training): Training organizations and apprenticeship providers who need to produce large volumes of instructional content at low cost. This market is underserved by enterprise tools and has extremely high volume potential.

SMB ICP: Smaller companies (field services, construction, food service, retail) who have traditionally relied on paper or verbal training and are converting to digital for the first time. Pinnacle Flag is the archetype.

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on the dual-channel model and enterprise positioning:

Platform (self-serve): Free tier for limited video output; paid individual plan at $50-$150/month for unlimited videos and brand customization; team/enterprise plan at $500-$2,000+/month based on seats, video output volume, and LMS integrations.

Studio (managed service): Per-video pricing likely at $500-$2,000 per finished video depending on length and complexity; retainer model for high-volume customers with predictable monthly output at a fixed fee.

The dual model creates natural upsell mechanics: a customer starts with Studio (paying per video, managed service), demonstrates internal ROI, then converts to Platform as the team builds capability and output volume increases. This mirrors the design agency-to-Canva migration pattern that happened in brand design.

## 8. Competitive Landscape

Synthesia is the dominant brand in AI video for enterprise L&D, but focuses on AI avatar talking-head format rather than animation-first explainer video. HeyGen has excellent AI avatars and translation features but uses a talking-head format. Vyond is the established animated video tool for enterprise L&D but requires manual animation skill with no AI document-to-video capability. Articulate Storyline is the gold standard for eLearning authoring but is a complex authoring tool, not video-first. InVideo is popular and affordable for broad features but is oriented toward consumer and social content. Sora is state-of-the-art for generative video but creates cinematic or creative output, not document-to-structured-explainer.

The key competitive observation is that Synthesia and HeyGen have won the AI avatar talking-head format for enterprise video. Knowlify is positioned in the animated explainer format -- a distinct visual style with different use cases. Vyond owns the traditional animated explainer market but requires manual creation. Knowlify's angle is AI automation of the Vyond workflow.

## 9. Expansion Path

Phase 1 (current): L&D, training, and onboarding content for SMB and mid-market. Prove the document-to-video pipeline at scale (CMS Vocational Training case is the reference).

Phase 2: Enterprise L&D with LMS integration depth. SOC 2 certification and enterprise security features. Multi-language narration for global workforce training.

Phase 3: Customer education and product marketing content for SaaS companies. This is a high-volume, high-value use case: every feature launch, every changelog update, every help center article is a candidate for video.

Platform play: As the content library grows, Knowlify could build video search and analytics -- which training videos are being watched, where viewers drop off, which content drives the best retention outcomes -- moving from production tool to learning analytics platform.

International: Multilingual AI narration is already technically achievable. International expansion primarily requires sales and support localization. The vocational training market is global and underserved everywhere.

## 10. What Is Missing from Public Data

- Revenue figures and ARR -- very early company (founded 2025)
- Platform versus Studio revenue mix and relative margins
- Average video length and quality level produced on the platform versus Studio
- Completion rates and learner engagement data for Knowlify-produced videos versus alternative formats -- the core learning efficacy claim
- Details on the ByteDance customer relationship -- revenue scale, use case, whether it represents enterprise adoption at meaningful scale
- Team backgrounds beyond high-level bios and ownership split among the four founders
- Pricing, ACV, and customer count
- Competitive win rate against Synthesia and Vyond in enterprise L&D evaluations
- Whether the Studio service is human-assisted AI or fully AI-automated
- LMS integration depth -- does Knowlify support SCORM/xAPI for tracking, or just video file export?

## 11. Founder Interview Questions

1. Your tagline is The ElevenLabs for explainer videos -- ElevenLabs won by having definitively the best voice quality. What is the analogous capability where Knowlify is definitively better than every alternative, and how do you measure and maintain that lead?

2. CMS Vocational Training produced 241 videos in 6 weeks -- that is an extraordinary output rate. Walk me through the workflow: how much human effort per video is still required after the AI generates a draft, and at what quality bar were those videos accepted?

3. You list ByteDance as a customer or partner in your imagery. Can you speak to that relationship -- are they a paying customer, a reference, or something else? What does their use case look like?

4. Synthesia is the dominant brand in AI video for enterprise L&D. When you compete against them in a deal, what is the outcome? What segment of the market prefers animation over the avatar talking-head format, and why?

5. Your Studio product promises 72-hour delivery of a finished video. What does that production pipeline actually look like -- is it AI plus human review, primarily human with AI assistance, or fully automated? And what happens when a client's source material is ambiguous or poorly structured?

6. LMS compatibility (Workday, Cornerstone, TalentLMS) is listed as a feature -- but LMS integrations often require SCORM or xAPI compliance for tracking completion and quiz results, not just video upload. Do you support tracking standards, and if not, what is the gap?

7. Training content goes stale quickly -- regulations change, products update, policies evolve. Your platform promises easy re-rendering when source material changes. How are you tracking which videos need updates, and do you have a notification system that tells L&D teams when source documents change?

8. You have 4 founders and 6 total team members. What is the division of responsibilities among the founders, and what does each non-founder employee own? Is the team sufficiently balanced between product and AI on one side and go-to-market on the other?

9. Your self-serve platform competes with InVideo on price and ease of use, while your Studio competes with production agencies on speed and cost. Is there a risk that these two motions pull the company in conflicting directions -- different ICPs, different sales motions, different support models?

10. If you were to run Knowlify's own annual compliance training at a hypothetical 500-person company, what would the end-to-end workflow look like -- from source material to deployed training to completion tracking -- and where in that workflow does Knowlify still require manual human effort?
