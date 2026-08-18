# Stellon Labs -- VC Investment Memo

**Batch:** S25 (Summer 2025) | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 2
**Tagline:** Building tiny frontier AI models that run on edge devices
**Website:** https://stellonlabs.com

---

## 1. Industry Reality and Underlying Pain

The dominant paradigm in AI deployment is cloud-first: models run in large data centers, users send requests over the network, and results come back over the wire. This architecture works well for many applications but creates four structural constraints that cloud-first AI cannot solve.

**Latency.** Round-trip network latency for cloud inference ranges from 50ms to 500ms depending on geography and infrastructure. For real-time applications -- voice assistants, AR/VR overlays, real-time translation, wearable health monitoring -- this latency is the difference between a magical product and an unusable one.

**Privacy.** Sending sensitive data (voice recordings, biometrics, health signals, private messages) to a cloud server creates regulatory exposure (GDPR, HIPAA, CCPA) and user trust barriers. On-device processing means the data never leaves the device -- a categorical privacy upgrade that cloud cannot match.

**Connectivity dependence.** Billions of edge devices operate in connectivity-constrained environments: factories, aircraft, rural areas, underground infrastructure, remote sensors. Cloud-dependent AI fails when the network does.

**Cost at scale.** Cloud inference is cheap at small scale and expensive at large scale. A device with 100 million users making 10 AI requests per day generates 1 billion daily inference calls -- a cost structure that makes most cloud AI business models unworkable without aggressive user pricing.

The problem is that powerful AI models are large. GPT-4-class models require hundreds of gigabytes of memory and purpose-built server infrastructure. Fitting capable intelligence into the 100MB-500MB memory budget of a smartphone or wearable, while maintaining low latency on limited compute, is a genuine research problem that the major AI labs have not prioritized because their business model depends on cloud inference revenue.

---

## 2. Why This Problem Deserves a Company Now

**The edge device market is exploding in AI ambition.** Apple Intelligence (iOS 18+), Samsung Galaxy AI, and Google's Gemini Nano represent platform-level commitments to on-device AI by the world's largest device manufacturers. This creates massive derived demand for high-quality small models that can run on-device. Platform players will build some in-house, but specialized research labs have historically outpaced platform companies in specific capability domains.

**Model compression research has crossed a threshold.** Quantization, pruning, knowledge distillation, and architectural innovations (State Space Models, sub-quadratic attention variants) have converged to make genuinely capable models possible at sub-500MB footprints. This is no longer theoretical -- Whisper-tiny, Phi-3-mini, Gemma 2B, and similar models demonstrate that sub-2B parameter models can perform meaningful tasks. Stellon's KittenTTS demonstrates they can extend this to new domains.

**The TTS market is a perfect proof-of-concept domain.** Text-to-speech is a well-defined, high-value capability with clear quality benchmarks. Cloud TTS solutions (ElevenLabs, Microsoft Azure TTS, Google Cloud TTS) are expensive at scale and require connectivity. On-device TTS enables offline voice assistants, accessibility tools, language learning apps, and wearable voice interfaces that cloud cannot support. KittenTTS's immediate GitHub traction (8K stars, 45K downloads in two weeks) confirms that the developer community recognizes this gap.

**Wearables are the next major compute platform.** Meta Ray-Bans, Apple Vision Pro, and a wave of AI-native wearables all require on-device AI to function at acceptable latency. These devices have tighter memory budgets than smartphones and cannot rely on cloud connectivity. Stellon's research is directly on the critical path for these products.

---

## 3. What Customers Did Before

Before capable small models existed, edge AI developers faced:

**Cloud inference with caching tricks.** Developers using ElevenLabs or Azure TTS cache commonly requested phrases and stream on-demand for everything else. This is a workaround, not a solution -- cache misses reintroduce latency, and coverage is incomplete.

**Legacy small TTS models.** Models like Festival and eSpeak produce speech that is recognizably robotic. They are fast and small but produce output quality that users find unacceptable for consumer products.

**Compromised user experience.** Apps simply disable voice features in offline mode, show loading spinners while waiting for cloud TTS, or warn users about connectivity requirements. The product degrades rather than adapts.

**On-device model distillation (DIY).** Some sophisticated teams built their own distillation pipelines to compress cloud-scale models for on-device use. This requires significant ML research expertise, months of effort, and continuous maintenance as base models improve. It is economically viable only for very large companies with dedicated model teams.

KittenTTS's download velocity suggests there is a large backlog of developers and companies who have been blocked by the absence of a good on-device TTS option and are waiting for exactly this kind of model to exist.

---

## 4. Product Mechanics

Stellon Labs describes itself as an AI research lab building tiny frontier models -- the word frontier is deliberate and important, signaling that the goal is not just small models but small models that approach the capability frontier for their size class.

