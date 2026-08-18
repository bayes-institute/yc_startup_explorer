# Investment Memo: LemonSlice

**YC Batch:** W24 (Winter 2024)
**Stage:** Seed (post-seed, $10.5M raised)
**Sector:** AI Research / Interactive Video Avatars / Developer Infrastructure
**Location:** San Francisco, CA
**Team Size:** 8
**Status:** Active

---

## 1. Executive Summary

LemonSlice is an AI research and product lab building interactive avatar technology: real-time digital characters that can listen, talk, and respond in a live video call from a single photograph. The company has developed what it claims is the world's first "Character World Model," a 20B parameter end-to-end diffusion transformer model that renders interactive video at 20fps on a single GPU. Backed by a $10.5M seed round from Matrix, Y Combinator, Emmett Shear (Twitch), Arash Ferdowsi (Dropbox), and Mantis VC (The Chainsmokers), LemonSlice targets developers and businesses building conversational AI experiences that need a visual layer. The market timing is strong: voice agents are proliferating, and the next natural product evolution is a face. LemonSlice is trying to be the infrastructure layer that provides it.

---

## 2. Company Overview

LemonSlice's core product is an Avatar API that animates any character -- from photorealistic humans to cartoon mascots -- from a single photograph into a real-time, interactive video call. The company's stated mission is to "break the avatar Turing Test": to build digital humans and characters indistinguishable from real humans (or real versions of their character type) on a video call.

The product operates as a developer infrastructure layer: software teams building voice agents, chatbots, customer support tools, or educational products can add a visual face to their AI using LemonSlice's API with minimal code changes. The avatar layer is LLM-agnostic and TTS-agnostic. It sits above the customer's existing AI stack and adds video output without requiring changes to the underlying conversational logic.

Key technical claims: ultra-low latency, 1,000+ concurrent sessions, 24-hour long calls, and support for non-human characters (the only avatar platform claiming this capability at this quality level). Pricing starts at $8/month for individuals; commercial and enterprise tiers available. Per-minute API usage runs approximately $0.16 for the base model.

---

## 3. Problem and Market Opportunity

The voice AI market has exploded. ElevenLabs, Hume, PlayAI, and others have made high-quality synthetic speech widely available. LLMs from OpenAI, Anthropic, and Google power increasingly capable conversational agents. The missing layer is visual presence: a face that makes the interaction feel human, trustworthy, and engaging.

Research consistently shows that visual presence in communication improves trust, engagement, and outcomes, whether in customer service, education, or sales. As AI agents increasingly interact with humans in high-stakes contexts (sales, support, healthcare, education), demand for humanized visual interfaces will grow in proportion to the deployment of voice agents.

LemonSlice has identified a specific architectural gap: traditional avatar technology (deepfakes, GAN-based generation, pre-rendered video) cannot handle non-human characters, cannot respond dynamically to novel situations, and cannot achieve the expressive quality needed to feel natural in real-time conversation.

Total addressable market spans customer service (contact centers globally process billions of interactions annually), edtech (language learning, tutoring, training), sales enablement, entertainment, and physical installations (kiosks, museums, retail). A conservative estimate of the interactive avatar API market opportunity is several billion dollars within five years as voice agent deployments scale.

---

## 4. Product and Technology

**Character World Model (LemonSlice-2.1):** A 20B parameter end-to-end diffusion transformer video model generating every pixel in real time at 20fps on a single GPU. Handles natural expressions, lip sync, and body language. Supports non-human characters (the key technical differentiator). Enables character appearance, emotion, and action updates during live sessions.

**Competitive technical framing:** Traditional avatar approaches use deepfakes or generative stitching. Both fail at non-human characters and produce uncanny valley artifacts at scale. The Character World Model trains from scratch on interactive conversation, meaning the model natively understands what it means for a character to listen vs. speak vs. react.

**API architecture:** WebRTC-based real-time video delivery. REST endpoints for session creation, control, and management. Drop-in hosted widget option (two lines of code). Compatible with any TTS and any LLM -- the customer's existing voice agent stack requires no changes.

**Key product metrics:** Ultra-low latency, 1,000+ concurrent sessions, 24-hour session duration support. These specs suggest genuine enterprise-grade infrastructure rather than a demo.

