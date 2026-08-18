# Kino AI -- VC Investment Memo

**Company:** Kino AI
**Batch:** YC S23
**Stage:** Early-stage / Active
**Location:** San Francisco, CA
**Team Size:** 4
**Founded:** 2022
**Website:** https://kino.ai

---

## 1. Industry Reality and Underlying Pain

Professional video editing is one of the last major creative workflows that has resisted meaningful software innovation for decades. The dominant tools -- Premiere Pro, Avid, DaVinci Resolve -- were architected for single-seat, local-file workflows and have changed only incrementally since the late 1990s. The result is a craft stubbornly bottlenecked by manual, time-intensive tasks: ingesting raw footage, logging and tagging clips, searching for the right take, assembling a rough cut, and iterating through review cycles.

At the professional end of the market -- film, television, streaming -- post-production houses face enormous cost pressure. A feature or episodic series can spend millions of dollars on editorial labor alone. Assistant editors spend the bulk of their time on fundamentally clerical tasks: syncing audio, organizing bins, adding metadata, pulling selects. The actual creative judgment -- which moment lands, which cut serves the story -- occupies a fraction of total hours. No collaboration-native solution has emerged: editors still work from shared SAN storage or pass project files via Dropbox, an artifact of on-premise infrastructure that predates cloud by decades.

The emergence of large multimodal models capable of semantic video understanding has created a genuine technical inflection point. A system can now search every frame of footage by meaning rather than by file name, understand dialogue and emotion, and surface the right clip without a human logging it. That capability did not exist at useful quality or cost three years ago.

## 2. Why This Problem Deserves a Company Now

Three converging forces make 2024-2026 the correct window to build a new video editing platform.

Semantic search is now viable at scale. Vector embedding models applied to video frames, speech transcripts, and scene descriptions enable footage search by concept rather than filename or manually applied tags. This eliminates the most labor-intensive part of an assistant editor's job.

Cloud-native collaboration has become the professional standard in adjacent tools. Figma proved that creative professionals will abandon local desktop software for browser-based collaboration when the experience is genuinely superior. The migration from Sketch to Figma happened faster than anyone expected because cloud collaboration unlocks workflows -- real-time co-editing, shareable links, version history -- that are impossible to retrofit into desktop apps. Video has not had this moment yet.

AI agent capability has crossed a threshold. The Cursor moment analogy in Kino's own positioning is apt: Cursor showed that an AI coding agent embedded in the editor -- not a chatbot beside it -- can take over large portions of execution while preserving human control over intent. The same architecture applied to video editing means an agent can handle the mechanical assembly of a rough cut, pull selects based on a director's notes, or generate B-roll suggestions, while the editor retains final judgment.

The incumbent tools (Adobe, Avid, Blackmagic) are too locked into legacy architectures and revenue models to rebuild from scratch for this paradigm.

## 3. What Customers Did Before

Before Kino, professional editorial teams assembled workflows from disconnected tools. Frame.io or Wipster handled review-and-approval. Premiere Pro, Avid Media Composer, or DaVinci Resolve served as the NLE, operating on local or SAN-attached storage. Manual logging used tools like Silverstack or spreadsheets, with assistant editors watching through footage to add metadata. Shared Dropbox or Google Drive passed project files, with elaborate conventions to avoid conflicts. ScriptSync or PluralEyes handled audio/video sync as narrow point solutions.

The workflow was asynchronous by default, expensive to coordinate, and required physical co-location or elaborate remote-access setups. No single product owned the full editorial loop.

## 4. Product Mechanics

Kino is a web-native (browser-based) video editor built around three interlocking capabilities.

Collaborative timeline sharing: A Kino timeline is a URL, not a file. Any collaborator with access can view, comment, or edit in real time -- or asynchronously -- without file transfer or version conflicts. This mirrors the Figma model precisely.

Semantic footage search: Kino indexes every frame of uploaded footage so editors can search by meaning, dialogue, emotion, or visual content. Finding the right take goes from a manual scrubbing exercise to a seconds-long query.

AI agents embedded in the editing workflow: Rather than a chatbot sidebar, Kino's agents operate on the timeline directly -- pulling selects based on a brief, assembling rough cuts, applying notes. The human editor works as a director of the agent's output, reviewing and approving rather than performing every mechanical step. This positions Kino as the Cursor for video editing.

The product was validated at the high end -- Hollywood episodic productions -- before being made available more broadly. This is a deliberate credibility strategy: if the most demanding professionals in the world use it, the quality bar is established for less demanding use cases.

## 5. Key Wedge and Differentiation

Kino's wedge is the combination of Hollywood validation plus Figma-style architecture. Winning on a major TV show or film creates a reference customer that signals production-grade quality to the rest of the market. It also creates a beachhead in the segment where editorial labor costs are highest and the ROI of AI assistance is most quantifiable.

The architectural differentiation -- web-native, collaboration-first -- is a genuine moat against incumbents, who cannot rebuild their products without destroying compatibility with existing project formats and workflows. Adobe acquired Frame.io to add collaboration to Premiere, but the result is two separate products with an awkward handoff, not a unified editing experience.

