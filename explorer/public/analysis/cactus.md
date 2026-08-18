# Cactus -- VC Analyst Investment Memo

**YC Batch:** S25 | **Location:** San Francisco, CA | **Category:** AI Infrastructure / Developer Tools / Edge Computing / Open Source
**Team:** 8 | **Founded:** 2025 | **Website:** https://www.cactuscompute.com
**Data Confidence:** Medium-High -- detailed open-source technical documentation on GitHub, engineering blog with benchmarks, publicly available performance data, and founder backgrounds; no disclosed revenue or customer metrics, consistent with open-source-first strategy

---

## Industry Reality and Underlying Pain

The AI application landscape is bifurcated. Cloud inference (sending queries to OpenAI, Anthropic, Google, or AWS) is the default for most developers because it is simple: one API call, no hardware management, pay per token. But cloud inference has structural limitations that become prohibitive for a specific and growing class of applications: (1) latency -- network round trips add 100-500ms+ on a good connection and degrade to multi-second waits on mobile networks, making real-time applications (voice assistants, on-device agents, live translation) impractical; (2) cost at scale -- cloud inference pricing is appropriate for low-volume applications but becomes expensive at the millions of queries per day that successful consumer apps generate; (3) privacy -- medical, legal, and personal data applications face compliance and user trust problems when data must leave the device; and (4) connectivity dependence -- offline use cases (remote workers, areas with poor coverage, aviation) are simply not addressable.

The alternative -- running AI models on-device -- has historically been impractical. Earlier approaches (TensorFlow Lite, Core ML, ONNX Runtime) were adequate for simple classification tasks but could not run the large language models that define modern AI capability. The consequence is that the smartphone -- a device that billions of people carry with them constantly, with increasingly powerful neural processing units -- is largely untapped as an AI compute surface. Cactus exists to change this by making it practical to run LLMs, vision-language models, and speech transcription models directly on the CPU and GPU of a modern phone, tablet, wearable, or Mac.

## Why This Problem Deserves a Company Now

The timing is driven by two simultaneous advances: model compression has caught up with hardware capability, and mobile hardware has crossed a critical threshold. On the hardware side, the iPhone 17 Pro's neural engine, Apple Silicon M-series chips, and Samsung/Pixel AI processors in 2025-2026 are meaningfully more powerful than their 2022-2023 predecessors. On the model side, the emergence of efficient small language models (Gemma 4 E2B at 2B parameters, Qwen3 at 1.7B, LFM2.5 at 450M) with genuinely useful capability has closed the gap between what fits on a phone and what is useful for real applications.

Cactus's benchmark data is concrete evidence that the window has opened: 37 tokens per second decode on an iPhone 17 Pro with Gemma 4 E2B is sufficient for streaming text generation; 0.51 seconds for a 20-second audio transcription is sub-real-time. These are not research benchmarks -- they are practical performance levels for production apps. The company's engineering blog (detailing custom quantization techniques, Hadamard rotation for 2-bit embeddings, and hybrid edge-cloud routing) demonstrates that the team is working at the technical frontier of what is achievable.

The open-source strategy (GitHub repository, published benchmarks, academic-style blog posts) accelerates adoption in a space where developer trust requires technical transparency. The Needle 26M parameter function-calling model -- distilled from Gemini and published openly -- is a particularly strong signal: it demonstrates Cactus can produce novel, deployable research, not just an inference engine wrapper.

## What Customers Did Before

Developers building applications that needed on-device AI inference had three options, all with significant limitations. Apple Core ML is deeply Apple-specific, does not support the most capable open-source models (Llama, Gemma, Qwen), and requires iOS/macOS-specific implementation that cannot be ported to Android or cross-platform frameworks. llama.cpp is the open-source community standard for CPU-based LLM inference and can run on any platform, but is not optimized for mobile (drains battery, runs slow, no ARM NEON SIMD optimizations for mobile silicon), and has no production SDK for Swift, Kotlin, or Flutter. MLC LLM (Apache TVM-based) offers better compilation but a more complex development experience and lower performance on mobile targets than Cactus claims. None of these alternatives offers Cactus's hybrid edge-cloud routing -- the ability to automatically fall back to cloud inference when the local model is insufficiently confident.