Timeline: April 2025, released LemonSlice-1 (first Character World Model). Current: LemonSlice-2.1 (production model, 20B parameters).

---

## 5. Business Model

LemonSlice operates on an API/SaaS hybrid:

- **Self-serve subscriptions:** Plans starting at $8/month with included usage credits
- **Per-minute API pricing:** approximately $0.16 per minute of avatar session on the base model
- **Enterprise tier:** Custom pricing for high-volume applications and enterprise support
- **BYOLLM / BYO voice:** Customers can bring their own LLM or voice model on any tier, making LemonSlice a pure infrastructure play

This model is attractive: recurring subscription revenue with usage-based upside creates a revenue profile that scales with the customer's own growth. The API-first approach means LemonSlice benefits from every voice agent deployment that chooses to add a visual layer, without bearing the cost of building the underlying conversational intelligence.

The Twilio/Stripe analogy is instructive: LemonSlice aspires to be the communications infrastructure layer for interactive AI video, analogous to how Twilio is the infrastructure layer for voice/SMS.

---

## 6. Traction and Milestones

- **$10.5M seed round** raised from Matrix, YC, Emmett Shear, Arash Ferdowsi, and Mantis VC (December 2025): strong signal of investor conviction
- **April 2025:** Launched LemonSlice-1, the first Character World Model
- **TechCrunch coverage** of the seed round (December 2025): mainstream tech press validation
- **Gizmodo coverage** (July 2026): President Trump chatting with an AI Teddy Roosevelt about the Panama Canal, a high-visibility cultural moment demonstrating real-world deployment
- **Public product availability:** API access, playground demos, Next.js + LiveKit integration examples live
- **Pricing live:** Indicates paying customers, not just demos
- YC W24 batch completion

Key unknowns: API revenue, number of active developer customers, largest customer deployments, and monthly session volume.

---

## 7. Team

**Lina Colucci, Co-Founder**
MIT PhD and Harvard research background. Previously co-founded a profitable ML company that generated $10M in revenue. Brazilian-American with strong interdisciplinary background (tech plus arts). The $10M profitable prior company is exceptional for a technical founder: it demonstrates commercial execution, not just research capability. Her public YouTube vlog following the YC journey signals comfort with brand building, which matters for a developer-facing API company.

**Sidney Primas, Co-Founder**
MIT PhD dropout in ML algorithms for medical imaging. Co-founded Edge Analytics, an ML consulting company scaling to 12 mostly PhD-level engineers and $3M/year in revenue. Originally from Switzerland. Growing a $3M consulting business to 12 PhD engineers demonstrates talent acquisition and client management skills beyond pure research.

**Andrew Weitz, Co-Founder**
10+ years in AI/ML and synthetic media. PhD in Bioengineering from Stanford University, specializing in medical imaging and computational neuroscience. Co-founded and led machine learning at Edge Analytics alongside Primas. The synthetic media and medical imaging backgrounds are directly applicable to the video diffusion challenge LemonSlice is solving.

**Team Assessment:** Exceptionally strong for an 8-person company. Three PhDs from MIT, Harvard, and Stanford. Two co-founders with prior profitable company experience (Edge Analytics at $3M revenue). The medical imaging background of Primas and Weitz is directly relevant to video generation challenges. Colucci's prior profitable company demonstrates end-to-end commercial execution. This is a research-heavy team that has already demonstrated it can sell.

---

## 8. Competitive Landscape

**Direct competitors:**
- **HeyGen:** The current market leader in AI avatar video. Strong in marketing/sales video use cases; less focused on real-time interactive applications. Does not claim non-human character support.
- **Synthesia:** Enterprise-focused AI video with avatars. Pre-rendered rather than real-time; different use case (training, marketing) than live interactive.
- **D-ID:** Real-time avatar platform with API. Established but lacks the diffusion transformer approach and non-human capability.
- **Tavus:** Personalized video AI, focused on sales outreach rather than real-time interaction.

**LemonSlice's differentiation:** The non-human character capability is genuinely unique and defensible in the short term. Real-time performance at 20fps on a single GPU suggests meaningful compute efficiency advantages. The WebRTC delivery and minimal integration burden differentiate from enterprise-only solutions.

---

## 9. Risks and Mitigations

