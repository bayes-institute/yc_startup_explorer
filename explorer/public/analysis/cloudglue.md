# Cloudglue -- VC Analyst Investment Memo

**YC Batch:** S24 (Summer 2024) | **Location:** San Francisco, CA | **Category:** Developer Tools / Machine Learning / Video / AI
**Team:** 4 | **Founded:** 2024 | **Website:** https://cloudglue.dev
**Data Confidence:** Medium -- Product is live with public documentation, pricing tiers, Python/JS SDKs, MCP server, and Playground; no disclosed customers, revenue figures, or usage metrics. Founder background is well-documented (Snapchat ML, AWS, Arize AI).

---

## 1. Industry Reality

Video is the fastest-growing data type on the internet and in enterprise systems, yet it remains almost entirely opaque to AI agents and applications. Text and structured data have robust extraction, search, and embedding infrastructure; video does not. For enterprises, this means millions of hours of meeting recordings, product demos, training content, customer calls, and compliance recordings sit in storage systems -- inert, unsearchable, and inaccessible to AI agents that could otherwise act on that information. As LLM-powered agents become the primary interface for knowledge work, the inability to incorporate video context is an increasingly acute capability gap. The video intelligence market is estimated in the multi-billion dollar range, but the infrastructure API layer enabling developers to make video queryable for any AI application -- as a composable primitive rather than a point solution -- is essentially unoccupied at meaningful scale.

## 2. Why Now

(1) Multimodal AI models (GPT-4V, Gemini 1.5 Pro, Claude 3) have reached sufficient capability to semantically understand visual content in video -- not just transcribe speech, but understand what is happening, who is speaking, and what appears on screen. (2) The proliferation of AI agent frameworks (LangChain, LlamaIndex, Claude Tool Use) has created structured developer demand for context layer APIs that feed agents with specific data types; video is the most glaring unaddressed gap. (3) The MCP (Model Context Protocol) ecosystem has created a standardized integration surface that Cloudglue has already exploited with an MCP server, giving it native access to Claude Desktop, Cursor, and Windsurf users without custom integration work. (4) Enterprise video volume is exploding: Zoom, Loom, and Teams produce millions of hours of recorded meetings daily that organizations want to analyze but cannot access at scale.

## 3. What Came Before

Developers who needed video understanding previously had to stitch together: a transcription service (AssemblyAI, Deepgram) for audio-only extraction; frame sampling plus image captioning (OpenAI Vision, Google Vision API) for visual content; custom pipelines to merge and index the separate outputs; and a vector database for semantic search over the combined result. This DIY stack is brittle, expensive to maintain, and does not natively support citation-backed answers across large video libraries. Enterprise alternatives were limited: Veritone (media and broadcast focus), Twelve Labs (most comparable direct competitor), and Google Video Intelligence (limited to classification and detection, not semantic reasoning or structured extraction).
## 4. Product Mechanics

Cloudglue provides a unified API platform with two functional layers. Video Document Parsing: Describe (moment-by-moment multimodal description including transcript, diarization, visual descriptions, audio descriptions, sound, and on-screen text); Extract (structured data extraction with custom JSON schema, enabling programmable query of video at scale); and Segment (intelligent shot detection or narrative chapter splitting). Video Reasoning: Search (semantic search across video libraries with natural-language queries and citations); Chat Completion (conversational AI reasoning across hundreds of videos with full citations); and Responses API (next-generation streaming, entity-backed, multi-turn conversational API with background processing). Inputs accepted from local files, direct URLs, YouTube, TikTok, and Loom integrations. Face detection and matching available. Python and JavaScript SDKs are production-ready. An MCP server enables direct integration with Claude Desktop and Cursor. Self-serve pricing tiers run from free through $600/month, with enterprise custom pricing above that.

## 5. Key Wedge

The MCP server integration is a high-leverage distribution play: it places Cloudglue's video capability directly in front of every developer using Claude Desktop or Cursor with minimal friction, creating bottom-up adoption without enterprise sales investment. The multimodal completeness -- not just transcript but visual content, audio, on-screen text, diarization, and face detection in a single unified API response -- creates meaningfully better output quality than transcription-only alternatives. The developer-first product philosophy (clean APIs, comprehensive SDKs, Playground, Schema Builder) follows the Stripe and Twilio model of winning through developer experience before expanding to enterprise sales.

## 6. Customer Profile