**KittenTTS (first released model):** A super-tiny text-to-speech model designed to run on smartphones, wearables, and embedded systems. Published as open source on GitHub under the KittenML organization. Key metrics: 8,000 GitHub stars and 45,000 model downloads within two weeks of launch -- exceptionally strong developer traction for a research artifact. Open source positioning suggests the go-to-market strategy is developer adoption first, with commercial products built on top.

**Research roadmap:** Stellon has articulated a staged research agenda progressing from a data foundation layer (semantic and exact search as grounding), to a verification layer (real-time simulation and closed-loop testing), to an intelligence layer (spatial reasoning for placement and routing). For a 2-person team, the existence of a coherent multi-stage research roadmap suggests strong technical vision even if near-term execution is necessarily focused on one capability at a time.

---

## 5. Key Wedge and Differentiation

**Research-first open source as distribution.** Stellon's go-to-market is not sales -- it is research credibility and open-source community trust. KittenTTS's GitHub traction demonstrates this is working: developers find the model, adopt it, build applications on top, and become evangelists. This is the same playbook that built Hugging Face, Stability AI, and Mistral into major companies. Distribution through developer community scales faster than sales and creates compounding network effects as community members contribute, benchmark, and publicize.

**Capability-per-parameter as the core metric.** Stellon competes not on absolute model capability but on capability-per-parameter at the smallest possible model size. This is a defensible research niche: it requires specialized expertise in quantization, architectural efficiency, and task-specific training that is distinct from the scaling-law research that dominates frontier lab efforts.

**Founder background creates a credibility moat.** Rohan Joshi (ex-Meta Research, CMU SCS) brings ML research credentials that make Stellon's technical claims credible to the developer community. Research credibility is a real moat in open-source AI -- developers adopt models from credible researchers before they adopt from unknown teams.

---

## 6. Customer Profile

**Current:** Developer-focused. The initial customer is any developer building an application that requires edge AI inference -- voice interfaces, accessibility tools, IoT products, mobile apps with offline functionality, wearable applications. These developers find Stellon through GitHub and integrate open-source models directly.

**Emerging:** Hardware companies and OEMs building AI-native edge products -- wearables manufacturers, embedded systems companies, automotive tier-1 suppliers, industrial IoT vendors. These are enterprise relationships where Stellon's research translates to licensing agreements, customization contracts, or embedded SDK deals.

**Long-term:** Platform companies (Apple, Samsung, Google, Qualcomm) that want specialized model capabilities for their device ecosystems and are willing to pay for research partnerships or model customization.

---

## 7. Business Model and Pricing

No commercial pricing is publicly disclosed. Stellon is currently operating in the open-source research phase. Likely evolution:

**Phase 1 (current):** Open-source models drive developer adoption and community credibility. Revenue is near zero; value is being built through community growth and usage data.

**Phase 2:** Dual licensing or commercial variant -- the open-source model is free for non-commercial or small-scale use; a commercial license (or a more capable closed variant) is sold to companies building products.

**Phase 3:** Enterprise contracts for custom small model development -- companies with specific edge AI needs (a wearable manufacturer who needs a custom wake-word plus NLU model under 50MB) contract Stellon to develop bespoke models. High margin, research-intensive, defensible.

**Phase 4:** SDK and inference runtime business -- a complete edge AI deployment stack (model plus runtime plus optimization tools) that companies buy to deploy any of their models efficiently on target hardware.

The YC batch and company size suggest Stellon is pre-revenue or very early revenue. The open-source phase makes sense for community building but creates funding dependency on equity until a commercial model is activated.

---

## 8. Competitive Landscape

**Apple, Google, Qualcomm (internal small model efforts):** Platform companies have enormous resources and direct hardware integration advantages for their own devices. Stellon cannot compete head-to-head with Apple on models for Apple devices. The opportunity is in the heterogeneous ecosystem of non-Apple, non-Google devices: Android OEMs, wearables startups, industrial devices, and cross-platform use cases.