**Model commoditization risk (High):** The AI video generation space is moving extremely fast. Google, Meta, and OpenAI all have video generation research programs that could yield competitive avatars. The window for LemonSlice to establish itself as the infrastructure standard is 18-24 months.
- Mitigation: First-mover advantage in non-human characters; deepening integrations and switching costs; pursuing enterprise contracts that create lock-in

**Deepfake and misuse risk (High):** Interactive avatar technology has significant potential for misuse: fraud, impersonation, misinformation. Regulatory attention is increasing globally.
- Mitigation: Use-case restrictions in ToS; content policies; proactive engagement with regulators; enterprise focus with identity verification requirements

**Infrastructure scaling risk (Medium):** Real-time video generation at scale requires significant GPU infrastructure investment. As concurrent session demand grows, unit economics must support the compute cost.
- Mitigation: $10.5M seed provides runway; per-minute pricing passes compute costs to customers; efficiency improvements in LemonSlice-2.1 model

**Enterprise sales cycle risk (Medium):** Enterprise buyers face procurement friction: legal review of deepfake policies, data processing agreements, IT security requirements.
- Mitigation: Self-serve API accelerates developer adoption bottom-up; enterprise tier for top-down; product-led growth reduces dependence on long sales cycles

**Competitor with deeper pockets (High):** HeyGen, Synthesia, or a large platform with existing avatar customers could accelerate to real-time with significant investment.
- Mitigation: Non-human character moat; research team depth; Matrix and YC network for follow-on capital

---

## 10. Investment Thesis

LemonSlice is the strongest team in a correctly timed market with genuine technical differentiation. The founders bring a rare combination: three PhDs from MIT/Harvard/Stanford who have already built and sold ML-based commercial products. The Character World Model approach -- training video generation end-to-end rather than layering deepfakes -- is the technically correct bet, and LemonSlice has shipped it first.

The market moment is real: voice agents are proliferating and the next UX layer is video presence. LemonSlice is building the infrastructure for that layer with API-first design, BYOLLM compatibility, and a pricing model that scales with customer growth.

The seed round investors (Matrix, Emmett Shear, Arash Ferdowsi) are operators and investors who understand infrastructure scale businesses. The Twitch and Dropbox founders' involvement provides distribution insight relevant to LemonSlice's developer go-to-market.

This is a high-conviction seed investment. The primary risk is the speed of the AI video generation arms race: execution velocity and enterprise adoption over the next 18 months will determine whether LemonSlice becomes the infrastructure standard or gets commoditized.

---

## 11. Key Concerns and Diligence Priorities

1. What is current API revenue and month-over-month growth? How many active developer accounts are building with the API?
2. What are the largest customer deployments today by session volume, and what use cases are generating the most usage?
3. What is the GPU infrastructure cost per session-minute, and how does that compare to the $0.16 pricing? What is the path to margin improvement?
4. How does LemonSlice plan to prevent misuse for fraud and impersonation at scale?
5. What is the model training roadmap: when is LemonSlice-3, and what capabilities will it add?

---

## Founder Questions

1. What is your current API revenue, and what does the revenue mix look like between self-serve subscriptions, consumption-based API usage, and enterprise contracts?

2. Walk me through your two or three largest customer deployments: what use case are they building, what session volumes are they running, and what feedback have they given on product quality vs. competitors?

3. The non-human character capability is your stated differentiator. Which competitor do you believe is closest to matching it, and what is your technical lead time?

4. What is your gross margin per session-minute at current scale, and what is your path to improving that margin as you grow?

5. HeyGen recently raised significant capital and is aggressively expanding into real-time. What is your specific plan to maintain or grow competitive distance over the next 12 months?

6. How are you thinking about misuse prevention -- specifically, fraudulent impersonation at scale? Have you seen any misuse cases in production, and what was the response?

7. Your research team has deep medical imaging backgrounds. Is there a specific technical advantage that carries over from medical imaging to video avatar generation that competitors without that background would not replicate easily?

8. The enterprise buyer for interactive avatars faces real legal and compliance questions (deepfake policies, data processing, identity verification). How long is your average enterprise sales cycle, and what are the most common objections?

9. You are currently 8 people. What are the 3-5 hires that would most accelerate the business in the next 12 months, and what domains are they in?

10. What is the roadmap for LemonSlice beyond the current avatar API: is there a broader vision for what the Character World Model enables beyond the current product surface?
