# Keyframe Labs - Investment Memo

**Batch:** P26 (Spring 2026)  **Stage:** Early-stage  **Team:** 2 founders - Parth Radia (CEO), Kaahan Radia (CTO)  **Location:** San Francisco, CA  **YC Partner:** David Lieb  **Website:** keyframelabs.com  **Pricing:** From $0.06/minute  **Category:** AI, Developer Tools, Human Foundation Models, Interactive Avatars, API/SaaS

---

## 1. Industry Reality and Underlying Pain

AI agents are becoming capable of performing real tasks - handling customer calls, conducting interviews, providing tutoring, running sales conversations, delivering therapy-adjacent support. But the dominant interface for all of these agents is text or voice. Voice is better than text for many interpersonal tasks, but it still creates an uncanny valley: you know you are talking to a machine because there is no visual presence, no expression, no eye contact, no body language.

Research consistently shows that humans form trust and comprehension more readily in video interaction than in voice-only or text interfaces. A sales rep on video closes better than one on a phone call. A tutor on video retains students better than an audio-only lesson. A customer service agent on video resolves emotional complaints more effectively than a voice bot. The absence of visual presence from AI agents is not a neutral limitation - it is a meaningful quality degradation in the interaction that reduces conversion, satisfaction, and trust.

The technical barrier has been that generating realistic, emotionally expressive, real-time video of a speaking avatar is extremely hard. Prior avatar technologies (D-ID, HeyGen, Synthesia) could generate scripted video but not real-time interactive video - they were for one-way broadcast, not dialogue. Real-time interactive video avatars require ultra-low latency (under 200ms for the conversational flow to feel natural), photorealistic rendering, authentic facial expression and emotional responsiveness, and the ability to synthesize all of this at scale without prohibitive compute cost. Until recently, the combination of these four requirements exceeded what was technically achievable.

## 2. Why This Problem Deserves a Company Now

Two enabling conditions now align. First, the underlying generative video and neural rendering research has reached a point where photorealistic, emotionally expressive, real-time synthesis is technically feasible - the key breakthroughs have been in efficient neural architectures for video generation and in the training datasets needed to capture the full range of human facial expression and motion. Second, the AI agent market has matured to the point where the demand side is real: companies are actively deploying voice AI agents for customer service, sales, recruiting, education, and healthcare. The interface upgrade from voice to video is a natural next step, and the infrastructure to support it now exists.

Keyframe Labs founders have unusual depth on both sides of this problem. Parth Radia spent five years at Ericsson building foundation models for voice and video synthesis on petascale human datasets - one of the very few places in the world where this kind of infrastructure existed. Kaahan Radia spent five years at Zipline building computer vision systems for autonomous drone operations, with published research at CVPR. The combination of large-scale human data training (Parth) and real-time computer vision systems (Kaahan) is precisely the skill set this problem demands.

## 3. What Customers Did Before

AI application developers who wanted a visual interface for their agents had four imperfect options. They could use voice-only (ElevenLabs, Hume AI, or direct API calls to LLMs with TTS) and accept the quality gap. They could use scripted, pre-rendered video (HeyGen, Synthesia, D-ID) which cannot handle live conversation because rendering takes minutes, not milliseconds. They could build internal avatar technology - an option available only to the largest technology companies with specialized research teams. Or they could use basic webcam-based video with a human-in-the-loop, which defeats the purpose of AI automation.

None of these options solved the real-time interactive video problem at a cost and latency that made them viable for production deployment. Developers who wanted to build video-enabled AI agents were essentially blocked: the technology did not exist as an accessible API.

## 4. Product Mechanics

Keyframe Labs builds human foundation models - neural network architectures trained on large-scale human video datasets - that enable lifelike interactive video avatars. The core capability is real-time synthesis: given a streaming audio input from an LLM-powered voice agent, the model generates synchronized facial video with appropriate emotional expression, lip sync, eye gaze, and head movement. The output is a video stream that can be embedded in any application or delivered over WebRTC.

The product is offered as an API - a few lines of code to integrate into an existing AI agent or application. Developers specify a character (from a library or custom-trained), connect their LLM and TTS pipeline, and receive a real-time video stream. The pricing is usage-based at $0.06 per minute, which positions it as a marginal addition to the cost of running an AI agent conversation. Key technical claims include photorealism (not cartoon or stylized avatars), emotional expressiveness (the avatar expressions respond to the content and tone of what is being said), and ultra-low latency enabling natural conversational turn-taking.

## 5. Key Wedge and Differentiation

The wedge is being the only API for real-time, photorealistic, emotionally expressive video avatars. The claim of photorealism, emotion, and real-time latency combined in a single product is not something any existing provider offers. HeyGen and Synthesia offer photorealism but not real-time. Basic real-time avatar tools offer real-time but not photorealism or authentic emotional range.

The differentiation is rooted in the founding team technical foundation. Having trained on one of the world first petascale human datasets (at Ericsson) is a meaningful barrier - the quality of a video generation model is tightly coupled to the scale and diversity of the training data. Building that dataset from scratch requires both years of investment and distribution access to raw video that most startups cannot acquire. The developer-first API model is the right wedge because it allows rapid distribution through AI agent companies that are actively looking for interface upgrades, without requiring Keyframe Labs to build its own end-user applications.

## 6. Customer Profile