## Product Mechanics

Cactus is a layered inference system comprising four components: Cactus Kernels (ARM NEON SIMD kernels for matmul, attention, quantization optimized for Apple, Samsung, and Pixel silicon), Cactus Graph (a zero-copy computation graph for tensor operations), Cactus Quants (custom rotation-and-codebook quantization from 4-bit to 1-bit for all weight tensors, including the novel CQ3.26 and CQ2.54 mixed-precision formats), and Cactus Engine (the top-level runtime exposing OpenAI-compatible APIs for text completion, speech transcription, embeddings, RAG, vision, and tool calling).

The OpenAI-compatible API design is strategically important: developers who have built against the OpenAI API can migrate to local inference without changing their application code. The hybrid edge-cloud routing (Cactus Hybrid) is equally important for production deployments -- the engine monitors model confidence on each generation and automatically routes to cloud inference when confidence falls below a configurable threshold, ensuring application quality does not degrade for complex queries while maintaining privacy and low-latency benefits for the majority of requests.

SDK bindings exist for Swift, Kotlin, Flutter, React Native, Python, and Rust -- covering the full spectrum of mobile and cross-platform development. Needle (26M parameters, 6000 tokens per second prefill, 1200 tokens per second decode on consumer devices) is a specialized function-calling model purpose-built for on-device agent workflows.

## Key Wedge and Differentiation

The technical wedge is the combination of custom quantization (CQ format), ARM NEON SIMD kernels, and the hybrid edge-cloud architecture. The CQ4 format retains near-identical accuracy to float16 across all standard benchmarks (ARC, HellaSwag, MMLU, GPQA, HumanEval) while achieving significant compression -- this is the core technical claim that enables running useful models on 600-700MB of phone RAM. The benchmark table showing CQ4 matching F16 accuracy across 12 tasks is the empirical anchor for the entire product thesis.

The open-source strategy creates a developer trust moat: by publishing the code, benchmarks, and research, Cactus builds credibility with the developer community that proprietary mobile AI SDKs cannot match. Henry Ndubuaku's decision to leave an AI/ML role at Nvidia to work on Cactus is a meaningful founder signal -- Nvidia's AI/ML roles are among the most coveted in the industry, and leaving to start an open-source edge inference company reflects conviction about the market opportunity.

## Customer Profile

The primary customer is a mobile developer or development team building an application that needs on-device AI capability: voice assistants, real-time transcription apps, on-device chatbots, privacy-sensitive data apps, offline-capable field tools, or wearable AI companions. The persona ranges from an independent iOS developer building a personal productivity app to an enterprise mobile development team adding AI features to a field service application.

The open-source repository (GitHub) is the primary discovery channel; the Python CLI and Homebrew install are the initial engagement points; the commercial SDK (Swift/Kotlin/Flutter bindings) and potentially a paid managed tier for cloud handoff capacity would be the monetization touchpoints.

## Business Model and Pricing

No pricing is publicly disclosed. The open-source repository is free. The most common business model for open-source infrastructure companies in this tier is: open-source core free, paid commercial license for proprietary use cases, and/or a managed cloud service for the hybrid cloud handoff component. The cloud handoff feature (routing queries to cloud inference when local confidence is low) is the natural commercial hook: Cactus could operate a managed cloud inference tier and charge for API usage when applications route to cloud, creating a recurring revenue stream tied directly to application scale.

Given the team of 8 and YC S25 backing, the company is in early revenue exploration; the priority in 2025-2026 is likely developer adoption and community growth, with monetization following adoption at critical mass.

## Competitive Landscape