Primary: AI-native application developers and teams building video-aware features -- meeting intelligence tools, sales coaching platforms (analyze call recordings), media companies (structured data from video archives), EdTech platforms (make lecture recordings searchable), compliance monitoring, and content moderation systems. Secondary: enterprise teams building internal video knowledge bases from years of recorded training and onboarding content. Buyer: engineering lead or ML engineer. The self-serve pricing tiers indicate a product-led growth motion for initial adoption, with enterprise sales overlay for large-volume contracts.

## 7. Business Model

Usage-based API pricing with tiered self-serve plans ($0, $15, $45, $350, $600/month in disclosed tiers) likely priced on video minutes processed, with premium charges for high-volume extraction or enterprise SLA requirements. This model scales naturally with customer value delivered -- a structurally sound fit for API infrastructure. The risk is on the cost side: multimodal video processing is compute-intensive, requiring simultaneous speech recognition, visual understanding, and OCR pipelines. Gross margin management will be critical as volume scales and as foundational model API costs fluctuate.
## 8. Competitive Landscape

Most direct: Twelve Labs (video understanding API for developers, has raised approximately $50M, launched prior to Cloudglue, has a head start in developer mindshare). Audio-focused with video expansion: AssemblyAI (strong transcription, adding visual understanding). Cloud giants: Google Video Intelligence (limited to classification, not semantic reasoning); AWS Rekognition Video (similar constraints); Azure Video Indexer (similar). Adjacent: Veritone (enterprise media, different buyer profile); Descript and Otter.ai (end-user meeting tools, not infrastructure APIs). The differentiation from Twelve Labs specifically is the most critical question for this investment thesis: both are building video understanding APIs for developers, and the space may not sustain multiple scaled infrastructure players.

## 9. Expansion Path

Phase 1: Capture developer mindshare via PLG (MCP integration, SDKs, Playground, free tier), convert to paying API customers across multiple use cases. Phase 2: Enterprise contracts with high-video-volume buyers -- media companies, compliance-heavy financial services (FINRA call recording requirements), legal (deposition analysis), and EdTech platforms. Phase 3: Vertical-specific products -- Tinycloud (already in beta) appears to be a more consumer-facing video agent built on the same infrastructure. Phase 4: Become the default video context layer that major AI agent frameworks integrate natively, analogous to how Twilio became the default for communication APIs.

## 10. What Is Missing

Key concerns: (a) Twelve Labs is well-funded and has a meaningful head start; the technical and positioning differentiation must be sharper and more durable than also multimodal. (b) A team of 4 is extremely thin for simultaneously executing developer relations, API reliability engineering, enterprise sales, and continuous ML research. (c) Video processing is compute-intensive -- COGS management is a real operational challenge, and gross margins may compress as foundational model providers adjust pricing or as large customers negotiate volume discounts. (d) No publicly disclosed customers, usage metrics, or revenue signals exist -- the product is live and documented, but commercial adoption cannot be assessed externally. (e) The Tinycloud consumer product represents a separate product bet at a 4-person company; the attention split raises execution risk on both the API and consumer tracks simultaneously.
## 11. Founder Interview Questions

1. Twelve Labs is the most direct competitor and is significantly better-funded. In side-by-side benchmarks on the same video corpus, where does Cloudglue output quality demonstrably exceed Twelve Labs, and what is the specific technical basis for that advantage?
2. You have self-serve pricing tiers and an MCP server live. How many developers are actively using the API (DAU, MAU), and what is the conversion rate from free to any paid tier?
3. Video processing is compute-intensive across multiple modalities. What are the current gross margins, and how do those margins change at enterprise-scale video volumes?
4. The founder background spans Snapchat ML infrastructure, AWS, and Arize AI (ML observability). How does the Snapchat experience building ML at scale specifically inform Cloudglue's video understanding architecture and reliability approach?
5. Tinycloud appears to be a consumer-facing product separate from the developer API. With 4 people, which is the primary bet, how is engineering time allocated between the two tracks, and what would cause you to sunset one?
6. The MCP server integration is a smart distribution play. How many developers have installed and are actively using the Cloudglue MCP server, and what are the 3 most common things they are building with it?
7. What does a typical enterprise deal look like in terms of ACV, video volume processed per month, and the primary use case driving the purchase?
8. If Google, OpenAI, or Anthropic natively expose low-cost video-to-structured-data APIs as part of their core model offering, what is the defensible position -- scale, composability, developer experience, specific vertical depth, or something else?
9. The documentation mentions the team actively publishes research in large-scale video and audio understanding. What published work exists, and how does it give Cloudglue a specific technical advantage that cannot easily be replicated by a well-resourced competitor?
10. Among current paying customers, what are the 3 most common use cases, which has the highest net revenue retention, and what does successful customer expansion look like in practice?