The initial customers are AI application developers - teams building customer service bots, sales outreach tools, AI tutors, digital companions, healthcare intake agents, or recruiting automation tools - who want to upgrade from voice-only to video-capable interfaces. These developers are already paying for LLM inference and TTS; adding $0.06/minute for video is a modest marginal cost that they can pass through to their end customers or absorb as a product quality investment.

Specific high-value verticals include: customer experience platforms deploying AI agents for inbound support or outbound sales; EdTech companies building AI tutoring with higher engagement than text or audio; healthcare and mental health apps where the warmth of video presence matters for trust and compliance; recruiting tools where AI-conducted video screening could replace live phone screens; and digital companion or social AI applications where visual presence is core to the product. Enterprise buyers - large BPOs, CCaaS platforms, major ed-tech companies - are the longer-term high-value customer segment once the API has proven itself in mid-market deployments.

## 7. Business Model and Pricing

Keyframe Labs uses usage-based pricing starting at $0.06 per minute of video generated. This is an intuitive and developer-friendly model: the cost scales directly with usage, enabling small teams to experiment at low cost while creating natural land-and-expand dynamics as successful applications scale. At $0.06/minute: a 5-minute customer service call costs $0.30 in video generation; a company running 10,000 calls per month would pay $3,000/month in video costs; an enterprise running 1M minutes per month would pay $60,000/month. As Keyframe Labs scales volume, the marginal compute cost of inference should decline, allowing for improved margins or competitive pricing. Enterprise and custom character training are likely offered at higher price points with custom contract structures.

## 8. Competitive Landscape

Direct competitors in the real-time interactive avatar space are limited but growing. Tavus (YC) is the most comparable company - it also offers a real-time video avatar API and has been growing rapidly. HeyGen has launched a real-time mode but is primarily known for async video generation. D-ID offers an interactive avatar SDK. Synthesia focuses on scripted training video, not real-time interaction.

The key competitive question for Keyframe Labs is how its photorealism and emotional expressiveness quality compare to Tavus and D-ID in head-to-head evaluation. Winning developers requires being demonstrably better on the quality dimensions that matter most - realism and expressiveness - because latency and developer experience are table stakes. Longer-term, the foundation model providers themselves (Google, Meta, Adobe) could enter this market. The defensibility question is whether Keyframe Labs can accumulate enough proprietary training data, fine-tuning capability, and developer ecosystem lock-in before major players move down-market.

## 9. Expansion Path

From the API infrastructure layer, Keyframe Labs could expand in several directions. It could build a marketplace of avatar characters - licensed likenesses of actors, influencers, or brand characters - that commands higher margins than the base infrastructure. It could offer custom character training (train a model to represent a company branded avatar or a specific person likeness) as an enterprise service. It could move into the application layer for specific high-value verticals (healthcare, education) where the video interface is most critical.

The human foundation model framing suggests a longer-term vision: becoming the infrastructure layer for all AI-human video interaction, analogous to what ElevenLabs is to voice synthesis. If the avatar generation capability is sufficiently good, it becomes the default choice for any developer building an application where a visual human presence matters. Internationally, many markets (Japan, Korea, large-population emerging markets) have strong demand for digital avatar applications - both for language localization (dubbing) and for culturally appropriate digital characters.

## 10. What Is Missing from Public Data

The index page for Keyframe Labs is sparse, providing mostly marketing copy without technical depth or customer references. Current customer names, revenue metrics, and adoption data are not public. It is unclear how Keyframe Labs output quality (photorealism, emotional range) compares to Tavus in a controlled head-to-head evaluation. The latency numbers are not specified precisely - what is the actual end-to-end P95 latency in production? The dataset provenance claim (petascale human dataset from Ericsson) raises questions about licensing and rights to use that data for a commercial product outside Ericsson. The team is two people at Spring 2026 - it is not clear whether the company has hired any additional engineers or has customers in production.

## 11. Founder Interview Questions

1. What is the actual end-to-end latency (P50 and P95) for generating video output given a TTS audio input, and how does that compare to human conversational response times?
2. How does your photorealism and emotional expressiveness quality compare to Tavus in a head-to-head evaluation - are there objective benchmark scores you can share?
3. The Ericsson petascale dataset is a significant claim - what are the data rights for using that training data for Keyframe Labs commercial product, and have you verified there are no IP entanglements?
4. Who are your first production customers, what use case are they deploying, and what is the conversion or engagement improvement they are measuring versus a voice-only interface?
5. What is your current monthly API revenue run rate, and what does the revenue distribution look like across customers (is it concentrated in a few large ones)?
6. Real-time video generation at scale is computationally intensive - what does your gross margin look like at current pricing ($0.06/minute) versus your actual per-minute inference cost?
7. How does the avatar handle out-of-distribution emotional content - situations where the AI agent is saying something the avatar training data did not cover, such as extreme emotional states or culturally specific expressions?
8. Google, Meta, and Adobe all have video generation research programs - what is your defensibility argument in 3 years if they launch real-time avatar APIs with the distribution of their existing developer platforms?
9. How are customers or regulators thinking about disclosure requirements when a person is interacting with a photorealistic video avatar - is there a transparency or consent framework you are building into the product?
10. Beyond character avatars, what is the longer-term vision for human foundation models - are there other applications of this core technology beyond the interactive avatar use case?