The mobile AI inference space has multiple active players. llama.cpp (by Georgi Gerganov) is the dominant open-source LLM inference engine with massive community adoption -- Cactus must differentiate on mobile-specific optimization, hybrid routing, and SDK quality rather than model compatibility breadth. Apple Core ML and MLCO are Apple-exclusive. MLC LLM (from the CMU/UW TVM ecosystem) offers similar cross-platform ambitions with a more research-oriented codebase. ExecuTorch (Meta) is focused on PyTorch model deployment and increasingly targeting on-device LLMs. Google MediaPipe and LiteRT cover Android.

The key competitive dynamic is fragmentation: each major platform (Apple, Google, Meta) has its own inference framework optimized for its own hardware. Cactus's bet is that cross-platform developers will prefer a unified solution over managing three separate platform-specific integrations.

## Expansion Path

The most immediate expansion is in model coverage -- supporting the full breadth of HuggingFace open-source models (Llama 4, Mistral, Phi, Gemma, Qwen) with pre-tested CQ conversion and accuracy validation. Beyond model breadth, the expansion vectors are: wearables (Apple Watch, Galaxy Watch, Pixel Watch -- all have increasingly capable NPUs and are natural targets for on-device AI); automotive (car infotainment systems and ADAS computers share the ARM + constrained-compute profile); and enterprise edge deployments (factory floor computers, IoT gateways, and medical devices where privacy or connectivity requirements mandate local inference).

The Needle model -- a 26M parameter function-calling model -- points toward a product layer above the inference engine: purpose-built small models for specific on-device agent use cases (scheduling, reminder setting, device control, context-aware assistants) that Cactus can maintain and distribute as part of its ecosystem.

## What Is Missing from Public Data

Active developer count and GitHub star trajectory are not disclosed. Commercial customer names or case studies are not available. Revenue and funding beyond YC standard terms are not disclosed. The accuracy of benchmark claims has not been independently replicated by third-party researchers (the benchmarks are self-reported). Battery drain and thermal performance benchmarks are notably absent from the public documentation -- these are critical for production mobile deployments where sustained inference loads affect user experience. The business model for monetizing the open-source project beyond cloud handoff is not articulated.

## Founder Interview Questions

1. What is the current GitHub star count and weekly download rate, and how are you measuring developer adoption and retention beyond these vanity metrics?
2. The hybrid cloud handoff is the most compelling commercial hook -- do you operate your own cloud inference infrastructure for this feature, and if so, what is the current cost structure and pricing model?
3. llama.cpp has a massive community lead -- what is the primary technical reason a developer who is already using llama.cpp would migrate to Cactus, and what does that migration look like in practice?
4. Battery and thermal performance are conspicuously absent from the benchmarks -- what does sustained 30-minute inference load look like in terms of battery drain and device temperature on an iPhone 17 Pro?
5. Henry left Nvidia to build Cactus -- what specific insight from Nvidia made you confident that mobile inference was the right bet, and what does Nvidia's own mobile strategy tell you about the competitive dynamics?
6. The Needle function-calling model (26M parameters distilled from Gemini) is a distinctive research contribution -- how are you thinking about building a library of purpose-built small models as a product layer on top of the inference engine?
7. What does the monetization roadmap look like -- when do you expect to have a paid product, who is the paying customer, and what is the rough unit economics model for the business?
8. Cross-platform (iOS + Android) is the stated differentiator, but most successful mobile AI apps are single-platform at first -- are your early adopters primarily cross-platform developers, or iOS-only or Android-only?
9. Enterprise mobile deployments (healthcare, field service, defense) have significant privacy and compliance requirements that make on-device AI attractive -- are you seeing interest from enterprise buyers and how are you approaching that market?
10. What does the company look like in three years -- an open-source project with a managed services business, a developer tools company with broad enterprise adoption, or an acquisition target for Apple, Qualcomm, or a major cloud provider?