The move to free for everyone after proving Hollywood viability is a classic land-and-expand play: establish credibility at the top, then capture the long tail of content creators, corporate video teams, and indie producers who aspire to the same production quality at a fraction of the cost.

## 6. Customer Profile

Primary (current): Post-production teams at major studios, streaming services, and production companies. Editors, assistant editors, and post supervisors on episodic TV and film who value collaboration and need to reduce assistant editor hours. Decision-makers are typically the post supervisor or head of editorial, with budget derived from the production post budget line.

Expansion (near-term): Corporate video teams, internal communications, and marketing departments at mid-to-large enterprises. These teams produce high volumes of video content with limited production resources and benefit enormously from AI-assisted editing without needing Hollywood-grade color science.

Long tail: Individual content creators (YouTube, TikTok, podcasts with video), indie filmmakers, and small production agencies who find existing tools too complex and expensive for their output volume.

## 7. Business Model and Pricing

Public pricing details are not disclosed. Based on the product architecture and comparable tools, likely models include seat-based SaaS for team/enterprise customers with pricing tiers based on storage, rendering compute, and number of collaborators; production-based pricing for episodic or project-based workflows; and a freemium/prosumer tier with upsell to paid plans for AI agent compute, higher resolution output, and team features.

The free for everyone announcement suggests a PLG (product-led growth) motion layered on top of enterprise direct sales, consistent with the Figma trajectory.

## 8. Competitive Landscape

Adobe Premiere Pro is the market leader with strong ecosystem lock-in but is desktop-first, with collaboration bolted on via the Frame.io acquisition. Avid Media Composer is the broadcast and TV standard but carries a legacy architecture with no meaningful AI roadmap. DaVinci Resolve offers excellent color grading and a free tier but is desktop-only with no collaboration and no AI agents. CapCut and Descript address consumer-grade AI video editing but lack production-grade quality or Hollywood credibility. Runway and Pika are generative AI video tools -- a fundamentally different use case from editorial.

Kino occupies a distinct position: the only web-native NLE with AI agents validated at Hollywood scale. The nearest strategic threat is Adobe building a genuinely unified cloud-native editor with real AI capabilities, which would require a multi-year rebuild and risks cannibalizing Premiere revenue.

## 9. Expansion Path

Phase 1 (current): Win Hollywood productions on collaboration and semantic search. Build reference customers and case studies.

Phase 2: Expand agent capabilities -- automated rough cut assembly, AI-generated music sync, dialogue-driven clip selection, automated color matching across cuts. Move downstream to corporate and prosumer markets.

Phase 3: Become the platform for AI-assisted video production end-to-end -- from footage ingestion through final export, with agent marketplaces for specialized tasks (VFX, subtitles, localization). Potentially integrate AI-generated footage directly into the editing timeline.

Platform opportunity: As AI video generation matures, the editor becomes the integration layer between AI-generated and human-captured footage. Kino is positioned to own that interface.

## 10. What Is Missing from Public Data

- Actual revenue or ARR figures -- no public disclosure
- Specific Hollywood productions or streaming services using the product (likely under NDA)
- Details on compute costs for AI agent operations and the unit economics of the AI features
- Competitive response from Adobe -- whether Premiere's AI features or Frame.io integration is narrowing the differentiation
- Retention and churn data from Hollywood customers -- whether productions continue using Kino after a single show
- Clarity on the free tier strategy: what is free, what converts to paid, and what the conversion funnel looks like
- Whether Kino is building proprietary video AI models or relying on third-party foundation models

## 11. Founder Interview Questions

1. You have described Kino as having a Figma moment and a Cursor moment for video editing -- which of those metaphors is actually driving your go-to-market today, and which is a longer-term aspiration? How do they tension against each other in product prioritization?

2. You validated on Hollywood productions before going free for everyone. Walk me through what the workflow looked like in practice on a specific production -- which tasks did Kino replace, and which did editors still do in traditional tools?

3. What does your AI agent actually do versus what it delegates to the human editor? Where has the agent surprised you by being better than expected, and where has it consistently failed in ways you have not yet solved?

4. The free for everyone move is a significant strategic choice. What is your conversion hypothesis -- what percentage of free users do you expect to pay, for what features, at what price point? Have you tested any of those assumptions?

5. Adobe's acquisition of Frame.io and its AI investments in Premiere are the most credible threat to your collaboration wedge. How do you think about the timeline before they can deliver a genuinely competitive unified cloud editing experience?

6. Your footage search is described as semantic -- are you using third-party embedding models, building proprietary ones, or fine-tuning on production footage? What are the storage and compute costs per hour of footage indexed?

7. Hollywood productions are project-based, not subscription-based -- a show wraps and the team disperses. How do you build retention and recurring revenue when your best customers are inherently transient?

8. You have 4 people. What is the one thing that would cause you to raise a large round and grow headcount aggressively right now, versus staying lean?

9. Video editing has historically been a craft with strong professional identity and guild culture (ACE, IATSE). How have editors responded to AI agents operating on their timelines? Have you encountered resistance, and how do you frame the product to editors who are worried about their jobs?

10. If a major AI video generation company decided tomorrow to build a full editing layer on top of their generation stack, how does Kino's position hold up? Is your moat in the editing workflow itself, or in Hollywood relationships, or in something else?