**Microsoft (Phi series):** Microsoft Research has published the Phi series with strong benchmarks at sub-4B parameters. These are serious research artifacts from a major lab. Stellon differentiates by targeting even smaller models and specific modalities (TTS is Phi's weakness).

**Hugging Face ecosystem (community small models):** The Hugging Face model hub has thousands of small models. Stellon competes by producing higher-quality, more reliable, better-documented models in specific capability areas.

**ElevenLabs, Play.ht, Azure TTS (cloud TTS competitors):** These are the status quo that KittenTTS displaces for edge use cases. They compete on quality and ecosystem, not on edge deployability. They are not competitors in the on-device space.

**Cartesia, Deepgram (emerging edge TTS startups):** Emerging companies also pursuing on-device voice AI. Competition at the research frontier will be real; differentiation will come from model quality benchmarks and developer relationships.

---

## 9. Expansion Path

**Near-term (0-12 months):** Ship additional capability domains beyond TTS -- logical next steps are wake word detection, keyword spotting, on-device ASR (automatic speech recognition), small language model inference for offline NLU. Each new capability expands the addressable developer base and strengthens the Stellon brand as the go-to source for edge AI models.

**Medium-term (12-24 months):** Activate a commercial model. Options include a commercial license for enterprise KittenTTS users, a custom model development service for hardware OEMs, or a commercial SDK that bundles Stellon models with an optimized inference runtime.

**Long-term:** The vision of powerful tiny models for edge applications scales to being the research backbone for the next generation of ambient computing devices. If Meta's AI glasses, the next generation of Apple AirPods, or industrial IoT devices need capable on-device AI, a research lab with a track record of producing the best-in-class small models for each capability domain is extraordinarily well-positioned to be the supplier.

An acquisition path also exists: Apple, Qualcomm, Meta, or a large semiconductor company (Arm, Mediatek, NXP) acquiring a specialized edge AI research team with proven community traction is a plausible outcome.

---

## 10. What Is Missing from Public Data

- **Revenue and commercialization timeline.** No indication of when or how Stellon plans to generate revenue from its open-source research. The funding runway from YC is finite.
- **Model quality benchmarks.** KittenTTS download numbers are a proxy for interest, not quality. Comparative benchmarks (naturalness MOS scores, latency on specific hardware, model size vs. quality trade-off curves) against competing models would allow a technical assessment of how large Stellon's capability lead actually is.
- **Hardware target specificity.** Edge devices is a broad category spanning smartphones (multi-GB RAM), smartwatches (~100MB), hearing aids (~1MB), and everything in between. Clarity on which hardware constraints Stellon is optimizing for would sharpen the competitive analysis.
- **Commercialization strategy.** Open-source is a distribution strategy; it is not a business model. Understanding how Stellon plans to convert developer community into revenue -- and on what timeline -- is critical to evaluating the investment.
- **Team scaling plan.** Two founders doing frontier AI research is possible but extremely constrained. Understanding how Stellon plans to build the team needed to execute across multiple capability domains simultaneously matters for evaluating execution risk.
- **IP strategy.** In AI research, open-source models are not patentable, but training pipelines, architectures, and proprietary datasets can be protected. Understanding Stellon's IP strategy determines whether there is a defensible moat beyond research credibility.

---

## 11. Founder Interview Questions

1. KittenTTS got 8,000 GitHub stars and 45,000 downloads in two weeks -- that is exceptional developer traction. Of those downloads, how many have you been able to identify as commercial applications in production, and what did those conversations reveal about what those developers are building and what they would pay for?

2. What is the technical performance profile of KittenTTS relative to ElevenLabs or Azure TTS on objective benchmarks (MOS scores, inference latency on a Snapdragon 8 Gen 2, model size in MB) -- and where specifically does KittenTTS win and where does it still lose?

3. Tiny frontier models covers an enormous research agenda. What is your prioritization framework for choosing which capabilities to tackle next after TTS -- what is the signal you are looking for in developer demand, technical feasibility, or commercial opportunity that tells you which capability domain to invest in?

4. Microsoft Research's Phi series, Apple's on-device models, and Google's Gemini Nano are all well-funded efforts in the small model space from organizations with vastly more resources than a 2-person YC company. What is your durable advantage over these efforts, and what do you know about the research problem that they do not?

5. Open-source is your distribution strategy, but what is your revenue strategy and on what timeline? At what point does continuing to release open-source models become insufficient to fund the research, and what does the commercial pivot look like when you need to make it?

6. The YC launch description says your first open-source model got traction immediately. Have you been approached by hardware OEMs, platform companies, or large enterprises about licensing, customization contracts, or acquisition conversations -- and if so, what was the nature of those conversations?

7. Rohan's background is Meta Research and CMU SCS -- deep ML research credentials. Divam's background is in packing intelligence in super-tiny AI models. How did the two of you come together as co-founders, what does each of you own in terms of technical work, and what gap in the team's capability is most important to fill with your first hire?

8. The edge AI space has attracted multiple well-funded startups alongside academic groups spinning out from Stanford, MIT, and CMU. What makes the Stellon research approach specifically different -- architecturally, methodologically, or in terms of training approach -- from what these other groups are doing?

9. Your roadmap describes a staged path from capability research to commercial products. How long do you think it takes to reach a commercialization milestone with your current resources, and what milestones would give you confidence that you should continue down the roadmap versus pivoting to a different application?

10. If you could not raise another round of venture capital, what is the minimum viable commercial product you could build from KittenTTS and your current research that would generate enough revenue to keep the research running -- and would you be willing to build that if it meant slower progress on the broader vision?
